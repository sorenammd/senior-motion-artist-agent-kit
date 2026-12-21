import hashlib
import tarfile
import zipfile
from pathlib import Path

from motion_artist_kit.packager import build_release_packages

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_package_builds_clean_archives_and_checksums(tmp_path: Path):
    report = build_release_packages(REPO_ROOT, dist_dir=tmp_path)
    names = {a["name"] for a in report["artifacts"]}
    assert "senior-motion-artist-agent-kit-1.0.0.tar.gz" in names
    assert "senior-motion-artist-agent-kit-1.0.0.zip" in names
    assert "senior-motion-artist-agent-kit-antigravity-plugin-1.0.0.zip" in names
    assert "senior-motion-artist-agent-kit-codex-plugin-1.0.0.zip" in names
    assert "senior-motion-artist-agent-kit-claude-plugin-1.0.0.zip" in names

    # Checksums verify
    sums_text = Path(report["checksums_file"]).read_text(encoding="utf-8").strip().splitlines()
    assert len(sums_text) == 5
    for line in sums_text:
        expected, fname = line.split()
        actual = hashlib.sha256((tmp_path / fname).read_bytes()).hexdigest()
        assert actual == expected

    # Verify source archive excludes secrets/renders/git
    src_zip = tmp_path / "senior-motion-artist-agent-kit-1.0.0.zip"
    with zipfile.ZipFile(src_zip) as zf:
        znames = zf.namelist()
        assert not any(n.endswith((".blend", ".mp4", ".env")) or "/.git/" in n for n in znames)

    # Verify tarball opens cleanly and includes skills + LICENSE
    src_tgz = tmp_path / "senior-motion-artist-agent-kit-1.0.0.tar.gz"
    with tarfile.open(src_tgz, "r:gz") as tf:
        tnames = tf.getnames()
        assert any(n.endswith("/LICENSE") for n in tnames)
        assert sum(1 for n in tnames if n.endswith("/SKILL.md")) == 18

    # Verify Claude plugin zip contains .claude-plugin/plugin.json + 18 skills
    with zipfile.ZipFile(tmp_path / "senior-motion-artist-agent-kit-claude-plugin-1.0.0.zip") as zf:
        cnames = set(zf.namelist())
        assert ".claude-plugin/plugin.json" in cnames
        assert sum(1 for n in cnames if n.startswith("skills/") and n.endswith("/SKILL.md")) == 18
