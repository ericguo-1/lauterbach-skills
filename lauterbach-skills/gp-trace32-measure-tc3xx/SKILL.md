---
name: gp-trace32-measure-tc3xx
description: Use this skill when the user wants to measure AURIX TC3xx function or A-to-B execution time, runtime percentiles, call period, jitter, or single and multi-variable waveforms in TRACE32. Includes BMC, SNOOPer, and miniMCDS. For flashing or general OS debugging use the corresponding dedicated skill.
---

# TC3xx 测量脚本使用规则

按用户目标选择脚本。根据场景给出可直接执行的命令。介绍功能时，覆盖函数名、两个地址、按次数或按时长采集，以及单路、叠加和分窗等适用形式。用中文解释输出含义和单位，英文只用于对照界面。用户需要操作手册、图示或实测样本时，指向 [ReadMe.html](ReadMe.html) 及其相对路径 `results/`。脚本本身只需 TRACE32 PowerView。

## 执行前

1. 区分用户要命令、分析已有记录，还是希望实际采集。只询问用法时给可执行命令，不操作目标。按当前会话定位本目录下的 `scripts/`，使用绝对路径或在 PowerView 中切换到该目录。
2. 实际执行时遵守当前 TRACE32 工具策略。使用 t32mcp 时先查 `trace32_get_status`，确认实例、核、运行状态和 PRACTICE 空闲。下列入口使用位置参数，不声明 MCP 参数接口。若策略允许，可用受控的 skill 脚本调用固定的 `DO` 命令并回读结果 AREA。不得把未校验的文本拼入脚本。
3. 核对目标型号、当前逻辑核、已加载 ELF 与固件版本。优先用符号，地址以当前反汇编为准。先做对应 `check`，检查 `Break.List`、时钟和所占用资源。不要替用户复位、烧录、禁用看门狗或清空其他断点。
4. 实采执行时间、分布或窗口平均前确认目标已在运行，支持在线读取代码、计数器和所用变量，关闭 StopAndGo。执行耗时与分布只采用不停核方案。禁止主动暂停或启动目标。采集失败时保留现场，报告原因。
5. 同时只运行一种采集。保护现有记录，标明将覆盖的配置。BMC、Alpha/Beta、ICNT、SNOOPer、Onchip Trace 都可能与现有工具冲突。脚本不恢复旧配置。采集中不要切核或调整断点。

## 选择与调用

手册分为（1）执行耗时 · 一次调用或 A 到 B、（2）耗时分布 · 找出较慢的调用、（3）调用周期与抖动 · 观察相邻两次入口、（4）变量波形 · 单路、叠加或分窗。全部实采保持目标运行。区分调用次数和采集窗口，不能仅根据是否有 `nostop` 判断是否停核。

命令以 `DO` 起始。方括号表示可选参数，尖括号需替换。TRACE32 时间写为 `1.s`、`5.ms`、`100.us`，次数和 timeout_ms 为十进制。

### [measure.cmm](scripts/measure.cmm)

入口转到同目录的 [sw_measure_runtime.cmm](scripts/sw_measure_runtime.cmm)。`<测点>` 为函数名或两个指令地址 `0xA 0xB`。读回 `AREA.view BMC_TIME`。

