# Tile 编程模型与编译器：从 Layout 到流水线

比较 Tile 系统时，先分四层：**布局**（逻辑坐标映射到哪里）、**搬运**（经过哪些存储空间）、**同步**（谁等谁、何时能复用缓冲）、**调度**（程序块映射、核内流水线和运行时派发分别由谁控制）。同叫 tile，可能是数组子块、编译器里的值，也可能明确对应物理寄存器组。

| 系统 | 布局与搬运 | 同步与调度边界 |
| --- | --- | --- |
| CuTe DSL | `Layout` / `Tensor` 显式描述索引映射；Copy/MMA Atom、TiledCopy/TiledMma 描述线程与数据分工。Blackwell GEMM 示例用 TMA 把数据搬入共享内存。 | 内核可组织多 stage 和生产者／消费者流水线，不等于跨 kernel 运行时任务调度。[API 概览](https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/overview.html) · [Blackwell GEMM](https://github.com/NVIDIA/cutlass/blob/main/examples/python/CuTeDSL/cute/blackwell_geforce/kernel/dense_gemm/dense_gemm.py) |
| cuTile Python | 接口是数组与 tile 值；`ct.bid` 选 block，`ct.load/store` 按 tile 坐标交换数据。逻辑形状不等于线程或寄存器布局。 | block 是执行单位，tile 是数据单位。按形状加载不表示直接指定了 TMA 或一个 warp 分工。[执行模型](https://docs.nvidia.com/cuda/cutile-python/execution.html) · [向量加法示例](https://docs.nvidia.com/cuda/cutile-python/quickstart.html) |
| PTO | `TLOAD`、`TMATMUL`、`TSTORE` 及片上／片外空间分开表达；有效区域和硬件映射需按目标核对。 | 用事件记录与等待表达 pipeline 依赖；双缓冲能表达上一块计算、下一块预取，实机是否重叠需要验证。[优化示例](https://github.com/hw-native-sys/pto-isa/blob/main/docs/coding/opt_zh.md) · [事件语义](https://github.com/hw-native-sys/pto-isa/blob/main/docs/coding/Event.md) |
| Triton／FlagTree | 标准 GEMM 由 `program_id` 决定输出块，块内用 `tl.load`／`tl.dot`／`tl.store`；`GROUP_SIZE_M` 改变块编号对坐标的映射，帮助局部性。 | 逻辑编号重排不承诺物理发射顺序。FlagTree 的 SpacemiT TLE lowering 和显式选择 VL、SEW 的 `smt_rvisa` raw-kernel eDSL 是公开下游工作，不是标准 Triton API。[Triton GEMM](https://triton-lang.org/main/getting-started/tutorials/03-matrix-multiplication.html) · [FlagTree 合入说明](https://github.com/flagos-ai/FlagTree/pull/1381) |
| RViSA | 虚拟 ISA 用目标 profile 表达 RVV、IME/VME/AME 的寄存器类别、分组与合法映射；形状视图与实际数据重排分开。 | 公开 `.rvisa` demo 是规范级记法，不是可独立编译运行的内核，也不能由它推断运行时任务依赖已经实现。[线性布局](https://github.com/spacemit-com/rvisa/blob/main/spec/core/linear-layout.md) · [参考 workload](https://github.com/spacemit-com/rvisa/blob/main/demos/README.md) |

## 沿同一个例子读源码

先看 cuTile 向量加法里 block 与 tile 的边界，再对读 Triton 和 CuTe DSL 的 GEMM：标出 `C[M,N]` 的归属、K 循环如何搬运、累加器在哪儿驻留，随后对照 PTO 事件和 RViSA 的寄存器约束。教程跑通、IR／汇编出现预期指令、真机实测搬运与计算有重叠，是三种不同证据。

延伸阅读　[[Agentic-IC-架构探索与软硬件协同]] 比较 Redwood、Jalapeño 与 MTIA，分别看 Agent 能改动哪些硬件、数据布局和 kernel。

关联：[[AI编译器2026格局]]、[[NVIDIA-Tensor-Core-TMA与AI指令体系]]、[[RISC-V矩阵扩展两年进展-2024-2026]]。
