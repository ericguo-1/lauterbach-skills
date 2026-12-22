---
name: lauterbach-trace32-skills-version
description: Use this skill when versions of the Lauterbach agent skills and t32mcp do not fit together, e.g. t32mcp reports "Version mismatch", or when the user asks which version of the skills or of t32mcp is installed, or whether they are up to date. Not for installing the skills (lauterbach-t32chat), not for setting up t32mcp (lauterbach-t32mcp).
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# Versions of the Skills and t32mcp

Two versions matter:
- Script interface: every script declares `"interface": <n>` in the JSON header of its leading comment block (`{"interface": ..., "strict": ..., "arguments": ...}`, see `lauterbach-trace32-skill-creator`), the interface of `t32mcp` it is written for (header format, argument passing, output capture). `t32mcp` supports a range of interface versions. Only this has to fit.
- Skills: the library version in the frontmatter of every `SKILL.md` (`metadata.version`, `metadata.date`). Tells whether the installed skills are up to date.

## Reading the Versions

- `t32mcp` and its interface versions: the `trace32_run_script` description and the server instructions ("This t32mcp (<version>) supports script interface <n>"). The user on the PowerView host: `t32mcp --version`.
- A script's interface version: the `"interface"` key in the JSON header of the script.
- Installed skills: frontmatter of `<skills-dir>/lauterbach-trace32/SKILL.md`.
- Newest skills: "Current skills version" in the server instructions of the `t32chat` MCP server, or in the result of its tool `trace32_install_skills`.

## Version Mismatch

`t32mcp` checks the interface version of every script with a header. Under the execution policy `strict`, a mismatch rejects the call and the script does not run. Under `unrestricted` and `scripts`, the result starts with a warning and the script runs anyway, possibly wrong (`lauterbach-t32mcp-execution-policy`).

The messages:
- "written for t32mcp interface N, ... Upgrade t32mcp": the skills are newer than `t32mcp`. Ask the user to download the newest `t32mcp` (`lauterbach-t32mcp`) and to restart the agent session.
- "defines an invalid t32mcp interface N (expected: M)": the script is older than `t32mcp`. Update the skills (`lauterbach-t32chat`).
- "does not declare its t32mcp interface version ... Update the skills" (`strict` only): a script without an `"interface"` key in its JSON header. Old `lauterbach-*` skills: update them. An own skill: add the key (`lauterbach-trace32-skill-creator`).

## Gotchas

- Do not edit the `"interface"` key of a `lauterbach-*` script to get past the check. The script would run with an interface it is not written for. Updates also replace it.
- After upgrading `t32mcp`, the agent's MCP client must start the new executable: restart the agent session.
