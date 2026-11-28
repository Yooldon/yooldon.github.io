---
title: 快速开始
order: 0
---

# 快速开始

本站**内容介绍**。包括**导航分区**、**站点搭建**、**操作指南**、**目录结构**、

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

## 关于本站

这是 Yooldon 的个人知识库，用 [VitePress](https://vitepress.dev/) 构建，托管在 GitHub Pages。
- GitHub：[@Yooldon](https://github.com/Yooldon)