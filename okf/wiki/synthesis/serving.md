---
type: synthesis
title: 大模型推理、内存与成本
description: 先验证容量、拓扑和运行时能力，再用每请求 P95 TPOT <100 ms 与达标输出 token 算成本。W4/W8、冷/热前缀、预填充/解码分开对照。
status: stable
tags:
- serving
sources:
- id: note-1
  resource: /wiki/sources/2026-11-25-HBF-NAND2027%E8%BD%AC%E5%90%91%E8%BF%87%E5%89%A9.md
  title: NAND 周期拐头：2027 转过剩，HBF 的 $/GB 论证要重算
- id: note-2
  resource: /wiki/sources/2026-11-26-MLSys-LLM42%E9%80%89%E6%8B%A9%E6%80%A7%E7%A1%AE%E5%AE%9A%E6%80%A7.md
  title: LLM-42：把「确定性」做成按请求的调度属性，而不是全局关掉动态批处理
- id: note-3
  resource: /wiki/sources/2026-11-26-MLSys-LMTracer%E5%9B%BE%E5%86%85%E6%8E%A2%E9%92%88.md
  title: LMTracer：把探针编成 GPU 执行图里的 trace 节点，生产 8 个月平均 0.9% 开销
- id: note-4
  resource: /wiki/sources/2026-11-27-%E6%8E%A8%E7%90%86%E9%83%A8%E7%BD%B2-SGLang-KV%E6%B1%A0%E8%B6%8A%E7%95%8C%E8%B7%A8%E7%A7%9F%E6%88%B7%E6%B3%84%E6%BC%8F.md
  title: KV 池小于上下文窗口：Cloudflare 的 GLM-5.3 把别人的请求吐给了 155 个用户
- id: note-5
  resource: /wiki/sources/2026-11-27-%E6%8E%A8%E7%90%86%E9%83%A8%E7%BD%B2-vLLM034-%E9%BB%98%E8%AE%A4%E5%80%BC%E4%B8%89%E9%87%8D%E5%8F%98%E6%9B%B4.md
  title: vLLM 0.34：KV cache 不再「按公式估」，改为启动后按剩余显存实测
- id: note-6
  resource: /wiki/concepts/HBF-NAND-AI%E6%8E%A8%E7%90%86%E5%86%85%E5%AD%982026.md
  title: HBF (High Bandwidth Flash) — AI 推理内存新层级
- id: note-7
  resource: /wiki/concepts/MI355X%E6%8E%A8%E7%90%86%E4%BC%98%E5%8C%96%E6%A1%88%E4%BE%8B.md
  title: MI355X 推理优化：13 周 19x 吞吐量提升
- id: note-8
  resource: /wiki/concepts/MLSys2026%E8%AE%BA%E6%96%87%E7%B2%BE%E9%80%89.md
  title: MLSys 2026 论文精选
- id: note-9
  resource: /wiki/concepts/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%80%A7%E8%83%BD%E4%B8%8E%E6%88%90%E6%9C%AC%E5%9F%BA%E7%BA%BF.md
  title: 大模型推理性能与成本基线
- id: note-10
  resource: /wiki/concepts/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md
  title: 推理引擎格局：vLLM vs SGLang
- id: note-11
  resource: /wiki/concepts/%E9%95%BF%E4%B8%8A%E4%B8%8B%E6%96%87%E4%B8%8E%E6%8E%A8%E7%90%86%E8%BF%90%E8%A1%8C%E6%97%B6.md
  title: 长上下文与推理运行时：状态、缓存与搬运
generated:
  by: process:obsidian-okf-import
  at: '2026-12-08T06:30:00Z'
---

# 大模型推理、内存与成本

## 如何使用

先验证容量、拓扑和运行时能力，再用每请求 P95 TPOT <100 ms 与达标输出 token 算成本。W4/W8、冷/热前缀、预填充/解码分开对照。

## 验证清单

- [大模型推理方案评估清单](../patterns/serving-review.md)

## 技术与研究笔记

- [HBF (High Bandwidth Flash) — AI 推理内存新层级](../concepts/HBF-NAND-AI%E6%8E%A8%E7%90%86%E5%86%85%E5%AD%982026.md)
- [MI355X 推理优化：13 周 19x 吞吐量提升](../concepts/MI355X%E6%8E%A8%E7%90%86%E4%BC%98%E5%8C%96%E6%A1%88%E4%BE%8B.md)
- [MLSys 2026 论文精选](../concepts/MLSys2026%E8%AE%BA%E6%96%87%E7%B2%BE%E9%80%89.md)
- [大模型推理性能与成本基线](../concepts/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%80%A7%E8%83%BD%E4%B8%8E%E6%88%90%E6%9C%AC%E5%9F%BA%E7%BA%BF.md)
- [推理引擎格局：vLLM vs SGLang](../concepts/%E6%8E%A8%E7%90%86%E5%BC%95%E6%93%8E%E6%A0%BC%E5%B1%80-vLLM-SGLang.md)
- [长上下文与推理运行时：状态、缓存与搬运](../concepts/%E9%95%BF%E4%B8%8A%E4%B8%8B%E6%96%87%E4%B8%8E%E6%8E%A8%E7%90%86%E8%BF%90%E8%A1%8C%E6%97%B6.md)

## 资料与来源

- [NAND 周期拐头：2027 转过剩，HBF 的 $/GB 论证要重算](../sources/2026-11-25-HBF-NAND2027%E8%BD%AC%E5%90%91%E8%BF%87%E5%89%A9.md)
- [LLM-42：把「确定性」做成按请求的调度属性，而不是全局关掉动态批处理](../sources/2026-11-26-MLSys-LLM42%E9%80%89%E6%8B%A9%E6%80%A7%E7%A1%AE%E5%AE%9A%E6%80%A7.md)
- [LMTracer：把探针编成 GPU 执行图里的 trace 节点，生产 8 个月平均 0.9% 开销](../sources/2026-11-26-MLSys-LMTracer%E5%9B%BE%E5%86%85%E6%8E%A2%E9%92%88.md)
- [KV 池小于上下文窗口：Cloudflare 的 GLM-5.3 把别人的请求吐给了 155 个用户](../sources/2026-11-27-%E6%8E%A8%E7%90%86%E9%83%A8%E7%BD%B2-SGLang-KV%E6%B1%A0%E8%B6%8A%E7%95%8C%E8%B7%A8%E7%A7%9F%E6%88%B7%E6%B3%84%E6%BC%8F.md)
- [vLLM 0.34：KV cache 不再「按公式估」，改为启动后按剩余显存实测](../sources/2026-11-27-%E6%8E%A8%E7%90%86%E9%83%A8%E7%BD%B2-vLLM034-%E9%BB%98%E8%AE%A4%E5%80%BC%E4%B8%89%E9%87%8D%E5%8F%98%E6%9B%B4.md)
