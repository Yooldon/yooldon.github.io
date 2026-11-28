---
title: 快速开始
order: 0
---

# 快速开始

本站**内容介绍**。包括**导航分区**、**站点搭建**、

## 导航分区（四个一级分类）

| 分区 | 内容说明 | 笔记篇数 |
| --- | --- | --- |
| [快速开始](/start/) | 站点说明、写作与维护手册 | 2 |
| [信息&知识](/knowledge/) | 信息收集、知识整理、主题讨论 | 3 |
| [学习&工作](/work/) | 知识学习、工作相关、问题处理 | 2 |
| [生活&兴趣](/life/) | 生活记录、兴趣爱好 | 1 |

## 站点搭建-VitePress搭建知识站

用 VitePress 搭建知识站 ：网站格式参照**Deepseek API 文档**网页，包括导航栏（左上一级分类）、左侧分页（父页-子页结构）、中间笔记内容（可复制的Markdown文本）、右侧本页目录。修改内容发布到`https://yooldon.github.io/`。

## 操作指南

加笔记、改样式、发布上线等网站内容调整，全部写在 [写作与维护手册](/start/guide)中。

## 目录结构

```text
知识笔记/
├─ docs/
│  ├─ .vitepress/
│  │  ├─ config.mts          # 全站唯一的配置：导航、侧栏、目录、搜索
│  │  └─ theme/
│  │     ├─ index.ts         # 继承默认主题
│  │     └─ custom.css       # 只放中文排版
│  ├─ index.md               # 首页
│  ├─ about.md
│  └─ notes/
│     ├─ index.md            # 总览
│     ├─ method/             # 分类
│     │  ├─ index.md         # 分类首页（标题即左侧分组名）
│     │  └─ note-structure.md
│     ├─ tools/
│     └─ dev/
├─ .github/workflows/deploy.yml
└─ package.json
```

约定只有三条：

1. `docs/notes/<分类>/` 就是一个左侧分组，分组名取该目录 `index.md` 的 `title`。
2. 目录里的每个 `.md` 是一页，标题取 frontmatter 的 `title`，没有就用文件名。
3. 排序用 `order`，其次按 `date` 倒序。

## 三个配置决定三栏

`docs/.vitepress/config.mts` 里只有三块是必须懂的：

```ts
themeConfig: {
  // 左上：一级分类（四个分区）
  nav: [
    { text: '快速开始', link: '/start/', activeMatch: '^/start/' },
    { text: '信息&知识', link: '/knowledge/', activeMatch: '^/knowledge/' },
  ],

  // 左侧：每个分区各生成一套目录
  sidebar: {
    '/start/': buildSectionSidebar('start'),
    '/knowledge/': buildSectionSidebar('knowledge'),
  },

  // 右侧：本页目录，只收 H2/H3
  outline: { level: [2, 3], label: '本页目录' },
}
```

`outline.level` 是关键：**只放两层**。放到 H4，右栏会变成一锅粥，锚点也就没人点了。

## 部署到 GitHub Pages

如果仓库名是 `Yooldon/yooldon.github.io`（用户站，域名根），`base` 保持 `/` 不用改。
工作流已经写好，你只需要在 GitHub 上做一次设置：

1. 仓库 **Settings → Pages → Build and deployment → Source** 选 **GitHub Actions**。
2. push 到 `main`，等 Actions 跑完。

::: warning 如果换成项目站
仓库名是 `notes` 这种项目站时，访问路径会带子路径，必须在 config 里加
`base: '/notes/'`，否则 CSS 和图片全 404。
:::

## 常见坑

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 本地正常、线上白屏 | 缺 `base` | 项目站必须设 `base: '/仓库名/'` |
| 链接带 `.html` 打不开 | `cleanUrls: true` 下路径不带后缀 | 链接写 `/knowledge/method/x`，不要写 `x.md` |
| 中文搜不到 | 本地搜索按空格分词 | 标题里用完整词，或用 Algolia DocSearch |
| 侧栏分组顺序乱 | `order` 写成字符串 | `order` 必须是数字 |




## 关于本站

这是 Yooldon 的个人知识库，用 [VitePress](https://vitepress.dev/) 构建，托管在 GitHub Pages。

## 联系

- GitHub：[@Yooldon](https://github.com/Yooldon)