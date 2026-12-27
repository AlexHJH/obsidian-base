# Agentic IC 案例与证据（2026-12-27）

这份档案按工程产物整理了 29 个案例与专题，保留 43 份原始资料和报道。

[返回知识地图](../Agentic-IC-知识地图.md) 可查看 Jalapeño、Google TPU、Apple、NVIDIA 的基础对照。这里继续收录其他团队及合作项目。数据来自项目团队、论文、会议报告或供应商披露，未作独立复现。

按问题索引　[架构](../Agentic-IC-架构探索与软硬件协同.md) · [验证](../Agentic-IC-验证与调试.md) · [物理实现](../Agentic-IC-物理实现与MetaEDA.md) · [评测](../Agentic-IC-评测与研发成本.md)

## 十分钟读法

- **前 3 分钟，先看 01 和 02。** 两个 AI 加速器的实物都是 FPGA。一个跑了完整的小模型，一个在 GPU 协同下跑了部分注意力。两个项目里人类预先定义的架构细节也不同。
- **再花 3 分钟，看 06、08、09。** 对比环境接入节省的分钟数、真实项目的周数和额外发现的缺陷。三种收益衡量的对象不同。
- **最后 4 分钟，看 22、23、24、25。** 这几组实验分别考察架构选择、电路质量、缺乏即时反馈时的判断力，以及同时满足功能与物理约束的能力。

## 看到“全流程”时，先弄清楚这四件事

| 读报告时的问题 | 容易混淆的证据 |
|---|---|
| 人先交付了什么？ | 一篇算法论文、确定的硬件架构、完整参考实现与成熟验证平台，决定了 Agent 剩下多少选择空间。 |
| 最后交付了什么？ | FPGA 映射、FPGA 上运行、GDS 版图、提交制造、回片测试是不同的交付结果。 |
| 谁判定它正确？ | 自写测试、隐藏向量、形式证明和芯片实测分别覆盖不同范围。 |
| 速度提高指什么？ | 人工工时、日历工期、工具运行时间、设计估算性能和实测吞吐不能混用。 |

## 从模型负载到硬件，谁跑通了哪一段

<a id="case-01"></a>

### 01　Architect Labs · Redwood

**FPGA 实跑推理｜2026 年 8 月**

两位架构师给出高层规格。团队报告，系统在两周内生成性能模型、RTL、UVM、形式验证材料、固件、驱动和 kernel，并部署到 FPGA。第三周跑通 Qwen3-0.6B。缩小版 2×2 tile 在 250 MHz 下生成 128 个 token，平均 12.1 token/s。

架构图里每个 tile 含 RISC-V 控制核、矩阵和向量单元以及 512 KB 本地存储。比较论文表格与发布稿，3.4 倍能效来自 8 nm ASIC 外推。

