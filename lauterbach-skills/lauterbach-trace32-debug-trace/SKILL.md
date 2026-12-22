---
name: lauterbach-trace32-debug-trace
description: Use this skill when the user wants to record and analyze what the target executed with TRACE32 trace, e.g. program flow trace (ETM, PTM, Nexus, Intel PT, RISC-V trace), on-chip trace buffers, SWO/ITM, "how did the code get here", sporadic crashes, or timing analysis from trace. Builds on lauterbach-trace32-debug-basic.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# Trace with TRACE32

Scripts: none yet. Generate them on demand with `lauterbach-trace32-skill-creator`, in a user skill, following its template.
Call conventions and tool order: see `lauterbach-trace32-debug-basic`. Write the steps below as a script. Do not chain `trace32_run_command` calls.

## Approach

1. Find out which trace is available: on-chip buffer (e.g. ETB/TMC, `Onchip`) or off-chip (`Analyzer`, needs PowerTrace or CombiProbe/µTrace). See `lauterbach-products`.
2. Select the method: `Trace.METHOD Onchip` or `Trace.METHOD Analyzer`. The board's demo script often configures the trace port already.
3. `Trace.Init`, let the target run to a breakpoint or for a fixed time, then halt.
4. Analyze:
    - `Trace.List`: recorded instructions and data.
    - `Trace.FindAll <address>`: find events.
    - `Trace.STATistic.Func`, `Trace.Chart.Func`: function runtime (see `lauterbach-trace32-debug-profiling`).
5. Print results for the agent with `PRinTer.Area` + `WinPrint.Trace.List ...`. Limit the record range: trace buffers can hold millions of records.

## Details

- `trace_tutorial.pdf`, `trace32_concepts.pdf`: concepts.
- `trace_<technology>.pdf`, e.g. `trace_arm_etm.pdf`, `trace_stm.pdf`, `trace_intel_pt.pdf`.
- `training_<core>_etm.pdf`, `training_nexus_mpc5500.pdf`.
- `general_ref_t.pdf` (`Trace`), `general_ref_a.pdf` (`Analyzer`), `general_ref_o.pdf` (`Onchip`).

## Gotchas

- Trace setup is highly target-specific (trace port pins, clocks, funnels). Start from the demo script, do not guess.
- On-chip buffers are small. Filter or stop early.
