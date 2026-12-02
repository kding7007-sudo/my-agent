"""状态派生聚合的脚本层测试：用合成 evidence 夹具验证取最低与无证据→unverified。"""
from __future__ import annotations

from scripts import _evidence_policy


def entry(target: str, status: str | None) -> dict:
    return {
        "ku_path": "04-knowledge/units/terms/example.md",
        "claim_target": target,
        "recommended_changes": {"evidence_status": status},
    }


def test_empty_entries_returns_unverified():
    assert _evidence_policy.aggregate_evidence_status([]) == "unverified"


def test_single_source_backed_returns_source_backed():
    assert (
        _evidence_policy.aggregate_evidence_status([entry("identity", "source_backed")])
        == "source_backed"
    )


def test_takes_lowest_across_fields():
    entries = [
        entry("identity", "partially_verified"),
        entry("definition", "source_backed"),
    ]
    assert _evidence_policy.aggregate_evidence_status(entries) == "source_backed"


def test_takes_lowest_within_same_field():
    entries = [
        entry("identity", "externally_verified"),
        entry("identity", "source_backed"),
    ]
    assert _evidence_policy.aggregate_evidence_status(entries) == "source_backed"


def test_model_supported_below_source_backed():
    entries = [
        entry("identity", "model_supported"),
        entry("definition", "source_backed"),
    ]
    assert _evidence_policy.aggregate_evidence_status(entries) == "model_supported"


def test_model_supported_alone_returns_model_supported():
    assert (
        _evidence_policy.aggregate_evidence_status([entry("identity", "model_supported")])
        == "model_supported"
    )


def test_missing_status_treated_as_unverified():
    entries = [
        entry("identity", "source_backed"),
        entry("definition", None),
    ]
    assert _evidence_policy.aggregate_evidence_status(entries) == "unverified"


def test_invalid_status_treated_as_unverified():
    entries = [
        entry("identity", "source_backed"),
        entry("definition", "bogus"),
    ]
    assert _evidence_policy.aggregate_evidence_status(entries) == "unverified"
