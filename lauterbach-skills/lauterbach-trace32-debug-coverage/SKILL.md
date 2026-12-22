---
name: lauterbach-trace32-debug-coverage
description: Use this skill when the user wants code coverage measured on the real target with TRACE32, e.g. statement, branch, decision or MC/DC coverage, coverage reports for certification (ISO 26262, DO-178C), or merging coverage results. Builds on lauterbach-trace32-debug-trace.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# Code Coverage with TRACE32

Scripts: none yet. Generate them on demand with `lauterbach-trace32-skill-creator`, in a user skill, following its template.
Call conventions and tool order: see `lauterbach-trace32-debug-basic`. Write the steps below as a script. Do not chain `trace32_run_command` calls.

## Approach

Coverage is computed from trace (see `lauterbach-trace32-debug-trace`).
1. Configure trace and `COVerage.METHOD` (e.g. `INCremental`). For MC/DC, prepare the ELF with `.eca` files (`sYmbol.ECA.*`).
2. Run the tests, halt, then `COVerage.ADD` to add the trace contents to the coverage database.
3. Repeat for more test runs.
4. Report:
    - `COVerage.ListFunc`, `COVerage.ListModule`: summaries.
    - `COVerage.EXPORT.JSONE <file>`: export for `t32covtool` (merge, HTML report).
5. `COVerage.Delete` resets the database.

Examples: `~~/demo/coverage/` (single file report, merge demo, MC/DC).

## Details

- `app_code_coverage.pdf`: complete workflow, metrics, `t32covtool`.
- `general_ref_c.pdf`: `COVerage` command group.

## Gotchas

- Coverage needs a complete program flow trace. Trace overflows produce gaps; use streaming or shorter runs.
- Qualified use in safety projects needs the Tool Qualification Support-Kit. Refer to `lauterbach-products`.
