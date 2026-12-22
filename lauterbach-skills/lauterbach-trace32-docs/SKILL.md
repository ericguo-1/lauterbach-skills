---
name: lauterbach-trace32-docs
description: Use this skill when the user asks where TRACE32 is documented, which manual covers a topic, or when an answer about a TRACE32 command, option or feature must be looked up rather than recalled. Also for the support site (knowledge base, forum, support ticket). Explains the manual naming scheme and the ways to search the manuals (local PDFs, t32chat resources and search, PowerView help).
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# TRACE32 Documentation

Always verify TRACE32 facts in the manuals. Model knowledge about TRACE32 commands is unreliable.

## Where the Manuals Are

Pick the first available source:
1. t32chat MCP (see `lauterbach-t32chat`):
    - `trace32_search_docs`: semantic search. Use full sentences plus keywords. Careful, returns a lot of text in output, can take up a lot of context.
    - `trace32://manuals/index`, then `trace32://manuals/<name>`: read a whole manual as markdown, e.g. `trace32://manuals/general_ref_b`. Careful, they are very large and will take up a lot of context.
    - `trace32_ask_expert`: complete answer with references, can be treated as a subagent, but uses the user's quota (not unlimited).
2. Local installation: `~~/pdf/*.pdf` (about 300 PDFs). To find `~~`, see `lauterbach-trace32-powerview`. Search with `pdftotext` + `grep` if available.
   These will be the sources that best matches the actual installed TRACE32 version. However, the pdftotext output is not quite as nicely formatted as the MCP resources and search results.
   Feel free to convert the pdfs directly in the pdf directory and save them as text files next to the pdfs. That way you do not have to convert them every time.
3. For human users in PowerView: type a command, a space, then press F1. Or `HELP.Index "<topic>"`, `HELP.Find "<text>"`.

## Support Site

https://support.lauterbach.com is public. It complements the manuals with shorter, task-oriented content:
- `/kb`: knowledge base. FAQs per architecture, how-tos, known issues, announcements (e.g. end of support for old glibc or Qt versions). Articles: `/kb/articles/<slug>`.
- `/community`: forum. Search it for error messages and problems other users had.
- `/guides`, `/news` (tips and tricks), `/downloads`.
- `/new-ticket`: contact Lauterbach support (login needed). Suggest it when the manuals and the KB do not help.

The t32chat tools do not search the support site yet. Use a web search with `site:support.lauterbach.com` and fetch the article.
TODO(user): remove this once t32chat covers the KB and forum.

## Naming Scheme

The overview of all manuals is in `main.pdf`.
- Getting started: `debugger_tutorial.pdf`, `training_<topic>.pdf`
- Command references: `general_ref_<letter>.pdf` (by first letter of the command, e.g. `Break.Set` in `general_ref_b.pdf`), `<x>_ref.pdf`
- Function references: `general_func.pdf`, `ide_func.pdf`, `<x>_func.pdf`
- User guides: `<x>_user.pdf`
- Application notes: `app_<topic>.pdf`, e.g. `app_python.pdf`, `app_code_coverage.pdf`
- Architecture manuals: `debugger_<arch>.pdf`, e.g. `debugger_armv8v9.pdf`, `debugger_riscv.pdf`, `debugger_tricore.pdf`. Commands in `debugger_<arch>.pdf` are specific to that architecture.
- OS awareness: `rtos_<os>.pdf`, e.g. `rtos_freertos.pdf`, `rtos_linux_stop.pdf`
- PRACTICE: `training_practice.pdf`, `practice_user.pdf`, `practice_ref.pdf`
- PowerView: `installation.pdf`, `ide_user.pdf`, `ide_ref.pdf`, `ide_func.pdf`
- APIs: `api_remote_c.pdf`, `app_python.pdf`; pyrcl via `trace32_search_docs` (`source="python_api"`)
- Flash: `norflash.pdf`, `serialflash.pdf`, `nandflash.pdf`, `emmcflash.pdf`, `flash_diagnosis.pdf`
- Trace: `trace_tutorial.pdf`, `trace_<technology>.pdf` (e.g. `trace_arm_etm.pdf`), `training_<core>_etm.pdf`
- Concepts and terms: `trace32_concepts.pdf`, `trace32_terms.pdf`

## Gotchas

- Search results can include unrelated chunks. Read the surrounding section before relying on them.
- The manual set changes with each release. If a documented command does not work, check the actual installed pdf directory instead, maybe it is due to a version mismatch.
