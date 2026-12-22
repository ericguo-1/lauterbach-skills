---
name: lauterbach-trace32-debug-rtos
description: Use this skill when the target runs an operating system and the user wants OS-aware debugging with TRACE32, e.g. list tasks or threads, task stacks and stack overflows, semaphores and queues, task-specific breakpoints, or Linux process debugging. Works for FreeRTOS, Zephyr, AUTOSAR OS, Linux and many more. Builds on lauterbach-trace32-debug-basic.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# OS-Aware Debugging with TRACE32

Scripts: none yet. Generate them on demand with `lauterbach-trace32-skill-creator`, in a user skill, following its template. Script prefix: `os_`.
Call conventions and tool order: see `lauterbach-trace32-debug-basic`. Write the steps below as a script. Do not chain `trace32_run_command` calls.

## Approach

1. Load the ELF with symbols first. The awareness needs the OS symbols.
2. Load the OS awareness: `TASK.CONFIG ~~/demo/<arch>/kernel/<os>/<os>.t32`. Most awarenesses configure themselves automatically when called without further arguments.
3. Optional menu: `MENU.ReProgram ~~/demo/<arch>/kernel/<os>/<os>.men`.
4. Inspect:
    - `TASK.List.tasks` (name depends on the OS, see `rtos_<os>.pdf`).
    - `TASK.STacK`: stack usage per task, detects overflows.
    - OS objects, e.g. `TASK.SEMaphore`, `TASK.Queue`, `TASK.MuTeX` (OS-specific).
5. Task-aware breakpoints and trace: see `rtos_<os>.pdf`.

Linux: see `training_rtos_linux.pdf`, `rtos_linux_stop.pdf` (stop mode) and `rtos_linux_run.pdf` (run mode).

## Details

- `rtos_<os>.pdf`: one manual per OS, e.g. `rtos_freertos.pdf`, `rtos_zephyr.pdf`.
- `~~/demo/<arch>/kernel/<os>/`: awareness files and example scripts.

## Gotchas

- The available `TASK.*` commands differ per OS. Look them up in `rtos_<os>.pdf` before scripting.
- If `TASK.CONFIG` finds nothing, symbols are missing or the OS version is unsupported.