| 目标 | 命令 | 执行与判读 |
| --- | --- | --- |
| 检查 | `DO measure.cmm <测点> check` | 核对 A、所有 B 和计次来源。仅静态检查，不配置 BMC。 |
| 单次或多次 | `DO measure.cmm <测点> [次数] [timeout_ms=1000]` | 默认 1，范围 1～8192。基准及每个有效样本分别超时，允许 10～10000 ms。 |
| 按次数统计分布 | `DO measure.cmm dist <测点> <次数> [timeout_ms=1000]` | 不停核轮询，取 2～8192 个有效样本。只预览时用 `DO measure.cmm dist demo`，标明为合成数据。 |
| 按时长轮询分布 | `DO measure.cmm dist <测点> nostop [时长]` | 默认 1 秒，最长 60 秒。保留已有 SNOOPer 数据，报告漏采。 |
| 高速采样分布 | `DO measure.cmm dist <测点> snoop [时长] [counter=<变量>]` | 双通道 SNOOPer。TC38x Core 0。默认 1 秒，可选 1 ms～8 秒，2～8192 个有效样本。先确认可覆盖 SNOOPer，必须有可在线读取的 4 字节对齐计次变量。 |
| 窗口平均 | `DO measure.cmm <测点> nostop [时长]` | 默认 1 秒，最长 60 秒。有计次变量时用周期增量除以次数增量，使用任务代理时标 Estimate。无变量时核对 Alpha、Beta、CLOCKS，多余 Beta 会标 Estimate。不能由平均值推断分布。 |

- 示例 `DO measure.cmm 0x8010943C 0x800DA7AE check` 核对 A、B 后，`DO measure.cmm 0x8010943C 0x800DA7AE` 测一次，`DO measure.cmm dist 0x8010943C 0x800DA7AE snoop 5.s` 看分布。地址来自示例版本，换构建需重查。
- 说明 BMC 计时从 A 到 B 指令之前，**包含期间的中断、抢占和子调用**。不要把它当成任务独占 CPU 时间或把不同任务耗时直接相加估算负载。入口前等待、B 之后的调度开销不计。
- 确认所选核上 A、B 严格配对且无重入。函数名用静态 RET，最多 8 个 Beta，受片上资源限制。项目 Core 0 的 7 个周期任务还可识别末尾跳至 Os_TerminateTask 的 J。Core 0 Pmic01 有尾调用，使用 Base_Core0_10ms_Start 中唯一直接 CALL 后继地址。核对 ELF 和尾调用路径，不能覆盖所有路径时用明确 A、B。
- 高频函数的耗时分布优先使用 `DO measure.cmm dist Gp_IoMcuAdc_MainFunction snoop 5.s`，按需替换函数名。用户指定次数时按次数轮询，需保留 SNOOPer 时可按时长轮询。说明漏采风险。两个地址也支持这三种分布命令。区分 `period.cmm … snoop` 的入口间隔和此处的 A→B 耗时。双通道交替采 CCNT 和计次值，请求 10 µs。读回实际间隔、Counter delta、Valid 和漏采数。Unequal CCNT pairs 包括正常运行时的变化，不可当成漏采。要保留波形时先保存记录。
- 逐次通过相邻稳定 CCNT 差分计时。首个变化仅同步。核对计次来源，ADC 用每核 RunCnt，Core 0 周期任务用自身计数，Mux、Pmic01 分别借用 1、10 ms 任务计数，须确认每周期调用且仅调用一次。其他函数在未指定变量时，轮询依赖 OTGSC0/1 实时计数。本机实测 OTGSC0/1 可能一直为零，优先指定已有计数变量。check、窗口平均和逐次命令末尾可用 `counter=<变量>` 指定已存在的 32 位累计次数，优先选区间内每次恰加 1 的变量。计数无法验证时停止，不根据固定指令数、主机轮询间隔或任务周期补造样本。
- 报告 Samples、Rejected intervals、Known calls in gaps、Clock、统计值和计时边界。保留所有可确认的长调用。PARTIAL 只代表有效子集，分布需核对各组之和及最近秩分位数。Incomplete capture、时钟变化、目标停机等情况不可当作完整测量。BMC 和时钟配置会改变，结束后复核 Alpha/Beta 已移除、ICNT.ATOB 已关闭。

### [period.cmm](scripts/period.cmm)

`<入口>` 为函数名或指令地址。测量相邻入口间隔。查看 `AREA.view PERIOD`。新采集需要目标运行，时长 1 ms～60 秒。

