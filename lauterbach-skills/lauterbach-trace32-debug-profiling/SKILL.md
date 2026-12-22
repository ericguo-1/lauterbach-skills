---
name: lauterbach-trace32-debug-profiling
description: Use this skill when the user wants to know where the target spends its time with TRACE32, e.g. function runtime, hot spots, CPU load, task runtime, worst-case execution time, or performance counters. Covers sampling (no trace hardware needed) and trace-based profiling. Builds on lauterbach-trace32-debug-basic.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# Profiling with TRACE32

Scripts: none yet. Generate them on demand with `lauterbach-trace32-skill-creator`, in a user skill, following its template.
Call conventions and tool order: see `lauterbach-trace32-debug-basic`. Write the steps below as a script. Do not chain `trace32_run_command` calls.

## Approach

Pick by available hardware:
- No trace: PC sampling with `PERF`.
    - `PERF.RESet`, `PERF.Mode PC` (or `TASK`), `PERF.METHOD <method>`, `PERF.Arm`, run, halt.
    - Results: `PERF.ListFunc`, `PERF.ListTASK`.
    - Statistical only. Short functions may not show up.
- Trace: exact timing from the recorded flow (see `lauterbach-trace32-debug-trace`).
    - `Trace.STATistic.Func`: runtime per function incl. min/max.
    - `Trace.Chart.Func`, `Trace.STATistic.TASK`, `Trace.PROfileChart.TASK`.
- Benchmark counters of the core: `BMC` command group, e.g. cache misses.

Print results with `PRinTer.Area` + `WinPrint.<window>`.

## Details

- `general_ref_p.pdf` (`PERF`), `general_ref_t.pdf` (`Trace.STATistic`), `general_ref_b.pdf` (`BMC`).
- `rtos_<os>.pdf`: task-level profiling for the OS in use.

## Gotchas

- `PERF` intrusiveness depends on `PERF.METHOD`. Some methods stop the core briefly. Tell the user.
- Task runtime needs OS awareness (see `lauterbach-trace32-debug-rtos`).
