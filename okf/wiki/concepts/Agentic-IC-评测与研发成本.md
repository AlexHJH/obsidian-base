---
type: technical-note
title: Agentic IC｜评测与研发成本
description: 比较跨团队结果时，先找到实验固定了什么。
status: stable
tags:
- agentic-ic
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/Agentic-IC-%E8%AF%84%E6%B5%8B%E4%B8%8E%E7%A0%94%E5%8F%91%E6%88%90%E6%9C%AC.md
  title: notes/Agentic-IC-评测与研发成本.md
- id: ref-1
  resource: https://arxiv.org/abs/2607.03601
  title: 原笔记引用（迁移时未复核）
- id: ref-2
  resource: https://chipagents.ai/research/build-a-chip-bench
  title: 原笔记引用（迁移时未复核）
- id: ref-3
  resource: https://research.ibm.com/blog/open-agent-factories-and-distributed-inference-for-chip-design)固定
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-27T13:19:22+08:00'
x-kc-complements:
- /wiki/concepts/Agentic-IC-%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE.md
- /wiki/concepts/Agentic-IC-%E6%9E%B6%E6%9E%84%E6%8E%A2%E7%B4%A2%E4%B8%8E%E8%BD%AF%E7%A1%AC%E4%BB%B6%E5%8D%8F%E5%90%8C.md
- /wiki/concepts/Agentic-IC-%E7%89%A9%E7%90%86%E5%AE%9E%E7%8E%B0%E4%B8%8EMetaEDA.md
- /wiki/concepts/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%80%A7%E8%83%BD%E4%B8%8E%E6%88%90%E6%9C%AC%E5%9F%BA%E7%BA%BF.md
- /wiki/concepts/%E8%8A%AF%E7%89%87%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%AE%9E%E6%B5%8B%E6%95%B0%E6%8D%AE%E6%BA%90.md
- /wiki/sources/2026-12-27-Agentic-IC-%E6%A1%88%E4%BE%8B%E4%B8%8E%E8%AF%81%E6%8D%AE.md
---

# Agentic IC｜评测与研发成本

## 摘要

比较跨团队结果时，先找到实验固定了什么。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/Agentic-IC-%E8%AF%84%E6%B5%8B%E4%B8%8E%E7%A0%94%E5%8F%91%E6%88%90%E6%9C%AC.md)（Git 版本固定）
- 所属专题：[Agentic IC · 大模型参与芯片研发](../synthesis/agentic-ic.md)

## 原文内容

- 有反馈时能优化，没反馈时能预测吗
- 为什么功能第一，综合分却排在后面
- 三种成本，三个分母
- 还缺什么样的对照

## 相关知识条目

- [Agentic IC 知识地图](Agentic-IC-%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE.md)
- [Agentic IC｜架构探索与软硬件协同](Agentic-IC-%E6%9E%B6%E6%9E%84%E6%8E%A2%E7%B4%A2%E4%B8%8E%E8%BD%AF%E7%A1%AC%E4%BB%B6%E5%8D%8F%E5%90%8C.md)
- [Agentic IC｜物理实现与 MetaEDA](Agentic-IC-%E7%89%A9%E7%90%86%E5%AE%9E%E7%8E%B0%E4%B8%8EMetaEDA.md)
- [大模型推理性能与成本基线](%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%80%A7%E8%83%BD%E4%B8%8E%E6%88%90%E6%9C%AC%E5%9F%BA%E7%BA%BF.md)
- [芯片架构与实测数据源](%E8%8A%AF%E7%89%87%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%AE%9E%E6%B5%8B%E6%95%B0%E6%8D%AE%E6%BA%90.md)
- [Agentic IC 案例与证据（2026-12-27）](../sources/2026-12-27-Agentic-IC-%E6%A1%88%E4%BE%8B%E4%B8%8E%E8%AF%81%E6%8D%AE.md)
