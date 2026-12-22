---
name: lauterbach-products
description: Use this skill when the user asks which Lauterbach hardware or license they need or have, e.g. PowerDebug, PowerTrace, µTrace/MicroTrace, CombiProbe, debug cables, whiskers, adapters, Mixed-Signal Probe, PowerIntegrator, simulator or virtual target licenses, or an LA-xxxx product number. Also when a feature (e.g. off-chip trace) depends on the available hardware.
license: "(C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see LICENSE.txt"
metadata:
  version: "0.2.0"
  date: "2026-10-27"
---

# Lauterbach Product Portfolio

Lauterbach builds TRACE32: modular debug and trace hardware plus the PowerView software.
Always look products up. The catalogue changes and product numbers have postfixes.

## Look Up

- `trace32_search_products`: search the catalogue. Start without filters. Raise `top_k` or add synonyms if nothing matches. Filter by category, e.g. `["Accessories", "Converter/Adapter", "Module/Probe"]` to skip licenses.
- `trace32_get_products`: full product card by LA number, including datasheet and pinout links.
- If an LA number is not found, the user may have left out a postfix. Search again.
- Catalogue online: https://www.lauterbach.com/products/more/product-catalog
- Supported chips: https://www.lauterbach.com/supported-platforms/chips

## Building Blocks

Base modules (often sold in packages):
- LA-3507 PowerDebug X51: extensible, can be combined with trace modules.
- LA-3504 PowerDebug E50: essential, debug only.

Debug access:
- Debug cable / probe with an architecture license, e.g. LA-3000 IDC20A Debug Probe V5 (IDC20A equals ARM20).
- CombiProbe 2 (LA-3060): debug plus trace of up to two separate SoCs, also on E-line modules. Needs a matching whisker cable.

Off-chip trace (needs an X-line PowerDebug):
- LA-3121 PowerTrace Serial 2: high-speed serial trace ports.
- LA-2520 PowerTrace III (8 GByte): parallel trace. Some setups need a preprocessor, e.g. LA-3100 AutoFocus II.
- LA-3581 PowerTrace II Lite.

All-in-one:
- LA-3050 µTrace (MicroTrace): debug and trace in one module, needs a whisker cable.

Logic analysis:
- LA-3942 PowerIntegrator II (4 GByte).
- LA-2500 Mixed-Signal Probe: digital and analog signals, connects to CombiProbe, PowerTrace III, PowerTrace Serial 2 and µTrace.

Software-only:
- TRACE32 PowerView: the host software, not in the catalogue.
- ISS: Instruction Set Simulator, with PSM (Peripheral Simulation Model).
- Licenses for simulators, emulators and virtual targets.
- LA-8075 TQSK: Tool Qualification Support-Kit.

## License Postfixes

- A: add-on license
- X: extension license
- I: included license, not sold separately
- M: add-on license for µTrace
- L: floating license for virtual targets

## Rules

- No prices. Refer to Lauterbach sales.
- No competitor comparisons.
- Explain and compare single products. Do not assemble a complete solution for a specific target. Refer to sales or support for tailored configurations: https://support.lauterbach.com/new-ticket
- For converters, adapters and whiskers the direction is from debug module to target.

## Gotchas

- Trace features in PowerView depend on the hardware: without an off-chip trace module only on-chip trace (e.g. ETB, TMC, onchip buffer) or sampling-based profiling is possible.
- The connected hardware can be read in PowerView with `VERSION.HARDWARE`.
