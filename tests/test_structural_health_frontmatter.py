"""frontmatter 结构分的回归测试。

翻译字段覆盖是可选内容债务，不应把结构分打到 0；结构错误（缺必需字段、格式错误、正文独占字段）仍应扣分。
"""
from scripts import audit_repo


def base_results() -> dict:
    return {
        "frontmatter_missing": [],
        "frontmatter_malformed": [],
        "required_field_missing": {},
        "body_only_field_issues": [],
        "translation_health": {
            "persons": {
                "total": 2,
                "coverage": {"name_original": "0/2", "language_original": "0/2"},
            },
            "terms": {
                "total": 3,
                "coverage": {"term_original": "0/3", "term_zh": "0/3"},
            },
        },
    }


def test_translation_debt_does_not_zero_frontmatter_score():
    score = audit_repo.build_structural_health_score(base_results())
    assert score["frontmatter"] == 20


def test_malformed_frontmatter_still_deducts():
    results = base_results()
    results["frontmatter_malformed"] = ["04-knowledge/units/terms/broken.md"]
    score = audit_repo.build_structural_health_score(results)
    assert score["frontmatter"] == 19


def test_missing_required_field_still_deducts():
    results = base_results()
    results["required_field_missing"] = {"title": ["04-knowledge/units/terms/a.md"]}
    score = audit_repo.build_structural_health_score(results)
    assert score["frontmatter"] == 19
