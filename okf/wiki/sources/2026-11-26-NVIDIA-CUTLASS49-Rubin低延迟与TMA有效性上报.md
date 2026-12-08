---
type: source-summary
title: CUTLASS 4.9（2026-11）：Rubin 补低延迟与 FP6，TMA 载荷有效性上报进 DSL
description: 4.9 的 Rubin 增量不再是「能不能跑」，而是低延迟 kernel 与 FP6 吞吐：C++ 侧新增带有效性上报的 TMA load，CuTe
  DSL/DSL-ext 也支持，并补上 FP4 MMA 的 2:4 结构化稀疏。
status: draft
tags:
- gpu
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/abffc482cfd35c0273afba33a7b29123e68336d4/inbox/2026-11-26-NVIDIA-CUTLASS49-Rubin%E4%BD%8E%E5%BB%B6%E8%BF%9F%E4%B8%8ETMA%E6%9C%89%E6%95%88%E6%80%A7%E4%B8%8A%E6%8A%A5.md
  title: inbox/2026-11-26-NVIDIA-CUTLASS49-Rubin低延迟与TMA有效性上报.md
- id: ref-1
  resource: https://docs.nvidia.com/cutlass/latest/overview.html
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
x-kc-complements:
- /wiki/concepts/NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md
- /wiki/concepts/AI%E7%BC%96%E8%AF%91%E5%99%A82026%E6%A0%BC%E5%B1%80.md
---

# CUTLASS 4.9（2026-11）：Rubin 补低延迟与 FP6，TMA 载荷有效性上报进 DSL

## 摘要

4.9 的 Rubin 增量不再是「能不能跑」，而是低延迟 kernel 与 FP6 吞吐：C++ 侧新增带有效性上报的 TMA load，CuTe DSL/DSL-ext 也支持，并补上 FP4 MMA 的 2:4 结构化稀疏。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/abffc482cfd35c0273afba33a7b29123e68336d4/inbox/2026-11-26-NVIDIA-CUTLASS49-Rubin%E4%BD%8E%E5%BB%B6%E8%BF%9F%E4%B8%8ETMA%E6%9C%89%E6%95%88%E6%80%A7%E4%B8%8A%E6%8A%A5.md)（Git 版本固定）
- 所属专题：[GPU、Tile 编程与低精度](../synthesis/gpu.md)

## 原文内容

- 摘要
- 要点

## 相关知识条目

- [NVIDIA Tensor Core、TMA 与 AI 指令体系](../concepts/NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md)
- [AI 编译器 2026 格局](../concepts/AI%E7%BC%96%E8%AF%91%E5%99%A82026%E6%A0%BC%E5%B1%80.md)
