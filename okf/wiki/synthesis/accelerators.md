---
type: synthesis
title: AI 芯片与硅架构
description: 先区分单芯片、整卡和整机，再看精度、稀疏和内存层级。芯片地图用于规格筛选，不能直接预测推理吞吐。
status: stable
tags:
- accelerators
sources:
- id: note-1
  resource: /wiki/entities/AI%20%E8%8A%AF%E7%89%87%E5%9C%B0%E5%9B%BE.md
  title: AI 芯片地图
- id: note-2
  resource: /wiki/sources/2026-11-25-AI%E8%8A%AF%E7%89%87-TPU8tx%E4%B8%8E8iMax%E5%8F%8Cdie.md
  title: TPU 8i Max 把两颗 die 塞进一个封装，TPU Sync 把 KV 分层到箱外
- id: note-3
  resource: /wiki/sources/2026-11-27-AI%E8%8A%AF%E7%89%87-%E8%B0%B7%E6%AD%8CTPU%E6%8B%86%E5%BC%80%E8%AE%BE%E8%AE%A1%E4%B8%8EHBM%E7%9B%B4%E9%87%87.md
  title: 谷歌把 TPU 的设计与 HBM 采购拆开：Compute die 自研、I/O 找联发科、内存自己买
- id: note-4
  resource: /wiki/concepts/3D%E9%94%AE%E5%90%88%E4%B8%8E%E9%92%BC%E6%9D%90%E6%96%99%E6%B7%B1%E5%BA%A6%E8%B0%83%E7%A0%94.md
  title: 3D键合与钼材料深度调研
- id: note-5
  resource: /wiki/concepts/AI%E8%8A%AF%E7%89%87%E5%86%85%E5%AD%98%E4%B8%8E%E4%BA%92%E8%81%94-LPDDR-GDDR-HBM%E5%88%B0%E5%A4%9A%E5%8D%A1%E5%A4%9A%E6%9C%BA.md
  title: 内存与互联：从 LPDDR、GDDR、HBM 到多卡多机
- id: note-6
  resource: /wiki/concepts/AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md
  title: AI 芯片推理硬件 2026 全景
- id: note-7
  resource: /wiki/concepts/%E6%98%87%E8%85%BE950-NPU%E6%9E%B6%E6%9E%84%E7%99%BD%E7%9A%AE%E4%B9%A6%E7%B2%BE%E8%AF%BB.md
  title: 昇腾950 NPU架构白皮书精读
- id: note-8
  resource: /wiki/concepts/%E8%8A%AF%E7%89%87%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%AE%9E%E6%B5%8B%E6%95%B0%E6%8D%AE%E6%BA%90.md
  title: 芯片架构与实测数据源
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
---

# AI 芯片与硅架构

## 如何使用

先区分单芯片、整卡和整机，再看精度、稀疏和内存层级。芯片地图用于规格筛选，不能直接预测推理吞吐。

## 验证清单

- [芯片地图收录与复核清单](../patterns/chip-screening.md)

## 芯片与规格

- [AI 芯片地图](../entities/AI%20%E8%8A%AF%E7%89%87%E5%9C%B0%E5%9B%BE.md)

## 技术与研究笔记

- [3D键合与钼材料深度调研](../concepts/3D%E9%94%AE%E5%90%88%E4%B8%8E%E9%92%BC%E6%9D%90%E6%96%99%E6%B7%B1%E5%BA%A6%E8%B0%83%E7%A0%94.md)
- [内存与互联：从 LPDDR、GDDR、HBM 到多卡多机](../concepts/AI%E8%8A%AF%E7%89%87%E5%86%85%E5%AD%98%E4%B8%8E%E4%BA%92%E8%81%94-LPDDR-GDDR-HBM%E5%88%B0%E5%A4%9A%E5%8D%A1%E5%A4%9A%E6%9C%BA.md)
- [AI 芯片推理硬件 2026 全景](../concepts/AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md)
- [昇腾950 NPU架构白皮书精读](../concepts/%E6%98%87%E8%85%BE950-NPU%E6%9E%B6%E6%9E%84%E7%99%BD%E7%9A%AE%E4%B9%A6%E7%B2%BE%E8%AF%BB.md)
- [芯片架构与实测数据源](../concepts/%E8%8A%AF%E7%89%87%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%AE%9E%E6%B5%8B%E6%95%B0%E6%8D%AE%E6%BA%90.md)

## 资料与来源

- [TPU 8i Max 把两颗 die 塞进一个封装，TPU Sync 把 KV 分层到箱外](../sources/2026-11-25-AI%E8%8A%AF%E7%89%87-TPU8tx%E4%B8%8E8iMax%E5%8F%8Cdie.md)
- [谷歌把 TPU 的设计与 HBM 采购拆开：Compute die 自研、I/O 找联发科、内存自己买](../sources/2026-11-27-AI%E8%8A%AF%E7%89%87-%E8%B0%B7%E6%AD%8CTPU%E6%8B%86%E5%BC%80%E8%AE%BE%E8%AE%A1%E4%B8%8EHBM%E7%9B%B4%E9%87%87.md)
