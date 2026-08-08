"""Resolve a user request into the layered Skill modules it needs."""

TOPIC_SKILLS = {
    "relationship": "bazi-relationship",
    "career": "bazi-career",
    "wealth": "bazi-wealth",
    "family": "bazi-family",
    "children": "bazi-children",
    "education": "bazi-education",
    "residence": "bazi-residence",
    "social": "bazi-social",
    "health": "bazi-health",
}

MODES = {"initial", "static", "timing", "calibration"}


def resolve_route(topic: str, mode: str, has_snapshot: bool) -> list[str]:
    """Return ordered Skill names for a validated request route."""
    if topic != "overall" and topic not in TOPIC_SKILLS:
        raise ValueError(f"Unknown topic: {topic}")
    if mode not in MODES:
        raise ValueError(f"Unknown mode: {mode}")

    modules = ["xuanji-bazi"]
    if mode == "initial" or not has_snapshot:
        modules.append("bazi-base")
    if topic != "overall":
        modules.append("bazi-evidence")
    if mode in {"timing", "calibration"}:
        if "bazi-evidence" not in modules:
            modules.append("bazi-evidence")
        modules.append("bazi-timing")
    if topic != "overall":
        modules.append(TOPIC_SKILLS[topic])
    modules.append("bazi-output")
    return modules
