---
name: lauterbach-t32chat
description: Use this skill when the user wants to set up or use Lauterbach's hosted TRACE32 AI Assistant (t32chat), the chatbot website, or its remote MCP server that requires a login and offers manual search, PRACTICE syntax check, product search, trace32_ask_expert and the Lauterbach agent skills (install, update, reset). It never touches the debugger or target. For the local MCP server that drives PowerView use lauterbach-t32mcp.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# t32chat: TRACE32 AI Assistant and Remote MCP Server

t32chat is Lauterbach's knowledge service for TRACE32.
It is grounded in the official manuals, the pyrcl docs and the product catalogue.
It does not access the user's target. For that, use `t32mcp`.

## Access

- Website (chatbot): https://assistant.ai.lauterbach.com
- The login works via the Lauterbach Customer Portal (may need to register an account first).
- On first login an access request gets created and Lauterbach should approve it within a couple of days.
- Each user has a usage limit, which they can check in their settings panel.
- The same account works for the website and the MCP server.

## Remote MCP Server

- Endpoint: `https://assistant.ai.lauterbach.com/mcp`, streamable HTTP.
- Authentication:
    - OAuth: the client opens the Lauterbach login in the browser. The login lasts 30 days.
    - MCP token for clients without OAuth: send `Authorization: Bearer <token>` or `x-t32chat-device-token: <token>`.
    - The user creates an MCP token in the t32chat settings panel (Access tokens). It only works for the MCP server.

Claude Code:

```
claude mcp add --transport http t32chat https://assistant.ai.lauterbach.com/mcp
```

Generic JSON config:

```json
{ "servers": { "t32chat": { "type": "http", "url": "https://assistant.ai.lauterbach.com/mcp" } } }
```

## Tools

You may use any of these tools to get TRACE32 information:
- `trace32_ask_expert`: runs the full assistant loop and answers with references. Counts against the user's quota (same as a user question on the chatbot website). Ask one complete, self-contained question and give context (CPU, debugger, what was tried). You may consider this to be a subagent: it lets you get succinct answers without polluting the your own context.
    - Budget: before the first `trace32_ask_expert` call in a session, call `trace32_get_usage` and ask the user whether it is OK to use their budget, with how much is used and when it resets. Every answer ends with the same usage line: ask again only when it is above 80%, or when the user said so. If the user declines, use the other tools.
- `trace32_get_usage`: how much of the user's budget is used (percent) and when it resets. Does not count against the quota.
- `trace32_search_docs`: semantic search. Write full sentences with keywords. `source`: `manuals` (all manuals except the API docs), `c_api` (Remote API for C, `api_remote_c.pdf`) or `python_api` (pyrcl, `lauterbach.trace32.rcl`).
- `trace32_check_syntax`: parses PRACTICE code. Fast and cheap. Use it on every script you write.
- `trace32_search_products`, `trace32_get_products`: product catalogue, look up by LA number.

Resources:
- `trace32://manuals/index`: list of all manuals. `trace32://manuals/<name>`: one full manual as markdown, e.g. `trace32://manuals/practice_ref`.

## Skills

t32chat provides the Lauterbach agent skills (`lauterbach-*`, start with `lauterbach-trace32`) through the tool `trace32_install_skills`. It returns a shell command with a download ticket (valid for 10 minutes, only for this download). The command downloads all skills as one archive and installs them.

The command replaces all `lauterbach-*` skills in the target directory: it installs, updates, or resets them to the original state. Local changes to `lauterbach-*` skills are lost. Other skills stay.

Install, update or reset, when the user asks:
1. Ask for the target directory, e.g. `~/.claude/skills/` (global) or `.claude/skills/` (project).
2. If the `lauterbach-*` skills there have local changes, tell the user that they will be lost, and ask before continuing. Changes belong in a skill with another name (`lauterbach-trace32-skill-creator`).
3. Call `trace32_install_skills`. Run the command for the platform, with `<skills-dir>` replaced by the target directory. Ticket expired: call the tool again.
4. Tell the user to restart the agent session, so that it loads the new skills.

Up to date? Compare `metadata.version` and `metadata.date` in the frontmatter of the local `<skills-dir>/lauterbach-trace32/SKILL.md` with "Current skills version" in the t32chat server instructions, or in the result of `trace32_install_skills`. Versions and compatibility with `t32mcp`: `lauterbach-trace32-skills-version`.

Without the t32chat MCP server, or if the agent may not run the command, the user copies the install command from the t32chat docs page (https://assistant.ai.lauterbach.com, "Agent skills", needs a login). It contains a download ticket for the user's account, valid for a few minutes. Same behavior: it replaces the `lauterbach-*` skills.
- Linux/macOS: `curl -fsSL https://assistant.ai.lauterbach.com/skills/install-lauterbach-agentskills.sh | sh -s -- --ticket <ticket> <skills-dir>`
- Windows (PowerShell): `& ([scriptblock]::Create((Invoke-RestMethod https://assistant.ai.lauterbach.com/skills/install-lauterbach-agentskills.ps1))) -Ticket <ticket> -Dir <skills-dir>`
- The user can review the script before running it.

## Gotchas

- Search results can contain irrelevant chunks. Cross-check before citing.
- The syntax check only checks syntax. Unknown commands and wrong options pass.
- When citing manuals, name the PDF, e.g. `general_ref_b.pdf`.
- The debug skills only work from local files: `t32mcp` runs their scripts from the PowerView host's file system. Install them, do not retype them.
