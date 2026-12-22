---
name: lauterbach-t32mcp-execution-policy
description: Use this skill when t32mcp limits what the agent may execute, e.g. trace32_run_command is missing or a script is "Rejected by execution policy", or when the user wants to restrict or sandbox an agent so that it only runs approved TRACE32 scripts (--execution-policy, --skills). Not for installing t32mcp (lauterbach-t32mcp), not for writing scripts (lauterbach-trace32-skill-creator).
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# t32mcp Execution Policy

The user decides what an agent may execute in TRACE32. `t32mcp` enforces it.
A limited tool set is intended by the user. It is not an error to fix.

## Policies

`--execution-policy <policy>`, required when `t32mcp` starts:
- `unrestricted`: all tools, `trace32_run_command` and any script (`script_path`). A script outside a skill gets a one-line warning.
- `scripts`: no `trace32_run_command`. Any script.
- `strict`: no `trace32_run_command`, no `trace32_manage_instances`. `trace32_run_script` takes `skill_name` and `script_name` instead of `script_path`. It runs only `<skill>/scripts/<script_name>.cmm` next to `<skill>/SKILL.md` inside the `--skills` directories (the first directory that has it wins). Rejected:
    - scripts whose header does not declare `"strict": true`, e.g. `run_tests.cmm` and `lbtest.cmm` of `lauterbach-trace32-test` (they run any test script),
    - any other header problem, e.g. a missing or wrong `"interface"` (`lauterbach-trace32-skills-version`).
- `strict` requires `--skills <dir>` and `--port <n>`.
- `--skills <dir>` (repeatable): the skill directories. Under `unrestricted` and `scripts`, a script outside them gets the warning.
- Several policies given: the most restrictive wins.
- The server instructions and the `trace32_run_script` description name the active policy.
- `t32mcp` checks `script_args` against the declared `arguments` under every policy (`lauterbach-trace32-skill-creator`): missing required, unknown, or not matching the `type`, `pattern` or `enum`. A problem rejects the call. The error names the argument and the pattern.

## Working Under a Policy

- `scripts`: write a script for a task that no skill script covers (`lauterbach-trace32-skill-creator`).
- `strict`:
    - Use the scripts of the loaded skills. Check the script references of all matching `lauterbach-trace32-debug-*` skills first.
    - No script fits: tell the user what is missing and which script would solve it. Then stop.
    - Do not work around the policy, even if other skills describe the way: no new or changed scripts or skills, no Python, Remote API code, `t32rem`, shell or GUI automation.
    - The user can add a reviewed script to an allowed skill, or restart `t32mcp` with another policy.
    - Skills missing: do not download them yourself. Ask the user to run the install script (`lauterbach-t32chat`).
- Both: a script paused in a dialog cannot be operated (no `trace32_run_command`). Ask the user to answer it in PowerView.

## Sandboxing an Agent

The policy only limits `t32mcp`. For a real sandbox, the user also takes away from the agent:
- Other Remote API clients: shell and code execution tools (Python, `t32rem`, own Remote API code). The Remote API port accepts every local process.
- Write access to the `--skills` directories. Otherwise the agent can change a skill script, or create a new skill there.
- Loose schemas in the allowed skills. PRACTICE expands arguments as text into command lines. `Break.Set &address` with `A:main /CMD "DO x.cmm"` sets a breakpoint that runs a script. Every argument needs a tight pattern (`lauterbach-trace32-skill-creator`).
- Scripts that run code from their arguments do not declare `"strict": true` in their header, so `strict` rejects them. Still point `--skills` to a directory that holds only the approved skills.

Allowed skill scripts keep their full power. PRACTICE can change the target and run host commands (`OS.*`). Review the scripts you allow.

Example (Claude Code, only the library skills):

```
claude mcp add-json t32mcp '{"type":"stdio","command":"/opt/t32mcp/t32mcp","args":["--execution-policy","strict","--skills","/home/me/.claude/skills","--port","20000"]}'
```

## Gotchas

- The agent cannot change the policy. Only the user can, by restarting `t32mcp` with other arguments.
- A rejected script stays rejected. Do not retry it from another path (copy, symlink, `..`).
- An argument that does not match its pattern: fix the value, e.g. a symbol instead of an expression. Do not try variants to get past the pattern.
- `strict`: pass the skill's directory name as `skill_name`, not a path. `skill_name` and `script_name` allow only letters, digits, `-` and `_`.
- `strict`: the scripts come from the `--skills` directories of the PowerView host. Skills that the agent loaded from elsewhere are not used, even with the same name.
- `unrestricted` and `scripts`: the check for the warning compares the path as given. Symlinks are not resolved, paths with `..` count as outside.
