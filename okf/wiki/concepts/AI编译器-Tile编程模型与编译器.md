---
type: technical-note
title: Tile 编程模型与编译器：从 Layout 到流水线
description: 比较 Tile 系统时，先分四层：**布局**（逻辑坐标映射到哪里）、**搬运**（经过哪些存储空间）、**同步**（谁等谁、何时能复用缓冲）、**调度**（程序块映射、核内流水线和运行时派发分别由谁控制）。
status: stable
tags:
- riscv
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/AI%E7%BC%96%E8%AF%91%E5%99%A8-Tile%E7%BC%96%E7%A8%8B%E6%A8%A1%E5%9E%8B%E4%B8%8E%E7%BC%96%E8%AF%91%E5%99%A8.md
  title: notes/AI编译器-Tile编程模型与编译器.md
- id: ref-1
  resource: https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/overview.html
  title: 原笔记引用（迁移时未复核）
- id: ref-2
  resource: https://github.com/NVIDIA/cutlass/blob/main/examples/python/CuTeDSL/cute/blackwell_geforce/kernel/dense_gemm/dense_gemm.py
  title: 原笔记引用（迁移时未复核）
- id: ref-3
  resource: https://docs.nvidia.com/cuda/cutile-python/execution.html
  title: 原笔记引用（迁移时未复核）
- id: ref-4
  resource: https://docs.nvidia.com/cuda/cutile-python/quickstart.html
  title: 原笔记引用（迁移时未复核）
- id: ref-5
  resource: https://github.com/hw-native-sys/pto-isa/blob/main/docs/coding/opt_zh.md
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-27T13:19:22+08:00'
x-kc-complements:
- /wiki/concepts/Agentic-IC-%E6%9E%B6%E6%9E%84%E6%8E%A2%E7%B4%A2%E4%B8%8E%E8%BD%AF%E7%A1%AC%E4%BB%B6%E5%8D%8F%E5%90%8C.md
- /wiki/concepts/AI%E7%BC%96%E8%AF%91%E5%99%A82026%E6%A0%BC%E5%B1%80.md
- /wiki/concepts/NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md
- /wiki/concepts/RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md
---

# Tile 编程模型与编译器：从 Layout 到流水线

## 摘要

比较 Tile 系统时，先分四层：**布局**（逻辑坐标映射到哪里）、**搬运**（经过哪些存储空间）、**同步**（谁等谁、何时能复用缓冲）、**调度**（程序块映射、核内流水线和运行时派发分别由谁控制）。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/a9051acd0dc6aed3b447d78ebdc51b4c77e2a5ea/notes/AI%E7%BC%96%E8%AF%91%E5%99%A8-Tile%E7%BC%96%E7%A8%8B%E6%A8%A1%E5%9E%8B%E4%B8%8E%E7%BC%96%E8%AF%91%E5%99%A8.md)（Git 版本固定）
- 所属专题：[RISC-V、K1/K3 与编译器](../synthesis/riscv.md)

## 原文内容

- 沿同一个例子读源码

## 相关知识条目

- [Agentic IC｜架构探索与软硬件协同](Agentic-IC-%E6%9E%B6%E6%9E%84%E6%8E%A2%E7%B4%A2%E4%B8%8E%E8%BD%AF%E7%A1%AC%E4%BB%B6%E5%8D%8F%E5%90%8C.md)
- [AI 编译器 2026 格局](AI%E7%BC%96%E8%AF%91%E5%99%A82026%E6%A0%BC%E5%B1%80.md)
- [NVIDIA Tensor Core、TMA 与 AI 指令体系](NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md)
- [RISC-V 矩阵扩展两年进展：IME、VME、AME（2024-2026）](RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md)
