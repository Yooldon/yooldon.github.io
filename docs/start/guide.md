---
title: 写作与维护手册
order: 1
date: 2026-11-27
type: guide
status: settled
---

# 写作与维护手册

功能查询：**修改导航分区**、**修改左侧分组（父页-子页）**、**修改笔记内容，Markdown语法基础**、**修改样式**等。

## 目录层级-文件夹结构

以**信息&知识**分区为例
```text
docs/
├─ knowledge/               ← 一级分区（导航栏分区）
│  ├─ index.md              ← 分区首页（「总览」页）
│  └─ 01哲学/               ← 分组（可折叠的父页）
│     ├─ index.md           ← 分组的名字和排序，写在它的 title / order 里
│     ├─ 中哲.md            ← 子页，名字及排序写在它的 title / order 里
│     ├─ 西哲.md            ← 子页，名字及排序写在它的 title / order 里
│     └─ 心理学.md          ← 子页，名字及排序写在它的 title / order 里
│  └─ 02宗教/               ← 分组（可折叠的父页）
│     ├─ index.md           ← 分组的名字和排序，写在它的 title / order 里
│  └─ 03社会科学/            ← 分组（可折叠的父页）
│     ├─ index.md           ← 分组的名字和排序，写在它的 title / order 里
...
```

## 增加或删除笔记

### 新建一级分区

三处同时修改
1. 新建目录 `docs/knowledge/`，目录中增加文件 `index.md`（`title: 信息&知识`、`order: 0`）
2. `docs/.vitepress/config.mts` 中的 `SECTIONS` 数组加 `'knowledge'`
3. `docs/.vitepress/config.mts` 中的 `nav` 加一行 `{ text: '信息&知识', link: '/knowledge/', activeMatch: '^/knowledge/' }`

### frontmatter 字段

每个 .md 文件开头两条 `---` 之间的部分：

| 字段 | 必填 | 作用 |
| --- | --- | --- |
| `title` | 是 | 左侧菜单和页面标题；不写就用文件名 |
| `order` | 否 | 排序，数字越小越靠前；不写按日期倒序 |
| `date` | 否 | `2026-11-27`，只影响排序 |
| `type` | 否 | `decision` / `failure` / `question` / `reference`，添加标签|
| `status` | 否 | `open` / `settled` / `stale` |
| `source` | 否 | 事实类笔记的出处链接 |
| `verified` | 否 | AI 参与过就写 `no` |

示意如下
```markdown
---
title: 信息&知识
order：0
date：2026-11-27
...
---
```

### 新建左侧分组（父页）

在 `docs/knowledge/` 目录下新建 `01哲学`文件夹，同时在 `docs/knowledge/01哲学/`目录中增加文件 `index.md`（`title: 哲学`、`order: 1`）。

```markdown
---
title: 哲学
order: 1
date: 2026-11-27
---
分组中`index.md`文件中的`order`决定分组的顺序。
```

### 新建子页

在 `docs/knowledge/01哲学/` 目录下新建文件`中哲.md`（`title: 中哲`、`order: 1`）。

```markdown
---
title: 中哲
order: 1
date: 2026-11-27
---
子页 `中哲.md`文件中的`order`决定子页的顺序。
```

## Markdown 基本语法

| 语法 | 效果 |
| --- | --- |
| `# 标题` / `##` / `###` | 一级/二级/三级标题（二级三级会进右侧目录） |
| `**加粗文本**` | **加粗文本** |
| `*斜体文本*` | *斜体文本*|
| `***加粗斜体文本***` | ***加粗斜体文本*** |
| `- 内容` | 无序列表 |
| `1. 内容` | 有序列表 |
| `\| 列 \| 列 \|` | 表格 |
| `内容`| `文本及背景颜色填充`|
| `[文字](地址)` | 网页链接 |

表格写法
```markdown
| 标题1 | 标题2 | 标题3 | `标题`
| --- | --- | --- | `标题与内容分段`
| 内容11 | 内容12 | 内容13 | `内容第一行`
| 内容21 | 内容22 | 内容23 | `内容第一行`
```
表给示意
| 标题1 | 标题2 | 标题3 | 
| --- | --- | --- | 
| 内容11 | 内容12 | 内容13 | 
| 内容21 | 内容22 | 内容23 | 

### 代码块、提示块、注意块、警示块

1. 代码块：三个反引号+语言名称，自带高亮和复制按钮。

````markdown
```markdown
代码或文本内容
```
````

2. 提示块：三个冒号+tip+提示标题，自带高亮和蓝色背景填充。

```markdown
::: tip 提示
内容
:::
```

::: tip 提示
内容
:::

3. 注意块：三个冒号+warning+注意标题，自带高亮和黄色背景填充。

```markdown
::: warning 注意
内容
:::
```

::: warning 注意
内容
:::

4. 警示块：三个冒号+danger+警示标题，自带高亮和红色背景填充。

```markdown
::: danger 警示
内容
:::
```

::: danger 警示
内容
:::

## 数学公式

公式用 LaTeX 语法写：行内一对 `$`，独立成行用两对 `$$`。渲染引擎是 KaTeX，字号和正文一致。

