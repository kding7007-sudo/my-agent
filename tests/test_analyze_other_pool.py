import json
import tempfile
import unittest
from pathlib import Path

from scripts import analyze_other_pool


def make_record(pool_id: str, kind: str, sources: list[str], status: str = "pooled") -> dict:
    return {
        "pool_id": pool_id,
        "captured_at": "2026-12-01",
        "label": f"Object {pool_id}",
        "proposed_kind": kind,
        "sources": [{"doc_id": source} for source in sources],
        "status": status,
    }


class AnalyzeOtherPoolTests(unittest.TestCase):
    def write_pool(self, records: list[dict]) -> Path:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "other-pool.jsonl"
        path.write_text(
            "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records),
            encoding="utf-8",
        )
        return path

    def test_empty_pool_is_valid(self):
        path = self.write_pool([])
        result = analyze_other_pool.analyze(analyze_other_pool.read_pool(path))
        self.assertEqual(result["total_records"], 0)
        self.assertEqual(result["clusters"], [])

    def test_five_same_kind_items_trigger(self):
        records = [make_record(f"o{i}", "ritual_object", ["src1"]) for i in range(5)]
        result = analyze_other_pool.analyze(records)
        cluster = result["clusters"][0]
        self.assertEqual(cluster["item_count"], 5)
        self.assertTrue(cluster["threshold_reached"])
        self.assertEqual(cluster["threshold_reasons"], ["items"])

    def test_three_independent_sources_trigger(self):
        records = [
            make_record("a", "ritual_object", ["s1", "s2"]),
            make_record("b", "ritual_object", ["s3"]),
        ]
        result = analyze_other_pool.analyze(records)
        cluster = result["clusters"][0]
        self.assertEqual(cluster["item_count"], 2)
        self.assertEqual(cluster["independent_source_count"], 3)
        self.assertTrue(cluster["threshold_reached"])
        self.assertEqual(cluster["threshold_reasons"], ["independent_sources"])

    def test_below_threshold_does_not_trigger(self):
        records = [make_record(f"o{i}", "ritual_object", [f"src{i % 2}"]) for i in range(4)]
        result = analyze_other_pool.analyze(records)
        cluster = result["clusters"][0]
        self.assertEqual(cluster["item_count"], 4)
        self.assertEqual(cluster["independent_source_count"], 2)
        self.assertFalse(cluster["threshold_reached"])

    def test_resolved_records_are_excluded(self):
        records = [
            make_record(f"o{i}", "ritual_object", [f"src{i}"], "resolved_new_type")
            for i in range(4)
        ] + [make_record("o5", "ritual_object", ["src5"])]
        result = analyze_other_pool.analyze(records)
        self.assertEqual(result["active_records"], 1)
        self.assertEqual(result["resolved_records"], 4)
        self.assertEqual(result["clusters"][0]["item_count"], 1)
        self.assertFalse(result["clusters"][0]["threshold_reached"])

    def test_reviewed_stay_remains_active(self):
        records = [make_record(f"o{i}", "ritual_object", [f"src{i}"], "reviewed_stay") for i in range(5)]
        result = analyze_other_pool.analyze(records)
        cluster = result["clusters"][0]
        self.assertEqual(cluster["item_count"], 5)
        self.assertEqual(cluster["reviewed_stay_count"], 5)
        self.assertTrue(cluster["threshold_reached"])

    def test_invalid_records_are_reported(self):
        bad_status = make_record("o1", "ritual_object", ["s1"], "bogus")
        missing_kind = make_record("o2", "ritual_object", ["s2"])
        missing_kind.pop("proposed_kind")
        result = analyze_other_pool.analyze([bad_status, missing_kind])
        self.assertEqual(result["active_records"], 0)
        self.assertEqual(len(result["invalid_records"]), 2)
        self.assertEqual(result["clusters"], [])


if __name__ == "__main__":
    unittest.main()
