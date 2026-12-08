---
type: technical-note
title: Nvidia GPU 微架构演进：Volta → Blackwell
description: 1. 控制粒度：warp → warpgroup → CTA 单线程
status: draft
tags:
- gpu
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/e87cca0889816c9332a84d2b4c471170f74a5bbb/notes/Nvidia-GPU%E5%BE%AE%E6%9E%B6%E6%9E%84%E6%BC%94%E8%BF%9B.md
  title: notes/Nvidia-GPU微架构演进.md
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
---

# Nvidia GPU 微架构演进：Volta → Blackwell

## 摘要

1. 控制粒度：warp → warpgroup → CTA 单线程

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/e87cca0889816c9332a84d2b4c471170f74a5bbb/notes/Nvidia-GPU%E5%BE%AE%E6%9E%B6%E6%9E%84%E6%BC%94%E8%BF%9B.md)（Git 版本固定）
- 所属专题：[GPU、Tile 编程与低精度](../synthesis/gpu.md)

## 原文内容

- Tensor Core 五代演进
- 设计趋势
- Blackwell 核心突破 (tcgen05)
- 编译器影响

## 证据缺口

原笔记中有 2 个仓库内无法解析的旧链接；见 [迁移审计](../../raw/legacy-link-gaps.json)。
