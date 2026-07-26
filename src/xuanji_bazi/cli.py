"""Command-line interface for catalog inspection and safe installation."""

from pathlib import Path
from typing import Annotated

import typer

from xuanji_bazi.catalog import load_catalog, skills_source_root
from xuanji_bazi.installer import apply_install, plan_install
from xuanji_bazi.paths import target_skills_dir

app = typer.Typer(no_args_is_help=True, help="玄机八字 Skills 管理工具")


def _broken_catalog_references() -> list[str]:
    catalog = load_catalog()
    source_root = skills_source_root().resolve()
    entries = catalog["skills"]
    names = {item.get("name") for item in entries}
    broken = []
    for item in entries:
        name = item.get("name", "<unknown>")
        path = item.get("path")
        if not isinstance(path, str):
            broken.append(f"{name}: missing Skill path")
        else:
            resolved_path = (source_root / path).resolve()
            if not resolved_path.is_relative_to(source_root):
                broken.append(f"{name}: Skill path escapes source root")
            elif not resolved_path.is_file():
                broken.append(f"{name}: missing Skill path")
        for dependency in item.get("dependencies", []):
            if dependency not in names:
                broken.append(f"{name}: missing dependency {dependency}")
    return broken


@app.command("catalog")
def catalog_command() -> None:
    """List the bundled Skill catalog."""
    catalog = load_catalog()
    skills = catalog["skills"]
    typer.echo(f"catalog version: {catalog['version']}")
    typer.echo(f"Skill count: {len(skills)}")
    for item in skills:
        typer.echo(f"- {item['name']} [{item['layer']}]")


@app.command()
def doctor(
    agent: Annotated[str, typer.Option("--agent", help="codex、claude-code 或 generic")],
    target: Annotated[
        Path | None,
        typer.Option("--target", help="generic 的显式 Skills 目录"),
    ] = None,
) -> None:
    """Report target state and catalog reference integrity."""
    try:
        destination_root = target_skills_dir(agent, target)
    except ValueError as error:
        typer.echo(f"ERROR: {error}")
        raise typer.Exit(code=2) from error

    catalog = load_catalog()
    names = [item["name"] for item in catalog["skills"]]
    installed = [name for name in names if (destination_root / name / "SKILL.md").is_file()]
    missing = [name for name in names if name not in installed]
    broken = _broken_catalog_references()

    typer.echo(f"catalog version: {catalog['version']}")
    typer.echo(f"Skill count: {len(names)}")
    typer.echo(f"target: {destination_root}")
    typer.echo(f"installed: {len(installed)}")
    typer.echo(f"missing: {len(missing)}")
    typer.echo(f"broken references: {len(broken)}")
    if installed:
        typer.echo(f"installed Skills: {', '.join(installed)}")
    if missing:
        typer.echo(f"missing Skills: {', '.join(missing)}")
    for issue in broken:
        typer.echo(f"BROKEN: {issue}")


@app.command()
def install(
    agent: Annotated[str, typer.Argument(help="codex、claude-code 或 generic")],
    target: Annotated[
        Path | None,
        typer.Option("--target", help="generic 的显式 Skills 目录"),
    ] = None,
    apply_changes: Annotated[
        bool,
        typer.Option("--apply", help="实际写入；缺省仅预览"),
    ] = False,
) -> None:
    """Preview or apply a catalog-scoped Skill installation."""
    try:
        actions = plan_install(agent, target)
    except (ValueError, FileNotFoundError, RuntimeError) as error:
        typer.echo(f"ERROR: {error}")
        raise typer.Exit(code=2) from error

    if not apply_changes:
        typer.echo(f"PREVIEW: {len(actions)} Skills")
        for action in actions:
            typer.echo(f"- {action.name} -> {action.destination}")
        return

    results = apply_install(actions)
    typer.echo(f"APPLIED: {len(results)} Skills")
    for result in results:
        detail = f"- {result.name} -> {result.destination}"
        if result.backup is not None:
            detail += f" (backup: {result.backup})"
        typer.echo(detail)


if __name__ == "__main__":
    app()
