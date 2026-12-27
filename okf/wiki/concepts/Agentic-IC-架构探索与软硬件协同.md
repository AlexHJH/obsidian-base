---
type: technical-note
title: Agentic IC｜架构探索与软硬件协同
description: 同样写着“AI 设计加速器”，决定数据流、指令和存储组织的人可能完全不同。
status: stable
tags:
- agentic-ic
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/Agentic-IC-%E6%9E%B6%E6%9E%84%E6%8E%A2%E7%B4%A2%E4%B8%8E%E8%BD%AF%E7%A1%AC%E4%BB%B6%E5%8D%8F%E5%90%8C.md
  title: notes/Agentic-IC-架构探索与软硬件协同.md
- id: ref-1
  resource: https://arxiv.org/html/2612.01783v1
  title: 原笔记引用（迁移时未复核）
- id: ref-2
  resource: https://arxiv.org/pdf/2608.26418
  title: 原笔记引用（迁移时未复核）
- id: ref-3
  resource: https://openai.com/index/jalapeno-first-results/
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-27T13:19:22+08:00'
x-kc-complements:
- /wiki/concepts/Agentic-IC-%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE.md
- /wiki/concepts/Agentic-IC-%E9%AA%8C%E8%AF%81%E4%B8%8E%E8%B0%83%E8%AF%95.md
- /wiki/concepts/AI%E7%BC%96%E8%AF%91%E5%99%A8-Tile%E7%BC%96%E7%A8%8B%E6%A8%A1%E5%9E%8B%E4%B8%8E%E7%BC%96%E8%AF%91%E5%99%A8.md
- /wiki/concepts/RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md
- /wiki/concepts/%E9%95%BF%E4%B8%8A%E4%B8%8B%E6%96%87%E4%B8%8E%E6%8E%A8%E7%90%86%E8%BF%90%E8%A1%8C%E6%97%B6.md
- /wiki/concepts/AI%E8%8A%AF%E7%89%87%E5%86%85%E5%AD%98%E4%B8%8E%E4%BA%92%E8%81%94-LPDDR-GDDR-HBM%E5%88%B0%E5%A4%9A%E5%8D%A1%E5%A4%9A%E6%9C%BA.md
- /wiki/sources/2026-12-27-Agentic-IC-%E6%A1%88%E4%BE%8B%E4%B8%8E%E8%AF%81%E6%8D%AE.md
---

# Agentic IC｜架构探索与软硬件协同

## 摘要

同样写着“AI 设计加速器”，决定数据流、指令和存储组织的人可能完全不同。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/Agentic-IC-%E6%9E%B6%E6%9E%84%E6%8E%A2%E7%B4%A2%E4%B8%8E%E8%BD%AF%E7%A1%AC%E4%BB%B6%E5%8D%8F%E5%90%8C.md)（Git 版本固定）
- 所属专题：[Agentic IC · 大模型参与芯片研发](../synthesis/agentic-ic.md)

## 原文内容

- 谁决定了什么
- 为什么提高搬运成本会改变矩阵乘结构
- 回到一条真实的数据路径

## 相关知识条目

- [Agentic IC 知识地图](Agentic-IC-%E7%9F%A5%E8%AF%86%E5%9C%B0%E5%9B%BE.md)
- [Agentic IC｜验证与调试](Agentic-IC-%E9%AA%8C%E8%AF%81%E4%B8%8E%E8%B0%83%E8%AF%95.md)
- [Tile 编程模型与编译器：从 Layout 到流水线](AI%E7%BC%96%E8%AF%91%E5%99%A8-Tile%E7%BC%96%E7%A8%8B%E6%A8%A1%E5%9E%8B%E4%B8%8E%E7%BC%96%E8%AF%91%E5%99%A8.md)
- [RISC-V 矩阵扩展两年进展：IME、VME、AME（2024-2026）](RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md)
- [长上下文与推理运行时：状态、缓存与搬运](%E9%95%BF%E4%B8%8A%E4%B8%8B%E6%96%87%E4%B8%8E%E6%8E%A8%E7%90%86%E8%BF%90%E8%A1%8C%E6%97%B6.md)
- [内存与互联：从 LPDDR、GDDR、HBM 到多卡多机](AI%E8%8A%AF%E7%89%87%E5%86%85%E5%AD%98%E4%B8%8E%E4%BA%92%E8%81%94-LPDDR-GDDR-HBM%E5%88%B0%E5%A4%9A%E5%8D%A1%E5%A4%9A%E6%9C%BA.md)
- [Agentic IC 案例与证据（2026-12-27）](../sources/2026-12-27-Agentic-IC-%E6%A1%88%E4%BE%8B%E4%B8%8E%E8%AF%81%E6%8D%AE.md)
