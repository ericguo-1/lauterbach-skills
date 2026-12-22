"""Extract the named SRC addresses and CPU guards from installed TRACE32 PER files."""

import argparse
import re
from collections import Counter, OrderedDict
from pathlib import Path


BASE = 0xF0038000
PROFILES = [
    ("tc23x", 'CPUIS("TC21*")||CPUIS("TC22*")||CPUIS("TC23*")||CPUIS("TC24*")'),
    ("tc26x", 'CPUIS("TC26*")'),
    ("tc27x", 'CPUIS("TC27*")'),
    ("tc29x", 'CPUIS("TC29*")'),
    ("tc2d5", 'CPUIS("TC2D5*")'),
    ("tc33x", 'CPUIS("TC32*")||CPUIS("TC33*")'),
    ("tc35x", 'CPUIS("TC35*")||CPUIS("TC3A*")'),
    ("tc36x", 'CPUIS("TC36*")'),
    ("tc37x", 'CPUIS("TC37*")'),
    ("tc38x", 'CPUIS("TC38*")||CPUIS("TC3E7QG")||CPUIS("TC3E7QX")'),
    ("tc39x-astep", 'CPUIS("TC39*")&&(CHIP.STEPping()=="A")'),
    ("tc39x", 'CPUIS("TC39*")'),
]


def branch_condition(stack):
    parts = []
    for current, previous in stack:
        parts.extend(f"!({condition})" for condition in previous)
        if current:
            parts.append(f"({current})")
    condition = "&&".join(parts)
    # Only accept the selectors used in the supplied AURIX peripheral files.
    # Never copy arbitrary commands from another file into the generated CMM.
    remainder = re.sub(r'cpuis\("TC[0-9A-Za-z?*]+"\)', "X", condition, flags=re.I)
    remainder = re.sub(r'CHIP\.STEPping\(\)(?:==|!=)"[0-9A-Za-z]+"', "X", remainder, flags=re.I)
    if re.search(r"[^X!()&|\s]", remainder):
        raise ValueError(f"Unsupported CPU/stepping guard: {condition}")
    return condition


def extract(path):
    lines = path.read_text(encoding="latin1").splitlines()
    start = next(i for i, line in enumerate(lines) if line.lower() == "base d:0xf0038000")
    end = next(
        (i for i in range(start + 1, len(lines))
         if lines[i].startswith("base ") and lines[i].lower() != "base d:0xf0038000"),
        len(lines),
    )
    stack = []
    conditions = OrderedDict()
    rows = []
    offset = None
    for line in lines[start:end]:
        line = line.strip()
        if line.startswith(("sif ", "if ")):
            stack.append([line.split(" ", 1)[1], []])
        elif line.startswith("elif "):
            stack[-1][1].append(stack[-1][0])
            stack[-1][0] = line.split(" ", 1)[1]
        elif line == "else":
            stack[-1][1].append(stack[-1][0])
            stack[-1][0] = ""
        elif line == "endif":
            stack.pop()
        elif line.startswith("group.long "):
            match = re.fullmatch(r"group\.long ([0-9A-Fa-fx()+*]+)\+\+0x0?3", line)
            if not match:
                raise ValueError(f"{path.name}: unexpected SRC group {line}")
            # The allowed expression consists only of integer literals, +, * and parentheses.
            offset = eval(match[1], {"__builtins__": {}}, {})
        elif line.startswith('line.long 0x00 "SRC_'):
            match = re.match(r'line\.long 0x00 "(SRC_[A-Za-z0-9_ -]+),', line)
            if not match:
                raise ValueError(f"{path.name}: unexpected SRC name {line}")
            if offset is None or not 0 <= offset < 0x2000 or offset % 4:
                raise ValueError(f"{path.name}: invalid SRC offset {offset}")
            condition = branch_condition(stack)
            condition_id = conditions.setdefault(condition, len(conditions))
            register = re.sub(r"[ -]+", "_", match[1].strip())
            rows.append((BASE + offset, register, condition_id))
    if stack or not rows:
        raise ValueError(f"{path.name}: incomplete SRC block")
    return rows, conditions


