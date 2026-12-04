"""把 OneNote 导出的 .docx 转成 VitePress 用的 Markdown。

用法：
    python scripts/onenote2md.py <docx 文件或目录> [输出目录]

    默认输出到 docs/inbox/，图片存到 docs/public/onenote/，
    站内引用路径是 /onenote/<文件名>。

能处理：标题、正文、粗体/斜体、行内代码、列表、表格、图片、超链接、分页。
处理不了：手写笔迹、录音、内嵌附件、OneNote 墨迹公式、页面缩进层级
（笔迹和墨迹公式会变成图片，附件和录音会丢）。
"""

import datetime
import hashlib
import re
import sys
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "docs" / "inbox"
IMAGE_OUT = ROOT / "docs" / "public" / "onenote"
IMAGE_URL_PREFIX = "/onenote"

# Windows 控制台默认 GBK，打印 ✓ 会炸
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def clean(text: str) -> str:
    return text.replace("\u00a0", " ").replace("\u200b", "").strip()


def slugify(title: str) -> str:
    name = re.sub(r'[\\/:*?"<>|]', "", title).strip()
    name = re.sub(r"\s+", "-", name)
    return (name or "untitled")[:60]


def flag(rpr, tag: str) -> bool:
    """读 <w:b/> <w:i/> 这类开关，显式关掉（val=0）不算。"""
    if rpr is None:
        return False
    element = rpr.find(qn(tag))
    if element is None:
        return False
    return element.get(qn("w:val")) not in ("0", "false", "off")


def run_text_to_md(text: str, rpr) -> str:
    text = clean(text)
    if not text:
        return ""

    mono = False
    if rpr is not None:
        fonts = rpr.find(qn("w:rFonts"))
        if fonts is not None:
            name = (fonts.get(qn("w:ascii")) or "") + (fonts.get(qn("w:hAnsi")) or "")
            mono = any(key in name for key in ("Consolas", "Courier", "Mono"))

    bold = flag(rpr, "w:b")
    italic = flag(rpr, "w:i")

    if mono:
        return f"`{text}`"
    if bold and italic:
        return f"***{text}***"
    if bold:
        return f"**{text}**"
    if italic:
        return f"*{text}*"
    return text


def paragraph_inline(paragraph: Paragraph) -> str:
    """把一个段落拼成一行 Markdown，保留超链接和行内格式。"""
    parts = []

    for child in paragraph._p.iterchildren():
        if child.tag == qn("w:hyperlink"):
            rid = child.get(qn("r:id"))
            text = clean("".join(node.text or "" for node in child.iter(qn("w:t"))))
            if not text:
                continue
            url = ""
            if rid:
                try:
                    url = paragraph.part.rels[rid].target_ref
                except KeyError:
                    url = ""
            parts.append(f"[{text}]({url})" if url.startswith("http") else text)

        elif child.tag == qn("w:r"):
            # 一个 run 里可能有多个 <w:t>
            text = "".join(node.text or "" for node in child.iter(qn("w:t")))
            if not text:
                continue
            parts.append(run_text_to_md(text, child.find(qn("w:rPr"))))

    return "".join(parts)


def style_heading_level(style_name: str) -> int:
    if not style_name:
        return 0
    if "Heading" in style_name or "标题" in style_name:
        match = re.search(r"(\d)", style_name)
        if match:
            return max(1, min(6, int(match.group(1))))
    return 0


def list_kind(style_name: str) -> str:
    if not style_name:
        return ""
    if "List Bullet" in style_name or "项目符号" in style_name:
        return "ul"
    if "List Number" in style_name or "编号" in style_name:
        return "ol"
    return ""


