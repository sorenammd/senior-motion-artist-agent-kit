from pathlib import Path
import pytest

from motion_artist_kit.adapters import resolve_skills_target
from motion_artist_kit.installer import inspect_install, install_skills

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = REPO_ROOT / "skills"


@pytest.mark.parametrize("platform,scope,expected_tail", [
    ("antigravity", "project", (".agents", "skills")),
    ("antigravity", "user", (".gemini", "config", "skills")),
    ("codex", "project", (".agents", "skills")),
    ("codex", "user", (".codex", "skills")),
    ("claude", "project", (".claude", "skills")),
    ("claude", "user", (".claude", "skills")),
])
def test_resolve_paths_isolated(tmp_path: Path, platform: str, scope: str, expected_tail: tuple[str, ...]):
    target = resolve_skills_target(platform, scope, home_dir=tmp_path / "home", project_dir=tmp_path / "proj")
    base = (tmp_path / "proj") if scope == "project" else (tmp_path / "home")
    assert target == base.joinpath(*expected_tail).resolve()


def test_dry_run_makes_no_changes(tmp_path: Path):
    target = tmp_path / "proj" / ".claude" / "skills"
    res = install_skills(
        skills_root=SKILLS_ROOT,
        target_root=target,
        platform="claude",
        scope="project",
        dry_run=True,
    )
    assert res.ok
    assert not target.exists()
    assert sum(1 for a in res.actions if a.action == "CREATE") == 18


def test_install_idempotent_and_subset(tmp_path: Path):
    target = tmp_path / "proj" / ".agents" / "skills"
    subset = ["rig-capability-discovery", "interaction-stress-test"]
    r1 = install_skills(
        skills_root=SKILLS_ROOT, target_root=target, platform="antigravity", scope="project", selected_skills=subset
    )
    assert r1.ok
    info = inspect_install(target)
    assert info["installed"] and info["skill_count"] == 2

    # Second run skips unchanged files cleanly
    r2 = install_skills(
        skills_root=SKILLS_ROOT, target_root=target, platform="antigravity", scope="project", selected_skills=subset
    )
    assert r2.ok
    assert all(a.action == "SKIP" for a in r2.actions)


def test_collision_blocked_without_force_and_backed_up_with_force(tmp_path: Path):
    target = tmp_path / "skills"
    collide = target / "rig-capability-discovery" / "SKILL.md"
    collide.parent.mkdir(parents=True)
    collide.write_text("# Unowned user skill\n", encoding="utf-8")

    r_block = install_skills(
        skills_root=SKILLS_ROOT,
        target_root=target,
        platform="codex",
        scope="user",
        selected_skills=["rig-capability-discovery"],
    )
    assert not r_block.ok
    assert any(a.action == "COLLISION" for a in r_block.actions)
    assert collide.read_text(encoding="utf-8") == "# Unowned user skill\n"

    r_force = install_skills(
        skills_root=SKILLS_ROOT,
        target_root=target,
        platform="codex",
        scope="user",
        selected_skills=["rig-capability-discovery"],
        force=True,
    )
    assert r_force.ok
    assert any(a.action == "BACKUP" for a in r_force.actions)
    backups = list((target / ".motion-artist-kit-backups").rglob("SKILL.md"))
    assert len(backups) == 1
    assert backups[0].read_text(encoding="utf-8") == "# Unowned user skill\n"


def test_user_edits_preserved_on_update_without_force(tmp_path: Path):
    target = tmp_path / "skills"
    install_skills(
        skills_root=SKILLS_ROOT,
        target_root=target,
        platform="claude",
        scope="user",
        selected_skills=["scoped-motion-repair"],
    )
    skill_md = target / "scoped-motion-repair" / "SKILL.md"
    custom = skill_md.read_text(encoding="utf-8") + "\n# My local note\n"
    skill_md.write_text(custom, encoding="utf-8")

    r_upd = install_skills(
        skills_root=SKILLS_ROOT,
        target_root=target,
        platform="claude",
        scope="user",
        selected_skills=["scoped-motion-repair"],
        is_update=True,
    )
    assert r_upd.ok
    assert any(a.action == "KEEP_USER_MODIFIED" for a in r_upd.actions)
    assert "# My local note" in skill_md.read_text(encoding="utf-8")


def test_symlink_target_rejected(tmp_path: Path):
    outside = tmp_path / "outside.md"
    outside.write_text("do not touch", encoding="utf-8")
    target = tmp_path / "skills"
    sd = target / "scoped-motion-repair"
    sd.mkdir(parents=True)
    link = sd / "SKILL.md"
    try:
        link.symlink_to(outside)
    except OSError:
        pytest.skip("symlinks unavailable on this platform")
    r = install_skills(
        skills_root=SKILLS_ROOT,
        target_root=target,
        platform="claude",
        scope="project",
        selected_skills=["scoped-motion-repair"],
        force=True,
    )
    assert not r.ok
    assert outside.read_text(encoding="utf-8") == "do not touch"
