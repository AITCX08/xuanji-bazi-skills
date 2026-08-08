from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1] / "skills"
SCHEMA_ROOT = Path(__file__).resolve().parents[1] / "schemas"


def test_output_skill_prescribes_optional_calibration_before_first_reading() -> None:
    text = (SKILL_ROOT / "bazi-output" / "SKILL.md").read_text(encoding="utf-8")

    for marker in (
        "你希望先用 2—3 件过去已经发生的事做回验，还是直接看整体？",
        "同一命盘仅询问一次",
        "符合 / 不符合 / 信息不足",
        "不得为迎合反馈倒改原局规则",
        "calibration_records",
    ):
        assert marker in text


def test_output_skill_prescribes_plain_first_conclusions_and_all_delivery_modes() -> None:
    text = (SKILL_ROOT / "bazi-output" / "SKILL.md").read_text(encoding="utf-8")

    for marker in (
        "直接结论 → 现实表现 → 命理依据 → 条件与边界",
        "首段不使用命理专业术语",
        "整体分析",
        "单一专题",
        "年份与应期",
        "每年只保留一个主应",
        "不得把“不是 A，而是 B”作为默认句法",
        "学习、争议、回测不符或用户追问依据",
    ):
        assert marker in text


def test_calibration_record_schema_preserves_feedback_without_rewriting_base_rules() -> None:
    schema = (SCHEMA_ROOT / "calibration-record.schema.json").read_text(encoding="utf-8")

    for marker in (
        '"time_window"',
        '"judgment"',
        '"user_verdict"',
        '"affected_assumptions"',
        '"recorded_at"',
        "不得为迎合反馈倒改原局规则",
    ):
        assert marker in schema
