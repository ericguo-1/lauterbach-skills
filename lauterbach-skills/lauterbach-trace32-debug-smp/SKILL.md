---
name: lauterbach-trace32-debug-smp
description: Use this skill when one TRACE32 PowerView instance debugs several cores (SMP), e.g. assigning cores with CORE.ASSIGN, selecting a core with CORE.select, per-core registers or breakpoints, or choosing the core of a multicore target in t32mcp. For several PowerView instances (AMP, several targets) use lauterbach-trace32-debug-amp. For the basic debug scripts use lauterbach-trace32-debug-basic.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# Several Cores in One Instance (SMP)

Status: stub. This skill is not written yet. The task for the agent that writes it is below.

## Known So Far

From the manuals (AURIX example in `debugger_tricore.pdf`):
- `CORE.ASSIGN 1. 2. 3.` before `SYStem.Up`: the cores of the SMP system.
- `CORE.select <n>`: switch the current core. Many commands also take `/CORE <n>`, e.g. `Register.view /CORE 1.`.
- `t32mcp`: `trace32_get_status` lists every core of an instance (`CORE.NUMBER()`) with its TRACE32 core number `core` and `selected`. The `core` argument selects it (`CORE.Select`) before the call.
- The SMP demo scripts are in `~~/demo/<arch>/hardware/<board>/`, e.g. `*_smp_demo_*.cmm`.

## Task for the Agent Writing This Skill

TODO(pfoth): research, test and write this skill. Follow `AGENTS.md` (writing rules, below about 80 lines, end with Gotchas, verify every command).
1. Research with `trace32_search_docs`: `CORE.*` commands and functions (`general_ref_c.pdf`, `ide_func.pdf`), the SMP sections of `debugger_<arch>.pdf` (ARM, RISC-V, TriCore), `SYStem.CONFIG.CORE`, run control of all cores (`Go`, `Break`, `SYStem.Option`), per-core breakpoints, per-core registers and stack.
2. Test on an Instruction Set Simulator, e.g. an ARM SMP CPU with `CORE.ASSIGN`. Start an own headless instance on a free port (as `tools/run_script_tests.py` does, from port 20100 on). Do not use the user's instances.
3. Test `t32mcp` with it:
    - `trace32_get_status`: one entry per core, `core`, `selected`, `state`, registers.
    - `core` with `trace32_run_command` and `trace32_run_script`. Is the core selection kept or restored after the call (scripts restore it, fire-and-forget `trace32_run_command` does not)?
    - The `lauterbach-trace32-debug-basic` scripts: do they act on the selected core only? Which need `/CORE`?
4. Write: when SMP vs. AMP, setup sequence, core selection, run control (all cores stop and go together?), per-core registers, breakpoints, stack, and how the `core` argument maps to `CORE.select`. Add scripts only if the debug-basic scripts cannot cover it.
5. Add evals, update the routing in `lauterbach-trace32` and `evals/routing.json`, remove this task section and the status line.

## Gotchas

- Not verified yet: treat the section Known So Far as a starting point and check the manuals before acting.
