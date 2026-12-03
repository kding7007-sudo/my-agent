"""英文描述核对债务的检测测试。"""
import tempfile
import unittest
from pathlib import Path

from scripts import audit_content_quality


def write_unit(root: Path, name: str, fm: str, desc: str) -> Path:
    path = root / "04-knowledge" / "units" / "terms" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{fm}---\n\n## 描述\n\n{desc}\n\n## 知识主体\n\n- **term_original**: x\n", encoding="utf-8")
    return path


class BilingualDescriptionDebtTests(unittest.TestCase):
    def make_root(self) -> Path:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        return Path(tmp.name)

    def test_english_without_translation_metadata_is_flagged(self):
        root = self.make_root()
        path = write_unit(
            root,
            "a.md",
            "title: A\nname_en: A\ntype: term\n",
            "**中文：** 中文描述。\n\n**English:** English description.",
        )
        findings = audit_content_quality.check_bilingual_description_unverified([path], root)
        self.assertEqual(len(findings), 1)

    def test_english_with_translation_status_is_not_flagged(self):
        root = self.make_root()
        path = write_unit(
            root,
            "b.md",
            "title: B\nname_en: B\ntype: term\ntranslation_status: confirmed\n",
            "**中文：** 中文描述。\n\n**English:** English description.",
        )
        findings = audit_content_quality.check_bilingual_description_unverified([path], root)
        self.assertEqual(findings, [])

    def test_missing_english_is_not_this_check(self):
        root = self.make_root()
        path = write_unit(
            root,
            "c.md",
            "title: C\nname_en: C\ntype: term\n",
            "**中文：** 只有中文描述。",
        )
        findings = audit_content_quality.check_bilingual_description_unverified([path], root)
        self.assertEqual(findings, [])
