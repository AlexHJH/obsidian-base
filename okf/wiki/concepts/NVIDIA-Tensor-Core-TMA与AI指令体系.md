---
type: technical-note
title: NVIDIA Tensor Core、TMA 与 AI 指令体系
description: NVIDIA 的 AI 计算接口应拆成三条相互配合的线：矩阵运算负责算，异步搬运负责供数，完成与可见性机制负责让二者正确重叠。
status: draft
tags:
- gpu
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/a08afc9e0296d93d287fb4ca6360f351035a747b/notes/NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md
  title: notes/NVIDIA-Tensor-Core-TMA与AI指令体系.md
- id: ref-1
  resource: https://docs.nvidia.com/cuda/archive/13.4.2/parallel-thread-execution/index.html
  title: 原笔记引用（迁移时未复核）
- id: ref-2
  resource: https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/guides/mma/wmma_programming.html
  title: 原笔记引用（迁移时未复核）
- id: ref-3
  resource: https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/guides/mma/wgmma_programming.html
  title: 原笔记引用（迁移时未复核）
- id: ref-4
  resource: https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/guides/mma/tcgen05_programming.html
  title: 原笔记引用（迁移时未复核）
- id: ref-5
  resource: https://docs.nvidia.com/cutlass/latest/media/docs/cpp/cute/0t_mma_atom.html
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
x-kc-complements:
- /wiki/sources/2026-10-25-NVIDIA-AI%E6%8C%87%E4%BB%A4-%E4%B8%80%E6%89%8B%E6%9D%A5%E6%BA%90%E4%B8%8E%E6%97%B6%E9%97%B4%E7%BA%BF.md
- /wiki/concepts/RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md
- /wiki/concepts/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md
- /wiki/concepts/AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md
- /wiki/concepts/Nvidia-GPU%E5%BE%AE%E6%9E%B6%E6%9E%84%E6%BC%94%E8%BF%9B.md
---

# NVIDIA Tensor Core、TMA 与 AI 指令体系

## 摘要

NVIDIA 的 AI 计算接口应拆成三条相互配合的线：矩阵运算负责算，异步搬运负责供数，完成与可见性机制负责让二者正确重叠。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/a08afc9e0296d93d287fb4ca6360f351035a747b/notes/NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md)（Git 版本固定）
- 所属专题：[GPU、Tile 编程与低精度](../synthesis/gpu.md)

## 原文内容

- 先建立完整图景
- 名词分层：硬件、ISA、编译器和算法不要混用
- 如何阅读本文的版本和证据
- 先分清四种“矩阵操作”
- 历史底座：Volta 与 Ampere
- Volta：从标量线程到分布式 fragment
- Ampere：类型扩展与供数流水线
- Hopper：WGMMA 的异步 warpgroup 语义

## 相关知识条目

- [NVIDIA AI 指令：一手来源、版本锚点与时间线](../sources/2026-10-25-NVIDIA-AI%E6%8C%87%E4%BB%A4-%E4%B8%80%E6%89%8B%E6%9D%A5%E6%BA%90%E4%B8%8E%E6%97%B6%E9%97%B4%E7%BA%BF.md)
- [RISC-V 矩阵扩展两年进展：IME、VME、AME（2024-2026）](RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md)
- [推理引擎格局：vLLM vs SGLang](%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md)
- [AI 芯片推理硬件 2026 全景](AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md)
- [Nvidia GPU 微架构演进：Volta → Blackwell](Nvidia-GPU%E5%BE%AE%E6%9E%B6%E6%9E%84%E6%BC%94%E8%BF%9B.md)

## 证据缺口

原笔记中有 8 个仓库内无法解析的旧链接；见 [迁移审计](../../raw/legacy-link-gaps.json)。
