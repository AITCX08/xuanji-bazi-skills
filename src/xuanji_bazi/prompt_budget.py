"""Measure the Markdown context loaded by a normalized Skill route."""

from __future__ import annotations

import re
from pathlib import Path

from xuanji_bazi.catalog import load_catalog, skills_source_root
from xuanji_bazi.router import resolve_route

_MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)]+\.md)(?:#[^)]+)?\)")


def _catalog_paths() -> dict[str, Path]:
    """Return catalogued Skill names mapped to their SKILL.md files."""
    root = skills_source_root()
    return {
        skill["name"]: root / skill["path"]
        for skill in load_catalog()["skills"]
    }


def _direct_markdown_references(skill_path: Path) -> set[Path]:
    """Return existing local Markdown files linked directly from one Skill file."""
    root = skills_source_root().resolve()
    references: set[Path] = set()
    for link in _MARKDOWN_LINK.findall(skill_path.read_text(encoding="utf-8")):
        candidate = (skill_path.parent / link).resolve()
        if candidate.is_relative_to(root) and candidate.is_file():
            references.add(candidate)
    return references


def skill_size(skill_name: str) -> int:
    """Return a catalogued Skill's UTF-8 character count without its references."""
    try:
        skill_path = _catalog_paths()[skill_name]
    except KeyError as error:
        raise ValueError(f"Unknown Skill: {skill_name}") from error
    return len(skill_path.read_text(encoding="utf-8"))


def route_size(topic: str, mode: str, has_snapshot: bool) -> int:
    """Return unique UTF-8 characters loaded by a route and direct references."""
    catalog_paths = _catalog_paths()
    route = resolve_route(topic, mode, has_snapshot)
    route_paths = {catalog_paths[name].resolve() for name in route}
    reference_paths = {
        reference
        for skill_path in route_paths
        for reference in _direct_markdown_references(skill_path)
    }
    return sum(len(path.read_text(encoding="utf-8")) for path in route_paths | reference_paths)
