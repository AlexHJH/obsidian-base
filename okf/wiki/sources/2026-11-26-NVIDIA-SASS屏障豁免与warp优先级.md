---
type: source-summary
title: SASS 里那个 nvcc 从不生成的控制位：屏障豁免 + 可编程 warp 优先级
description: SASS 每条指令都带控制码，其中一个字段在 cuBLAS/cuDNN 里出现 50 万次以上、nvcc 却从不生成。
status: draft
tags:
- gpu
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/abffc482cfd35c0273afba33a7b29123e68336d4/inbox/2026-11-26-NVIDIA-SASS%E5%B1%8F%E9%9A%9C%E8%B1%81%E5%85%8D%E4%B8%8Ewarp%E4%BC%98%E5%85%88%E7%BA%A7.md
  title: inbox/2026-11-26-NVIDIA-SASS屏障豁免与warp优先级.md
- id: ref-1
  resource: https://arxiv.org/abs/2611.24437
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
x-kc-complements:
- /wiki/concepts/NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md
- /wiki/concepts/Nvidia-GPU%E5%BE%AE%E6%9E%B6%E6%9E%84%E6%BC%94%E8%BF%9B.md
---

# SASS 里那个 nvcc 从不生成的控制位：屏障豁免 + 可编程 warp 优先级

## 摘要

SASS 每条指令都带控制码，其中一个字段在 cuBLAS/cuDNN 里出现 50 万次以上、nvcc 却从不生成。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/abffc482cfd35c0273afba33a7b29123e68336d4/inbox/2026-11-26-NVIDIA-SASS%E5%B1%8F%E9%9A%9C%E8%B1%81%E5%85%8D%E4%B8%8Ewarp%E4%BC%98%E5%85%88%E7%BA%A7.md)（Git 版本固定）
- 所属专题：[GPU、Tile 编程与低精度](../synthesis/gpu.md)

## 原文内容

- 摘要
- 要点

## 相关知识条目

- [NVIDIA Tensor Core、TMA 与 AI 指令体系](../concepts/NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md)
- [Nvidia GPU 微架构演进：Volta → Blackwell](../concepts/Nvidia-GPU%E5%BE%AE%E6%9E%B6%E6%9E%84%E6%BC%94%E8%BF%9B.md)
