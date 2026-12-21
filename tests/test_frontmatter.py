from pathlib import Path

from motion_artist_kit.frontmatter import discover_skills, load_skill, parse_frontmatter

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_all_18_canonical_skills_valid():
    skills, disc_errs = discover_skills(REPO_ROOT / "skills", repo_root=REPO_ROOT)
    assert not disc_errs
    assert len(skills) == 18
    names = [s.name for s in skills]
    assert len(names) == len(set(names))
    for s in skills:
        assert not s.errors, f"{s.directory.name}: {s.errors}"
        assert s.directory.name == s.name
        assert len(s.description) >= 25


def test_malformed_frontmatter_rejected():
    fm, _, errs = parse_frontmatter("# No frontmatter here")
    assert fm is None
    assert errs


def test_duplicate_key_rejected():
    text = "---\nname: foo\nname: bar\ndescription: Valid desc text here.\n---\n# Body\n"
    _, _, errs = parse_frontmatter(text)
    assert any("Duplicate" in e for e in errs)


def test_dir_name_mismatch_rejected(tmp_path: Path):
    d = tmp_path / "wrong-folder"
    d.mkdir()
    (d / "SKILL.md").write_text(
        "---\nname: right-name\ndescription: Use when testing mismatch detection.\n---\n# Body\n",
        encoding="utf-8",
    )
    info = load_skill(d)
    assert any("does not match" in e for e in info.errors)


def test_broken_relative_link_rejected(tmp_path: Path):
    d = tmp_path / "link-test"
    d.mkdir()
    (d / "SKILL.md").write_text(
        "---\nname: link-test\ndescription: Use when testing broken relative links.\n---\nSee [missing](refs/nope.md).\n",
        encoding="utf-8",
    )
    info = load_skill(d)
    assert any("Broken relative link" in e for e in info.errors)
