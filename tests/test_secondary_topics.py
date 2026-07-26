from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1] / "skills"


def read(skill_name: str) -> str:
    return (SKILL_ROOT / skill_name / "SKILL.md").read_text(encoding="utf-8")


SECONDARY_TOPICS = (
    "bazi-family",
    "bazi-children",
    "bazi-education",
    "bazi-residence",
    "bazi-social",
    "bazi-health",
)


def test_secondary_topics_require_shared_layers_and_keep_timing_conditional() -> None:
    for skill_name in SECONDARY_TOPICS:
        text = read(skill_name)

        assert "analysis_snapshot" in text
        assert "bazi-evidence" in text
        assert "静态分析" in text
        assert "应期问题" in text
        assert "bazi-timing" in text
        assert "不得自行生成具体年份" in text
        assert "主结论" in text
        assert "反向证据" in text
        assert "成立条件" in text
        assert "验证方式" in text


def test_secondary_topics_reference_shared_rules_without_copying_shared_engines() -> None:
    forbidden_copied_sections = (
        "人物锁定评分门槛",
        "高频人物冲突裁决表",
        "唯一事件评分",
        "六阶段定义",
        "跨年状态转移与去重",
    )

    for skill_name in SECONDARY_TOPICS:
        text = read(skill_name)
        for heading in forbidden_copied_sections:
            assert heading not in text


def test_family_skill_preserves_parent_and_family_arbitration() -> None:
    text = read("bazi-family")

    for marker in ("父亲", "母亲", "年月父母宫", "财印人物星"):
        assert marker in text


def test_children_skill_preserves_gender_stars_and_reality_gate() -> None:
    text = read("bazi-children")

    for marker in ("时柱", "女命食伤", "男命官杀", "现实阶段"):
        assert marker in text


def test_education_skill_preserves_qualification_chain() -> None:
    text = read("bazi-education")

    for marker in ("官印相生", "考试", "录取", "证书"):
        assert marker in text


def test_residence_skill_preserves_home_and_migration_chain() -> None:
    text = read("bazi-residence")

    for marker in ("住所宫", "印库", "搬家", "房屋成交"):
        assert marker in text


def test_social_skill_preserves_person_role_arbitration() -> None:
    text = read("bazi-social")

    for marker in ("比劫", "朋友", "同事", "合作方"):
        assert marker in text


def test_health_skill_is_observational_and_never_diagnostic() -> None:
    text = read("bazi-health")

    for marker in ("传统偏性", "不得诊断", "检查", "就医"):
        assert marker in text

    assert "传统命理" in text
    assert "医疗专业意见" in text
    assert "不得断言具体疾病" in text

