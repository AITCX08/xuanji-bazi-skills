from xuanji_bazi.catalog import load_catalog


def test_catalog_names_and_paths_are_unique() -> None:
    catalog = load_catalog()
    skills = catalog["skills"]
    names = [item["name"] for item in skills]
    paths = [item["path"] for item in skills]
    assert len(names) == len(set(names)) == 13
    assert len(paths) == len(set(paths)) == 13
