---
name: lauterbach-trace32-vscode
description: Use this skill when the user wants to work with TRACE32 in Visual Studio Code or VSCodium, e.g. PRACTICE (*.cmm) syntax highlighting, debugging a target from VS Code via TRACE32 (Debug Adapter Protocol), or setting up the Lauterbach MCP servers and the t32chat assistant in VS Code with the Lauterbach extensions. For PRACTICE syntax itself use lauterbach-trace32-scripting. For other MCP clients use lauterbach-t32mcp and lauterbach-t32chat.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# TRACE32 in VS Code

Lauterbach publishes VS Code extensions in the Visual Studio Marketplace under the publisher `lauterbach`.
They are not on Open VSX. For VSCodium and other forks, download the `.vsix` from the Marketplace and run `codium --install-extension <file>.vsix`.

## Extensions

- `lauterbach.practice`: syntax highlighting for PRACTICE scripts (`*.cmm`). No script execution.
- TODO(user): ID of the DAP extension. Debug a target from VS Code with TRACE32 as the backend (Debug Adapter Protocol).
- TODO(user): ID of the AI extension. Configures the MCP servers `t32mcp` and `t32chat`, and adds the t32chat assistant as a chat participant.

Install: `code --install-extension <id>`, or search for "Lauterbach" in the Extensions view.
TODO(user): publish to Open VSX too?

## Debugging (DAP)

- The extension talks to PowerView via the Remote API. PowerView must run with the Remote API enabled (see `lauterbach-trace32-remote-api`).
- TODO(user): `launch.json` settings and how the extension starts PowerView.

## AI (MCP and Chat)

- Prefer the AI extension over manual MCP configuration in VS Code. The manual setup is in `lauterbach-t32mcp` and `lauterbach-t32chat`.
- TODO(user): name of the chat participant (`@t32chat`) and the extension settings.

## Other Editors

- Community language server for PRACTICE: `xasc.t32ls-vsc`.
- Neovim and Helix: highlighting via `tree-sitter-t32` (see `lauterbach-trace32-scripting`).

## Gotchas

- The PRACTICE extension only highlights. It does not check syntax. Use `trace32_check_syntax` (t32chat) or the offline check in `lauterbach-trace32-scripting`.
- Older Lauterbach support articles describe a DAP setup with `t32debugadapter`, configured by hand. You can still use that to debug with TRACE32 in VS Code, if you prefer not to install the extension.
