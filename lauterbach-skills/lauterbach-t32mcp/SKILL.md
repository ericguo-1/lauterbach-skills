---
name: lauterbach-t32mcp
description: Use this skill when the user wants to install, configure or troubleshoot t32mcp, Lauterbach's local MCP server that runs next to TRACE32 PowerView and lets an AI agent run PRACTICE scripts and commands. Not for AI Assistant (lauterbach-t32chat), not for API (lauterbach-trace32-remote-api), not for debugging (lauterbach-trace32-debug-basic), not for UI interaction (lauterbach-trace32-debug-ui), not for lbtest (lauterbach-trace32-test), not for restrictions (lauterbach-t32mcp-execution-policy).
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# t32mcp: Local MCP Server for TRACE32

`t32mcp` connects an AI agent to TRACE32 PowerView.
It executes PRACTICE scripts, usually those shipped with skills, and single PRACTICE commands.
The skills document what each script does. The server only runs them.

## How It Works

- Agent -> `t32mcp` (MCP, stdio or http) -> PowerView (Remote API) -> debugger -> target.
- `t32mcp` must run on the same host as PowerView. It uses the Remote API plus a local pipe for results.
    - It connects to `localhost`. So PowerView should deny remote hosts (`REMOTEHOSTDENY`, see `lauterbach-trace32-remote-api`).
- If the AI Agent runs on the same host as `t32mcp` + PowerView, choose stdio (default). Otherwise use http (`--http <port>`), see Security.
- Policies `unrestricted` and `scripts`: the agent passes the absolute script path. It knows it from the skill directory it loaded the `SKILL.md` from.
  Note that the MCP server resolves the path on its own host system. If the AI agent runs elsewhere, it must be aware of and use the remote system file paths.
- Policy `strict`: the agent passes the skill and script name. `t32mcp` looks them up in its `--skills` directories, so the paths of the agent's host do not matter.

Tools:
- `trace32_get_status`: `instances`, one entry per PowerView instance: `port`, `state` (`connected`, `not reachable` with `error`), and for connected ones:
    - `practice`: script `state` (`idle`, `running`, `paused`, `error`), call `stack` (file, line, text) and open `windows`.
    - `cores`: TRACE32 core number `core`, `selected`, `cpu`, `state`, `running` and registers of halted cores.
- `trace32_run_script`: the script, `script_args` (all values strings), optional `port` and `core`, `timeout` (seconds, default 5), `if_busy`, `device_prompt`.
    - The script: `script_path` (absolute, or starting with `~~`). Under `strict` instead `skill_name` (directory name of the skill) and `script_name` (e.g. `get_state` or `get_state.cmm`).
    - The output is what reaches the AREA `A000`: what the script prints, and the error, warning and info messages of its commands.
    - A script outside a skill directory (`<skill>/scripts/*.cmm` next to `SKILL.md`, below a `--skills` directory if given) runs, but the result starts with a one-line warning.
    - The script header is checked (see `lauterbach-trace32-skill-creator`). `script_args` that do not match the declared `arguments` reject the call under every policy. Other header problems, e.g. the `interface` version, reject it under `strict` and are a warning otherwise.
- `trace32_run_command`: `command` (one or more PRACTICE lines), optional `port` and `core`, `timeout`, `collect_output`, `if_busy`, `device_prompt`.
    - Fallback: For single commands that no skill script covers, e.g. `PRINT Register(PC)`. Simpler than writing Remote API code.
    - The agent should look the command up first (`t32chat`). Tool order: `lauterbach-trace32-debug-basic`.
    - Returns only `PRINT` and `WinPrint.<command>` output.
- `trace32_manage_instances`: `action` `inspect`, `add` or `remove`, `port`. Changes the PowerView instances at runtime; `--port` sets the initial ones. Returns `port` and `state` per instance. Not under `strict`. Details: `lauterbach-trace32-debug-amp`.
- `trace32_run_script` and `trace32_run_command` return script errors: message, failing command and the output so far. The script is terminated.
- A script that pauses at `STOP` (e.g. in a dialog) or times out keeps running. The result shows its call stack.
- While a script is active, a new call fails with its call stack. `if_busy`:
    - `terminate`: end it first.
    - `nest`: run on top of a paused script, e.g. to operate its dialog (see `lauterbach-trace32-debug-ui`).

## Install

1. Get the executable:
    - Prebuilt: https://gitlab.com/lauterbach/t32mcp/-/releases (`t32mcp-linux-x86_64`, `t32mcp-linux-aarch64`, `t32mcp-windows-x86_64.exe`, `t32mcp-macos-aarch64`, `t32mcp-macos-x86_64`). On Linux and macOS: `chmod +x`. The macOS executables are unsigned.
    - Or clone and build from source: `cargo build --manifest-path t32mcp-rs/Cargo.toml --release`.
2. Enable the Remote API in PowerView, localhost only (`REMOTEHOSTDENY`, see `lauterbach-trace32-remote-api`). Default: TCP port 20000.
3. Register the server in the agent.

