"""Resolve supported Agent Skill installation targets."""

import os
from pathlib import Path


def target_skills_dir(agent: str, target: Path | None = None) -> Path:
    """Return the Skill directory for an Agent without creating it."""
    if agent == "codex":
        configured_home = os.environ.get("CODEX_HOME")
        codex_home = (
            Path(configured_home).expanduser()
            if configured_home
            else Path.home() / ".codex"
        )
        return codex_home / "skills"
    if agent == "claude-code":
        return Path.home() / ".claude" / "skills"
    if agent == "generic" and target is not None:
        return target.expanduser().resolve()
    if agent == "generic":
        raise ValueError("generic install requires an explicit target")
    raise ValueError(f"unsupported agent: {agent}")
