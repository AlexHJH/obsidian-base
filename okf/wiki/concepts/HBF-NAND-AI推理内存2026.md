---
type: technical-note
title: HBF (High Bandwidth Flash) — AI 推理内存新层级
description: 种子文档（2026-08-11 创建）。
status: draft
tags:
- serving
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/373ce2d6d4b18eba1eba1f94e677a2bbcd72aefd/notes/HBF-NAND-AI%E6%8E%A8%E7%90%86%E5%86%85%E5%AD%982026.md
  title: notes/HBF-NAND-AI推理内存2026.md
- id: ref-1
  resource: https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript（2026-10-29
  title: 原笔记引用（迁移时未复核）
- id: ref-2
  resource: https://apac.kioxia.com/en-apac/business/news/2026/20261125-1.html)公布原型样品的平均闪存读取延迟
  title: 原笔记引用（迁移时未复核）
- id: ref-3
  resource: https://www.kioxia.com/en-jp/business/news/2026/20261126-2.html)给出的
  title: 原笔记引用（迁移时未复核）
- id: ref-4
  resource: https://www.kioxia.com/en-jp/business/news/2026/20261126-1.html)是
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
x-kc-complements:
- /wiki/concepts/AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md
- /wiki/concepts/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md
- /wiki/concepts/3D%E9%94%AE%E5%90%88%E4%B8%8E%E9%92%BC%E6%9D%90%E6%96%99%E6%B7%B1%E5%BA%A6%E8%B0%83%E7%A0%94.md
- /wiki/concepts/AI-Agent-2026%E6%A0%BC%E5%B1%80.md
---

# HBF (High Bandwidth Flash) — AI 推理内存新层级

## 摘要

种子文档（2026-08-11 创建）。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/373ce2d6d4b18eba1eba1f94e677a2bbcd72aefd/notes/HBF-NAND-AI%E6%8E%A8%E7%90%86%E5%86%85%E5%AD%982026.md)（Git 版本固定）
- 所属专题：[大模型推理、内存与成本](../synthesis/serving.md)

## 原文内容

- 一句话
- 关键参数对比
- 玩家格局（截至 FMS 2026）
- LLM 推理应用
- 对系统架构的影响（异构 SoC 视角）
- OCP 首版技术规范发布（2026-08-11 归档）
- Google DeepMind 站台 HBF（2026-08-13 归档）
- FMS 2026 规格补充：8/16 层堆叠 + 三档带宽 + 分层内存（2026-08-19 归档）

## 相关知识条目

- [AI 芯片推理硬件 2026 全景](AI%E8%8A%AF%E7%89%87%E6%8E%A8%E7%90%86%E7%A1%AC%E4%BB%B62026%E5%85%A8%E6%99%AF.md)
- [推理引擎格局：vLLM vs SGLang](%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md)
- [3D键合与钼材料深度调研](3D%E9%94%AE%E5%90%88%E4%B8%8E%E9%92%BC%E6%9D%90%E6%96%99%E6%B7%B1%E5%BA%A6%E8%B0%83%E7%A0%94.md)
- [AI Agent 2026 格局](AI-Agent-2026%E6%A0%BC%E5%B1%80.md)

## 证据缺口

原笔记中有 64 个仓库内无法解析的旧链接；见 [迁移审计](../../raw/legacy-link-gaps.json)。
