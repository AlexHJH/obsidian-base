# Agentic IC 知识地图

判断大模型在芯片研发中承担了多少工作，可以先看工程师预先决定了什么，再看最终在哪一层验证了结果。

更新于 2026-12-27 · [29 个案例与专题，43 份资料](sources/2026-12-27-Agentic-IC-案例与证据.md) · [证据核对清单](https://github.com/AlexHJH/obsidian-base/blob/main/okf/wiki/patterns/agentic-ic-evidence.md)

## 从问题进入

| 想弄清的事 | 对读案例 | 深入阅读 |
|---|---|---|
| 是在现有芯片上写 kernel，还是能改变指令和硬件？ | Meta MTIA → Redwood → Frostbite | [架构探索与软硬件协同](Agentic-IC-架构探索与软硬件协同.md) |
| 测试用例增加后，有没有发现新的缺陷？ | Trainium、香山、IBM Z、Tenstorrent | [验证与调试](Agentic-IC-验证与调试.md) |
| 有版图后还有哪些不确定性？能否连布局工具一起生成？ | TSMC、清华、Simra、南京大学与华为 | [物理实现与 MetaEDA](Agentic-IC-物理实现与MetaEDA.md) |
| 功能通过率更高，为什么最后的设计反而得分更低？ | ArchEval、Build-A-Chip-Bench、IBM Research | [评测与研发成本](Agentic-IC-评测与研发成本.md) |

## 反馈如何影响上游决策

这张图对照不同项目中的反馈路径。每条边都能在下方的项目或分支笔记里找到案例，尚无证据表明一家公司已经把整张图无人化。

```mermaid
flowchart TD
    W["算法与真实负载"] --> A["架构与性能模型"]
    A --> K["编译器、内核与运行时"]
    A --> R["微架构与 RTL"]
    K --> T["仿真或 FPGA 联调"]
    R --> T
    R --> V["独立参考模型与形式检查"]
    V -->|"反例"| R
    R --> P["综合、布局布线与时序"]
    P -->|"校准功耗与时延"| A
    T -->|"暴露访存或调度瓶颈"| A
    P --> S["送制造与回片测试"]
```

- **架构和软件互相影响。** 看 [Redwood](sources/2026-12-27-Agentic-IC-案例与证据.md#case-01) 的完整小模型，再看 [MSA](sources/2026-12-27-Agentic-IC-案例与证据.md#case-02) 的部分注意力。两者都有 FPGA，工作负载边界不同。
- **正确性与物理反馈可能指向相反结论。** [FormalRTL](sources/2026-12-27-Agentic-IC-案例与证据.md#case-23) 用反例修正逻辑。[Frostbite](sources/2026-12-27-Agentic-IC-案例与证据.md#case-04) 则用实现结果校准架构模型。前一种通过了，后一种仍可能暴露问题。
- **流片后还要明确验证了哪一块。** [清华的 I/O 环](sources/2026-12-27-Agentic-IC-案例与证据.md#case-20) 有回片结果，内部混合信号核由人类设计。它能回答的范围比一份完整 SoC 版图窄，但对应的硅上证据更直接。

## 四个产业参照点

| 团队 | 公开成果 | 证据边界 |
|---|---|---|
| OpenAI 与 Broadcom · Jalapeño | OpenAI 估计，模型建议使向量与矩阵单元的标准单元面积分别下降约 13% 和 10%，相关优化通过回片验证。[电路细节](https://openai.com/index/advancing-chip-design-with-our-models/) | 9 个月指初始设计到流片。面积估算限于两个模块。[编程模型与实测](https://openai.com/index/jalapeno-first-results/) |
| Google · TPU | [AlphaChip](https://deepmind.google/blog/how-alphachip-transformed-computer-chip-design/) 用强化学习做布局。[AlphaEvolve](https://deepmind.google/blog/alphaevolve-impact/) 则用大模型改写矩阵单元算术电路。 | [技术报告 §3.3.3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/AlphaEvolve.pdf#page=16) 记载综合器也独立发现了冗余位，无法据此认定最终多省了面积。 |
| NVIDIA · ChipNeMo 与 Marco | [股东会问答第 3 页](https://s201.q4cdn.com/141608511/files/doc_downloads/2026/08/2026-Annual-Meeting-Q-A.pdf#page=3) 披露近 300 个专用 Agent，超过 6,000 名硬件工程师使用。 | [Marco](https://developer.nvidia.com/blog/configurable-graph-based-task-solving-with-the-marco-multi-ai-agent-framework-for-chip-design/) 展示 RTL、DRC 和时序调试等任务。平台使用人数不能换算成流片周期。 |
| Apple · Chip AI | [团队岗位](https://jobs.apple.com/en-us/details/200697448-0865/agentic-ai-technical-lead-chip-design) 涵盖 LLM 接入 EDA、设计数据和内部基础设施。[物理实现研究岗位](https://jobs.apple.com/en-nz/details/200693100-1451/ai-research-engineer-chip-design?team=MLAI) 涉及布局布线和时序收敛。 | 招聘说明团队关心哪些问题，无法证明某代 Apple Silicon 的部署范围或 PPA 收益。 |

## 从产业项目转到研究问题

- [22 · 数据搬运的价格](sources/2026-12-27-Agentic-IC-案例与证据.md#case-22) 和 [24 · 架构判断力](sources/2026-12-27-Agentic-IC-案例与证据.md#case-24) 一起读。前者改变目标函数，后者减少模拟器反馈。两者都能改变优胜方案。
- [25 · 从负载到 GDS](sources/2026-12-27-Agentic-IC-案例与证据.md#case-25) 和 [27 · 搜索成本](sources/2026-12-27-Agentic-IC-案例与证据.md#case-27) 一起读。前者看最后交付的设计，后者看为得到设计测试了多少假设、花了多少推理费用。
- [08 · Andes 的模块定制](sources/2026-12-27-Agentic-IC-案例与证据.md#case-08) 和 [12 · AMD 的送制造变更](sources/2026-12-27-Agentic-IC-案例与证据.md#case-12) 一起读。一份说明工期，另一份说明改动获采纳的阶段。

## 哪些后续消息值得更新

| 跟踪对象 | 还欠缺的证据 | 归入 |
|---|---|---|
| Architect Labs、Verkor、MiniMax | ASIC 回片、可复跑工作负载、完整模型和局部算子的差别 | 架构探索 |
| Trainium、香山、IBM Z、Andes | 同等覆盖与缺陷难度下的回归耗时、漏报、人工复核投入 | 验证与调试 |
| EDA 三厂、TSMC、Simra | 工艺和工具版本、未参与调参的设计、签核及回片结果。G1 团队目前预计 2027 年 6 月有样片 | 物理实现 |
| 华为、ArchEval、ChipAgents | 隐藏输入、少反馈条件、工具预算与独立复现，尤其是原有结论被推翻的案例 | 评测与成本 |

检索词覆盖 AI for EDA、agentic chip design、architecture DSE、spec-to-RTL、formal verification、PPA closure、MetaEDA、post-silicon validation。会议优先看 DAC 和 ICCAD 的工程报告、ISCA 和 MICRO 的架构实验、ISSCC 和 Hot Chips 的实现披露。

## 关联笔记

- [[Agentic-IC-架构探索与软硬件协同]] · [[Agentic-IC-验证与调试]] · [[Agentic-IC-物理实现与MetaEDA]] · [[Agentic-IC-评测与研发成本]]
- [[2026-12-27-Agentic-IC-案例与证据]] · [[AI-Agent-2026格局]] · [[AI芯片推理硬件2026全景]] · [[芯片架构与实测数据源]] · [[AI 芯片地图]]

#Agentic-IC #AI芯片 #EDA
