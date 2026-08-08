from pathlib import Path

from typer.testing import CliRunner

from xuanji_bazi.cli import _broken_catalog_references, app

runner = CliRunner()


def test_catalog_lists_version_count_and_skills() -> None:
    result = runner.invoke(app, ["catalog"])

    assert result.exit_code == 0
    assert "0.1.0" in result.stdout
    assert "14" in result.stdout
    assert "xuanji-bazi" in result.stdout
    assert "bazi-health" in result.stdout


def test_install_preview_does_not_write(tmp_path: Path) -> None:
    target = tmp_path / "skills"

    result = runner.invoke(
        app,
        ["install", "generic", "--target", str(target)],
    )

    assert result.exit_code == 0
    assert "PREVIEW" in result.stdout
    assert "APPLIED" not in result.stdout
    assert not target.exists()


def test_install_apply_writes_catalog_skills(tmp_path: Path) -> None:
    target = tmp_path / "skills"

    result = runner.invoke(
        app,
        ["install", "generic", "--target", str(target), "--apply"],
    )

    assert result.exit_code == 0
    assert "APPLIED" in result.stdout
    assert "14" in result.stdout
    assert (target / "xuanji-bazi" / "SKILL.md").is_file()
    assert (target / "bazi-health" / "SKILL.md").is_file()


def test_generic_install_without_target_is_actionable() -> None:
    result = runner.invoke(app, ["install", "generic"])

    assert result.exit_code != 0
    assert "explicit target" in result.stdout


def test_doctor_reports_target_install_state_and_references(
    tmp_path: Path,
) -> None:
    codex_home = tmp_path / "codex-home"

    result = runner.invoke(
        app,
        ["doctor", "--agent", "codex"],
        env={"CODEX_HOME": str(codex_home)},
    )

    assert result.exit_code == 0
    assert "0.1.0" in result.stdout
    assert "14" in result.stdout
    assert str(codex_home / "skills") in result.stdout
    assert "installed: 0" in result.stdout
    assert "missing: 14" in result.stdout
    assert "broken references: 0" in result.stdout


def test_doctor_marks_catalog_paths_outside_source_root_as_broken(
    tmp_path: Path, monkeypatch
) -> None:
    source_root = tmp_path / "skills"
    source_root.mkdir()
    escaped_skill = tmp_path / "outside" / "SKILL.md"
    escaped_skill.parent.mkdir()
    escaped_skill.write_text("# escaped", encoding="utf-8")
    catalog = {
        "version": "0.1.0",
        "skills": [
            {
                "name": "escaped",
                "path": "../outside/SKILL.md",
                "dependencies": [],
            }
        ],
    }
    monkeypatch.setattr("xuanji_bazi.cli.load_catalog", lambda: catalog)
    monkeypatch.setattr("xuanji_bazi.cli.skills_source_root", lambda: source_root)

    issues = _broken_catalog_references()

    assert issues == ["escaped: Skill path escapes source root"]
