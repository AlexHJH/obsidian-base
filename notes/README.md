# Notes

> 整理后的永久笔记，每篇一个 .md
> 使用 [[双向链接]] 和 #标签

## 专题入口

- [[AI 芯片地图]]：型号、内存、算力与发布阶段的独立栏目。

- [[大模型推理性能与成本基线]]：200B–2T 工作负载、合格吞吐与 TCO 数据源。
- [[K1-K3上游变更与回归档案]]：从上游变更到构建、QEMU 和板测的验证矩阵。
- [[低精度量化格式与硬件实现]]：MXFP4、MXINT4、NVFP4 的格式、转换和精度。
- [[芯片架构与实测数据源]]：Chips and Cheese 等独立测量、架构披露与规格索引。

- [[RISC-V矩阵扩展两年进展-2024-2026]]：IME、VME、AME 的规范演化、架构语义、软件支持与实现证据（截至 2026-10-31）。
- [[NVIDIA-Tensor-Core-TMA与AI指令体系]]：从 warp MMA、Hopper WGMMA/TMA 到 Blackwell tcgen05/TMEM，梳理数据流、同步、低精度与软件映射（截至 2026-10-31）。
- [[昇腾950-NPU架构白皮书精读]]：Cube/Vector、NDDMA、BufferID、STARS2.0 与 UB/CCU 数据流，区分白皮书规格、推论与未披露项。
- [[zartbot文章阅读地图]]：15篇作者GitHub文章导读与90条公开索引，区分正文、片段、目录及转载归属。

## 技术拓展专题

- [[AI芯片内存与互联-LPDDR-GDDR-HBM到多卡多机]]：内存层次、物理拓扑、集合通信与公开 USB4 对照。
- [[长上下文与推理运行时]]：GDN、MLA、稀疏注意力、KV 分层、P/D 与 MTP 的状态流转。
- [[AI编译器-Tile编程模型与编译器]]：CuTe DSL、cuTile、PTO、Triton/TLE 与 RViSA 的布局、搬运、同步和调度。

## 来源档案（`notes/sources/`）

> inbox 中超期的「一手来源 / 版本锚点 / 索引」类长档案不删除，移入本目录长期留存，供主笔记按 commit / 版本号复核。
> 引用方式仍为 `[[文件名]]`（Obsidian 按 basename 解析），主笔记的「来源档案」链接不受移动影响。

- [[2026-10-25-RISC-V矩阵扩展-一手来源与时间线]]：IME/VME/AME 规范快照、投票里程碑、上游 PR 合并状态。主笔记 [[RISC-V矩阵扩展两年进展-2024-2026]]。
- [[2026-10-25-NVIDIA-AI指令-一手来源与时间线]]：PTX 6.4→9.4 归档基线、CUTLASS v4.8.1 / Triton v3.8.0 固定 commit。主笔记 [[NVIDIA-Tensor-Core-TMA与AI指令体系]]。
- [[2026-10-25-zartbot公开文章90条索引]]（含 .json 数据）：90 条索引逐条阅读状态与可用链接。导读 [[zartbot文章阅读地图]]。

