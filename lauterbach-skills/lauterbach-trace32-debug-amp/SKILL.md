---
name: lauterbach-trace32-debug-amp
description: Use this skill when more than one TRACE32 PowerView instance is involved, e.g. AMP debugging (one instance per core or core cluster), several targets debugged at the same time, starting a further instance, connecting t32mcp to it, or controlling one instance from another via InterCom. For several cores in one instance (SMP, CORE.select) use lauterbach-trace32-debug-smp. For the basic debug scripts use lauterbach-trace32-debug-basic.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# Several PowerView Instances (AMP)

One PowerView instance controls one core or one SMP cluster. AMP systems and several targets need one instance each.
An agent can control the instances in two ways:
- Recommended: one `t32mcp` connection per instance. Every call returns its own output and errors.
- InterCom: one connection, the other instances are controlled from it. Use it if the user's setup is built on InterCom.

## Connect t32mcp to Each Instance

- Every instance needs its own Remote API TCP port, e.g. 20000, 20001.
- `trace32_manage_instances` (`t32mcp`): `inspect`, `add` or `remove` an instance by `port`.
    - Not under the execution policy `strict`. There, the user passes one `--port` per instance when `t32mcp` starts.
- `trace32_get_status` lists every instance by `port`, with its cores.
- Pass `port` (and `core`) to the other tools. Without `port`, the first reachable instance is used.
- `remove` detaches the AREA output pipe. PowerView keeps running.

## Start a Further Instance

- Manually, also for simulators: start `t32m<arch> --t32-api-rcl-remotehost=DENY --t32-api-rcl=TCP:<port>` (see `lauterbach-trace32-powerview`, Quit and Restart).
- From a running (simulator) instance, with its own config file:
    1. `PRINT OS.PresentConfigurationFile()` and `PRINT OS.PresentExecutableFile()`.
    2. Write a copy of the config with `OPEN #1 <file> /Create`, `WRITE #1 "<line>"`, `CLOSE #1`: another `PORT=` under `RCL=NETTCP`, a block `IC=NETASSIST` + `NAME=` + `PORT=` + `REMOTEHOSTDENY`, and the license lines.
    3. Linux/macOS: `OS.Command "<executable>" -c <config> >/dev/null 2>&1 &`. The `&` keeps it from blocking.
        - TODO(pfoth): untested on Windows (`OS.Command` does not block there, the first argument must be `CMD.EXE`).
    4. `PRINT InterCom.PING(localhost:<ic_port>)` until TRUE, then `add` the Remote API port.
- From a running instance on hardware: `TargetSystem.NewInstance <intercom_name> [/ARCHitecture <arch>] [/ONCE]`. It connects to the same debugger or MCI server.
    - TODO(pfoth): untested. The manual says `/API.PORT <port>` passes a UDP Remote API port. Check whether the new instance gets a TCP port, otherwise enable it via InterCom (below).
- Enable the Remote API of an instance that has none: `InterCom.execute <instance> SETUP.API.RCL.Enable /PRotocol TCP /Port <port>. /RemoteHost DENY` from an instance with InterCom (the dot is needed for decimal numbers), then `add` the port.
- Quit an instance: `remove` its port, then `InterCom.executeNoWait <instance> QUIT`. `InterCom.PING` returns FALSE afterwards.

## InterCom

UDP messaging between instances. `<instance>` is an InterCom name, `[<host>:]<port>`, `ALL` or `OTHERS`.
- Enable it: `IC=NETASSIST` + `PORT=` + `NAME=` + `REMOTEHOSTDENY` in `config.t32`, or at runtime `InterCom.PORT <port>.` or `InterCom.ENable <name>` (picks a free port).
- `PRINT InterCom.PING(<instance>)`: reachable?
- `InterCom.execute <instance> <command>`: run a command and wait. `InterCom.executeNoWait`: do not wait.
- `InterCom.Evaluate <instance> <function>` then `PRINT EVAL.STRing()` (or `EVAL()`): read a value from the other instance. Works via `trace32_run_command`, e.g. `Register(PC)`, `STATE.RUN()`.
- `InterCom.GetPracticeState(<instance>)`: `none`, `running`, `stopped`, `dialog`, `err_*`.
- `InterCom.WAIT <instance>`: wait until the instance responds or its script is idle. Not from the command line, only in scripts.
    - TODO(pfoth): untested via `trace32_run_command`. `trace32_run_command` runs its lines as a temporary script, `WAIT 500.ms` works there.
- `TargetSystem.state`: overview of the instances started with `TargetSystem.NewInstance`, with InterCom names and ports. Instances started otherwise are not listed.
- Details: `ide_ref.pdf` (InterCom, TargetSystem), `ide_func.pdf` (InterCom functions).

## Gotchas

- Output of `InterCom.execute` (e.g. `PRINT`) goes to the AREA of the other instance, not to the agent. Read values with `InterCom.Evaluate`.
- `TargetSystem.NewInstance` fails on the Instruction Set Simulator (`PBI=SIM`): "unknown command" or "Operation mode doesn't support multiple instances". Start simulator instances manually or with `OS.Command` (above).
- Address a separately started instance by `localhost:<ic_port>`. `InterCom.PING(<name>)` returned FALSE for its `NAME=` while the port worked.
    - TODO(pfoth): find out when InterCom resolves names.
- A new instance without the license lines of the original config runs in demo mode: "session limited to 50 PRACTICE commands from script". After the limit PowerView stops responding (t32mcp: TRACE32 error 60).
- InterCom runs commands on other instances without authentication, like the Remote API. Keep `REMOTEHOSTDENY` unless the instances run on different hosts.
- Ports must be unique per host: Remote API TCP ports and InterCom UDP ports separately.
- `SETUP.API.RCL.Enable` does not open a second TCP port on an instance that already has one.
- The instances can debug unrelated targets. Check `cpu` per `port` in `trace32_get_status` before acting.
- A new instance without `SYStem.CPU` reports `cpu` `NONE` and `system down`. Set it up with `trace32_run_command` and its `port`.
