---
name: gp-trace32-interrupt-aurix
description: Inspect AURIX TC2xx/TC3xx interrupt router SRC registers in TRACE32, including interrupt enable, service provider/core, priority, pending requests, overflow flags and shared priorities. Supports explicit IOV-only clearing for runtime diagnosis without MCDS trace or target code changes.
---

# AURIX 中断诊断

主入口为 [interrupt.cmm](scripts/interrupt.cmm)。它按当前 CPU 型号选择对应 SRC 地址清单，在线读取每个有效 SRC 一次，解码 SRPN、SRE、TOS、SRR、IOV，并显示原始寄存器值。不依赖应用 ELF 或 RTOS 符号。

## 调用方式

先用 `trace32_get_status` 确认实例已连接、PRACTICE 空闲。实板检查应保持当前运行状态，查询模式只读取 E: 存储器。仅在用户明确要求清除 IOV 时才执行 `clear`。

TRACE32 命令行使用位置参数，可组合模式、目标核和模块前缀。例如：

```text
DO interrupt.cmm
DO interrupt.cmm all
DO interrupt.cmm core0
DO interrupt.cmm pending
DO interrupt.cmm overflow
DO interrupt.cmm CAN
DO interrupt.cmm core0 pending
DO interrupt.cmm issues
DO interrupt.cmm clear
```

默认扫描所有有效 SRC，显示使能、挂起或溢出的节点。指定模块时默认显示该模块全部节点。模式 `all`、`active`、`enabled`、`pending`、`overflow`、`issues`、`clear` 可显式指定；目标为 `core0` 至 `core5` 或 `dma`；模块为 SRC 名称前缀（如 `CAN`、`STM`、`GTM`、`SRC_CAN0INT0`）。`overflow` 仅列出 SRE=1 且 IOV=1 的节点，汇总仍包含未使能节点的单独计数。

## 清除 IOV 并重新观察

- `DO interrupt.cmm clear` 对完整快照中已置位的 IOV 执行一次清除，默认包括已使能和未使能节点。也可使用 `DO interrupt.cmm clear CAN`、`DO interrupt.cmm clear core0` 缩小范围。
- 写前检查调试主机的 SRC 控制字节访问权限；仅向 SRC 地址加 3 的字节写入 `0x10`（IOVCLR，位 28）。保持 SRC 低 24 位配置和 ECC，保留 SRR 及 SWS 的硬件状态。写后回读并再次采集整个范围，报告请求清除数、实际写入数、确认清零数、仍置位/重新置位数和跳过数。
- 未使能节点如有持续外设请求，IOV 可在清除后立即重新置位；脚本只执行一轮清除。在实际工作负载下，隔一段时间重新执行 `DO interrupt.cmm overflow`，只看已使能节点。
- `clear` 需应用运行，当前 TC389QP 已实板验证。支持 TC3xx 普通 SRC 布局及 TC2xx 普通 SRC 布局（TC2D 和 TC27x A-step 的额外 BUSY 位布局暂未验证清除）。如目标使用访问保护，按芯片代际检查相应 ACCEN 的 Cerberus TAG 权限，遇到禁止写入的节点会报告跳过。

MCP 使用同一脚本，参数均可省略：

- `mode` 为上述模式或 `help`。
- `target` 为 `core0` 至 `core5` 或 `dma`。
- `module` 为寄存器名称前缀，例如 `CAN`。

示例参数 `{"mode":"pending","target":"core0","module":"CAN"}`。

## 结果判读

- SOURCE、ADDRESS、RAW 分别为节点名、物理地址、32 位原始值。TOS 为服务类型编码，TARGET 按 CPU 型号解码 TOS，SRPN 为优先级（DMA 等目标的含义由对应模块决定）。
- SRE 为使能，SRR 为采集瞬间请求挂起状态，IOV 表示上一次请求仍挂起时再次产生服务请求，由硬件保留至清除。汇总分别显示所有节点、已使能节点和未使能节点的 Pending 与 IOV set 数量。未使能节点也可能积累请求和溢出标志；使能节点上的 IOV 可能来自之前的历史事件。单次快照无法测出频率、延迟、溢出发生时刻或连续挂起时长。
- DISABLED_PENDING 是未使能但有待处理请求；CPU_PRIO_0 为已使能 CPU 服务请求的零优先级；RESERVED_TOS 为已使能节点使用保留目标；OVERFLOW 为硬件标志置位；SHARED_PRIO 表示同一 CPU 有其他使能节点采用相同非零优先级，基于完整快照分析，模块筛选后仍有效。共享优先级可能是设计的一部分，应结合向量处理方式检查。MAP_ALIASES 表示外设定义中多个名称共用一个物理地址，脚本只读一次并显示全部名称。
- Scanned 为全局有效 SRC 读取数，Scope 为目标和模块筛选后的节点数，Displayed 为模式筛选后显示行数。出现 Incomplete 时不可将结果当作完整快照。

## 型号与数据来源

profiles 下的清单从 TRACE32 R.2020.09 的 AURIX PER 外设定义提取；保留 CPU/步进条件，不猜测连续保留地址。覆盖 TC21x/22x/23x/24x、TC26x/27x/29x/2D5 和 TC32x/33x/35x/36x/37x/38x/39x，以及源定义中的 TC3Ax、TC3E7QG/QX。TC2xx 和 TC3xx 使用不同的 TOS 解码；无匹配型号时退出。TC4xx 需要对应版本的独立寄存器配置。

已在 TC389QP 四核运行、TRACE32 R.2020.09 环境实板验证 791 个 SRC 的读取和解码，以及全部命令模式。其他型号的清单提取和条件选择经过离线核对，需在对应实板验证。维护时运行 `python tools/build_profiles.py <TRACE32系统目录>`，然后对目标型号进行实板验证。

中文操作说明见 [ReadMe.html](ReadMe.html)，本轮数据见 [实板验证记录](results/TC389QP_interrupt_20261221.txt)。

## Gotchas

- 暂态请求可能在读取前被清除；逐节点采集并非所有 SRC 同时锁存。
- 查询模式只读取寄存器。需要清除 IOV 历史标志时执行明确的 `clear` 命令，保留现有中断配置、SRR 和 SWS。清除不可恢复，先记录需要保留的诊断信息。
- 系统启动代码可能在运行期间重新配置 SRC；跨节点的优先级信息来自同一轮顺序快照。
- 寄存器值及名称暂存在 TRACE32 调试器的局部变量中，分析时不再读取硬件。若目标状态或核发生变化、读取失败、有效地址或清单行数不一致，脚本报告快照不完整。
