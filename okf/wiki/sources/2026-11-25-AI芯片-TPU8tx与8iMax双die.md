---
type: source-summary
title: TPU 8i Max 把两颗 die 塞进一个封装，TPU Sync 把 KV 分层到箱外
description: 第八代 TPU 一年内出到第四款：8i Max 是把两颗 8i 拼进同一封装来打内存墙，8tx 是与 8t 同硅片加硬件级机密计算。
status: draft
tags:
- accelerators
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/3d9033efc76265ce0965585e1a3029ec6ba990a8/inbox/2026-11-25-AI%E8%8A%AF%E7%89%87-TPU8tx%E4%B8%8E8iMax%E5%8F%8Cdie.md
  title: inbox/2026-11-25-AI芯片-TPU8tx与8iMax双die.md
- id: ref-1
  resource: https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/tpu-8i-max-and-8tx
  title: 原笔记引用（迁移时未复核）
- id: ref-2
  resource: https://newsroom.arm.com/news/google-expands-ai-infrastructure-on-arm-with-tpu-8i-max
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
x-kc-complements:
- /wiki/concepts/AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md
- /wiki/concepts/HBF-NAND-AI%E6%8E%A8%E7%90%86%E5%86%85%E5%AD%982026.md
- /wiki/concepts/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md
---

# TPU 8i Max 把两颗 die 塞进一个封装，TPU Sync 把 KV 分层到箱外

## 摘要

第八代 TPU 一年内出到第四款：8i Max 是把两颗 8i 拼进同一封装来打内存墙，8tx 是与 8t 同硅片加硬件级机密计算。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/3d9033efc76265ce0965585e1a3029ec6ba990a8/inbox/2026-11-25-AI%E8%8A%AF%E7%89%87-TPU8tx%E4%B8%8E8iMax%E5%8F%8Cdie.md)（Git 版本固定）
- 所属专题：[AI 芯片与硅架构](../synthesis/accelerators.md)

## 原文内容

- 摘要
- 要点

## 相关知识条目

- [AI 芯片推理硬件 2026 全景](../concepts/AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md)
- [HBF (High Bandwidth Flash) — AI 推理内存新层级](../concepts/HBF-NAND-AI%E6%8E%A8%E7%90%86%E5%86%85%E5%AD%982026.md)
- [推理引擎格局：vLLM vs SGLang](../concepts/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md)
