---
type: playbook
title: 芯片地图收录与复核清单
description: 同一配置同时满足 AI ≥80 TOPS（或按公开精度标注的矩阵 ≥80 TFLOPS）和外部/统一内存 ≥128 GB/s。
status: stable
tags:
- accelerators
sources:
- id: note-1
  resource: /wiki/entities/AI%20%E8%8A%AF%E7%89%87%E5%9C%B0%E5%9B%BE.md
  title: AI 芯片地图
- id: note-2
  resource: /wiki/concepts/%E8%8A%AF%E7%89%87%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%AE%9E%E6%B5%8B%E6%95%B0%E6%8D%AE%E6%BA%90.md
  title: 芯片架构与实测数据源
- id: note-3
  resource: /wiki/concepts/AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md
  title: AI 芯片推理硬件 2026 全景
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
---

# 芯片地图收录与复核清单

## 操作顺序

1. 同一配置同时满足 AI ≥80 TOPS（或按公开精度标注的矩阵 ≥80 TFLOPS）和外部/统一内存 ≥128 GB/s。
2. 不把不同核的峰值相加；保留精度、稀疏、计量范围与理论/实测标签。
3. 互联、SRAM 带宽和节点聚合不替代外部内存带宽；量产、官方披露、云端和路线图分别标识。
4. 规格与板测分开；缺口保持待核，不猜值、不跨 SKU 补齐。

## 依据

- [AI 芯片地图](../entities/AI%20%E8%8A%AF%E7%89%87%E5%9C%B0%E5%9B%BE.md)
- [芯片架构与实测数据源](../concepts/%E8%8A%AF%E7%89%87%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%AE%9E%E6%B5%8B%E6%95%B0%E6%8D%AE%E6%BA%90.md)
- [AI 芯片推理硬件 2026 全景](../concepts/AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md)