| 目标 | 命令 | 条件与资源 |
| --- | --- | --- |
| 检查首条指令 | `DO period.cmm <入口> check` | 检查 Alpha、唯一后继 Beta 和断点。后继不明确时换必经直线指令或用 trace。 |
| 调用频率与平均周期 | `DO period.cmm <入口> snoop [时长] [请求间隔]` | TC38x Core 0。默认 5.s、10.us，间隔至少 1 µs 且小于时长。占用 ICNT、Alpha/Beta，覆盖 SNOOPer。 |
| 保留 SNOOPer | `DO period.cmm <入口> [时长] [标称周期]` | BMC 轮询，默认 1.s。占用 ICNT、Alpha/Beta。标称周期只用于计算偏差。 |
| 精细抖动 | `DO period.cmm <入口> trace <时长>` | TC38x Core 0，需有效 MCDS 授权或试用、空闲 8 KB TRAM、可用 TraceEnable 和有效时钟。覆盖 Onchip Trace。 |
| 已有程序 Trace | `DO period.cmm <入口> trace` | 省略时长只分析现有带时间戳的程序记录。查看地址间隔统计窗口。 |

- 先核对实际窗口、命中数、有效周期、Gaps、Hits in gaps、最大采样间隔和 PARTIAL。相邻入口无法拆分时排除相关周期。结束后复核 Alpha/Beta 已移除、ICNT.ATOB 已关闭。轮询和 snoop 只能估算入口时间，不能据此验收微秒级抖动。
- 硬件 Trace 还需检查丢包与保留时长。R.2020.09 的 `LICENSE.List` 可检查 TriCore-MCDS 授权；未授权时可能有 5 分钟试用。首次解码出现警告时脚本重试一次，并以实际解码出的时间戳为准。试用到期后报告失败阶段和授权要求。Trace 方法为 NONE 时即使 `Trace.RECORDS()` 返回 1 也不能统计；已有记录分析需检查方法、状态和实际样本数。

### [trend.cmm](scripts/trend.cmm)

`DO trend.cmm [check] [split] <变量或预设> [时长] [请求间隔]`

- 仅验证 ELF 和参数时加前置 `check`。实采需目标运行并可在线读内存，关闭 StopAndGo，会重置 SNOOPer。默认 1.s、100.us。按时长除以间隔、乘通道数再加 256 估算，最多 200 万条。
- 空格分隔 1～16 个地址互异的固定标量，支持 1、2、4 字节含 float32。默认叠加，`split` 分窗联动缩放，12～16 路自动分窗。工程预设 `@cpu` 为四核负载，`@tasks` 为 Core 0 的 1/5/10 ms 任务耗时，`@core0` 为负载和 10 ms 耗时，建议分窗。核对项目对应符号与下标。
- 查看 `SNOOPer.DRAW.Var`、`SNOOPer.List`、`SNOOPer.state`。按同一地址的时间差核对实际采样间隔，区分请求间隔、变量更新周期与实际读数。各路依次读取。
- R.2020.09 的采样编号末条可能为 0 或 -1。维护耗时分布、周期、变量波形脚本时，从 `SNOOPer.FIRST()` 开始，按 `SNOOPer.RECORDS()` 确定范围；硬件 Trace 对应 `Trace.FIRST()` 和 `Trace.RECORDS()`。不要直接把负记录数作为首条编号。

## 收尾与异常

- 对照采集前后每个核的状态、所选核和断点。仅清理本次安装且可确认归属的标记。意外停机时保留现场，检查 PC、A11、核号、`Break.List` 和 `AREA.view A000`。出现复位、掉电或连接丢失时停止采集，排查供电与看门狗。
- 回复中写明实际命令、目标和核、样本或窗口、单位、是否停核及采集局限。区分实测、历史数据、估算和合成演示。没有完整采集时报告失败阶段，不用历史样本替代。
- [2026-12-21 手册命令实板回归记录](results/ReadMe_regression_20261221.txt) 包含全部 28 条命令、采集结果、授权试用到期处理与断点检查。
