---
type: playbook
title: 大模型推理方案评估清单
description: 锁定具体模型版本、权重格式、真实分片大小、输入和输出长度。
status: stable
tags:
- serving
sources:
- id: note-1
  resource: /wiki/concepts/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%80%A7%E8%83%BD%E4%B8%8E%E6%88%90%E6%9C%AC%E5%9F%BA%E7%BA%BF.md
  title: 大模型推理性能与成本基线
- id: note-2
  resource: /wiki/concepts/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md
  title: 推理引擎格局：vLLM vs SGLang
- id: note-3
  resource: /wiki/entities/AI%20%E8%8A%AF%E7%89%87%E5%9C%B0%E5%9B%BE.md
  title: AI 芯片地图
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
---

# 大模型推理方案评估清单

## 操作顺序

1. 锁定具体模型版本、权重格式、真实分片大小、输入和输出长度。
2. 按最紧张的 rank 计算权重、实际分配的 KV、图和工作区。互联核对方向、拓扑与实测有效带宽。
3. 用同一请求分布报告 TTFT、请求级 P95 TPOT、达标输出吞吐，失败及预填充混跑单列。
4. 先筛掉不满足 P95 TPOT <100 ms 的方案，再计算购置摊销、电与运维；和 API 比时对齐可见输出、缓存命中和账单 token。

## 依据

- [大模型推理性能与成本基线](../concepts/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%80%A7%E8%83%BD%E4%B8%8E%E6%88%90%E6%9C%AC%E5%9F%BA%E7%BA%BF.md)
- [推理引擎格局：vLLM vs SGLang](../concepts/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md)
- [AI 芯片地图](../entities/AI%20%E8%8A%AF%E7%89%87%E5%9C%B0%E5%9B%BE.md)
