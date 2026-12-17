#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"
OUT = REF / "defines_index.md"

FILES = [
    ("00_defines.lua", "NDefines"),
    ("00_graphics.lua", "NDefines_Graphics"),
    ("01_career_profile.lua", "NDefines_CareerProfile"),
]


def remove_block_comments(s: str) -> str:
    return re.sub(r"--\[\[.*?\]\]", "", s, flags=re.S)


def strip_line_comment(line: str) -> str:
    in_str = False
    quote = ""
    for i, ch in enumerate(line):
        if ch in ('"', "'"):
            if not in_str:
                in_str = True
                quote = ch
            elif quote == ch:
                in_str = False
        elif not in_str and line.startswith("--", i):
            return line[:i]
    return line


def parse_root_table(text: str, root_name: str):
    lines = remove_block_comments(text).splitlines()

    start = None
    for i, l in enumerate(lines):
        if re.match(rf"^\s*{re.escape(root_name)}\s*=\s*\{{", l):
            start = i
            break

    if start is None:
        return {}

    sections = {}
    current_section = None
    depth = 0
    i = start

    line = strip_line_comment(lines[i])
    depth += line.count("{") - line.count("}")
    i += 1

    pending_comment = None

    while i < len(lines):
        raw = lines[i]
        line = strip_line_comment(raw).strip()

        if not line:
            i += 1
            continue

        if line.startswith("--"):
            pending_comment = line[2:].strip()
            i += 1
            continue

        if depth == 1:
            m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*\{", line)
            if m:
                current_section = m.group(1)
                sections.setdefault(current_section, [])
                depth += line.count("{") - line.count("}")
                i += 1
                continue

            depth += line.count("{") - line.count("}")
            i += 1
            continue

        if depth == 2:
            m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$", line)
            if m:
                key = m.group(1)
                val_part = m.group(2)

                val_lines = [val_part]
                d = val_part.count("{") - val_part.count("}")

                while d > 0 and i + 1 < len(lines):
                    i += 1
                    nxt = strip_line_comment(lines[i]).strip()
                    val_lines.append(nxt)
                    d += nxt.count("{") - nxt.count("}")

                val = " ".join(x for x in val_lines if x).strip().rstrip(",").strip()

                comment = ""
                if "--" in raw:
                    comment = raw.split("--", 1)[1].strip()
                if pending_comment:
                    comment = (pending_comment + " " + comment).strip()

                sections[current_section].append((key, val, comment))
                pending_comment = None
                i += 1
                continue

            depth += line.count("{") - line.count("}")
            i += 1
            continue

        depth += line.count("{") - line.count("}")
        i += 1

    return sections


def md_escape(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", "<br>")


def write_md(all_tables):
    out = [
        "# HOI4 Defines 完整索引",
        "",
        "> 自动生成，勿手改。重新生成：`python scripts/gen_defines_index.py`",
        "",
    ]

    for root, sections in all_tables.items():
        out.append(f"## {root}")
        out.append("")

        for sec, items in sections.items():
            out.append(f"### {sec}")
            out.append("")
            out.append("| 常量 | 默认值 | 说明 |")
            out.append("|---|---|---|")

            for key, val, comment in items:
                out.append(
                    f"| `{key}` | `{md_escape(val)}` | {md_escape(comment)} |"
                )

            out.append("")

    OUT.write_text("\n".join(out), encoding="utf-8")


def main():
    all_tables = {}

    for fname, root_name in FILES:
        path = REF / fname
        if not path.exists():
            print(f"[skip] {path} not found")
            continue

        text = path.read_text(encoding="utf-8")
        all_tables[root_name] = parse_root_table(text, root_name)
        print(f"[ok] {fname}: {len(all_tables[root_name])} sections")

    write_md(all_tables)
    print(f"[done] wrote {OUT}")


if __name__ == "__main__":
    main()