Arguments:
- `--execution-policy unrestricted|scripts|strict` (required): what the agent may execute. `scripts` hides `trace32_run_command`. `strict` also hides `trace32_manage_instances` and runs only skill scripts that declare `"strict": true` in their header. Details and sandboxing: `lauterbach-t32mcp-execution-policy`.
- `--skills <dir>`: root directory of agent skills (repeatable). Required by `strict`.
- `--port <n>`: Remote API port, default 20000. Repeat for several PowerView instances (AMP). `strict` requires it explicitly.
- `--http <n>`: serve MCP over http on port `<n>` instead of stdio.
- `--bind <address>`: with `--http`, the address to listen on, default `127.0.0.1`. Another address requires `--token` and `--allow-origin`.
- `--token <token>`: with `--http`, clients must send `Authorization: Bearer <token>` (otherwise `401`). Default: environment variable `T32MCP_TOKEN`.
- `--allow-origin <origin>`: with `--http`, accept browser requests from `<origin>` (repeatable), e.g. `http://localhost:6274` for the MCP Inspector. Otherwise requests with an `Origin` header get `403`.

## Agent Configuration

- Any client: stdio server, command = executable, arguments at least `--execution-policy <policy>`. Ask the user which policy (`lauterbach-t32mcp-execution-policy`).
- The skills come from `t32chat` (see `lauterbach-t32chat`). Their scripts must be local files on the PowerView host: download the skills into a skills directory first.
- Examples for Claude Code, OpenCode and Mistral Vibe: `references/agent-config.md`.

## Security

- Whoever reaches `t32mcp` or the Remote API port controls PowerView: the target and host commands (`OS.*`).
- stdio: nothing is exposed. Prefer it.
- http: listens on `127.0.0.1` only, unless `--bind` says otherwise. Always set a token, via `T32MCP_TOKEN` (an argument is visible in the process list). Without it, every local process and user can use the server.
- Agent on another host: forward the port, e.g. `ssh -L <n>:127.0.0.1:<n> <powerview-host>`. Do not expose the port with a proxy without TLS and the token.
- PowerView: `REMOTEHOSTDENY`. Enabling remote hosts gives the whole network the access that `--token` and `--execution-policy` protect.
- What the agent may execute: `lauterbach-t32mcp-execution-policy`.

## Troubleshooting

- The server does not start: "--execution-policy must be set", or `strict` without `--skills` or `--port`. Fix the arguments in the agent's MCP configuration.
- "File not found": the path does not exist on the PowerView host. `t32mcp` and PowerView must run on the same host and see the same paths.
- "Skill '<name>' not found in the --skills directories" (`strict`): the skill is not installed below a `--skills` directory of the server, or `skill_name` is not its directory name.
- Empty output: the script opens windows instead of printing. Use `WinPrint.<command>`, or adapt the script with `lauterbach-trace32-skill-creator`.
- Connection refused: PowerView not running, Remote API not enabled, or wrong `--port`. The server reconnects automatically, so retry after starting PowerView.
    - PowerView runs without Remote API: ask the user to enter `SETUP.API.RCL.Enable /PRotocol TCP /Port <port>. /RemoteHost DENY` in PowerView (the dot is needed for decimal numbers). No restart needed.
- Missing or partial output, pipe errors: see `references/area-and-pipe.md`.
- Timeout: the script waits (`WAIT`) or takes long, e.g. flash programming or trace analysis. It keeps running. Check it with `trace32_get_status`, raise `timeout` next time.
- Timeout with the script waiting in a modal dialog (`DIALOG.OK`, `DIALOG.YESNO`, `DIALOG.File`, see the call stack): ask the user to answer it. Workaround with the user's consent: `lauterbach-trace32-debug-ui` (Dialogs). `if_busy` `terminate` ends the script, but the dialog window stays open.
- "Version mismatch": the skills and `t32mcp` do not fit together. See `lauterbach-trace32-skills-version`.
- http `401`: missing or wrong token in the client's `Authorization` header. `403`: the request came from a browser, see `--allow-origin`.
- "PowerView does not respond": PowerView is busy or hangs. On Linux, also a modal dialog blocks the Remote API. Ask the user to check PowerView and to close open dialogs.

## Gotchas

- Only one script runs at a time per PowerView instance.
- One `t32mcp` per PowerView instance. Several agents or `t32mcp` servers on the same instance are not supported: they share `A000` and its pipe (the last one pipes it, the others lose their output) and the PRACTICE stack.
- Do not terminate a script you did not start without asking the user. It may be the user's own script.
- Old arguments are refused and the server does not start: `--skill-root` (now `--skills`), `--disable-run-command` (now `--execution-policy scripts`), the policy names `all` (now `unrestricted`) and `skill-scripts` (now `strict`).
- `port` selects the instance, `core` the core within it. Without `port`: the first reachable instance. Without `core`: its selected core.
- `device_prompt` (default `B::`): selected before every script and command. It stays selected in PowerView after the call. Leave it unset: other prompts are for non-standard devices only (extremely rare).
- The agent's output also appears in the user's default AREA window (`A000`), together with a warning `[t32mcp (PID=<pid>): output-end-marker]` per call.
- If another AREA gets selected during a call (`AREA.Select`, or `AREA.Create` in the script or by the user), the rest of the output is missing. The result warns about it. Details: `references/area-and-pipe.md`.
- `t32mcp` does not have prebuilt tools to reset or power-cycle the target, as this depends heavily on the specific target. Ask the user for support when in doubt.