def extract_images(paragraph: Paragraph, doc) -> list[str]:
    """把段落里的图片存到 public 目录，返回 Markdown 片段。"""
    results = []
    for blip in paragraph._p.findall(".//" + qn("a:blip")):
        rid = blip.get(qn("r:embed"))
        if not rid:
            continue
        try:
            part = doc.part.related_parts[rid]
        except KeyError:
            continue

        blob = part.blob
        digest = hashlib.md5(blob).hexdigest()[:10]
        ext = Path(part.partname).suffix or ".png"
        name = f"img-{digest}{ext}"

        IMAGE_OUT.mkdir(parents=True, exist_ok=True)
        target = IMAGE_OUT / name
        if not target.exists():
            target.write_bytes(blob)

        results.append(f"![]({IMAGE_URL_PREFIX}/{name})")
    return results


def table_to_md(table: Table) -> str:
    rows = []
    for row in table.rows:
        cells = []
        for cell in row.cells:
            text = " ".join(clean(p.text) for p in cell.paragraphs if clean(p.text))
            cells.append(text.replace("|", "\\|"))
        rows.append(cells)

    if not rows:
        return ""

    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]

    lines = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * width]
    for row in rows[1:]:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def convert(docx_path: Path, out_dir: Path) -> Path:
    doc = Document(str(docx_path))

    blocks = []       # [(kind, text)]
    title = ""
    list_buffer = {"kind": "", "items": []}

    def flush_list():
        if list_buffer["items"]:
            lines = [
                f"- {item}" if list_buffer["kind"] == "ul" else f"1. {item}"
                for item in list_buffer["items"]
            ]
            blocks.append(("list", "\n".join(lines)))
            list_buffer["items"] = []
            list_buffer["kind"] = ""

    for child in doc.element.body.iterchildren():
        if child.tag == qn("w:tbl"):
            flush_list()
            md = table_to_md(Table(child, doc))
            if md:
                blocks.append(("table", md))
            continue

        if child.tag != qn("w:p"):
            continue

        paragraph = Paragraph(child, doc)
        style = paragraph.style.name if paragraph.style is not None else ""

        for image in extract_images(paragraph, doc):
            flush_list()
            blocks.append(("image", image))

        text = paragraph_inline(paragraph)
        if not text:
            continue

        if style in ("Title", "标题"):
            if not title:
                title = clean(text)
            flush_list()
            blocks.append(("h1", text))
            continue

        level = style_heading_level(style)
        if level:
            flush_list()
            blocks.append((f"h{level}", text))
            continue

        kind = list_kind(style)
        if kind:
            if list_buffer["kind"] and list_buffer["kind"] != kind:
                flush_list()
            list_buffer["kind"] = kind
            list_buffer["items"].append(text)
            continue

        flush_list()
        blocks.append(("p", text))

    flush_list()

    if not title:
        title = docx_path.stem
    if not any(kind == "h1" for kind, _ in blocks):
        blocks.insert(0, ("h1", title))

    def render(block):
        kind, text = block
        if kind.startswith("h") and kind[1:].isdigit():
            return f"{'#' * int(kind[1:])} {text}"
        return text

    body = "\n\n".join(render(block) for block in blocks if block[1].strip())
    body = re.sub(r"\n{3,}", "\n\n", body)

    content = (
        "---\n"
        f"title: {slugify(title)}\n"
        f"date: {datetime.date.today().isoformat()}\n"
        "source: OneNote\n"
        "---\n\n"
        f"{body}\n"
    )

    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{slugify(title)}.md"
    target.write_text(content, encoding="utf-8")
    return target


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    source = Path(sys.argv[1])
    out_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_OUT

    files = sorted(source.glob("*.docx")) if source.is_dir() else [source]
    if not files:
        print("没找到 .docx 文件")
        sys.exit(1)

    for file in files:
        try:
            target = convert(file, out_dir)
            print(f"OK  {file.name} -> {target.relative_to(ROOT)}")
        except Exception as error:  # noqa: BLE001
            print(f"ERR {file.name}: {error}")

    print(f"\n图片目录：{IMAGE_OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
