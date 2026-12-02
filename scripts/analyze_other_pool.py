#!/usr/bin/env python3
"""Read-only analysis of the other-pool ledger.

`other` is not a KU type and never counts toward the 13-type taxonomy. This
script groups active pooled records by `proposed_kind`, reports item and
independent-source counts, and flags clusters that meet the emergence threshold
(>=5 items in the same kind OR >=3 independent sources). It does not decide.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DEFAULT_POOL = BASE / "04-knowledge" / "structure" / "taxonomy" / "other-pool.jsonl"
ACTIVE_STATUSES = {"pooled", "reviewed_stay"}
RESOLVED_STATUSES = {"resolved_new_type", "resolved_subtype", "resolved_merged"}
VALID_STATUSES = ACTIVE_STATUSES | RESOLVED_STATUSES
REQUIRED_FIELDS = ("pool_id", "captured_at", "label", "proposed_kind", "sources", "status")
THRESHOLD_ITEMS = 5
THRESHOLD_SOURCES = 3


def read_pool(path: Path) -> list[dict]:
    records: list[dict] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{line_number}: invalid JSON: {exc}") from exc
        if not isinstance(record, dict):
            raise ValueError(f"{path}:{line_number}: record must be an object")
        records.append(record)
    return records


def independent_sources(record: dict) -> set[str]:
    sources: set[str] = set()
    refs = record.get("sources")
    if not isinstance(refs, list):
        return sources
    for ref in refs:
        if not isinstance(ref, dict):
            continue
        key = ref.get("doc_id") or ref.get("source_file") or ref.get("url")
        if key:
            sources.add(str(key))
    return sources


def validate(record: dict, line_number: int) -> str | None:
    missing = [field for field in REQUIRED_FIELDS if not record.get(field)]
    if missing:
        return f"missing fields: {', '.join(missing)}"
    if record.get("status") not in VALID_STATUSES:
        return f"invalid status: {record.get('status')}"
    if not isinstance(record.get("sources"), list):
        return "sources must be a list"
    return None


def analyze(records: list[dict]) -> dict:
    clusters: dict[str, dict] = defaultdict(lambda: {"pool_ids": [], "sources": set(), "reviewed_stay": 0})
    invalid: list[dict] = []
    resolved = 0
    active = 0
    for line_number, record in enumerate(records, start=1):
        problem = validate(record, line_number)
        if problem:
            invalid.append({"line": line_number, "pool_id": record.get("pool_id"), "issue": problem})
            continue
        status = record["status"]
        if status in RESOLVED_STATUSES:
            resolved += 1
            continue
        active += 1
        kind = str(record["proposed_kind"]).strip()
        clusters[kind]["pool_ids"].append(record["pool_id"])
        clusters[kind]["sources"].update(independent_sources(record))
        if status == "reviewed_stay":
            clusters[kind]["reviewed_stay"] += 1

    report = []
    for kind, data in sorted(clusters.items()):
        item_count = len(data["pool_ids"])
        source_count = len(data["sources"])
        reasons = []
        if item_count >= THRESHOLD_ITEMS:
            reasons.append("items")
        if source_count >= THRESHOLD_SOURCES:
            reasons.append("independent_sources")
        report.append({
            "proposed_kind": kind,
            "item_count": item_count,
            "independent_source_count": source_count,
            "reviewed_stay_count": data["reviewed_stay"],
            "threshold_reached": bool(reasons),
            "threshold_reasons": reasons,
            "pool_ids": data["pool_ids"],
        })

    return {
        "pool_path": "04-knowledge/structure/taxonomy/other-pool.jsonl",
        "total_records": len(records),
        "active_records": active,
        "resolved_records": resolved,
        "invalid_records": invalid,
        "thresholds": {"items": THRESHOLD_ITEMS, "independent_sources": THRESHOLD_SOURCES},
        "clusters": report,
        "threshold_reached": [item["proposed_kind"] for item in report if item["threshold_reached"]],
        "note": "Read-only signal. The Agent decides new type / new subtype / merge / stay; the pool never counts toward the 13-type statistics.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pool", type=Path, default=DEFAULT_POOL)
    args = parser.parse_args(argv)
    if not args.pool.exists():
        print(json.dumps({"error": f"pool not found: {args.pool}"}, ensure_ascii=False))
        return 2
    records = read_pool(args.pool)
    print(json.dumps(analyze(records), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
