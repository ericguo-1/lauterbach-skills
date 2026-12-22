---
name: lauterbach-trace32
description: Use this skill only for overview questions about Lauterbach TRACE32 as a whole, e.g. what TRACE32 offers AI agents, which lauterbach-* skills and MCP servers exist, or where to start. If the request fits a more specific lauterbach-* skill (setup, scripting, debugging, products, manuals, APIs), load that skill instead.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# Lauterbach TRACE32 Skill Index

TRACE32 is Lauterbach's brand for their debug and trace tools for embedded systems.
It consists of debug and trace hardware (see `lauterbach-products`) and the host software TRACE32 PowerView.
PowerView is fully scriptable in the PRACTICE language (`*.cmm`).

## What an Agent Can Use

- `t32mcp`: local MCP server. Runs the skills' PRACTICE scripts (by absolute path, or by skill and script name under the execution policy `strict`) in a running PowerView. Use it to act on a real target. Prefer this over single PRACTICE commands (`trace32_run_command`), see the tool order in `lauterbach-trace32-debug-basic`. Skill: `lauterbach-t32mcp`.
- `t32chat`: remote MCP server by Lauterbach. Searches the manuals, checks PRACTICE syntax, looks up products, and provides these skills. Use it for knowledge. Skill: `lauterbach-t32chat`.
- Do not answer TRACE32 questions from memory: commands are often hallucinated. Verify with the manuals and tools.

## Routing

Knowledge:
- `lauterbach-products`: which debugger, trace module, probe, adapter or license fits
- `lauterbach-trace32-docs`: where the manuals and the support knowledge base are and how to search them
- `lauterbach-trace32-powerview`: install, start, configuration, startup scripts, GUI basics
- `lauterbach-trace32-scripting`: PRACTICE language, reference card, demo scripts
- `lauterbach-trace32-remote-api`: enable and use the Remote API (needed by t32mcp, Python, C)
- `lauterbach-trace32-python`: control TRACE32 from Python with `lauterbach-trace32-rcl`
- `lauterbach-t32mcp`: install and configure the local MCP server
- `lauterbach-t32mcp-execution-policy`: why tools or scripts are restricted, and how to sandbox the agent
- `lauterbach-trace32-skills-version`: versions of the skills and t32mcp, version mismatch, updates
- `lauterbach-t32chat`: remote MCP server and the TRACE32 AI Assistant website
- `lauterbach-trace32-vscode`: Lauterbach VS Code extensions (PRACTICE, debugging, AI)

Debugging a connected target (scripts via `t32mcp`):
- `lauterbach-trace32-debug-basic`: run control, registers, memory, breakpoints, source, stack. Start here.
- `lauterbach-trace32-debug-flash`: flash programming
- `lauterbach-trace32-debug-trace`: program flow trace
- `lauterbach-trace32-debug-coverage`: code coverage
- `lauterbach-trace32-debug-profiling`: function and task runtime
- `lauterbach-trace32-debug-rtos`: OS awareness, tasks
- `lauterbach-trace32-debug-ui`: what the user sees in PowerView: open windows as text, screenshots, dialogs
- `lauterbach-trace32-debug-smp`: several cores in one PowerView instance (SMP)
- `lauterbach-trace32-debug-amp`: several PowerView instances (AMP, several targets), InterCom

Tooling:
- `lauterbach-trace32-skill-creator`: write new skills and scripts
- `lauterbach-trace32-test`: unit tests for PRACTICE scripts with lbtest

## Conventions

- Library skills are named `lauterbach-<topic>`. Debug skills are named `lauterbach-trace32-debug-<area>`.
- Script names inside debug skills follow the perspective prefixes defined in `lauterbach-trace32-debug-basic`.
- Knowledge skills are short. They point to the manual that has the details. Read it before answering in depth.
- Users extend the library with their own skills under their own prefix, created with `lauterbach-trace32-skill-creator`. Treat those skills like library skills.

## Links

- Homepage: https://www.lauterbach.com
- Support: https://support.lauterbach.com
- Supported chips: https://www.lauterbach.com/supported-platforms/chips

## Gotchas

- Target-specific details (register addresses, memory maps, flash layout) are not in the general manuals.
  Do not guess. Ask the user to provide the manuals and datasheets of their chip or look into the demo scripts for their chip.
- Prices for Lauterbach products are not public. Refer interested users to Lauterbach sales.
