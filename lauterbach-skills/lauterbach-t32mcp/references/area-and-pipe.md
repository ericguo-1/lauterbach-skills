<!-- @Copyright: (C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see the skill's LICENSE.txt -->
# t32mcp: AREA Output and Pipe

Read this when `t32mcp` calls behave strangely: missing or partial output, pipe errors, timeouts with empty output.

## How Output Reaches the Agent

- `t32mcp` pipes the default AREA `A000` to a FIFO (Linux) or named pipe (Windows).
    - Only `A000` receives error, warning and info messages of TRACE32 commands. `AREA.Select` redirects only `PRINT` and `ENTER`.
    - The agent therefore sees the same as the user in `AREA.view A000`, including the messages.
- Per call, `t32mcp`:
    1. remembers the selected AREA and selects `A000`,
    2. discards what reached the pipe since the last call, e.g. messages of the user's work,
    3. starts the script with `DO` (`trace32_run_command`: a temporary script),
    4. waits until the script ends, pauses or stops at an error,
    5. selects `A000` again and prints an end marker (`PRINT %WARNING`),
    6. returns everything up to the marker and restores the previous AREA selection.
- `PRINT`, `ECHO` and `WinPrint.<command>` (after `PRinTer.Area`) write to the selected AREA.
- If the script stops at an error, `t32mcp` also reads the error with `ERROR.MESSAGE()`.
- On a normal exit, `t32mcp` detaches the pipe (`AREA.CLOSE A000`). After a kill, `A000` stays piped. The next `t32mcp` pipes it again.

## What Breaks It

- Another AREA gets selected during a call: by `AREA.Select` in the script, or by `AREA.Create` in the script or in PowerView (`AREA.Create` also selects the new AREA).
    - `PRINT` output after that goes to the other AREA. The result ends with a warning that names it.
    - Read the rest with `trace32_run_command`: `PRINT AREA.LINE("<area>",0.)` is the last line, `-1.` the one before.
- `AREA.CLOSE` or `AREA.RESet` in a script closes the pipe.
    - The call fails with "AREA output pipe was closed". The output is incomplete.
    - The next call pipes a new one.
- A second `t32mcp` on the same PowerView takes over the pipe. The first one pipes again on its next call. Use one `t32mcp` per PowerView.

## Troubleshooting

- Partial output with "Warning: the selected AREA changed": see above. Do not use `AREA.Select` or `AREA.Create` in scripts run by the agent.
- "AREA output pipe was closed": the script used `AREA.CLOSE` or `AREA.RESet`. Remove them from the script.
- "no memory for file pipe": PowerView produced output faster than the pipe was read. Print less, e.g. `WinPrint` a smaller range.
- "critical error accessing file pipe" in the user's own scripts: `A000` is piped, but nobody reads it, usually because `t32mcp` was killed. Fix: start `t32mcp` again, or `AREA.CLOSE A000` in PowerView.
- `PRINT` in PowerView shows nothing: another AREA is selected, e.g. an AREA without window. `AREA.List` highlights the selected one. Fix: `AREA.Select A000`.
- Timeout: the script still runs or waits. The result contains the output so far. `A000` stays selected while the script runs; the result warns if another AREA was selected before.
    - The further output goes to `A000`, but not into later results. Read it with `PRINT AREA.LINE("A000",<line>)`.
    - Check the script with the `practice` field of `trace32_get_status`.
- `[t32mcp (PID=<pid>): output-end-marker]` in the AREA window: the end marker of a call (see above). It is stripped from the results.
- Several of these at once: a restart of PowerView and `t32mcp` resets the AREA system.
