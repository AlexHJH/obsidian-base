---
type: playbook
title: K1/K3 后端变更回归清单
description: 锁定提交、GGUF、编译器 flags、设备和实际核组/worker。
status: stable
tags:
- riscv
sources:
- id: note-1
  resource: /wiki/concepts/K1-K3%E4%B8%8A%E6%B8%B8%E5%8F%98%E6%9B%B4%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%A1%A3%E6%A1%88.md
  title: K1/K3 上游变更与回归档案
- id: note-2
  resource: /wiki/concepts/RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md
  title: RISC-V 矩阵扩展两年进展：IME、VME、AME（2024-2026）
- id: note-3
  resource: /wiki/concepts/%E4%BD%8E%E7%B2%BE%E5%BA%A6%E9%87%8F%E5%8C%96%E6%A0%BC%E5%BC%8F%E4%B8%8E%E7%A1%AC%E4%BB%B6%E5%AE%9E%E7%8E%B0.md
  title: 低精度量化格式与硬件实现
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
---

# K1/K3 后端变更回归清单

## 操作顺序

1. 锁定提交、GGUF、编译器 flags、设备和实际核组/worker。
2. 先查通用参考与优化路径；记录真正命中的 dtype、shape、边界和 fallback。
3. MTP 关闭与 draft 2/3 分开，验逐 token greedy 和拒绝后的状态回滚。
4. 正确性通过后再测草稿、验证、回滚分项耗时；模拟器与真机、代码路径与硬件结果分别记录。

## 依据

- [K1/K3 上游变更与回归档案](../concepts/K1-K3%E4%B8%8A%E6%B8%B8%E5%8F%98%E6%9B%B4%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%A1%A3%E6%A1%88.md)
- [RISC-V 矩阵扩展两年进展：IME、VME、AME（2024-2026）](../concepts/RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md)
- [低精度量化格式与硬件实现](../concepts/%E4%BD%8E%E7%B2%BE%E5%BA%A6%E9%87%8F%E5%8C%96%E6%A0%BC%E5%BC%8F%E4%B8%8E%E7%A1%AC%E4%BB%B6%E5%AE%9E%E7%8E%B0.md)