[论文首页和表格](https://arxiv.org/pdf/2608.26418) · [架构与开发记录](https://architectlabs.com/blog/redwood)

<a id="case-02"></a>

### 02　MiniMax × 中科院计算所 ChipGPT × 华大九天

**物理版图与两类 FPGA 平台验证｜2026 年 12 月 22 日**

稀疏注意力 MSA 的架构探索和硬件方案由 ChipGPT 团队完成。M4 依据论文和硬件规格编写 RTL 与测试，调用七款国产 EDA，按验证及时序结果修改。55 nm ePDK 下完成约 427.5 万逻辑门的版图。

两类 FPGA 平台验证了 4,920 万组激励。H3 视频生成时，FPGA 承担部分注意力，GPU 完成其余计算。版图功耗、FPGA 功能和混合系统演示是三个口径。

[中文工程报告](https://www.minimax.cn/blog/eda-chip-design) · [英文报告与评测](https://www.minimax.io/blog/eda-chip-design)

<a id="case-03"></a>

### 03　Verkor · VerTQ

**FPGA 映射与系统仿真｜2026 年 5 月**

Design Conductor 2.0 用约 80 小时，把 TurboQuant 的 KV 压缩与 attention 方案推进到 RTL、验证及 125 MHz FPGA 映射。输入还包括参考软件和明确的目标平台。

论文 §2.1.3 写明，仿真服务器有限，覆盖 Qwen3-4B 全部 36 层的系统用例只跑了一个，长度 64。多读 §4 的错误与回退记录。

[论文与任务说明](https://arxiv.org/pdf/2605.05170) · [项目主页](https://verkor.io/)

<a id="case-04"></a>

### 04　Architect Labs · Frostbite

**ISA 到版图，硅前研究｜2026 年 11 月 18 日**

把候选范围扩到新 ISA、编译与执行、微架构和 RTL。团队用自研 ASL 描述行为，关联性能模型、RTL 与验证，再用 RTL 级功耗估算校准模型。四轮搜索加消融共尝试 58 个想法，留下 37 个。

留意图 5 和评估段落。综合阶段的 800 MHz 到最终版图变为 500 MHz。比较对象是一个双发射顺序执行核，结果不能直接外推到通用高性能 CPU。

[项目报告](https://architectlabs.com/blog/frostbite)

<a id="case-05"></a>

### 05　Verkor · VerCore

**RISC-V 核仿真与研究工艺版图**

团队报告约 12 小时生成多个微架构变体，用 Spike 对照行为。媒体报道的 1.5 GHz 来自学术 ASAP7 工艺库的时序评估，Linux 能力指仿真环境中的 uClinux。

把最初需求、Agent 的自由度和最终时序结果对照起来看。媒体采访还记录了 Agent 定位时序问题时走过的弯路。

[论文](https://arxiv.org/abs/2603.08716) · [IEEE Spectrum 采访](https://spectrum.ieee.org/ai-chip-design)

<a id="case-06"></a>

### 06　AWS Annapurna Labs · Trainium

**真实团队部署｜2026 年 3 月**

下一代 Trainium 团队的 Silicon AI Agent 连接规格、Git、工单、回归库和内部构建。开源工具 Slang、EBMC 先做快速检查，再进入商业验证环境。

生成中型模块本地 testbench，通用 Agent 平均 30 分钟，接入内部 filelist 工具后约 5 分钟。这里比较两种 Agent 环境。文章还列出当时硬件团队月使用比例超过 80%，日使用比例超过 30%。

[AWS 工程师原文](https://kiro.dev/blog/bringing-agentic-ai-to-silicon-development/)

<a id="case-07"></a>

### 07　Meta · KernelEvolve

**已部署芯片上的软件优化｜2026 年 4 月**

用私有架构手册、指令资料和 MTIA Insight 分析结果指导 kernel 生成与迭代。团队披露一个广告模型在 MTIA 上训练吞吐提高超过 25%。

同一框架还处理 Triton、CuTe DSL、FlyDSL 和 MTIA C++。结果衡量已知硬件上的模型吞吐，不能据此判断芯片 RTL 有过改动。

[Meta 工程团队](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)

## 真实工程里，时间究竟省在哪

<a id="case-08"></a>

### 08　Andes 晶心科技 × ChipAgents

**RISC-V 处理器 IP 生产项目｜2026 年 9 月**

LSU 定制要先读旧 RTL、理解依赖，然后加入新功能，工期由 8.5 周降至 6 周。另一个 BIU 验证流程需要同步规格、更新用例和构造并发激励，从 2–3 个月缩至约 3 周。

两个任务分别计时，技术供应商与客户联合披露。

[客户案例](https://chipagents.ai/newsroom/chipagents-andes-technology-custom-processor)

<a id="case-09"></a>

### 09　中科院计算所、开芯院 · 香山 UCAgent

**真实回归｜2026 年 7 月接入 XSV，12 月披露**

从规格列功能点，构造验证环境，按覆盖率补用例。团队披露在向量浮点加法模块发现 3 处特殊值处理缺陷。生成用例和人工用例在同一平台回归。

万众一芯把 RTL 封成可从 Python、C++ 调用的库。官方文章里另有 DiffTest-H 的缺陷统计，应分开计算。

[香山项目记录](https://docs.xiangshan.cc/zh-cn/latest/blog/2026/12/14/news-xiangshan-1000forks/) · [计算所技术说明](https://www.ict.ac.cn/xwgg/jssxw/202607/t20260706_8242043.html)

<a id="case-10"></a>

### 10　IBM Z · 失败归因

**已部署｜DAC 2026**

Agent 跨规格、HDL、覆盖率、波形与旧问题追踪故障，把事务与可能影响错误信号的逻辑关联。团队估计该环节人工投入减少 15%–40%。

工程报告同时讨论了 MCP 接口粒度、上下文膨胀以及百万级仿真作业下的故障分类。

[DAC 工程报告](https://63dac.conference-program.com/presentation/?id=ENGPRES420&sess=sess267)

<a id="case-11"></a>

### 11　Tenstorrent × Cadence

**三模块试评**

其中一个复杂模块的验证从人工约 104 小时降至不足 20 小时，两者发现同一批缺陷，覆盖相近或更好。70B 模型跑在 Tenstorrent 自己的 TT-LoudBox 上。

既有验证结果提供了对照。它还说明芯片团队在关心内网推理、工程数据和并发资源。

[Cadence 客户材料](https://www.cadence.com/en_US/home/resources/success-stories/how-tenstorrent-accelerates-its-ai-chip-development.html)

<a id="case-12"></a>

### 12　AMD × OpenAI × Synopsys

**部分 GPU IP 改动已送制造｜2026 年 11 月**

模型改写 SystemVerilog 中的算术、控制和数据搬运逻辑，调用 Synopsys 检查行为并评估 PPA。部分改动进入已交付制造的设计，另有改动已写入供后续版本使用的设计文件。

最高 14% 描述特定 GPU IP 的 PPA 改善。原文没有提供量产整卡实测收益。

[联合工作披露](https://openai.com/index/advancing-chip-design-with-our-models/)

<a id="case-13"></a>

### 13　Arm · 功能覆盖率

**验证架构师访谈｜2026 年 12 月**

工程师指出流量进行中触发 reset 这类漏测条件，Agent 按现有环境补激励、跑仿真并检查覆盖率变化。

访谈里最有价值的是工程师仍要判断覆盖目标是否完整。个人经验不能代表全公司部署情况。

[技术访谈](https://www.electronicsforu.com/technology-trends/ai-is-an-additional-tool-in-the-verification-flow-not-a-direct-replacement-for-engineers-vikash-kumar-from-arm)

<a id="case-14"></a>

### 14　Samsung · 旗舰 SoC 软件联调

**硅前硬件仿真环境｜DAC 2026**

用虚拟化 fastboot 支持无人值守测试，通过内网 LLM 判断 kernel panic 属于真实缺陷还是早期调试噪声。团队称已发现真实软件问题。

测试对象是软件和 SoC 的交互，不能把软件问题计为 RTL 缺陷。

[DAC 工程报告](https://63dac.conference-program.com/presentation/?id=ENGPRES061&sess=sess263)

## EDA 厂商、晶圆厂和创业公司的切入点

<a id="case-15"></a>

### 15　Cadence × 瑞萨 · InnoStack

**客户评估｜2026 年 12 月**

瑞萨 8 个部门累计评估 119 个任务，包括日志和报告分析、数据库查询、脚本、优化建议及文档。厂商披露合计工程工时从 6,153 降至 398。

94% 是按任务工时加权的降幅，无法据此推算一颗 MCU 的设计周期。

[评估范围与明细](https://www.cadence.com/zh_TW/home/company/newsroom/press-releases/pr/2026/cadence-agentic-ai-delivers-major-engineering-productivity-gains.html)

<a id="case-16"></a>

### 16　Synopsys × Microsoft × AMD

**早期评估与已有工具部署**

Microsoft Discovery 编排验证和根因分析，AMD 参与早期评估，披露的 debug 周期降幅为 25%–40%。微软自身团队也使用 Copilot 生成形式验证环境、SVA 和辅助逻辑。

两个项目口径不同。另据富士通负责人披露，AgentEngineer 在 RTL 生成、断言和参数化模块等环节的生产率改善为 10%–30%。

[评估说明](https://investor.synopsys.com/news/news-details/2026/Synopsys-Advances-Agentic-AI-Chip-Design-with-AMD-and-Microsoft/default.aspx) · [微软团队](https://www.synopsys.com/blogs/chip-design/ai-chip-design-synopsys-microsoft.html) · [富士通与其他用户](https://investor.synopsys.com/news/news-details/2026/Synopsys-Powers-Autonomous-Engineering-with-a-Broad-Portfolio-of-Long-Horizon-Agents-and-Autopilot-Platform/default.aspx)

<a id="case-17"></a>

### 17　Siemens · Fuse EDA

**多工具演示｜2026 年 11 月**

展示从 Catapult、Questa 到 Tessent 的验证与可测性设计，以及 Aprisa 和 Calibre 间的物理检查、寄生参数与时序反馈。还有 3D IC 的电热分析。

各段演示说明了工具间如何交接，未提供同一颗量产芯片自起点到签核的完整对照。

[多个流程演示](https://blogs.sw.siemens.com/cicv/2026/11/02/autonomous-eda-agents/)

<a id="case-18"></a>

### 18　TSMC · AI Design Kit

**欧洲 OIP 预览｜2026 年 11 月**

在 PDK 之外补充工艺相关的实现经验和指引。预览针对 A14，EDA Agent 据此生成布局布线参考流程，涉及电源网格、单元使用与布线配置。

公开范围集中在物理实现。预览报道没有提供实际客户 PPA、量产结果或确定的可用时间。

[OIP 现场报道](https://www.tomshardware.com/tech-industry/semiconductors/tsmc-gives-a-sneap-peak-at-ai-design-kit-agentic-ai-with-foundry-expertise) · [Siemens 与台积电合作](https://news.siemens.com/en-us/siemens-eda-tsmc-technology-symposium-2026/)

<a id="case-19"></a>

### 19　Ricursive、Cognichip、Silimate

**三种产品方向**

Ricursive 训练支撑芯片平台的自有模型，开放了通用变体 Ripple-65B Preview。Cognichip 以 ACI 覆盖从微架构规格到前端验证。Silimate 把 PPA 快速预测和优化前移到 RTL 阶段。

三种证据分别是模型发布、匿名客户评估与产品说明。把这些和具名回片、生产对照分开看。

[Ricursive](https://www.ricursive.com/ripple) · [Cognichip](https://www.cognichip.ai/blog/chip-design-at-10x-speed-shifting-semiconductor-economics) · [Silimate](https://www.silimate.com/blog/2025-year-end-review)

<a id="case-20"></a>

### 20　清华 · AMS-IO-Agent

**28 nm 混合信号原型回片**

两名工程师设计内部核，Agent 负责 48 个 Pad 的外围 I/O 环。引脚顺序变化后重新生成，设计通过 DRC、LVS 并回片测得功能正确。

这个案例有清晰的任务边界，也有硅后结果。报告中另有更多流片项目的描述，但只有此处按论文明确给出的实测范围计。

[论文案例](https://arxiv.org/html/2512.21613v1) · [上交大学术报告记录](https://bicasl.sjtu.edu.cn/info/1005/3812.htm)

<a id="case-21"></a>

### 21　Simra Labs · G1

**提交并获受理，样片待测**

团队称自研 Agent 操作 EDA，工程师作决策、签核。IHP 已受理 130 nm SiGe BiCMOS 混合信号测试芯片，预计 2027 年 6 月有样片。

已受理、样片返回、通过实测是不同节点。G1 是测试芯片。

[团队披露](https://www.simratech.com/)

## 研究界正在验证哪些有争议的问题

<a id="case-22"></a>

### 22　华为瑞士 Computing Systems Lab · Beyond Equivalence

**改动架构的自由度｜2026 年 12 月**

给定逐周期等价要求时，原来的调度和访存顺序大体被锁定。改到任务级输入输出约束后，Agent 能改变调度和数据复用。矩阵乘里，增加数据搬运的成本权重，最优候选从单 MAC、带缓冲的单 MAC，到 8 路分块和全缓冲阵列。

论文 §7 将移动数据的代价单列。这里的功能测试与 ASAP7 评估没有给出产品回片或全部输入的形式证明。前作 RTLScout 研究 RTL 改写和综合优化。

[论文与开源地址](https://arxiv.org/html/2612.01783v1) · [RTLScout](https://arxiv.org/html/2606.06530v3)

<a id="case-23"></a>

### 23　港中大、东南大学、华为 · FormalRTL

**功能等价与物理质量**

以 C 参考模型和形式检查反例修复 RTL。表 3 的 HiFloat8 乘法器生成版为 1,015 μm²、3.29 ns，人工版 743 μm²、1.78 ns。

同一 Nangate45 实验条件下，即使功能通过检查，PPA 仍有很大差距。

[表 3](https://arxiv.org/html/2603.08738v1)

<a id="case-24"></a>

### 24　ArchEval · 20 个架构问题

**架构判断力｜2026 年 11 月修订版**

四套 Agent 用 8 个模拟器解决 CPU、存储、系统与加速器等问题。有完整实验环境和反复反馈时，四套总体表现都达到或超过基线。去掉提交前的模拟反馈后，只有一套仍高于基线。

原文分三档，额外设置了只给模拟器源码、要自己搭工作流的中间档。强项集中在反馈驱动的优化，预测哪种设计会赢仍难。

[论文摘要与全文入口](https://arxiv.org/abs/2607.03601)

<a id="case-25"></a>

### 25　ChipAgents · Build-A-Chip-Bench

**从负载到 GDS 的联合评测｜2026 年 10 月**

以 Qwen3-0.6B INT4 加速器等为例，要在隐藏功能测试、可布通、保持时间和 DRC 过关后再按 PPA 打分。表 1 汇总了该版全部任务，其中，GPT-6 Astra 的功能通过率为 85%，综合分为 8.7%，Claude Fable 5.1 分别为 65% 和 16.6%。

综合分包含 PPA 达标程度和失败任务的零分，绝非流片成功率。两列排序相反，能直观看到验证分数和设计质量之间的差距。

[任务卡、表 1 和失败轨迹](https://chipagents.ai/research/build-a-chip-bench)

<a id="case-26"></a>

### 26　南京大学 × 华为诺亚 · 从零生成物理设计程序

**专门为某个电路写 EDA｜2026 年 12 月**

让 Agent 为 7 个 RISC-V 设计、两种研究工艺分别编写 C++ 物理设计工具。外部商业工具反馈 PPA 与违规。在 14 组实验中，生成工具有 12 组满足 setup 时序，对照商业流程有 10 组。

这是按设计定制、使用评测反馈的研究。另一项从零重写通用工具链的工作显示，在少于 2,000 个标准单元的电路上已具有竞争力，规模继续放大仍困难。两篇结果对应不同任务。

[南京大学与华为](https://arxiv.org/html/2612.35488v1) · [通用工具链对照](https://arxiv.org/abs/2612.17479) · [MetaEDA-Bench](https://arxiv.org/abs/2612.35130)

<a id="case-27"></a>

### 27　IBM Research · 多 Agent 硬件搜索

**计算成本｜2026 年 10 月**

在一个量子纠错解码器 HLS 实验里，固定 100 个假设的探索预算。开放权重配置推理成本约 26 美元，闭源配置约 299 美元。相对原始基线，HLS 估计分别加速 52 倍和 204 倍。

价格只含模型推理，速度是合成估算。论文关心每单位预算能完成多少经过验证的探索，未统计全部人力、EDA 授权与基础设施。

[IBM 研究报告](https://research.ibm.com/blog/open-agent-factories-and-distributed-inference-for-chip-design)

<a id="case-28"></a>

### 28　Samsung · DRAM 外围电路

**多目标之间的冲突｜DAC 2026**

根据专家描述从网表里识别电路结构，再指导布局分组。单个电路的设计规则违规数（DRV）减少 80.6%，setup WNS 改善 0.9%，同时 hold WNS 恶化 128%。

这里的 WNS 是最差负裕量。论文报告的相对变化不能换算成频率升降。

[DAC 海报摘要](https://63dac.conference-program.com/presentation/?id=ENGPOST473&sess=sess224)

<a id="case-29"></a>

### 29　首尔大学 × 三星 · Rule2DRC

**工艺规则的语义验证**

把自然语言工艺规则翻译成可执行 DRC 脚本。评测包含 1,000 个问题和 13,921 张测试版图，实际执行脚本判断是否识别违规。

这项工作评估规则实现的行为，系统能发现语法正确却漏报的检查脚本。

[首尔大学研究说明](https://en-cdn.snu.ac.kr/research/highlights?bbsidx=173066&md=v)

## 常见术语

- **PPA** 指功耗、性能、面积。频率、延迟与吞吐可能分别用作性能指标。
- **GDS** 是物理版图交付格式。**DRC** 检查设计规则，**LVS** 核对版图和原理图的连接关系。
- **Setup / Hold** 指建立与保持时间。修好一类时序问题，可能会恶化另一类。
- **PDK** 是工艺设计套件。论文中的预测性工艺库适合相对比较，不能代替代工厂签核。

## 关联专题

[[Agentic-IC-知识地图]] · [[Agentic-IC-架构探索与软硬件协同]] · [[Agentic-IC-验证与调试]] · [[Agentic-IC-物理实现与MetaEDA]] · [[Agentic-IC-评测与研发成本]]
