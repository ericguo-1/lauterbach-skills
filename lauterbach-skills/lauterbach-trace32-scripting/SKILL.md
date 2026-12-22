---
name: lauterbach-trace32-scripting
description: Use this skill before writing, fixing or explaining any PRACTICE script (*.cmm) or TRACE32 command, even a small snippet, because PRACTICE syntax is unusual (decimal dot, whitespace rules) and TRACE32 commands are easily hallucinated. Also for finding ready-made demo scripts in the TRACE32 installation for a chip, board, flash or RTOS. Also for beautifying a *.cmm file. For scripts an AI agent runs via t32mcp use lauterbach-trace32-skill-creator; for unit tests use lauterbach-trace32-test.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# PRACTICE Scripting

PRACTICE is TRACE32's script language. Files end in `.cmm`.
Every TRACE32 command can be used in a script. Scripts control startup, automation and the GUI.

## Workflow

1. Look for an existing demo script first (see below). Adapt it instead of writing from scratch.
2. Look up every command you are not sure about with `trace32_search_docs`. Do not rely on memory as there are a lot of different and special PRACTICE commands.
3. Write the script.
4. Run `trace32_check_syntax` on the complete script.
    - Edit only the lines with errors. Keep edits minimal.
    - Re-run the check after every fix.
    - The checker is not perfect and may report false positives, e.g. for complex arguments such as symbols with backslashes.
5. If `t32mcp` is connected, format the file with `beautify_script.cmm` (see below).
6. Tell the user which parts are target-specific placeholders for them to fill, if you were not able to find all necessary details.

## Offline Syntax Check

`trace32_check_syntax` is based on the tree-sitter grammar https://codeberg.org/xasc/tree-sitter-t32 (with some extra logic).
Without t32chat, check locally with the PyPI package `tree-sitter-t32`:

```
uv run -q --with 'tree-sitter-t32[core]' python - <file>.cmm <<'EOF'
import sys, tree_sitter_t32
from tree_sitter import Language, Parser
parser = Parser(Language(tree_sitter_t32.language()))
for path in sys.argv[1:]:
    stack = [parser.parse(open(path, "rb").read()).root_node]
    while stack:
        node = stack.pop()
        if node.is_error or node.is_missing:
            print(f"{path}:{node.start_point.row + 1}: syntax error")
        stack.extend(node.children)
EOF
```

No output: the script parses. Editors: Neovim (`:TSInstall t32`), Helix, VS Code (see `lauterbach-trace32-vscode`).

Read `references/practice-refcard.md` when you need syntax details: macros and quoting, `ENTRY` vs `PARAMETERS`, loops, subroutines, event handlers, path prefixes, parameter types, operator precedence.

## Language Essentials

- Macros: `PRIVATE &x` (script only), `LOCAL &x` (script and subroutines), `GLOBAL &x`. Assign with `&x=5.`.
- Arguments: `ENTRY &a &b` or `PARAMETERS &a &b`. Call with `DO script.cmm arg1 arg2`.
- Control flow: `IF`/`ELSE`, `WHILE`, `RePeaT`, `GOSUB label`/`RETURN`, `GOTO`, `ENDDO`. Blocks use `(` and `)` on their own lines.
- Output: `PRINT`, `PRINT %ERROR`. Window content to text: `PRinTer.Area` then `WinPrint.<command>`.
- Errors: `ON ERROR GOSUB` / `ON ERROR CONTinue`, `ERROR.OCCURRED()`.
- Paths: `~~/` system dir, `~~~/` temp dir, `~~~~/` directory of the running script (`OS.PPD()`).
- Debug a script: `PSTEP script.cmm`, `PBREAK.Set`, `PLIST`.
- Record GUI actions as commands: `LOG.OPEN` / `LOG.CLOSE`. Copy current settings as script: `ClipSTOre`.

## Formatting a Script

This skill has one script. It runs in PowerView via `t32mcp` (setup: see `lauterbach-t32mcp`).
Call `trace32_run_script` with `script_path=<this skill's directory>/scripts/beautify_script.cmm` (execution policy `strict`: `skill_name=lauterbach-trace32-scripting`, `script_name=beautify_script`) and `timeout` 15. The default of 5 seconds is too short.

