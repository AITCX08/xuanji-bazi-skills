import pytest

from xuanji_bazi.router import resolve_route


@pytest.mark.parametrize(
    ("topic", "mode", "has_snapshot", "expected"),
    [
        ("overall", "initial", False, ["xuanji-bazi", "bazi-base"]),
        (
            "relationship",
            "static",
            True,
            ["xuanji-bazi", "bazi-evidence", "bazi-relationship"],
        ),
        (
            "relationship",
            "timing",
            True,
            ["xuanji-bazi", "bazi-evidence", "bazi-timing", "bazi-relationship"],
        ),
        (
            "family",
            "timing",
            False,
            ["xuanji-bazi", "bazi-base", "bazi-evidence", "bazi-timing", "bazi-family"],
        ),
        (
            "overall",
            "timing",
            True,
            ["xuanji-bazi", "bazi-evidence", "bazi-timing"],
        ),
        (
            "overall",
            "calibration",
            True,
            ["xuanji-bazi", "bazi-evidence", "bazi-timing"],
        ),
    ],
)
def test_resolve_route(topic: str, mode: str, has_snapshot: bool, expected: list[str]) -> None:
    assert resolve_route(topic, mode, has_snapshot) == expected


def test_unknown_topic_is_rejected() -> None:
    with pytest.raises(ValueError, match="Unknown topic"):
        resolve_route("lottery", "static", True)
