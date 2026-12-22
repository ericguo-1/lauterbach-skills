---
name: lauterbach-trace32-debug-flash
description: Use this skill when the user wants to program, erase or verify flash memory of a target with TRACE32, e.g. "flash my ELF", "download the application to the board", on-chip flash, external NOR/SPI/NAND/eMMC flash, or flash programming errors. Builds on lauterbach-trace32-debug-basic.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# Flash Programming with TRACE32

Scripts: none yet. Generate them on demand with `lauterbach-trace32-skill-creator`, in a user skill, following its template.
Call conventions and tool order: see `lauterbach-trace32-debug-basic`. Write the steps below as a script. Do not chain `trace32_run_command` calls.

## Approach

1. Find the chip's flash script: `~~/demo/<arch>/flash/<chip>.cmm`. It declares the flash sectors and the target-controlled algorithm.
2. Run it with `PREPAREONLY` if supported (see the comment header of the script), e.g. `DO ~~/demo/<arch>/flash/<chip>.cmm CPU=<cpu> PREPAREONLY`.
3. Program:
    - `FLASH.ReProgram ALL /Erase`
    - `Data.LOAD.Elf <file>`
    - `FLASH.ReProgram off`
4. Verify: `Data.LOAD.Elf <file> /DIFF`, then `FOUND()` is true on mismatch.
5. `FLASH.List` shows the declaration and sector states.

Off-chip CFI flash: `FLASH.RESet`, `FLASH.CFI <start> <bus_width> /TARGET <code_range> <data_range>`, then the same sequence.

## Details

- `norflash.pdf`: on-chip and NOR flash, `FLASH.ReProgram`, target-controlled programming.
- `serialflash.pdf`, `nandflash.pdf`, `emmcflash.pdf`, `flash_diagnosis.pdf`.
- `debugger_<arch>.pdf` and `app_<arch>_flash.pdf` if present, e.g. `app_tricore_flash.pdf`.

## Gotchas

- Do not guess sector layouts or RAM buffer addresses. Use the demo script or ask the user.
- Security-relevant sectors (boot headers, OTP, UCB, HSM) are declared `NOP` by the demo scripts on purpose. Never change them without explicit user consent: a wrong value can lock the chip permanently.
- Flash programming takes long. Raise the `t32mcp` `timeout`.
- `sw_load_elf.cmm` from `lauterbach-trace32-debug-basic` does not erase or program flash. Use it only for RAM or symbols.
