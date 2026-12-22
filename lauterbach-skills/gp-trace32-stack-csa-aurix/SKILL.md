---
name: gp-trace32-stack-csa-aurix
description: Inspect AURIX TC2xx/TC3xx stack high-water marks and historical CSA fill-marker usage in TRACE32 while the application runs. Configure linker symbol or address bounds, marker patterns, spacing and direction per region. No MCDS trace or target code changes required.
---

# AURIX Stack / CSA 容量检查

使用当前 ELF 的链接符号或配置的绝对地址，通过 `Data.Long(E:...)` 读取初始化标记。脚本保持 CPU 原有运行状态，无需 MCDS、OS Awareness 或目标软件监测变量。

## 两个入口

在 `scripts/` 目录下，TRACE32 命令行执行：

```text
DO stack.cmm
DO csa.cmm
```

MCP 先调用 `trace32_get_status` 确认 PowerView 已连接且 PRACTICE 空闲，再调用 `trace32_run_script`，传入对应脚本的绝对路径，`script_args={}`，建议 timeout 30 秒。两个脚本无需参数。

- [stack.cmm](scripts/stack.cmm) 读取配置的 USTACK、ISTACK 或其他软件栈，输出总字节数、历史写入水位、剩余空间及使用率。
- [csa.cmm](scripts/csa.cmm) 扫描每个 64 字节 CSA 块的标记，输出总块数、已覆盖标记块数、仍保留标记的块数及比例。

## 工程配置

[profiles/stack.txt](profiles/stack.txt) 和 [profiles/csa.txt](profiles/csa.txt) 各行描述一个区域。默认配置来自 GP TASKING 四核启动方案。其他工程首次使用时，按实际 ELF、内存布局和启动填充规则调整两份文件。增减区域行即可适配实际核数及额外软件栈。

每行 9 列，用 `|` 分隔，无空格。以 `;` 开头的行是注释。

```text
region|low|high|fill32|stride|offset|reserve|direction|alias
```

- `region` 显示名称。
- `low`、`high` 是区域低地址（包含）和高地址（不包含），可为 ELF 精确链接符号或 `0x...` 格式绝对地址。
- `fill32` 为启动时写入的 32 位标记。 `stride` 为标记间隔，`offset` 为标记字相对该间隔低地址的字节偏移。
- `reserve` 为增长起始端初始化时预留、未填充的字节数。Stack 水位包含此值。
- `direction` 取 `down`（高到低）或 `up`（低到高）。
- `alias` 为本地 DSPR 的全局段基址（例如 CPU0 为 `0x70000000`）。若边界使用全局地址，可填 `0x0`；本地 D 段地址必须指定所属核的全局段基址。
- 数值用 PRACTICE 的十进制带点格式（例如 `16.`）或十六进制格式。CSA 的 stride 固定为 64 字节，offset 使用 4～60 字节、4 字节对齐的实际标记位置，reserve 填 `0.`。第一个 Word 是 CSA 链接字，不作为填充标记。

## 结果解读

- Stack 的 USED 是从增长起始端到最深已覆盖标记所在间隔末端的字节数，包括预留区域；REMAIN 是总量减去该水位。逐个扫描全部标记，避免中间未覆盖标记截断测量。
- CSA 的 USED 是扫描时已覆盖标记的块数，UNTOUCHED 是标记仍保留的块数。这是历史写入统计，CSA 当前空闲链和同时占用峰值属于不同指标。
- GAPS 为最深覆盖位置之前仍匹配的标记数，可能来自栈跳跃分配等情况。NO_PATTERN 表示全部标记均已覆盖，需结合实际容量及初始化规则判断。
- 标记扫描只能估算历史写入范围。SP 移动而未写入标记、偶然写回相同标记值均可能影响结果。读数是 CPU 运行期间顺序采集的内存状态。
- 缺少符号、无效边界/配置或读取错误时停止并报告不完整结果。

已在 TRACE32 R.2020.09、TC389QP 四核运行环境实测。更多操作说明见 [ReadMe.html](ReadMe.html)，结果见 [实板验证记录](results/TC389QP_stack_csa_20261221.txt)。

## Gotchas

- 配置必须和实际启动填充规则匹配。未进行标记初始化的区域不能用本工具估算历史使用量。
- GP 默认 Stack 的标记位于每 16 字节间隔的最后一个 Word，因此 offset 为 `12.`，CSA 的最后一个 Word 则为 `60.`。Stack 顶部 128 字节没有初始化标记。
- 配置全核区域时务必使用正确的 DSPR 全局地址，避免通过当前选中核误读本地地址。扫描内部不会切换核。
- R.2020.09 不支持较新版本的 `EDIT.FORMAT /Beautify`。脚本已手工格式化，并通过离线语法检查和实板执行。
