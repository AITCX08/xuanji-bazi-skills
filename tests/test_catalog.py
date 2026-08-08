from xuanji_bazi.catalog import load_catalog, skills_source_root


def test_catalog_names_and_paths_are_unique() -> None:
    catalog = load_catalog()
    skills = catalog["skills"]
    names = [item["name"] for item in skills]
    paths = [item["path"] for item in skills]
    assert len(names) == len(set(names)) == 14
    assert len(paths) == len(set(paths)) == 14


def test_all_catalog_skill_paths_exist() -> None:
    root = skills_source_root()
    for item in load_catalog()["skills"]:
        assert (root / item["path"]).is_file(), item["path"]