#### `beautify_script.cmm`
Format a PRACTICE file in place with `EDIT.FORMAT /Beautify`: re-indent blocks and camel-case commands, functions and options.
- `file` (string, required): path of the `.cmm` file on the PowerView host, e.g. `"C:/work/scripts/startup.cmm"`

Example: { "file": "C:/work/scripts/startup.cmm" }

The script saves the editor settings, switches to the PowerView editor, formats, saves and closes the file, then restores the settings.

## Demo Scripts

The installation ships thousands of scripts in `~~/demo`. They are the best source for target-specific setup. Here are a few useful path conventions (not complete):
- `~~/demo/<arch>/hardware/<board_or_chip>/`: connect and startup scripts per board.
- `~~/demo/<arch>/flash/`: flash declaration and programming scripts per chip.
- `~~/demo/<arch>/kernel/<os>/`: OS awareness files (`*.t32`, `*.men`) and examples.
- `~~/demo/<arch>/compiler/`: sample applications with ready ELF files, useful with the simulator.
- `~~/demo/practice/`: generic PRACTICE examples (dialogs, strings, files, templates). For unit tests use `lauterbach-trace32-test`, not the `unittest/` copy.
- `~~/demo/api/`: Remote API clients (C, Python, .NET, Tcl).
- `~~/demo/coverage/`, `~~/demo/per/`: coverage examples, peripheral file examples.

`<arch>` is e.g. `arm`, `riscv`, `tricore`, `powerpc`, `rh850`.
To find a script for a chip, the user runs `WELCOME.SCRIPTS` or menu Help > Demo Scripts in PowerView.
If the agent can read the installation, search the directory. Its location: see `lauterbach-trace32-powerview`.

## Gotchas

- Always qualify numbers: decimal with a trailing dot (`10.`), hex with `0x` (`0x1F`, never a dot), binary with `0y`. Only `0`..`9` work without. An unqualified `10` depends on the radix mode (`SETUP.RADIX`, set by the user, query with `SETUP.RADIX()`):
    - `Hex` (default in the manual): `10` is sixteen, silently.
    - `Decimal`: `10` is ten.
    - `WideStrictWarn` (e.g. PowerView without config file): `10` is sixteen plus `Warning: number without hex or decimal qualifier not allowed in strict radix mode (<script>:<line>)`.
    - `WideStrict`: error `number without hex or decimal qualifier not allowed in strict radix mode`, the script stops.
    - Do not change the radix mode in a script, qualify the numbers. This also applies to command lines for the user, e.g. `/Port 20000.`.
- No whitespace inside expressions: `(&a>10.)`, not `(&a > 10.)`. At least one space after a command: `WHILE (&i<5.)`.
- HLL expressions (e.g. `Var.*`, `/VarCONDition`) use C syntax, so no decimal dot there.
- Comments start with `;` or `//`. There are no block comments.
- `B::` in front of a command, e.g. in `ERROR.CMDLINE()` (`'B::Register.Set QQ 1'`) or window titles (`B::Register.view`), is the device prompt. `B::` is the default (debugger and simulator) and is harmless. Read the command after it. A script runs with the prompt selected in the command line: under another one, e.g. `::`, debugger commands fail with `unknown command` (`'::Register.view'`). `t32mcp` selects `B::` before each call. A bare `B::` line selects it permanently, `B::<command>` only for that command. Details: `ide_user.pdf`, "Device Selection".
- `&` marks a macro. Macros are replaced textually before the line is parsed. Quote them (`"&x"`) when a string is expected.
- `Break.Set var` sets a breakpoint on the start address only. `Var.Break.Set var` covers the whole variable.
- Commands from `debugger_<arch>.pdf` usually only work for that architecture.
- `beautify_script.cmm` overwrites the file. Indentation follows the user's `SETUP.EDITOR` settings. A file that is already open in a PowerView editor with unsaved changes gets saved too.
- Saving leaves a backup `<name>.bak` next to the file. Delete it unless the user wants it.
- The `file` path is a path on the PowerView host. If the agent runs elsewhere (e.g. WSL with PowerView on Windows), translate it, e.g. `/mnt/c/Users/...` to `C:/Users/...`.
- A script that an agent runs via `t32mcp` returns only its AREA output. In modal dialogs it waits until a user clicks. To adapt a script for MCP execution, use `lauterbach-trace32-skill-creator`.
