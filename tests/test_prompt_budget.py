from pathlib import Path

from xuanji_bazi.prompt_budget import route_size, skill_size

SYNTHETIC_DISCLAIMER = (
    "> 本例为 synthetic 虚构命盘，仅用于演示 Skill 路由和输出结构，不对应真实人物。"
)


def test_root_skill_stays_within_its_character_budget() -> None:
    assert skill_size("xuanji-bazi") <= 6_000


def test_initial_overall_route_stays_within_its_character_budget() -> None:
    assert route_size("overall", "initial", False) <= 18_000


def test_static_wealth_route_stays_within_its_character_budget() -> None:
    assert route_size("wealth", "static", True) <= 22_000


def test_timing_relationship_route_stays_within_its_character_budget() -> None:
    assert route_size("relationship", "timing", True) <= 35_000


def test_synthetic_examples_have_required_disclaimer_and_no_source_screenshot() -> None:
    examples_root = Path(__file__).resolve().parents[1] / "examples"
    for filename in (
        "overall-synthetic.md",
        "relationship-timing-synthetic.md",
        "wealth-static-synthetic.md",
    ):
        text = (examples_root / filename).read_text(encoding="utf-8")
        assert text.startswith(SYNTHETIC_DISCLAIMER)
        assert "问真八字" not in text
        assert ".png" not in text
        assert ".jpg" not in text
