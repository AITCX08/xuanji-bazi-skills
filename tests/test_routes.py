import pytest

from xuanji_bazi.router import resolve_route


@pytest.mark.parametrize(
    ("topic", "mode", "has_snapshot", "expected"),
    [
        (
            "overall",
            "initial",
            False,
            ["xuanji-bazi", "bazi-base", "bazi-output"],
        ),
        (
            "relationship",
            "static",
            True,
            ["xuanji-bazi", "bazi-evidence", "bazi-relationship", "bazi-output"],
        ),
        (
            "relationship",
            "timing",
            True,
            [
                "xuanji-bazi",
                "bazi-evidence",
                "bazi-timing",
                "bazi-relationship",
                "bazi-output",
            ],
        ),
        (
            "family",
            "timing",
            False,
            [
                "xuanji-bazi",
                "bazi-base",
                "bazi-evidence",
                "bazi-timing",
                "bazi-family",
                "bazi-output",
            ],
        ),
        (
            "overall",
            "timing",
            True,
            ["xuanji-bazi", "bazi-evidence", "bazi-timing", "bazi-output"],
        ),
        (
            "overall",
            "calibration",
            True,
            ["xuanji-bazi", "bazi-evidence", "bazi-timing", "bazi-output"],
        ),
    ],
)
def test_resolve_route(topic: str, mode: str, has_snapshot: bool, expected: list[str]) -> None:
    assert resolve_route(topic, mode, has_snapshot) == expected


def test_unknown_topic_is_rejected() -> None:
    with pytest.raises(ValueError, match="Unknown topic"):
        resolve_route("lottery", "static", True)


@pytest.mark.parametrize(
    ("user_request", "topic", "mode", "has_snapshot", "expected"),
    [
        (
            "分析一下这个八字",
            "overall",
            "initial",
            False,
            ["xuanji-bazi", "bazi-base", "bazi-output"],
        ),
        (
            "我的财运模式怎么样",
            "wealth",
            "static",
            True,
            ["xuanji-bazi", "bazi-evidence", "bazi-wealth", "bazi-output"],
        ),
        (
            "2028年会不会破财",
            "wealth",
            "timing",
            True,
            [
                "xuanji-bazi",
                "bazi-evidence",
                "bazi-timing",
                "bazi-wealth",
                "bazi-output",
            ],
        ),
        (
            "哪年确定恋爱关系",
            "relationship",
            "timing",
            True,
            [
                "xuanji-bazi",
                "bazi-evidence",
                "bazi-timing",
                "bazi-relationship",
                "bazi-output",
            ],
        ),
        (
            "父亲哪几年变化最大",
            "family",
            "timing",
            True,
            [
                "xuanji-bazi",
                "bazi-evidence",
                "bazi-timing",
                "bazi-family",
                "bazi-output",
            ],
        ),
        (
            "这个命局为什么身弱",
            "overall",
            "static",
            True,
            ["xuanji-bazi", "bazi-output"],
        ),
    ],
)
def test_golden_normalized_routes(
    user_request: str,
    topic: str,
    mode: str,
    has_snapshot: bool,
    expected: list[str],
) -> None:
    """Natural-language requests document the root Skill's semantic classification."""
    assert user_request
    assert resolve_route(topic, mode, has_snapshot) == expected
