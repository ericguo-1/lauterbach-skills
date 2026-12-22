---
name: lauterbach-trace32-remote-api
description: Use this skill when an external program, tool or CI job must connect to TRACE32 PowerView, e.g. enabling, checking or securing the Remote API (RCL) port in config.t32, errors when connecting to that port, controlling TRACE32 from C, LabVIEW or other languages, or several PowerView instances. Explains why the Remote API is needed and what it can do. For Python code use lauterbach-trace32-python; for setting up t32mcp use lauterbach-t32mcp.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# TRACE32 Remote API (RCL)

The Remote API lets an external application control a running PowerView instance over a socket.
Everything external goes through it: `t32mcp`, Python (pyrcl), the C API, LabVIEW, test automation.
It talks to PowerView, not directly to the debug hardware.

## Enable It

Default: TCP port 20000. Use TCP unless an old client needs UDP.
The config `PORT=AUTO` picks a free port, the user can query it with `api.RCL.TCP.PORT()`.

In `config.t32` (blank line before and after each section):

```
RCL=NETTCP
PORT=20000
REMOTEHOSTDENY
```

UDP variant (legacy, one section per client):

```
RCL=NETASSIST
PORT=20000
PACKLEN=1024
REMOTEHOSTDENY
```

Alternatives:
- Running PowerView, no restart: `SETUP.API.RCL.Enable /PRotocol TCP /Port 20000. /RemoteHost DENY` in the PowerView command line (the dot is needed for decimal numbers).
    - An agent cannot send it without a Remote API connection. Ask the user to enter it.
- Command line: `t32m<arch> --t32-api-rcl-remotehost=DENY --t32-api-rcl=TCP:20000`.
    - Also works without `config.t32` (interactive connection mode). Restarting a running PowerView: see `lauterbach-trace32-powerview` (Quit and Restart).
- T32Start (Windows): Advanced settings > API Port > Use Port: yes.

Check from PowerView: `PRINT api.RCL.TCP.PORT()` returns 0 if TCP is not enabled.

## Security

- The Remote API has no authentication. Whoever reaches the port can run any PRACTICE command, including host commands (`OS.*`) as the PowerView user.
- Default (`REMOTEHOSTALLOW`): PowerView listens on all network interfaces.
- `REMOTEHOSTDENY`, `/RemoteHost DENY` or `--t32-api-rcl-remotehost=DENY`: PowerView listens on `127.0.0.1` only.
- Always deny remote hosts, unless the user explicitly needs a client on another host, e.g. Python on a CI server (and recommend a firewall or trusted network).
- `t32mcp` should run on the PowerView host and connect to `localhost` so it never needs remote hosts.
    - Agent on another host: run `t32mcp --http` with a token instead of allowing remote hosts. Unlike the Remote API, it has authentication. See `lauterbach-t32mcp` (Security).
- InterCom (`IC=NETASSIST`) and the GDB, TCF and Simulink servers (`SETUP.API.*.Enable`) accept the same option.

## What It Can Do

- Execute any PRACTICE command and read the message line (`T32_Cmd`, `T32_GetMessageString`).
- Evaluate functions (`EVAL`, `T32_EvalGet`, `T32_EvalGetString`).
- Run control: `T32_Go`, `T32_Break`, `T32_Step`, `T32_GetState`.
- Memory and registers: `T32_ReadMemoryObj`, `T32_WriteMemoryObj`, register access by name.
- Breakpoints, symbols, window content (`T32_GetWindowContent`).
- Start PRACTICE scripts and poll them (`T32_GetPracticeState`).
- JTAG access for special cases.

Sources and examples: `~~/demo/api/capi` (C sources, prebuilt libraries, tests), `~~/demo/api/python`, `~~/demo/api/csharp`, `~~/demo/api/dotnet`, `~~/demo/api/tcl`.

## Several Instances

- Each PowerView instance needs its own port, e.g. 20000, 20001...
- One TCP port per instance, it accepts several clients (`api.RCL.TCP.NrUsedCons()`). `SETUP.API.RCL.Enable` on an instance that already has a port does not open a second one (no error, the old port stays).
- Several ports per instance only with UDP: one `RCL=NETASSIST` section per client. `api.RCL.PORT(<index>)` returns the port of client `<index>`.
- For AMP, if you start the other instances from the first one with `TargetSystem.NewInstance` (often recommended), then you need to be careful to avoid port conflicts, e.g. by explicitly setting it: `TargetSystem.NewInstance yourNewInstanceName /API.PORT 20001.`.
    - TODO(pfoth): the manual calls `/API.PORT` a UDP port. Check whether `t32mcp` (TCP) can connect to it. See `lauterbach-trace32-debug-amp`.
- `t32mcp` takes one `--port` argument for each open instance to be controlled.

## Details

- `api_remote_c.pdf`: full C API. Search with `trace32_search_docs` (`source="c_api"`).
- `installation.pdf`: `config.t32` sections, command line, firewall ports.
- `app_python.pdf`: Python overview.

## Gotchas

- `config.t32` sections must be separated by blank lines. Otherwise PowerView ignores or misreads them.
- PowerView must be restarted after editing `config.t32` (see `lauterbach-trace32-powerview`).
- `--t32-api-rcl-remotehost=DENY` must come before `--t32-api-rcl=`. After it, it is ignored silently and PowerView listens on all interfaces.
- With `REMOTEHOSTDENY`, clients must connect to `localhost` or `127.0.0.1`. The host's own network address is refused too.
- Check what PowerView listens on: Linux `ss -ltn | grep :<port>` (`127.0.0.1` or `*`), Windows `netstat -an | findstr :<port>`.
- In demo mode (no license) the Remote API is restricted or completely disabled.
- TODO(pfoth): verify this one...: Memory addresses in the API are byte addresses, also on word-addressed DSPs.
