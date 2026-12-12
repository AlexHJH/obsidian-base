---
type: technical-note
title: 内存与互联：从 LPDDR、GDDR、HBM 到多卡多机
description: 同样标为 GB/s，可能说的是本地 DRAM 峰值、链路单向有效载荷、双向总量，或集合通信折算值。
status: stable
tags:
- accelerators
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/764f314f7819fb09cc950e701030beaf9e0f0ba0/notes/AI%E8%8A%AF%E7%89%87%E5%86%85%E5%AD%98%E4%B8%8E%E4%BA%92%E8%81%94-LPDDR-GDDR-HBM%E5%88%B0%E5%A4%9A%E5%8D%A1%E5%A4%9A%E6%9C%BA.md
  title: notes/AI芯片内存与互联-LPDDR-GDDR-HBM到多卡多机.md
- id: ref-1
  resource: https://www.micron.com/products/memory/dram-components/lpddr5x
  title: 原笔记引用（迁移时未复核）
- id: ref-2
  resource: https://www.micron.com/products/memory/graphics-memory/gddr7
  title: 原笔记引用（迁移时未复核）
- id: ref-3
  resource: https://www.micron.com/products/memory/hbm/hbm3e
  title: 原笔记引用（迁移时未复核）
- id: ref-4
  resource: https://www.uciexpress.org/specifications
  title: 原笔记引用（迁移时未复核）
- id: ref-5
  resource: https://pcisig.com/pci-express-6.0-specification
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-12T09:58:41+08:00'
x-kc-complements:
- /wiki/entities/AI%20%E8%8A%AF%E7%89%87%E5%9C%B0%E5%9B%BE.md
- /wiki/concepts/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%80%A7%E8%83%BD%E4%B8%8E%E6%88%90%E6%9C%AC%E5%9F%BA%E7%BA%BF.md
- /wiki/concepts/%E9%95%BF%E4%B8%8A%E4%B8%8B%E6%96%87%E4%B8%8E%E6%8E%A8%E7%90%86%E8%BF%90%E8%A1%8C%E6%97%B6.md
---

# 内存与互联：从 LPDDR、GDDR、HBM 到多卡多机

## 摘要

同样标为 GB/s，可能说的是本地 DRAM 峰值、链路单向有效载荷、双向总量，或集合通信折算值。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/764f314f7819fb09cc950e701030beaf9e0f0ba0/notes/AI%E8%8A%AF%E7%89%87%E5%86%85%E5%AD%98%E4%B8%8E%E4%BA%92%E8%81%94-LPDDR-GDDR-HBM%E5%88%B0%E5%A4%9A%E5%8D%A1%E5%A4%9A%E6%9C%BA.md)（Git 版本固定）
- 所属专题：[AI 芯片与硅架构](../synthesis/accelerators.md)

## 原文内容

- 本地内存到跨节点
- 物理布线和集合通信算法分开看
- 一个公开的 USB4 对照
- 2026-12-12｜同引脚、同物理内存，仍可能是不同带宽

## 相关知识条目

- [AI 芯片地图](../entities/AI%20%E8%8A%AF%E7%89%87%E5%9C%B0%E5%9B%BE.md)
- [大模型推理性能与成本基线](%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%80%A7%E8%83%BD%E4%B8%8E%E6%88%90%E6%9C%AC%E5%9F%BA%E7%BA%BF.md)
- [长上下文与推理运行时：状态、缓存与搬运](%E9%95%BF%E4%B8%8A%E4%B8%8B%E6%96%87%E4%B8%8E%E6%8E%A8%E7%90%86%E8%BF%90%E8%A1%8C%E6%97%B6.md)
