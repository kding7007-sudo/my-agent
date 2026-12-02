"""状态派生回写脚本的测试：无证据→unverified、有证据→取最低、已一致跳过。"""
import json
import tempfile
import unittest
from pathlib import Path

from scripts import derive_evidence_status


def write_ku(root: Path, rel: str, status: str | None = None) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    fm = (
        "title: Example\n"
        "name_en: Example\n"
        "type: term\n"
        "created: 2026-12-02\n"
        "updated: 2026-12-02\n"
        "confidence: medium\n"
        "consensus: tentative\n"
        "source_count: 0\n"
        "sources: []\n"
        "version: 1\n"
    )
    if status:
        fm += f"evidence_status: {status}\n"
    path.write_text(f"---\n{fm}---\n\n## 描述\n\nBody\n", encoding="utf-8")


def write_evidence(root: Path, ku_path: str, status: str) -> None:
    path = root / "06-runtime" / "automation" / "batch" / "evidence.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "ku_path": ku_path,
        "claim_target": "identity",
        "recommended_changes": {"evidence_status": status},
    }
    path.write_text(json.dumps(entry) + "\n", encoding="utf-8")


class DeriveEvidenceStatusTests(unittest.TestCase):
    def make_root(self) -> Path:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        return Path(tmp.name)

    def test_no_evidence_ku_derives_unverified(self):
        root = self.make_root()
        write_ku(root, "04-knowledge/units/terms/example.md")
        planned = derive_evidence_status.plan(root)
        self.assertEqual(len(planned), 1)
        self.assertEqual(planned[0][2], "")
        self.assertEqual(planned[0][3], "unverified")

    def test_evidence_ku_derives_source_backed(self):
        root = self.make_root()
        write_ku(root, "04-knowledge/units/terms/example.md")
        write_evidence(root, "04-knowledge/units/terms/example.md", "source_backed")
        planned = derive_evidence_status.plan(root)
        self.assertEqual(len(planned), 1)
        self.assertEqual(planned[0][3], "source_backed")

    def test_evidence_takes_lowest(self):
        root = self.make_root()
        write_ku(root, "04-knowledge/units/terms/example.md")
        write_evidence(root, "04-knowledge/units/terms/example.md", "partially_verified")
        write_evidence(root, "04-knowledge/units/terms/example.md", "source_backed")
        planned = derive_evidence_status.plan(root)
        self.assertEqual(planned[0][3], "source_backed")

    def test_already_correct_status_skips(self):
        root = self.make_root()
        write_ku(root, "04-knowledge/units/terms/example.md", status="unverified")
        planned = derive_evidence_status.plan(root)
        self.assertEqual(len(planned), 0)


if __name__ == "__main__":
    unittest.main()
