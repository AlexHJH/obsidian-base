---
type: synthesis
title: GPU、Tile 编程与低精度
description: 指令能力、库实际派发及性能分三层核对。比量化时保留组大小、尺度、舍入、稀疏口径与实际任务精度。
status: stable
tags:
- gpu
sources:
- id: note-1
  resource: /wiki/sources/2026-11-25-MLX-0325-NAX%E7%9F%A9%E9%98%B5%E5%8C%96%E9%87%8F%E5%8C%96%E5%86%85%E6%A0%B8.md
  title: MLX 0.32.5：量化 matmul 全线搬上 M5 神经加速器（NAX），并暴露可用性查询
- id: note-2
  resource: /wiki/sources/2026-11-26-NVIDIA-CUTLASS49-Rubin%E4%BD%8E%E5%BB%B6%E8%BF%9F%E4%B8%8ETMA%E6%9C%89%E6%95%88%E6%80%A7%E4%B8%8A%E6%8A%A5.md
  title: CUTLASS 4.9（2026-11）：Rubin 补低延迟与 FP6，TMA 载荷有效性上报进 DSL
- id: note-3
  resource: /wiki/sources/2026-11-26-NVIDIA-SASS%E5%B1%8F%E9%9A%9C%E8%B1%81%E5%85%8D%E4%B8%8Ewarp%E4%BC%98%E5%85%88%E7%BA%A7.md
  title: SASS 里那个 nvcc 从不生成的控制位：屏障豁免 + 可编程 warp 优先级
- id: note-4
  resource: /wiki/concepts/MLX%E7%94%9F%E6%80%812026.md
  title: MLX 生态 2026
- id: note-5
  resource: /wiki/concepts/NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md
  title: NVIDIA Tensor Core、TMA 与 AI 指令体系
- id: note-6
  resource: /wiki/concepts/Nvidia-GPU%E5%BE%AE%E6%9E%B6%E6%9E%84%E6%BC%94%E8%BF%9B.md
  title: Nvidia GPU 微架构演进：Volta → Blackwell
- id: note-7
  resource: /wiki/sources/2026-10-25-NVIDIA-AI%E6%8C%87%E4%BB%A4-%E4%B8%80%E6%89%8B%E6%9D%A5%E6%BA%90%E4%B8%8E%E6%97%B6%E9%97%B4%E7%BA%BF.md
  title: NVIDIA AI 指令：一手来源、版本锚点与时间线
- id: note-8
  resource: /wiki/concepts/%E4%BD%8E%E7%B2%BE%E5%BA%A6%E9%87%8F%E5%8C%96%E6%A0%BC%E5%BC%8F%E4%B8%8E%E7%A1%AC%E4%BB%B6%E5%AE%9E%E7%8E%B0.md
  title: 低精度量化格式与硬件实现
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
---

# GPU、Tile 编程与低精度

## 如何使用

指令能力、库实际派发及性能分三层核对。比量化时保留组大小、尺度、舍入、稀疏口径与实际任务精度。

## 技术与研究笔记

- [MLX 生态 2026](../concepts/MLX%E7%94%9F%E6%80%812026.md)
- [NVIDIA Tensor Core、TMA 与 AI 指令体系](../concepts/NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md)
- [Nvidia GPU 微架构演进：Volta → Blackwell](../concepts/Nvidia-GPU%E5%BE%AE%E6%9E%B6%E6%9E%84%E6%BC%94%E8%BF%9B.md)
- [低精度量化格式与硬件实现](../concepts/%E4%BD%8E%E7%B2%BE%E5%BA%A6%E9%87%8F%E5%8C%96%E6%A0%BC%E5%BC%8F%E4%B8%8E%E7%A1%AC%E4%BB%B6%E5%AE%9E%E7%8E%B0.md)

## 资料与来源

- [MLX 0.32.5：量化 matmul 全线搬上 M5 神经加速器（NAX），并暴露可用性查询](../sources/2026-11-25-MLX-0325-NAX%E7%9F%A9%E9%98%B5%E5%8C%96%E9%87%8F%E5%8C%96%E5%86%85%E6%A0%B8.md)
- [CUTLASS 4.9（2026-11）：Rubin 补低延迟与 FP6，TMA 载荷有效性上报进 DSL](../sources/2026-11-26-NVIDIA-CUTLASS49-Rubin%E4%BD%8E%E5%BB%B6%E8%BF%9F%E4%B8%8ETMA%E6%9C%89%E6%95%88%E6%80%A7%E4%B8%8A%E6%8A%A5.md)
- [SASS 里那个 nvcc 从不生成的控制位：屏障豁免 + 可编程 warp 优先级](../sources/2026-11-26-NVIDIA-SASS%E5%B1%8F%E9%9A%9C%E8%B1%81%E5%85%8D%E4%B8%8Ewarp%E4%BC%98%E5%85%88%E7%BA%A7.md)
- [NVIDIA AI 指令：一手来源、版本锚点与时间线](../sources/2026-10-25-NVIDIA-AI%E6%8C%87%E4%BB%A4-%E4%B8%80%E6%89%8B%E6%9D%A5%E6%BA%90%E4%B8%8E%E6%97%B6%E9%97%B4%E7%BA%BF.md)