行内示例：质能方程 $E = mc^2$，欧拉恒等式 $e^{i\pi} + 1 = 0$，正态分布密度 $\frac{1}{\sqrt{2\pi\sigma^2}}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$。

独立公式会居中单独占一行：

$$
\int_{-\infty}^{+\infty} e^{-x^2}\,\mathrm{d}x = \sqrt{\pi}
$$

矩阵、方程组这种也放独立块里写：

$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix}
\begin{pmatrix} x \\ y \end{pmatrix}
=
\begin{pmatrix} ax+by \\ cx+dy \end{pmatrix}
$$

常用符号：

| 想写 | 代码 |
| --- | --- |
| 上下标 | `$x_i^2$` |
| 分数 | `$\frac{a}{b}$` |
| 根号 | `$\sqrt{x}$`、`$\sqrt[3]{x}$` |
| 求和／连乘 | `$\sum_{i=1}^{n} a_i$`、`$\prod_{i=1}^{n} a_i$` |
| 积分 | `$\int_a^b f(x)\,\mathrm{d}x$` |
| 极限 | `$\lim_{x \to 0}$` |
| 希腊字母 | `$\alpha\ \beta\ \gamma\ \Delta\ \Omega$` |
| 向量／导数 | `$\vec{v}$`、`$\dot{x}$`、`$\nabla f$` |
| 不等号 | `$\leq$`、`$\geq$`、`$\approx$`、`$\neq$` |

::: tip 三条排版习惯
- 短公式用行内，长公式才独立成块，否则行距会被撑开
- 公式里别写中文标点，会被当成未知符号
- 想加空隙用 `\quad`、`\,`，想强制换行用 `\\`
:::

::: warning 美元符号
`$` 要成对出现才算公式。要写「100 美元」，写成 `100 美元` 或 `\$100`。
:::

## 右侧目录-自动生成

- 抓取正文里的 `##` 和 `###` 二级和三级标题，按先后顺序排序。
- **标题改了，目录自动跟着改**
- 控制目录层级，`####` 及更深的标题不进目录，用加粗或列表。

## 网页布局样式修改

| 文件 | 作用 |
| --- | --- |
| `docs/.vitepress/theme/custom.css` | 布局、留白、配色、字体 |
| `docs/.vitepress/theme/components/SectionTabs.vue` | 第二行分类栏的字号、间距、下划线 |

常用值（都在 `custom.css` 的 `@media (min-width: 960px)` 里）：

| 修改 | 函数 | 当前值 |
| --- | --- | --- |
| 整体左边距（logo / 分类 / 目录共用） | `--gutter` | `50px` |
| 左侧目录栏宽度 | `--vp-sidebar-width` | `280px` |
| 头部总高度 | `--vp-nav-height` | `108px`（64 第一行 + 44 分类行） |
| 正文离左侧目录的距离 | `.VPDoc .container` 的 `padding-left` | `16px`（加上容器自身 32，实际 48） |
| 右侧目录栏宽度 | `.aside` | `250px` |

::: warning 有两组值必须成组改
- 右侧目录是**四个选择器**一起控制宽度：`.aside`（250）、`.aside-content` / `.VPDocAside` / `.VPDocAsideOutline`（220）。只改一个会溢出。
- `--gutter` 改了，导航、分类栏、侧栏三处会一起动，这是设计好的；侧栏里 `.group` 的负外边距也跟着它算，别单独写死数字。
:::

修改配色，改 `:root` 里的品牌色：

```css
:root {
  --vp-c-brand-1: #2563eb;  /* 链接、下划线、当前项 */
}
```

## 如何发布
### 方式一：网页修改及发布

1. 打开 <https://github.com/Yooldon/yooldon.github.io>
2. 进到 `docs/` 下对应目录，**Add file → Create new file**（改已有文件就点编辑）
3. 写完点 **Commit changes**
4. 等 1 分钟，Actions 自动构建部署

适用：在手机或电脑上小范围修改，直接登录Github网页修改。

### 方式二：本地命令

```bash
cd D:\Documents\Project\知识笔记
pnpm dev                   # PowerShell键入上述命令，浏览器打开预览网址http://localhost:5173 
# 本地文件夹修改，.md文件保存后浏览器自动刷新预览。

cd D:\Documents\Project\知识笔记     
pnpm ship "修改说明"        # 另开一个终端，原来到终端保持运行，键入上述命令执行推送，并部署至Github上。
# 打开Github Action网页https://github.com/Yooldon/yooldon.github.io/actions 查看是否部署成功。
```

### 方式三：挂机发布

```bash
cd D:\Documents\Project\知识笔记
pnpm watch:push
#监听 `docs/`目录下的文件变化，停止修改 2 分钟就自动提交并推送。窗口关掉就停止监听。
```

`D:\Documents\Project\知识笔记`目录下已有方式二及方式三的命令脚本，`1-本地预览.cmd` `2-发布.cmd` `3-自动发布.cmd`。

::: danger 三件不要动
- `docs/.vitepress/dist/`：构建产物，每次构建会被覆盖
- `.git-ca/`、`.gh-token.txt`：本机的证书和令牌，已 gitignore
- 在 `.md` 里写 Windows 绝对路径（`D:\...`）：网页上打不开，用 `/knowledge/...` 这种站内路径
:::