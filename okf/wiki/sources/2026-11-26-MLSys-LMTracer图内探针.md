---
type: source-summary
title: LMTracer：把探针编成 GPU 执行图里的 trace 节点，生产 8 个月平均 0.9% 开销
description: 原有 LLM 服务剖析手段失效的根因不是采样率，而是「停下来收数据」打断了高度异步的 GPU 执行流。
status: draft
tags:
- serving
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/abffc482cfd35c0273afba33a7b29123e68336d4/inbox/2026-11-26-MLSys-LMTracer%E5%9B%BE%E5%86%85%E6%8E%A2%E9%92%88.md
  title: inbox/2026-11-26-MLSys-LMTracer图内探针.md
- id: ref-1
  resource: https://sigops.org/s/conferences/sosp/2026/schedule.html
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
x-kc-complements:
- /wiki/concepts/MLSys2026%E8%AE%BA%E6%96%87%E7%B2%BE%E9%80%89.md
- /wiki/concepts/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md
---

# LMTracer：把探针编成 GPU 执行图里的 trace 节点，生产 8 个月平均 0.9% 开销

## 摘要

原有 LLM 服务剖析手段失效的根因不是采样率，而是「停下来收数据」打断了高度异步的 GPU 执行流。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/abffc482cfd35c0273afba33a7b29123e68336d4/inbox/2026-11-26-MLSys-LMTracer%E5%9B%BE%E5%86%85%E6%8E%A2%E9%92%88.md)（Git 版本固定）
- 所属专题：[大模型推理、内存与成本](../synthesis/serving.md)

## 原文内容

- 摘要
- 要点

## 相关知识条目

- [MLSys 2026 论文精选](../concepts/MLSys2026%E8%AE%BA%E6%96%87%E7%B2%BE%E9%80%89.md)
- [推理引擎格局：vLLM vs SGLang](../concepts/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md)