def routes(name):
    # Service-provider encodings differ between AURIX generations and variants.
    if name == "tc23x":
        return [
            '&tosMask=0x1',
            '&routes="CPU0|DMA|RESERVED|RESERVED|RESERVED|RESERVED|RESERVED|RESERVED"',
            'IF CPUIS("TC24*")',
            '(',
            '  &tosMask=0x3',
            '  &routes="CPU0|DMA|CPU0|DMA|RESERVED|RESERVED|RESERVED|RESERVED"',
            ')',
        ]
    if name == "tc26x":
        return ['&tosMask=0x3', '&routes="CPU0|CPU1|RESERVED|DMA|RESERVED|RESERVED|RESERVED|RESERVED"']
    if name == "tc27x":
        return [
            '&tosMask=0x3',
            '&routes="CPU0|CPU1|CPU2|DMA|RESERVED|RESERVED|RESERVED|RESERVED"',
            'IF CHIP.STEPping()=="A"',
            '(',
            '  &tosMask=0x7',
            '  &routes="CPU0|CPU1|CPU2|SDMA|DMA|RESERVED|RESERVED|RESERVED"',
            ')',
        ]
    if name == "tc29x":
        return ['&tosMask=0x3', '&routes="CPU0|CPU1|CPU2|DMA|RESERVED|RESERVED|RESERVED|RESERVED"']
    if name == "tc2d5":
        return ['&tosMask=0x7', '&routes="CPU0|CPU1|CPU2|SDMA0|SDMA1|DMA0|DMA1|RESERVED"']
    count = {"tc33x": 1, "tc35x": 3, "tc36x": 2, "tc37x": 3, "tc38x": 4,
             "tc39x": 4, "tc39x-astep": 6}[name]
    def route_list(cores, pdma=False):
        values = ["CPU0", "DMA"] + [f"CPU{i}" for i in range(1, cores)]
        values += ["RESERVED"] * (8 - len(values))
        if pdma:
            values[7] = "PDMA"
        return '&routes="' + "|".join(values) + '"'
    output = ['&tosMask=0x7', route_list(count, name == "tc39x-astep")]
    special = {
        "tc33x": ('CPUIS("TC337D*")||CPUIS("TC336D*")', 2),
        "tc35x": ('CPUIS("TC3A*")', 4),
        "tc39x": ('CPUIS("TC39?X*")', 6),
    }
    if name in special:
        condition, cores = special[name]
        output += [f"IF {condition}", "(", "  " + route_list(cores), ")"]
    return output


def build(source, destination):
    generated = {}
    selector = [
        "; Generated by tools/build_profiles.py from TRACE32 peripheral definitions.",
        "; Called only by interrupt.cmm. Caller supplies LOCAL profile, allowed, routes, tosMask, expectedRows.",
        '&profile=""',
        '&allowed="|"',
        '&expectedRows=0.',
    ]
    for name, match in PROFILES:
        filename = f"per{name}.per"
        rows, conditions = extract(source / filename)
        condition_counts = Counter(condition for _, _, condition in rows)
        selector += [f"IF {match}", "(", f'  &profile="{name}"']
        for line in routes(name):
            selector.append("  " + line)
        for condition, index in conditions.items():
            statement = f'&allowed="&allowed"+"{index}|"'
            count_statement = f'&expectedRows=&expectedRows+{condition_counts[index]}.'
            if condition:
                selector += [f"  IF {condition}", "  (", "    " + statement, "    " + count_statement, "  )"]
            else:
                selector += ["  " + statement, "  " + count_statement]
        selector += ["  ENDDO", ")"]
        contents = [f"{address:#010x} {register} {condition}"
                    for address, register, condition in sorted(rows)]
        generated[f"{name}.txt"] = "\n".join(contents) + "\n"
        print(f"{name}: {len(rows)} conditional rows / {len(conditions)} guards")
    selector.append("ENDDO")
    generated["select.cmm"] = "\n".join(selector) + "\n"
    # Parse every source successfully before changing any installed data file.
    destination.mkdir(parents=True, exist_ok=True)
    for filename, content in generated.items():
        (destination / filename).write_text(content, encoding="ascii")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("per_directory", type=Path)
    args = parser.parse_args()
    build(args.per_directory, Path(__file__).resolve().parents[1] / "profiles")
