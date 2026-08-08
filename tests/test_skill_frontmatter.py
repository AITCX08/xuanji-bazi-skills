from pathlib import Path

import yaml


def parse_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n")
    _, header, _ = text.split("---", 2)
    return yaml.safe_load(header)


def test_all_skills_have_name_and_description() -> None:
    root = Path(__file__).resolve().parents[1] / "skills"
    paths = sorted(root.glob("*/SKILL.md"))
    assert len(paths) == 14
    for path in paths:
        metadata = parse_frontmatter(path)
        assert metadata["name"] == path.parent.name
        assert metadata["description"].strip()
