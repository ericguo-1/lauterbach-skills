---
name: lauterbach-trace32-python
description: Use this skill when Python code has to talk to TRACE32, e.g. test automation, CI pipelines, pytest fixtures, data extraction, or scripting the debugger with lauterbach-trace32-rcl (pyrcl, import lauterbach.trace32.rcl). Also for choosing between Python and PRACTICE. Not for Python that never connects to TRACE32. For enabling the API port use lauterbach-trace32-remote-api.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# Controlling TRACE32 from Python

`lauterbach-trace32-rcl` (pyrcl) is Lauterbach's native Python client for the Remote API.
Prefer it over the legacy ctypes examples in `~~/demo/api/python/legacy`.

## Install

- From PyPI: `uv add lauterbach-trace32-rcl` (or `pip install lauterbach-trace32-rcl`).
- Offline: wheel in `~~/demo/api/python/rcl/dist`.
- HTML docs of the installed version: `~~/demo/api/python/rcl/doc/html/index.html`.
- Match versions: a new major pyrcl version usually needs an up-to-date TRACE32 version. Check with `trace32_search_docs` (`source="python_api"`).

Prerequisite: PowerView runs with the Remote API enabled (see `lauterbach-trace32-remote-api`).

## Minimal Example

```python
import lauterbach.trace32.rcl as t32

dbg = t32.connect(node="localhost", port=20000, protocol="TCP", timeout=10.0)

dbg.cmd("SYStem.CPU CortexA55")        # any PRACTICE command
print(dbg.fnc("CPU()"))                # any PRACTICE function
dbg.cmm("C:/project/start.cmm")        # run a PRACTICE script

addr = dbg.address.from_string("D:0x1000")
print(dbg.memory.read_uint32(address=addr))

sym = dbg.symbol.query_by_name(name="main")
bp = dbg.breakpoint.set(address=sym.address)
```

- `t32.autoconnect()` reads `--node` and `--port` from the command line.
- Several instances: one `connect()` per port.

## When to Use What

- PRACTICE scripts via `t32mcp`: interactive agent debugging.
- `trace32_run_command` via `t32mcp`: fallback for an agent's single command that no skill script covers. No Python needed.
- Python API client: for separate scripts e.g. test automation, CI, loops over many targets, processing results in Python.
  - Mixed: Python calls `dbg.cmm()` to reuse existing PRACTICE scripts.

## Details

- `trace32_search_docs` (`source="python_api"`): full pyrcl API reference.
- `app_python.pdf`: overview, legacy approach.

## Gotchas

- Addresses are byte addresses. On word-addressed DSPs multiply by the word width.
- Access classes like `AXI:` need `SYStem.Mode Prepare`, `D:`/`P:` need an attached target. `VM:` always works.
- `dbg.cmm()` blocks by default and raises `PracticeError` on script errors or `TimeoutError` if `timeout` expires. `timeout=0` returns immediately without waiting.
