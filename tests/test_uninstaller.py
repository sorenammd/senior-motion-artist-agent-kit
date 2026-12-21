from pathlib import Path

from motion_artist_kit.installer import install_skills, uninstall_skills

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = REPO_ROOT / "skills"


def test_uninstall_preserves_unrelated_files_and_shared_parent(tmp_path: Path):
    target = tmp_path / "proj" / ".claude" / "skills"
    unrelated = target / "my-own-skill" / "SKILL.md"
    unrelated.parent.mkdir(parents=True)
    unrelated.write_text("# Keep me\n", encoding="utf-8")

    install_skills(skills_root=SKILLS_ROOT, target_root=target, platform="claude", scope="project")
    assert (target / "senior-motion-orchestrator" / "SKILL.md").is_file()

    # Dry-run removes nothing
    rd = uninstall_skills(target_root=target, dry_run=True)
    assert rd.ok
    assert (target / "senior-motion-orchestrator" / "SKILL.md").is_file()

    ru = uninstall_skills(target_root=target)
    assert ru.ok
    assert not (target / "senior-motion-orchestrator").exists()
    assert unrelated.is_file()
    assert unrelated.read_text(encoding="utf-8") == "# Keep me\n"
    assert target.is_dir()


def test_uninstall_preserves_user_modified_skill_without_force(tmp_path: Path):
    target = tmp_path / "skills"
    install_skills(
        skills_root=SKILLS_ROOT,
        target_root=target,
        platform="antigravity",
        scope="user",
        selected_skills=["render-and-delivery"],
    )
    fp = target / "render-and-delivery" / "SKILL.md"
    fp.write_text(fp.read_text(encoding="utf-8") + "\n# edited\n", encoding="utf-8")

    r = uninstall_skills(target_root=target)
    assert r.ok
    assert any(a.action == "KEEP_USER_MODIFIED" for a in r.actions)
    assert fp.is_file()

    r2 = uninstall_skills(target_root=target, force=True)
    assert r2.ok
    assert not fp.exists()


def test_uninstall_refuses_without_manifest(tmp_path: Path):
    target = tmp_path / "unmanaged"
    target.mkdir()
    r = uninstall_skills(target_root=target)
    assert not r.ok
