---
name: lauterbach-trace32-debug-ui
description: Use this skill when the user asks you to look at TRACE32 PowerView, e.g. read what an open window shows (a trace list, a watch window), list the open windows, take a screenshot of a window or chart, or fill in and confirm a PowerView dialog. Not for registers, memory, source or breakpoints (lauterbach-trace32-debug-basic has dedicated scripts), not for writing new scripts (lauterbach-trace32-skill-creator).
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# PowerView Windows and Dialogs

The scripts of this skill read the PowerView GUI via `t32mcp`.
Call `trace32_run_script` with `script_path=<this skill's directory>/scripts/<name>.cmm`.
Under the execution policy `strict`: `skill_name=lauterbach-trace32-debug-ui` and `script_name=<name>` instead.
Setup of `t32mcp`: see skill `lauterbach-t32mcp`.

## Workflow

1. The user mentions a window ("the trace list", "the window on the right"): call `ui_list_windows.cmm` to find its name.
2. Read it as text with `ui_get_window.cmm`.
3. Need content that is not open: `trace32_run_command` with `WinPrint.<command>`, e.g. `WinPrint.Trace.List (-100.)--0.`. It prints without opening a window.
4. Text is not enough (charts, colors, layout): `ui_get_screenshot.cmm`, then open the PNG with your own file tool.

## Script Reference

#### `ui_list_windows.cmm`
List the current page, the current (top) window, and under `pages:` every page with its windows and their `command:`. No function returns the name of the top window: the script matches it by its command. If several windows on the current page have that command, `current_window` starts with `(could not identify uniquely)` and lists all of them.

#### `ui_get_window.cmm`
Print the content of the open window `window` as text.
- `window` (string, required): window name from `ui_list_windows.cmm`, e.g. `"W003"`. Case-sensitive. Do not print AREA windows: printing them would write the log back into the output AREA.
- `all` (string, optional): `"true"` prints the whole content, not only the visible part. Default `"false"`.

Example: `{ "window": "W003", "all": "true" }`

#### `ui_get_screenshot.cmm`
Save a PNG screenshot and print its absolute path.
- `window` (string, optional): window name. Default: the whole PowerView GUI.
- `file` (string, optional): target file on the PowerView host. Default `"~~~/t32mcp_screenshot.png"` (TRACE32 temp directory).

Example: `{ "window": "W003" }`

## Other Output Formats

- The scripts return plain text from the AREA window.
- For CSV or XHTML, write to a file instead: `PRinTer.FILE ~~~/out.csv CSV`, then `WinPrint.<command>`. Read the file with your own file tool.

## Dialogs

A script that waits in a dialog (e.g. `DIALOG.view` plus `STOP`) keeps waiting.
The `t32mcp` result says so and shows the call stack and the open windows and named dialogs.
- Operate the dialog with `trace32_run_command` and `if_busy` `nest`. `DIALOG.SELect <name>` first:
    - `PRINT DIALOG.STRing(<label>)` reads an element.
    - `DIALOG.Set <label> <value>` sets it.
    - `DIALOG.EXecute <label>` presses a button.
- The labels are in the script source, e.g. `ED1: EDIT ...`.
- `CONTinue` (with `nest`) resumes the script. `if_busy` `terminate` ends it and closes its dialogs.
- Only named dialogs are reachable: `NAME "<name>"` in the dialog definition, or `WinPOS ,,,,,, <name>` before it. Unnamed dialogs must be adapted (see `lauterbach-trace32-skill-creator`).
- Modal dialogs (`DIALOG.OK`, `DIALOG.YESNO`, `DIALOG.File`) are not suited for scripts run by an agent. Adapt such scripts (see `lauterbach-trace32-skill-creator`).
    - If a script waits in one, ask the user to answer it.
    - Workaround: operate it via the host OS, see `references/windows.md` and `references/linux.md`.

## Gotchas

- Window and page names are case-sensitive. Default names are `W000`, `W001`, ... and `P000`, `P001`, ...
- A button that continues the waiting script returns that script's further output in the same `trace32_run_command` call.
- Modal dialogs (`DIALOG.OK`, `DIALOG.YESNO`, `DIALOG.File`) have no name, so `DIALOG.*` commands cannot operate them. The script waits in them until the user answers. On Windows, the Remote API stays responsive: `t32mcp` calls time out and report the waiting script. On Linux, it is blocked: every `t32mcp` call fails with "PowerView does not respond". `if_busy` `terminate` ends the script, but the dialog window stays open (Windows). Ask the user to close it (see Dialogs).
- `ui_get_window.cmm` and `ui_get_screenshot.cmm` bring the window to the top. The previous page is selected again afterwards.
- Do not use `ui_get_window.cmm` with AREA windows (`command:` `B::area`): their `WinPRT` would print the log into the piped AREA, so the following calls would return stale output. Read the log with `PRINT AREA.LINE("A000",<line>)` (0 = last line, -1 = the one before) instead.
- Without `all`, only the visible lines are printed. With `all`, large windows get truncated by the agent harness. Prefer `WinPrint.<command>` with a range.
- `all` prints from the top visible line to the end. Infinite windows (`List.*`, `Data.dump`) have no end, so `all` prints only the visible lines. Use `WinPrint.<command>` with an address range instead.
- `PRinTer.Area` stays active after the scripts. Printing from the GUI then goes to the AREA window, not to a printer.
- Screenshots need the PowerView GUI. Without GUI, `ui_get_screenshot.cmm` fails with an error (`SCREEN=OFF` in the config file). With `--t32-screen=off` it cannot detect this: the call times out without output. Do not retry, use `ui_get_window.cmm` instead. The next script call works normally.
- The screenshot path is a path on the PowerView host. If the agent runs elsewhere (e.g. WSL with PowerView on Windows), translate it, e.g. `C:\Users\...` to `/mnt/c/Users/...`.
- `SCreenShot` works only on Windows, macOS and Linux with the Qt GUI.
