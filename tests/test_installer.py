import re
from pathlib import Path

import pytest

from xuanji_bazi.catalog import load_catalog
from xuanji_bazi.installer import apply_install, plan_install
from xuanji_bazi.paths import target_skills_dir


def test_codex_target_uses_codex_home_environment(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    codex_home = tmp_path / "codex-home"
    monkeypatch.setenv("CODEX_HOME", str(codex_home))

    assert target_skills_dir("codex") == codex_home / "skills"


def test_codex_target_falls_back_to_dot_codex(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("CODEX_HOME", raising=False)
    monkeypatch.setattr(Path, "home", lambda: tmp_path)

    assert target_skills_dir("codex") == tmp_path / ".codex" / "skills"


def test_claude_code_target_uses_home_directory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(Path, "home", lambda: tmp_path)

    assert target_skills_dir("claude-code") == tmp_path / ".claude" / "skills"


def test_generic_target_must_be_explicit() -> None:
    with pytest.raises(ValueError, match="explicit target"):
        target_skills_dir("generic")


def test_dry_run_plans_catalog_skills_without_writing(tmp_path: Path) -> None:
    target = tmp_path / "agent-skills"

    actions = plan_install("generic", target)

    expected_names = [item["name"] for item in load_catalog()["skills"]]
    assert [action.name for action in actions] == expected_names
    assert [action.destination for action in actions] == [
        target.resolve() / name for name in expected_names
    ]
    assert not target.exists()


def test_apply_copies_all_catalog_skills(tmp_path: Path) -> None:
    target = tmp_path / "agent-skills"

    applied = apply_install(plan_install("generic", target))

    expected_names = [item["name"] for item in load_catalog()["skills"]]
    assert [result.name for result in applied] == expected_names
    assert len(expected_names) == 14
    for name in expected_names:
        assert (target / name / "SKILL.md").is_file()


def test_apply_backs_up_existing_skill_with_utc_timestamp(tmp_path: Path) -> None:
    target = tmp_path / "agent-skills"
    existing = target / "xuanji-bazi"
    existing.mkdir(parents=True)
    (existing / "user-note.txt").write_text("preserve me", encoding="utf-8")

    apply_install(plan_install("generic", target))

    backups = list(target.glob("xuanji-bazi.bak-*"))
    assert len(backups) == 1
    assert re.fullmatch(r"xuanji-bazi\.bak-\d{8}T\d{6}Z", backups[0].name)
    assert (backups[0] / "user-note.txt").read_text(encoding="utf-8") == "preserve me"
    assert (existing / "SKILL.md").is_file()


def test_apply_restores_existing_skill_when_copy_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    target = tmp_path / "agent-skills"
    existing = target / "xuanji-bazi"
    existing.mkdir(parents=True)
    (existing / "user-note.txt").write_text("preserve me", encoding="utf-8")
    action = plan_install("generic", target)[0]

    def fail_after_partial_copy(source: Path, destination: Path) -> None:
        destination.mkdir()
        (destination / "partial.txt").write_text(str(source), encoding="utf-8")
        raise OSError("simulated copy failure")

    monkeypatch.setattr("xuanji_bazi.installer.shutil.copytree", fail_after_partial_copy)

    with pytest.raises(OSError, match="simulated copy failure"):
        apply_install([action])

    assert (existing / "user-note.txt").read_text(encoding="utf-8") == "preserve me"
    assert not (existing / "partial.txt").exists()
    assert list(target.glob("xuanji-bazi.bak-*")) == []
