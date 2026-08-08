from xuanji_bazi.prompt_budget import route_size, skill_size


def test_root_skill_stays_within_its_character_budget() -> None:
    assert skill_size("xuanji-bazi") <= 6_000


def test_initial_overall_route_stays_within_its_character_budget() -> None:
    assert route_size("overall", "initial", False) <= 18_000


def test_static_wealth_route_stays_within_its_character_budget() -> None:
    assert route_size("wealth", "static", True) <= 22_000


def test_timing_relationship_route_stays_within_its_character_budget() -> None:
    assert route_size("relationship", "timing", True) <= 35_000


def test_repository_does_not_ship_chart_example_fixtures() -> None:
    from pathlib import Path

    examples_root = Path(__file__).resolve().parents[1] / "examples"
    assert not list(examples_root.glob("*.md"))
