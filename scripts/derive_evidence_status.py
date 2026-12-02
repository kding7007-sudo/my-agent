#!/usr/bin/env python3
"""派生全库 evidence_status：按 KU 聚合其 evidence 取最低，无证据则 unverified。

这是「无证据 → unverified」与「逐陈述 → 字段 → 整卡取最低」的回写入口。
只写 evidence_status，不写 confidence / consensus / verification_level / last_verified。
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "04-knowledge" / "units"
EVIDENCE_DIRS = [BASE / "06-runtime" / "automation", BASE / "03-processing"]
FRONTMATTER_RE = re.compile(r"^﻿?---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)

try:
    from scripts._evidence_policy import aggregate_evidence_status
except ModuleNotFoundError:
    from _evidence_policy import aggregate_evidence_status


def discover_kus(base: Path = BASE) -> list[Path]:
    units = base / "04-knowledge" / "units"
    return sorted(p for p in units.rglob("*.md") if p.is_file())


def discover_evidence(base: Path = BASE) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = {}
    for dir_name in ("06-runtime/automation", "03-processing"):
        directory = base / dir_name
        if not directory.exists():
            continue
        for path in directory.rglob("evidence.jsonl"):
            for line in path.read_text(encoding="utf-8-sig").splitlines():
                if not line.strip():
                    continue
                try:
                    item = json.loads(line)
                except json.JSONDecodeError:
                    continue
                ku = item.get("ku_path")
                if ku:
                    grouped.setdefault(str(ku), []).append(item)
    return grouped


def scalar_fm(frontmatter: str, field: str) -> str:
    match = re.search(rf"^{re.escape(field)}\s*:\s*(.+?)\s*$", frontmatter, re.MULTILINE)
    return match.group(1).strip().strip('"').strip("'") if match else ""


def set_scalar(frontmatter: str, field: str, value: str) -> str:
    if re.search(rf"^{re.escape(field)}\s*:", frontmatter, re.MULTILINE):
        return re.sub(
            rf"^{re.escape(field)}\s*:.*?$",
            f"{field}: {value}",
            frontmatter,
            flags=re.MULTILINE,
        )
    return frontmatter.rstrip() + f"\n{field}: {value}"


def plan(base: Path = BASE) -> list[tuple[Path, str, str, str, str]]:
    """Return (ku_path, rel, current_status, derived_status, new_text)."""
    grouped = discover_evidence(base)
    planned: list[tuple[Path, str, str, str, str]] = []
    for ku in discover_kus(base):
        rel = str(ku.relative_to(base)).replace("\\", "/")
        text = ku.read_text(encoding="utf-8-sig")
        match = FRONTMATTER_RE.search(text)
        if not match:
            continue
        frontmatter = match.group(1)
        entries = grouped.get(rel, [])
        derived = aggregate_evidence_status(entries)
        current = scalar_fm(frontmatter, "evidence_status")
        if current == derived:
            continue
        new_frontmatter = set_scalar(frontmatter, "evidence_status", derived)
        new_text = text[: match.start()] + "---\n" + new_frontmatter + "\n---" + text[match.end() :]
        planned.append((ku, rel, current, derived, new_text))
    return planned


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--dry-run", action="store_true")
    group.add_argument("--apply", action="store_true")
    args = parser.parse_args(argv)

    planned = plan()
    for _ku, rel, current, derived, _text in planned:
        print(f"{rel}: {current or '<missing>'} -> {derived}")
    if args.apply:
        for ku, _rel, _current, _derived, new_text in planned:
            ku.write_text(new_text, encoding="utf-8")
    print(f"{'applied' if args.apply else 'would apply'}: {len(planned)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
