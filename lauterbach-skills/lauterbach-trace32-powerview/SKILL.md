---
name: lauterbach-trace32-powerview
description: Use this skill when the user wants to install, find, start or configure TRACE32 PowerView, e.g. config.t32, T32Start, command line options, startup scripts, which t32m<arch> executable to use, connecting to a debugger or to the Instruction Set Simulator (no hardware needed), start-up errors, or first steps like SYStem.CPU, SYStem.Up and loading an ELF. For the Remote API port use lauterbach-trace32-remote-api. To look at the windows the user has open, use lauterbach-trace32-debug-ui.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# TRACE32 PowerView

PowerView is the TRACE32 host software. There is one executable per target architecture: `t32m<arch>`, e.g. `t32marm`, `t32mriscv`, `t32mtc` (TriCore), `t32mppc`.
It runs on Windows, Linux and macOS. It works with Lauterbach hardware, the built-in Instruction Set Simulator, or virtual targets.

## Install

- Installer from the Lauterbach download area or DVD. Details: `installation.pdf`.
- Linux: `setup_linux.sh [<installdir>]`, then set `T32SYS`, `T32TMP`, `T32ID` and add `bin/pc_linux64` to `PATH`.
- Default system directory: `C:\T32` (Windows), `~/t32` (Linux). Referred to as `~~` in scripts.

## Find the Installation

- PowerView is running: `PRINT OS.PresentSystemDirectory()` and `PRINT OS.PresentExecutableFile()` via `t32mcp`.
- Otherwise: `T32SYS`, the default system directories, then ask the user.
- Once found, store the system directory and the `t32m<arch>` path persistently. Next session, use it and search only if it no longer exists.
- Where: the agent's memory, or else the user-level instruction file (e.g. `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`). Tell the user.
- Not in the project's `AGENTS.md` or `CLAUDE.md` unless the user agrees: they are shared, and the path is per machine.

## Start

```
t32m<arch> [-c <config_file>] [-s <startup_script> [args]] [--t32-api-rcl-remotehost=DENY --t32-api-rcl=TCP:20000] [--t32-screen=off]
```

- `-c`: config file. Default: `T32CONFIG` env var, then `./config.t32`, then `~~/config.t32`.
- `-s`: startup script, runs after `autostart.cmm`.
- `--t32-screen=off`: no GUI, for automation.
- `--t32-safestart`: skip all startup scripts, for troubleshooting.
- Since 09/2024 PowerView starts in interactive connection mode if no config file exists. The user picks debugger or simulator in a wizard.
- Windows alternative: T32Start (`app_t32start.pdf`) generates config files.

## Quit and Restart

Ask the user first: the debug session is lost (target connection, loaded program, breakpoints, windows).
- Only to enable the Remote API, do not restart: ask the user to enter `SETUP.API.RCL.Enable /PRotocol TCP /Port <port>. /RemoteHost DENY` in PowerView (the dot is needed for decimal numbers, see `lauterbach-trace32-remote-api`).
- Quit: `QUIT` via `t32mcp` `trace32_run_command` with `collect_output` `false`. Without Remote API, ask the user to close PowerView. End the process (`kill -TERM <pid>`) only if the agent started it.
- Restart with the same setup. Linux: `/proc/<pid>/cmdline`, `/proc/<pid>/cwd` and `/proc/<pid>/environ` of the running instance. Windows: `Get-CimInstance Win32_Process -Filter "Name like 't32m%'"` (`CommandLine`).
- Remote API: if the port is not in the command line or `config.t32`, add `--t32-api-rcl-remotehost=DENY --t32-api-rcl=TCP:<port>` (the port `t32mcp` uses, see `trace32_get_status`), in this order. Alternatively write an own config file with an `RCL=NETTCP` section and `REMOTEHOSTDENY`, and pass it with `-c`.
- Start detached from the agent's shell, otherwise PowerView ends with it. Linux: `setsid nohup ./t32m<arch> <args> >/dev/null 2>&1 </dev/null &`. Windows: `Start-Process`.
- Wait until the port listens (Linux: `ss -ltn | grep :<port>`), usually about 1 s. `t32mcp` reconnects by itself.
- Without a config file (interactive connection mode), PowerView reconnects to the last interface, e.g. the simulator, or shows the wizard. The target is `system down`: rerun the setup script.

## config.t32

Sections start with a header line and end with a blank line.
- `OS=` with `ID=`, `SYS=`, `TMP=`, `HELP=`: paths.
- `PBI=` then `USB` or `NET` + `NODE=<name>`: connection to a PowerDebug module. `PBI=SIM` as header: Instruction Set Simulator. No `PBI` section: interactive connection mode (recommended for new installations).
- `RCL=NETTCP` + `PORT=` + `REMOTEHOSTDENY`: Remote API, localhost only (see `lauterbach-trace32-remote-api`).
- `LICENSE=` + `RLM_LICENSE=port@server`: floating license for simulators and virtual targets.
- `SCREEN=` + `TITLE=`: GUI settings.
- `${1}` and `${ENV_VAR}` insert command line arguments and environment variables.

## Startup Scripts

`autostart.cmm` in the system directory runs on every start and calls:
- `system-settings.cmm` (system directory)
- `user-settings.cmm` (`%APPDATA%\TRACE32` or `~/.trace32`)
- `work-settings.cmm` (working directory)

Then the `-s` script runs. `--t32-logautostart` logs which scripts ran.

## First Session

A minimal startup sequence is:
```
SYStem.CPU <cpu>          ; exact name from the chip list or the demo script
SYStem.Up                 ; connect and reset
Data.LOAD.Elf app.elf     ; load code and symbols
Go main                   ; run until the main function entry
List.auto                 ; source view
```

Start from the board's demo script in `~~/demo/<arch>/hardware/` (see `lauterbach-trace32-scripting`).
Peripheral registers: `PER.view`. They come from CPU-specific PER files in the system directory.

## Details

- `installation.pdf`: install, config file, command line, firewall.
- `ide_user.pdf`, `ide_ref.pdf`: GUI and PowerView commands.
- `debugger_<arch>.pdf`: architecture-specific setup (`SYStem.CPU`, options, pitfalls). Menu: Help > Processor Architecture Manual.
- `debugger_tutorial.pdf`: first steps.

## Gotchas

- Wrong executable for the architecture: the CPU is not found. Match `t32m<arch>` to the core.
- Changes to `config.t32` need a restart of PowerView.
- Target power and reset sequence matter. Follow `debugger_<arch>.pdf`. Ask the user for complete power-cycling.
- Do not guess `SYStem.CPU` names or board settings. Take them from the demo script or `SYStem.CPU` dialog.
