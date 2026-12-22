---
name: gp-trace32-flash-tc3xx
description: Use when the user asks to flash, download, or verify an application ELF on an Infineon AURIX TC3xx board through TRACE32 PowerView and t32mcp, including requests such as 烧写 or 下载 ELF.
---

# AURIX TC3xx application flash

This platform skill currently supports **TC389QP** application PFlash. It wraps Lauterbach's installed `~~/demo/tricore/flash/tc38x.cmm` in `PREPAREONLY` mode and uses that demo's flash algorithm. The desktop TC3XX manual scripts have their own entry points.

## Run

1. For a programming request, require both the **ELF path** and the **exact CPU model** explicitly from the user. If either is missing, ask only for the missing value. A currently selected CPU or an old ELF path does not supply a missing input.
2. Check that the Windows host can read the absolute ELF path and that the selected CPU model is supported. This entry is for application ELF load segments in the TC389QP PFlash aliases `0x80000000–0x809FFFFF` and `0xA0000000–0xA09FFFFF`. Check an unfamiliar image's load segments before using it. Use the applicable platform workflow for data flash, boot configuration or HSM images.
3. Call `trace32_get_status` and select the unique intended PowerView instance and core 0. A connected CPU that differs from the request is a mismatch. A busy script or ambiguous target is reported before programming. If both user inputs are present and prechecks pass, execute directly without a second confirmation.
4. Call `trace32_run_script` with the absolute path of [soc_flash_elf.cmm](scripts/soc_flash_elf.cmm), `port` from status, `core: 0`, and `timeout: 300` seconds. Under strict policy use `skill_name: gp-trace32-flash-tc3xx` and `script_name: soc_flash_elf` when deployed under an approved skills root.

Arguments:

- `elf` (required): absolute Windows path ending in `.elf`.
- `cpu` (required): `TC389QP`.
- `mode` (optional): `program` by default. Use `verify` only for an explicitly requested readback check or a read-only validation. It uses the already halted target and leaves flash and the loaded symbols alone.

```json
{"elf":"D:/build/application.elf","cpu":"TC389QP"}
```

Treat `status=ok` and `verify=match` together as success. In `program` mode the script stages application PFlash, commits, compares the ELF's PFlash contents, then loads symbols and leaves the target stopped. On error report the failing phase. If MCP times out, query status before considering any follow-up call because programming may still be active.

## Gotchas

- An affected flash sector can be erased during programming. The address filters restrict writes to application PFlash, and the vendor flash hook retains its protection checks with warnings configured to deny instead of prompting.
- Each address-filtered ELF pass can report bytes dropped for the other alias. For a new image check that its loadable bytes are all within the supported application ranges. Use the final comparison status and the preflight range check to interpret the output.
- Use the official TC38x demo and its installed algorithm on the PowerView host. An unsupported CPU requires an independently verified platform entry.
