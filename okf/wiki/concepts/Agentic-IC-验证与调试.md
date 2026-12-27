---
type: technical-note
title: Agentic IC｜验证与调试
description: 验证 Agent 可能只负责把测试跑起来，也可能发现此前漏掉的错误。
status: stable
tags:
- agentic-ic
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/Agentic-IC-%E9%AA%8C%E8%AF%81%E4%B8%8E%E8%B0%83%E8%AF%95.md
  title: notes/Agentic-IC-验证与调试.md
- id: ref-1
  resource: https://research.google/pubs/from-prompt-to-probe-left-shifting-soc-debug-with-generative-ai/)中
  title: 原笔记引用（迁移时未复核）
- id: ref-2
  resource: https://arxiv.org/html/2603.08738v1
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-27T13:19:22+08:00'
x-kc-complements:
- /wiki/concepts/Agentic-IC-%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE.md
- /wiki/concepts/Agentic-IC-%E6%9E%B6%E6%9E%84%E6%8E%A2%E7%B4%A2%E4%B8%8E%E8%BD%AF%E7%A1%AC%E4%BB%B6%E5%8D%8F%E5%90%8C.md
- /wiki/concepts/Agentic-IC-%E7%89%A9%E7%90%86%E5%AE%9E%E7%8E%B0%E4%B8%8EMetaEDA.md
- /wiki/concepts/AI-Agent-2026%E6%A0%BC%E5%B1%80.md
- /wiki/concepts/%E4%BD%8E%E7%B2%BE%E5%BA%A6%E9%87%8F%E5%8C%96%E6%A0%BC%E5%BC%8F%E4%B8%8E%E7%A1%AC%E4%BB%B6%E5%AE%9E%E7%8E%B0.md
- /wiki/concepts/K1-K3%E4%B8%8A%E6%B8%B8%E5%8F%98%E6%9B%B4%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%A1%A3%E6%A1%88.md
- /wiki/sources/2026-12-27-Agentic-IC-%E6%A1%88%E4%BE%8B%E4%B8%8E%E8%AF%81%E6%8D%AE.md
---

# Agentic IC｜验证与调试

## 摘要

验证 Agent 可能只负责把测试跑起来，也可能发现此前漏掉的错误。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/Agentic-IC-%E9%AA%8C%E8%AF%81%E4%B8%8E%E8%B0%83%E8%AF%95.md)（Git 版本固定）
- 所属专题：[Agentic IC · 大模型参与芯片研发](../synthesis/agentic-ic.md)

## 原文内容

- 一次回归里有哪几种工作
- 为什么超时记录少了，不能说缺陷也少了
- 参考模型和断言能证明什么

## 相关知识条目

- [Agentic IC 知识地图](Agentic-IC-%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE.md)
- [Agentic IC｜架构探索与软硬件协同](Agentic-IC-%E6%9E%B6%E6%9E%84%E6%8E%A2%E7%B4%A2%E4%B8%8E%E8%BD%AF%E7%A1%AC%E4%BB%B6%E5%8D%8F%E5%90%8C.md)
- [Agentic IC｜物理实现与 MetaEDA](Agentic-IC-%E7%89%A9%E7%90%86%E5%AE%9E%E7%8E%B0%E4%B8%8EMetaEDA.md)
- [AI Agent 2026 格局](AI-Agent-2026%E6%A0%BC%E5%B1%80.md)
- [低精度量化格式与硬件实现](%E4%BD%8E%E7%B2%BE%E5%BA%A6%E9%87%8F%E5%8C%96%E6%A0%BC%E5%BC%8F%E4%B8%8E%E7%A1%AC%E4%BB%B6%E5%AE%9E%E7%8E%B0.md)
- [K1/K3 上游变更与回归档案](K1-K3%E4%B8%8A%E6%B8%B8%E5%8F%98%E6%9B%B4%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%A1%A3%E6%A1%88.md)
- [Agentic IC 案例与证据（2026-12-27）](../sources/2026-12-27-Agentic-IC-%E6%A1%88%E4%BE%8B%E4%B8%8E%E8%AF%81%E6%8D%AE.md)
