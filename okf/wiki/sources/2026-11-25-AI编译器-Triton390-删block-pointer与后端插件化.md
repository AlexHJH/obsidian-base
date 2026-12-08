---
type: source-summary
title: Triton 3.9.0：删掉 block pointer，把「厂商后端」正式做成插件
description: Triton 3.9.0（2026-10-27）是继 3.8.0 之后的一版结构性发布：语言层删掉了 block pointer，编译层把
  barrier 插入独立成 pass，扩展层则把插件注册、外部 layout、独立 LLVM pin 全部制度化。
status: draft
tags:
- riscv
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/1b65415f47ddddbac3e795b6dcde5c10488d0803/inbox/2026-11-25-AI%E7%BC%96%E8%AF%91%E5%99%A8-Triton390-%E5%88%A0block-pointer%E4%B8%8E%E5%90%8E%E7%AB%AF%E6%8F%92%E4%BB%B6%E5%8C%96.md
  title: inbox/2026-11-25-AI编译器-Triton390-删block-pointer与后端插件化.md
- id: ref-1
  resource: https://github.com/triton-lang/triton/releases/tag/v3.9.0
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
x-kc-complements:
- /wiki/concepts/AI%E7%BC%96%E8%AF%91%E5%99%A82026%E6%A0%BC%E5%B1%80.md
- /wiki/concepts/RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md
---

# Triton 3.9.0：删掉 block pointer，把「厂商后端」正式做成插件

## 摘要

Triton 3.9.0（2026-10-27）是继 3.8.0 之后的一版结构性发布：语言层删掉了 block pointer，编译层把 barrier 插入独立成 pass，扩展层则把插件注册、外部 layout、独立 LLVM pin 全部制度化。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/1b65415f47ddddbac3e795b6dcde5c10488d0803/inbox/2026-11-25-AI%E7%BC%96%E8%AF%91%E5%99%A8-Triton390-%E5%88%A0block-pointer%E4%B8%8E%E5%90%8E%E7%AB%AF%E6%8F%92%E4%BB%B6%E5%8C%96.md)（Git 版本固定）
- 所属专题：[RISC-V、K1/K3 与编译器](../synthesis/riscv.md)

## 原文内容

- 摘要
- 要点

## 相关知识条目

- [AI 编译器 2026 格局](../concepts/AI%E7%BC%96%E8%AF%91%E5%99%A82026%E6%A0%BC%E5%B1%80.md)
- [RISC-V 矩阵扩展两年进展：IME、VME、AME（2024-2026）](../concepts/RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md)
