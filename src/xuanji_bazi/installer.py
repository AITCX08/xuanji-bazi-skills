"""Plan and apply catalog-scoped Skill installations."""

import shutil
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from xuanji_bazi.catalog import load_catalog, skills_source_root
from xuanji_bazi.paths import target_skills_dir


@dataclass(frozen=True)
class InstallAction:
    """One catalog Skill copy planned for an Agent target."""

    name: str
    source: Path
    destination: Path


@dataclass(frozen=True)
class InstallResult:
    """One successfully applied Skill copy and its optional backup."""

    name: str
    destination: Path
    backup: Path | None


def _catalog_skill_source(root: Path, item: dict) -> tuple[str, Path]:
    name = item.get("name")
    relative_skill_file = item.get("path")
    if not isinstance(name, str) or not name or Path(name).name != name:
        raise ValueError(f"unsafe catalog Skill name: {name!r}")
    if not isinstance(relative_skill_file, str):
        raise ValueError(f"catalog Skill {name!r} has no path")

    resolved_root = root.resolve()
    skill_file = (resolved_root / relative_skill_file).resolve()
    if not skill_file.is_relative_to(resolved_root):
        raise ValueError(f"catalog Skill path escapes source root: {relative_skill_file}")
    if not skill_file.is_file() or skill_file.name != "SKILL.md":
        raise ValueError(f"catalog Skill file is missing: {relative_skill_file}")

    source = skill_file.parent
    if source.name != name:
        raise ValueError(f"catalog Skill name/path mismatch: {name!r}")
    return name, source


def plan_install(agent: str, target: Path | None = None) -> list[InstallAction]:
    """Build a dry-run install plan without creating target files."""
    destination_root = target_skills_dir(agent, target)
    source_root = skills_source_root()
    actions = []
    for item in load_catalog()["skills"]:
        name, source = _catalog_skill_source(source_root, item)
        actions.append(
            InstallAction(
                name=name,
                source=source,
                destination=destination_root / name,
            )
        )
    return actions


def _backup_path(destination: Path, timestamp: str) -> Path:
    backup = destination.with_name(f"{destination.name}.bak-{timestamp}")
    if backup.exists():
        raise FileExistsError(f"backup already exists: {backup}")
    return backup


def apply_install(actions: Iterable[InstallAction]) -> list[InstallResult]:
    """Apply a precomputed plan, backing up each existing Skill first."""
    action_list = list(actions)
    for action in action_list:
        if not action.source.is_dir() or not (action.source / "SKILL.md").is_file():
            raise FileNotFoundError(f"Skill source is missing: {action.source}")

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    results = []
    for action in action_list:
        action.destination.parent.mkdir(parents=True, exist_ok=True)
        backup = None
        if action.destination.exists():
            backup = _backup_path(action.destination, timestamp)
            action.destination.rename(backup)
        try:
            shutil.copytree(action.source, action.destination)
        except Exception:
            if action.destination.is_symlink() or action.destination.is_file():
                action.destination.unlink()
            elif action.destination.is_dir():
                shutil.rmtree(action.destination)
            if backup is not None:
                backup.rename(action.destination)
            raise
        results.append(
            InstallResult(
                name=action.name,
                destination=action.destination,
                backup=backup,
            )
        )
    return results
