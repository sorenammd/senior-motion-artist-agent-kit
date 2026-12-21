"""Reproducible source and native plugin packager with SHA-256 checksums."""
from __future__ import annotations

import hashlib
import shutil
import tarfile
import zipfile
from pathlib import Path

from . import KIT_NAME, __version__
from .adapters import ADAPTERS

EXCLUDE_PARTS = {
    ".git",
    "dist",
    "build",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".venv",
    "venv",
}
EXCLUDE_SUFFIXES = {".pyc", ".pyo", ".blend", ".mp4", ".mov", ".exr", ".zip", ".tar.gz", ".sha256"}


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _should_include(rel: Path) -> bool:
    if any(part in EXCLUDE_PARTS for part in rel.parts):
        return False
    if any(str(rel).endswith(sfx) for sfx in EXCLUDE_SUFFIXES):
        return False
    if rel.name.startswith(".env"):
        return False
    return True


def build_plugin_dir(repo_root: Path, platform: str, out_dir: Path) -> Path:
    """Assemble a clean standalone plugin directory from canonical skills + adapter manifest."""
    adapter = ADAPTERS[platform]
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    adapter_src = repo_root / "adapters" / adapter.adapter_dir
    for fp in sorted(adapter_src.rglob("*")):
        if fp.is_file():
            dest = out_dir / fp.relative_to(adapter_src)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(fp, dest)

    # Copy canonical single-source-of-truth skills into the plugin bundle
    shutil.copytree(repo_root / "skills", out_dir / "skills")
    for extra in ("LICENSE", "VERSION"):
        ef = repo_root / extra
        if ef.is_file():
            shutil.copy2(ef, out_dir / extra)
    return out_dir


def _zip_dir(src_dir: Path, out_zip: Path) -> Path:
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fp in sorted(src_dir.rglob("*")):
            if fp.is_file():
                info = zipfile.ZipInfo(fp.relative_to(src_dir).as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                zf.writestr(info, fp.read_bytes())
    return out_zip


def build_release_packages(repo_root: Path, dist_dir: Path | None = None) -> dict:
    """Build source tarball, source zip, native plugin zips, and SHA256SUMS.txt."""
    dist = (dist_dir or (repo_root / "dist")).resolve()
    dist.mkdir(parents=True, exist_ok=True)
    stem = f"{KIT_NAME}-{__version__}"

    artifacts: list[Path] = []

    # 1. Clean source .tar.gz and .zip
    src_tgz = dist / f"{stem}.tar.gz"
    src_zip = dist / f"{stem}.zip"
    files = sorted(
        fp for fp in repo_root.rglob("*") if fp.is_file() and _should_include(fp.relative_to(repo_root))
    )

    with tarfile.open(src_tgz, "w:gz") as tf:
        for fp in files:
            rel = fp.relative_to(repo_root).as_posix()
            ti = tarfile.TarInfo(name=f"{stem}/{rel}")
            data = fp.read_bytes()
            ti.size = len(data)
            ti.mtime = 1767225600  # 2026-01-01T00:00:00Z reproducible mtime
            ti.mode = 0o755 if fp.suffix == ".py" and rel.startswith("scripts/") else 0o644
            import io
            tf.addfile(ti, io.BytesIO(data))
    artifacts.append(src_tgz)

    with zipfile.ZipFile(src_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fp in files:
            rel = fp.relative_to(repo_root).as_posix()
            info = zipfile.ZipInfo(f"{stem}/{rel}", date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, fp.read_bytes())
    artifacts.append(src_zip)

    # 2. Native plugin bundles (staged + zipped) from single canonical skills/ source
    plugins_stage = dist / "plugins"
    for pid in ADAPTERS:
        pdir = build_plugin_dir(repo_root, pid, plugins_stage / pid)
        pzip = dist / f"{KIT_NAME}-{pid}-plugin-{__version__}.zip"
        _zip_dir(pdir, pzip)
        artifacts.append(pzip)

    # 3. SHA256SUMS.txt
    sums_lines = [f"{_sha256(a)}  {a.name}" for a in artifacts]
    sums_file = dist / "SHA256SUMS.txt"
    sums_file.write_text("\n".join(sums_lines) + "\n", encoding="utf-8")

    return {
        "version": __version__,
        "dist_dir": str(dist),
        "artifacts": [{"name": a.name, "size_bytes": a.stat().st_size, "sha256": _sha256(a)} for a in artifacts],
        "checksums_file": str(sums_file),
    }
