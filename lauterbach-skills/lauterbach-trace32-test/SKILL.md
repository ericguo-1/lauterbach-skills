---
name: lauterbach-trace32-test
description: Use this skill when the user wants to write, run or debug automated unit tests for PRACTICE scripts or debugger workflows with Lauterbach's lbtest framework (test_*.cmm, scenarios, assertions, lbtest logs). Tests run via t32mcp; for setting up t32mcp itself use lauterbach-t32mcp.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# Unit Testing in TRACE32 with lbtest

Execute the `*.cmm` scripts of this skill with Lauterbach's MCP server `t32mcp`.

## Concept

- `lbtest.cmm` is a unit test framework for PRACTICE, shipped with this skill in `scripts/lbtest.cmm`.
- A test case is a PRACTICE script named `test_<name>.cmm`.
- A test case contains one or more scenarios: subroutines named `Scenario_<name>`.
- A test case starts with the mandatory preamble `GOSUB AutoRunAllScenarios`.
- Optional hooks, defined as subroutines in the test case:
    - `SetupTestScript`: called once before the first scenario
    - `SetupTestScenario`: called before every scenario
    - `TearDownTestScenario`: called after every scenario
    - `TearDownTestScript`: called once after the last scenario
- A scenario fails if an assertion fails, an unhandled error occurs, or it returns `FAIL`.
- A scenario may return `PASS`, `FAIL` or `NOT_EXEC` (skipped). Returning nothing counts as `PASS`.
- `PUTS "<text>"` prints indented text inside scenarios and hooks.
- To disable a test case, rename its file so it does not start with `test_`.
- To disable a scenario, rename its subroutine so it does not start with `Scenario`.

## Workflow

1. Create test cases in a test working directory, based on the templates of this skill.
2. Run them with `run_tests.cmm`.
3. On failures, rerun with `debugmode=failedassertion` and inspect the target state.
    Execution then stops at the failing line via a temporary script breakpoint.
    Continue in the PowerView GUI afterwards.

## Assertions

- `A_TRUE <condition>`: condition is true
- `A_FALSE <condition>`: condition is false
- `A_EQUALS <expected> <actual>`: arguments are equal, including their types
- `A_UNEQUAL <expected> <actual>`: arguments are unequal
- `A_NUM_EQ <expected> <actual>`: numerically equal
- `A_NUM_NE <expected> <actual>`: numerically unequal
- `A_NUM_GT <arg1> <arg2>`: arg1 greater than arg2
- `A_NUM_GE <arg1> <arg2>`: arg1 greater than or equal to arg2
- `A_NUM_LT <arg1> <arg2>`: arg1 less than arg2
- `A_NUM_LE <arg1> <arg2>`: arg1 less than or equal to arg2
- `A_STR_EQ <expected> <actual>`: strings are equal
- `A_STR_NE <expected> <actual>`: strings are unequal
- `A_STR_Z <arg>`: string is empty
- `A_STR_N <arg>`: string is not empty
- `A_FILE_EQ "<referenceFile>" "<actualFile>" ["/IgnoreSpace"]`: file contents are equal
- `A_X_PASS <command> [args]`: command executes without error
- `A_X_FAIL <command> [args]`: command raises an error

All assertions accept an optional fail message as last argument.
Numerical assertions work for decimal, hexadecimal and binary values.
Assertions are also allowed inside the Setup and TearDown hooks.

## Configuration and Selection

- `cfg.cmm` in the config directory: executed once before all test cases.
- `cfg_<name>.cmm` in the config directory: executed before `test_<name>.cmm`.
    Use it to set up the debugged system, e.g. `SYStem.Up` and `sYmbol.Loader`.
- `cfg_<name>.sel` in the config directory: selects or skips scenarios of `test_<name>.cmm`.
    One selector per line: `Scenario_<name>` runs it, `!Scenario_<name>` skips it.
    Comments start with `;` or `//`.
    If at least one scenario is selected explicitly, all others are skipped implicitly.

## Script Reference

#### `run_tests.cmm`
Run all test cases (`test_*.cmm`) in a directory with lbtest.
Not available under the `t32mcp` execution policy `strict`: it runs any test script, so its header does not declare `"strict": true` and `t32mcp` rejects it. See `lauterbach-t32mcp-execution-policy`.
Use a short timeout and read the log files instead of waiting for large test suites.
The run always writes `<workingdir>/lbtest.log` and `<workingdir>/lbtest_summary.log` and prints the summary log. Read `lbtest.log` for details.
- `workingdir` (string, optional): directory containing the test cases, e.g. `"C:/tests/demo"`. Default: current working directory
- `configdir` (string, optional): directory containing `cfg_*.cmm` and `cfg_*.sel`. Default: workingdir
- `debugmode` (string, optional): `"failedassertion"` or `"unhandlederror"`, stops the script at the failing line for debugging
- `verbose` (string, optional): `"true"` prints more log messages
- `lbtest` (string, optional): path to `lbtest.cmm`, e.g. `"C:/tools/lbtest.cmm"`. Default: the `lbtest.cmm` shipped in this skill's `scripts/` directory

Example: `{ "workingdir": "C:/tests/demo", "debugmode": "failedassertion" }`

## Templates

Templates are plain files in the `templates/` directory of this skill, not executable via `t32mcp`.
Copy them into the test working directory with a file tool, rename and adapt them:

- `templates/test_template.cmm`: rename to `test_<name>.cmm`, one example assertion per category
- `templates/cfg_template.cmm`: rename to `cfg.cmm` or `cfg_<name>.cmm`
- `templates/cfg_template.sel`: rename to `cfg_<name>.sel`

## Gotchas

- Decimal argument values require a trailing dot, e.g. `12.`. Without it: hex, or `number without hex or decimal qualifier not allowed in strict radix mode`.
- "Rejected by execution policy" for `run_tests.cmm` or `lbtest.cmm`: the user restricted the agent on purpose. Do not run the tests another way. Ask the user to run them, or to restart `t32mcp` with another policy.
- `A_EQUALS` and `A_UNEQUAL` fail with "Wrong usage" if the argument types differ, e.g. `16.` and `0x10`. Use `A_NUM_EQ` for numbers.
- lbtest writes `lbtest.log` and `lbtest_summary.log` into the working directory.
- If a `t32mcp` call times out, the run may still have finished. Read the log files in the working directory instead of retrying.
- Do not use `AREA.Select`, `AREA.CLOSE` or `AREA.RESet` in scripts run via `t32mcp`.
    `t32mcp` reads the output from the AREA `A000`. Selecting another AREA loses the output, closing it ends the pipe.
- lbtest logs to files via the `PUTS` helper. Raw system and error messages are not part of `lbtest.log`.
- With `debugmode`, execution stops at the failing line. Continue in the PowerView GUI.
- lbtest requires a recent TRACE32 version.
- The skill ships its own `lbtest.cmm` in `scripts/`. Do not use the `~~/demo/practice/unittest/` copy; its `AREA.*` calls (e.g. `AREA.RESet`) break the `t32mcp` output pipe.
- Test cases using the legacy style (`Test_*` labels with an `ENTRY` preamble) still work, but prefer the `Scenario_*` style.
