# 内存与互联：从 LPDDR、GDDR、HBM 到多卡多机

同样标为 GB/s，可能说的是本地 DRAM 峰值、链路单向有效载荷、双向总量，或集合通信折算值。先画数据路径，再比较带宽：算子读本地权重、机内设备传张量、跨机迁移 KV，通常不经过同一条链路。

## 本地内存到跨节点

| 层次 | 机制与边界 | 阅读入口 |
| --- | --- | --- |
| LPDDR / GDDR / HBM | LPDDR 面向低功耗，统一内存是平台组织方式，不是 LPDDR 的属性；GDDR 用较高的每 pin 速率提供显存带宽；HBM 用堆叠和宽接口提升每堆栈带宽。峰值可从数据率与总位宽核算，实际值还要测读、写及混合访问。 | Micron [LPDDR5X](https://www.micron.com/products/memory/dram-components/lpddr5x) · [GDDR7](https://www.micron.com/products/memory/graphics-memory/gddr7) · [HBM3E](https://www.micron.com/products/memory/hbm/hbm3e) |
| 封装内 | UCIe 是 die-to-die 互联。支持某版 UCIe 不自动意味着实现了统一地址、一致性，或能达到协议标称速率。 | [UCIe 规范](https://www.uciexpress.org/specifications) |
| 主机与设备 | PCIe 提供 I/O 传输；CXL 在适用设备上增加一致性及内存访问协议。扩容或池化还要看控制器、交换结构和软件。PCIe 6.0 x16 的 256 GB/s 是双向峰值，不能当作单向应用带宽。 | [PCI-SIG](https://pcisig.com/pci-express-6.0-specification) · [CXL 3.1](https://computeexpresslink.org/blog/introducing-the-cxl-3-1-specification-webinar-qa-recap-2307/) |
| 跨节点 | RDMA 访问对端已注册的内存。能否直接读写设备内存取决于完整硬件和软件路径；RDMA 本身不提供全局缓存一致、等延迟内存。 | [Windows 的 USB4 RDMA 实验](https://techcommunity.microsoft.com/blog/microsoftusbblog/introducing-rdma-over-usb4%C2%AE-on-windows-run-larger-local-ai-models-across-pcs/4574602) |

## 物理布线和集合通信算法分开看

- **物理环形**看最慢链路与逐跳延迟；**物理 mesh** 看路由热点和割带宽；**树形或 Clos** 看上联过订阅、跨组流量与跳数。
- **逻辑 ring / tree** 是通信算法，在交换网络上也能运行。比如 [NCCL 双二叉树](https://developer.nvidia.com/blog/massively-scale-deep-learning-training-nccl-2-4/) 针对 all-reduce 的消息步数和带宽设计，不是物理布线建议。
- 实测顺序：**本地 DRAM → 点对点 → 集合通信 → 模型**。点对点扫消息大小和传输方向，区分直接设备路径与主机中转。集合通信分别看 TP 的归约、EP 的 all-to-all、PP 的激活发送；用 [NCCL Tests 指标定义](https://github.com/NVIDIA/nccl-tests/blob/master/doc/PERFORMANCE.md) 区分算法吞吐和折算后的 `busbw`，后者不是网卡实际读数。

## 一个公开的 USB4 对照

微软报告：三台各有 128 GB UMA 的 Ryzen AI Max 小主机，通过 40 Gb/s USB4 全互联，用 AMD 优化版 llama.cpp 跑 4-bit Qwen3-235B-A22B，生成约 18.5 tok/s。这是厂商实验室整套系统的结果。40 Gb/s 只折合 5 GB/s 的原始链路速率，不是实测 RDMA payload；三个 UMA 节点也不是一个统一地址域。原文未给这笔结果的高并发请求级 P95，不能从它推出单机吞吐或线性扩展。

关联：[[AI 芯片地图]]、[[大模型推理性能与成本基线]]、[[长上下文与推理运行时]]。

## 2026-12-12｜同引脚、同物理内存，仍可能是不同带宽

- [Micron 车规 LPDDR6 送样](https://investors.micron.com/news/press-release/2026/Micron-First-to-Ship-Automotive-Grade-LPDDR6-Accelerating-AI-at-the-Intelligent-Edge/default.aspx) 给出 15 颗的参考计算：12.8 Gb/s/pin 的 LPDDR6 为约 2.05 TB/s，9.6 Gb/s/pin 的 LPDDR5X 为约 1.15 TB/s。按 [256/288 的 burst 有效载荷](https://in.micron.com/products/memory/lpddr-components/lpddr6)，数字与每颗 96 对 64 个数据引脚一致，这是推导而非封装披露。固定引脚数，用同一 9.6 基准，理论有效带宽增幅约 18.5%，不是约 80%。这是送样和参考规格，不是报价或应用带宽。
- [GB10 专家分页实验](https://arxiv.org/html/2612.15161v1) 中，同一 LPDDR5X 上，GPU 读设备分配内存为 233 GB/s，读注册主内存为 168 GB/s；CPU 与 GPU 并行读合计 223–229 GB/s，不是两个峰值相加。60% 专家驻留时，次层预取使 SSD 读取量 19.2→28.1 GB/请求，但暴露等待 11.6→7.1 ms/生成 token、解码 27.9→30.0 tok/s；低至 25% 驻留时预取则无明显收益。这是单请求专家权重分页，不是 KV 分页或并发 SLA。
- [NVIDIA PAIR](https://docs.nvidia.com/local-ai/nvpair/) 把请求分配给已有模型副本的节点，不把内存拼为一个模型域。其 [llama.cpp 管理方式](https://build.nvidia.com/rtx-spark/pair/app-setup) 文档列出空闲睡眠；副本 A/B 应拆开唤醒、排队、热 TTFT 和请求级 TPOT。
