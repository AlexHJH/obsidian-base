---
type: technical-note
title: Agentic IC｜物理实现与 MetaEDA
description: 把模型接到布局布线工具、修改工艺规则脚本、为某个电路编写新的布局程序，是三个可分别评测的问题。
status: stable
tags:
- agentic-ic
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/Agentic-IC-%E7%89%A9%E7%90%86%E5%AE%9E%E7%8E%B0%E4%B8%8EMetaEDA.md
  title: notes/Agentic-IC-物理实现与MetaEDA.md
- id: ref-1
  resource: https://arxiv.org/html/2612.35488v1)取
  title: 原笔记引用（迁移时未复核）
- id: ref-2
  resource: https://arxiv.org/abs/2612.17479)在少于
  title: 原笔记引用（迁移时未复核）
- id: ref-3
  resource: https://arxiv.org/abs/2612.35130)把固定实现的分步任务与规格到版图的端到端任务分开测
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-27T13:19:22+08:00'
x-kc-complements:
- /wiki/concepts/Agentic-IC-%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE.md
- /wiki/concepts/Agentic-IC-%E9%AA%8C%E8%AF%81%E4%B8%8E%E8%B0%83%E8%AF%95.md
- /wiki/concepts/Agentic-IC-%E8%AF%84%E6%B5%8B%E4%B8%8E%E7%A0%94%E5%8F%91%E6%88%90%E6%9C%AC.md
- /wiki/concepts/%E8%8A%AF%E7%89%87%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%AE%9E%E6%B5%8B%E6%95%B0%E6%8D%AE%E6%BA%90.md
- /wiki/concepts/3D%E9%94%AE%E5%90%88%E4%B8%8E%E9%92%BC%E6%9D%90%E6%96%99%E6%B7%B1%E5%BA%A6%E8%B0%83%E7%A0%94.md
- /wiki/sources/2026-12-27-Agentic-IC-%E6%A1%88%E4%BE%8B%E4%B8%8E%E8%AF%81%E6%8D%AE.md
---

# Agentic IC｜物理实现与 MetaEDA

## 摘要

把模型接到布局布线工具、修改工艺规则脚本、为某个电路编写新的布局程序，是三个可分别评测的问题。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/Agentic-IC-%E7%89%A9%E7%90%86%E5%AE%9E%E7%8E%B0%E4%B8%8EMetaEDA.md)（Git 版本固定）
- 所属专题：[Agentic IC · 大模型参与芯片研发](../synthesis/agentic-ic.md)

## 原文内容

- 谁掌握工艺知识，谁执行检查
- MetaEDA 的三个不同实验
- 从版图到硅片还差什么

## 相关知识条目

- [Agentic IC 知识地图](Agentic-IC-%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE.md)
- [Agentic IC｜验证与调试](Agentic-IC-%E9%AA%8C%E8%AF%81%E4%B8%8E%E8%B0%83%E8%AF%95.md)
- [Agentic IC｜评测与研发成本](Agentic-IC-%E8%AF%84%E6%B5%8B%E4%B8%8E%E7%A0%94%E5%8F%91%E6%88%90%E6%9C%AC.md)
- [芯片架构与实测数据源](%E8%8A%AF%E7%89%87%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%AE%9E%E6%B5%8B%E6%95%B0%E6%8D%AE%E6%BA%90.md)
- [3D键合与钼材料深度调研](3D%E9%94%AE%E5%90%88%E4%B8%8E%E9%92%BC%E6%9D%90%E6%96%99%E6%B7%B1%E5%BA%A6%E8%B0%83%E7%A0%94.md)
- [Agentic IC 案例与证据（2026-12-27）](../sources/2026-12-27-Agentic-IC-%E6%A1%88%E4%BE%8B%E4%B8%8E%E8%AF%81%E6%8D%AE.md)
