---
type: technical-note
title: Agentic IC 知识地图
description: 判断大模型在芯片研发中承担了多少工作，可以先看工程师预先决定了什么，再看最终在哪一层验证了结果。
status: stable
tags:
- agentic-ic
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/Agentic-IC-%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE.md
  title: notes/Agentic-IC-知识地图.md
- id: ref-1
  resource: https://github.com/AlexHJH/obsidian-base/blob/main/okf/wiki/patterns/agentic-ic-evidence.md
  title: 原笔记引用（迁移时未复核）
- id: ref-2
  resource: https://openai.com/index/advancing-chip-design-with-our-models/
  title: 原笔记引用（迁移时未复核）
- id: ref-3
  resource: https://openai.com/index/jalapeno-first-results/
  title: 原笔记引用（迁移时未复核）
- id: ref-4
  resource: https://deepmind.google/blog/how-alphachip-transformed-computer-chip-design/
  title: 原笔记引用（迁移时未复核）
- id: ref-5
  resource: https://deepmind.google/blog/alphaevolve-impact/
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-27T13:19:22+08:00'
x-kc-complements:
- /wiki/concepts/Agentic-IC-%E6%9E%B6%E6%9E%84%E6%8E%A2%E7%B4%A2%E4%B8%8E%E8%BD%AF%E7%A1%AC%E4%BB%B6%E5%8D%8F%E5%90%8C.md
- /wiki/concepts/Agentic-IC-%E9%AA%8C%E8%AF%81%E4%B8%8E%E8%B0%83%E8%AF%95.md
- /wiki/concepts/Agentic-IC-%E7%89%A9%E7%90%86%E5%AE%9E%E7%8E%B0%E4%B8%8EMetaEDA.md
- /wiki/concepts/Agentic-IC-%E8%AF%84%E6%B5%8B%E4%B8%8E%E7%A0%94%E5%8F%91%E6%88%90%E6%9C%AC.md
- /wiki/sources/2026-12-27-Agentic-IC-%E6%A1%88%E4%BE%8B%E4%B8%8E%E8%AF%81%E6%8D%AE.md
- /wiki/concepts/AI-Agent-2026%E6%A0%BC%E5%B1%80.md
- /wiki/concepts/AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md
- /wiki/concepts/%E8%8A%AF%E7%89%87%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%AE%9E%E6%B5%8B%E6%95%B0%E6%8D%AE%E6%BA%90.md
- /wiki/entities/AI%20%E8%8A%AF%E7%89%87%E5%9C%B0%E5%9B%BE.md
---

# Agentic IC 知识地图

## 摘要

判断大模型在芯片研发中承担了多少工作，可以先看工程师预先决定了什么，再看最终在哪一层验证了结果。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/Agentic-IC-%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE.md)（Git 版本固定）
- 所属专题：[Agentic IC · 大模型参与芯片研发](../synthesis/agentic-ic.md)

## 原文内容

- 从问题进入
- 反馈如何影响上游决策
- 四个产业参照点
- 从产业项目转到研究问题
- 哪些后续消息值得更新
- 关联笔记

## 相关知识条目

- [Agentic IC｜架构探索与软硬件协同](Agentic-IC-%E6%9E%B6%E6%9E%84%E6%8E%A2%E7%B4%A2%E4%B8%8E%E8%BD%AF%E7%A1%AC%E4%BB%B6%E5%8D%8F%E5%90%8C.md)
- [Agentic IC｜验证与调试](Agentic-IC-%E9%AA%8C%E8%AF%81%E4%B8%8E%E8%B0%83%E8%AF%95.md)
- [Agentic IC｜物理实现与 MetaEDA](Agentic-IC-%E7%89%A9%E7%90%86%E5%AE%9E%E7%8E%B0%E4%B8%8EMetaEDA.md)
- [Agentic IC｜评测与研发成本](Agentic-IC-%E8%AF%84%E6%B5%8B%E4%B8%8E%E7%A0%94%E5%8F%91%E6%88%90%E6%9C%AC.md)
- [Agentic IC 案例与证据（2026-12-27）](../sources/2026-12-27-Agentic-IC-%E6%A1%88%E4%BE%8B%E4%B8%8E%E8%AF%81%E6%8D%AE.md)
- [AI Agent 2026 格局](AI-Agent-2026%E6%A0%BC%E5%B1%80.md)
- [AI 芯片推理硬件 2026 全景](AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md)
- [芯片架构与实测数据源](%E8%8A%AF%E7%89%87%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%AE%9E%E6%B5%8B%E6%95%B0%E6%8D%AE%E6%BA%90.md)
- [AI 芯片地图](../entities/AI%20%E8%8A%AF%E7%89%87%E5%9C%B0%E5%9B%BE.md)
