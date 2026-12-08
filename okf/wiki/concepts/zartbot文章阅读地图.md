---
type: technical-note
title: zartbot 文章阅读地图
description: 这位作者最值得读的不是单篇行业判断，而是把模型形状、芯片数据通路、编译器调度、内存语义和互联放在同一个问题里讨论。
status: stable
tags:
- industry
sources:
- id: legacy
  resource: https://github.com/AlexHJH/obsidian-base/blob/6aadbbab3ad919e627967978fb5afb981016be3b/notes/zartbot%E6%96%87%E7%AB%A0%E9%98%85%E8%AF%BB%E5%9C%B0%E5%9B%BE.md
  title: notes/zartbot文章阅读地图.md
- id: ref-1
  resource: https://mp.weixin.qq.com/s/qlTlTiWoKnPzneJ1VWV_jw
  title: 原笔记引用（迁移时未复核）
- id: ref-2
  resource: https://github.com/zartbot/blog/issues/3
  title: 原笔记引用（迁移时未复核）
- id: ref-3
  resource: https://github.com/zartbot/blog/issues/11
  title: 原笔记引用（迁移时未复核）
- id: ref-4
  resource: https://github.com/zartbot/blog/issues/2
  title: 原笔记引用（迁移时未复核）
- id: ref-5
  resource: https://www.cnblogs.com/wujianming-110117/p/18993605
  title: 原笔记引用（迁移时未复核）
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
x-kc-complements:
- /wiki/sources/2026-10-25-zartbot%E5%85%AC%E5%BC%80%E6%96%87%E7%AB%A090%E6%9D%A1%E7%B4%A2%E5%BC%95.md
- /wiki/concepts/NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md
- /wiki/concepts/RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md
---

# zartbot 文章阅读地图

## 摘要

这位作者最值得读的不是单篇行业判断，而是把模型形状、芯片数据通路、编译器调度、内存语义和互联放在同一个问题里讨论。

这是原库的结构化导读；原文保留，历史数字和主张未重新背书。

- [打开原笔记](https://github.com/AlexHJH/obsidian-base/blob/6aadbbab3ad919e627967978fb5afb981016be3b/notes/zartbot%E6%96%87%E7%AB%A0%E9%98%85%E8%AF%BB%E5%9C%B0%E5%9B%BE.md)（Git 版本固定）
- 所属专题：[产业、量化与阅读研究](../synthesis/industry.md)

## 原文内容

- 面向矩阵架构、数据流与 AI 系统软件的分层导读
- 一、先说结论
- 二、覆盖范围与证据等级
- 三、八个优先阅读入口
- 1. Blackwell 到 Rubin：计算单元之外的真正瓶颈
- 2. TMA 与 Host Memory：先把完成语义拆开
- 3. 软硬件交付界面：不是 SIMT 与 DSA 二选一
- 4. Groq 与 Jalapeño：确定性放在哪里

## 相关知识条目

- [zartbot 公开文章90条索引](../sources/2026-10-25-zartbot%E5%85%AC%E5%BC%80%E6%96%87%E7%AB%A090%E6%9D%A1%E7%B4%A2%E5%BC%95.md)
- [NVIDIA Tensor Core、TMA 与 AI 指令体系](NVIDIA-Tensor-Core-TMA%E4%B8%8EAI%E6%8C%87%E4%BB%A4%E4%BD%93%E7%B3%BB.md)
- [RISC-V 矩阵扩展两年进展：IME、VME、AME（2024-2026）](RISC-V%E7%9F%A9%E9%98%B5%E6%89%A9%E5%B1%95%E4%B8%A4%E5%B9%B4%E8%BF%9B%E5%B1%95-2024-2026.md)
