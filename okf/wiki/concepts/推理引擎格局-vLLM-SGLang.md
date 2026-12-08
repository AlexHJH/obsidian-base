---
type: technical-note
title: 推理引擎格局：vLLM vs SGLang
description: '整理自: 2026-06-15-vLLM-SGLang推理引擎格局, 2026-06-17-vLLM-SGLang商业化-推理引擎, 2026-06-23-推理分离架构18月回顾-DisaggInference、2026-07-23-大模型推理-DeepSeek推理引擎开源与格局演变'
status: draft
tags:
- serving
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/974ac840f8f3fbb2890c69b9506d73aaf51489ef/notes/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md
  title: notes/推理引擎格局-vLLM-SGLang.md
- id: ref-1
  resource: https://github.com/sgl-project/sglang/pulls?q=is%3Apr+is%3Amerged+merged%3A2026-10-09
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
x-kc-complements:
- /wiki/concepts/MLX%E7%94%9F%E6%80%812026.md
- /wiki/concepts/AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md
- /wiki/concepts/AI-Agent-2026%E6%A0%BC%E5%B1%80.md
- /wiki/concepts/HBF-NAND-AI%E6%8E%A8%E7%90%86%E5%86%85%E5%AD%982026.md
- /wiki/concepts/MLSys2026%E8%AE%BA%E6%96%87%E7%B2%BE%E9%80%89.md
- /wiki/concepts/AI%E7%BC%96%E8%AF%91%E5%99%A82026%E6%A0%BC%E5%B1%80.md
---

# 推理引擎格局：vLLM vs SGLang

## 摘要

整理自: 2026-06-15-vLLM-SGLang推理引擎格局, 2026-06-17-vLLM-SGLang商业化-推理引擎, 2026-06-23-推理分离架构18月回顾-DisaggInference、2026-07-23-大模型推理-DeepSeek推理引擎开源与格局演变

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/974ac840f8f3fbb2890c69b9506d73aaf51489ef/notes/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md)（Git 版本固定）
- 所属专题：[大模型推理、内存与成本](../synthesis/serving.md)

## 原文内容

- 商业化（2026）
- 社区起源
- 技术趋同
- 竞争者
- Prefill-Decode 分离架构（2026）
- 关联
- KV Cache 瓶颈与 TurboQuant 4-bit 量化
- 推理系统治理：多引擎控制平面（2026-06-25 归档）

## 相关知识条目

- [MLX 生态 2026](MLX%E7%94%9F%E6%80%812026.md)
- [AI 芯片推理硬件 2026 全景](AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md)
- [AI Agent 2026 格局](AI-Agent-2026%E6%A0%BC%E5%B1%80.md)
- [HBF (High Bandwidth Flash) — AI 推理内存新层级](HBF-NAND-AI%E6%8E%A8%E7%90%86%E5%86%85%E5%AD%982026.md)
- [MLSys 2026 论文精选](MLSys2026%E8%AE%BA%E6%96%87%E7%B2%BE%E9%80%89.md)
- [AI 编译器 2026 格局](AI%E7%BC%96%E8%AF%91%E5%99%A82026%E6%A0%BC%E5%B1%80.md)

## 证据缺口

原笔记中有 95 个仓库内无法解析的旧链接；见 [迁移审计](../../raw/legacy-link-gaps.json)。
