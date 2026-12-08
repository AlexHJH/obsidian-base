---
type: synthesis
title: RISC-V、K1/K3 与编译器
description: 矩阵扩展的标准状态、编译器派发与真机执行分别验证。回归证据区分原始输出一致性、算子正确性和性能。
status: stable
tags:
- riscv
sources:
- id: note-1
  resource: /wiki/sources/2026-11-25-AI%E7%BC%96%E8%AF%91%E5%99%A8-Triton390-%E5%88%A0block-pointer%E4%B8%8E%E5%90%8E%E7%AB%AF%E6%8F%92%E4%BB%B6%E5%8C%96.md
  title: Triton 3.9.0：删掉 block pointer，把「厂商后端」正式做成插件
- id: note-2
  resource: /wiki/concepts/AI%E7%BC%96%E8%AF%91%E5%99%A8-Tile%E7%BC%96%E7%A8%8B%E6%A8%A1%E5%9E%8B%E4%B8%8E%E7%BC%96%E8%AF%91%E5%99%A8.md
  title: Tile 编程模型与编译器：从 Layout 到流水线
- id: note-3
  resource: /wiki/concepts/AI%E7%BC%96%E8%AF%91%E5%99%A82026%E6%A0%BC%E5%B1%80.md
  title: AI 编译器 2026 格局
- id: note-4
  resource: /wiki/concepts/K1-K3%E4%B8%8A%E6%B8%B8%E5%8F%98%E6%9B%B4%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%A1%A3%E6%A1%88.md
  title: K1/K3 上游变更与回归档案
- id: note-5
  resource: /wiki/concepts/RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md
  title: RISC-V 矩阵扩展两年进展：IME、VME、AME（2024-2026）
- id: note-6
  resource: /wiki/sources/2026-10-25-RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95-%E4%B8%80%E6%89%8B%E6%9D%A5%E6%BA%90%E4%B8%8E%E6%97%B6%E9%97%B4%E7%BA%BF.md
  title: RISC-V 矩阵扩展：一手来源、版本与时间线
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
---

# RISC-V、K1/K3 与编译器

## 如何使用

矩阵扩展的标准状态、编译器派发与真机执行分别验证。回归证据区分原始输出一致性、算子正确性和性能。

## 验证清单

- [K1/K3 后端变更回归清单](../patterns/k3-regression.md)

## 技术与研究笔记

- [Tile 编程模型与编译器：从 Layout 到流水线](../concepts/AI%E7%BC%96%E8%AF%91%E5%99%A8-Tile%E7%BC%96%E7%A8%8B%E6%A8%A1%E5%9E%8B%E4%B8%8E%E7%BC%96%E8%AF%91%E5%99%A8.md)
- [AI 编译器 2026 格局](../concepts/AI%E7%BC%96%E8%AF%91%E5%99%A82026%E6%A0%BC%E5%B1%80.md)
- [K1/K3 上游变更与回归档案](../concepts/K1-K3%E4%B8%8A%E6%B8%B8%E5%8F%98%E6%9B%B4%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%A1%A3%E6%A1%88.md)
- [RISC-V 矩阵扩展两年进展：IME、VME、AME（2024-2026）](../concepts/RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md)

## 资料与来源

- [Triton 3.9.0：删掉 block pointer，把「厂商后端」正式做成插件](../sources/2026-11-25-AI%E7%BC%96%E8%AF%91%E5%99%A8-Triton390-%E5%88%A0block-pointer%E4%B8%8E%E5%90%8E%E7%AB%AF%E6%8F%92%E4%BB%B6%E5%8C%96.md)
- [RISC-V 矩阵扩展：一手来源、版本与时间线](../sources/2026-10-25-RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95-%E4%B8%80%E6%89%8B%E6%9D%A5%E6%BA%90%E4%B8%8E%E6%97%B6%E9%97%B4%E7%BA%BF.md)
