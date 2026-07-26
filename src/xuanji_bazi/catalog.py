"""Load the Skill catalog from source checkout or installed wheel data."""

from importlib.resources import files
from pathlib import Path

import yaml


def skills_source_root() -> Path:
    """Find the source Skills directory, falling back to packaged data."""
    development_root = Path(__file__).resolve().parents[2] / "skills"
    if development_root.is_dir():
        return development_root

    bundled_root = Path(str(files("xuanji_bazi").joinpath("skill_data")))
    if bundled_root.is_dir():
        return bundled_root
    raise RuntimeError("bundled Skill data is missing")


def load_catalog(path: Path | None = None) -> dict:
    """Return the parsed catalog, optionally from an explicit file path."""
    catalog_path = path or skills_source_root() / "catalog.yaml"
    return yaml.safe_load(catalog_path.read_text(encoding="utf-8"))
