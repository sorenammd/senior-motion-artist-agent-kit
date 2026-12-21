"""Safe, idempotent, conservative installer/updater/uninstaller for Agent Skills."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from . import KIT_NAME, __version__

MANIFEST_FILENAME = ".motion-artist-kit-manifest.json"
BACKUP_DIRNAME = ".motion-artist-kit-backups"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def _safe_within(root: Path, candidate: Path) -> bool:
    """Prevent path traversal and symlink escapes outside the managed install root."""
    root_r = root.resolve()
    try:
        # Resolve parents even when file doesn't exist yet
        cand_r = candidate.resolve()
    except OSError:
        return False
    if candidate.is_symlink():
        return False
    try:
        cand_r.relative_to(root_r)
        return True
    except ValueError:
        return False


def _load_manifest(target_root: Path) -> dict[str, Any]:
    mf = target_root / MANIFEST_FILENAME
    if not mf.is_file():
        return {
            "kit": KIT_NAME,
            "version": None,
            "platform": None,
            "scope": None,
            "files": {},
            "dirs": [],
        }
    return json.loads(mf.read_text(encoding="utf-8"))


def _save_manifest(target_root: Path, manifest: dict[str, Any]) -> None:
    mf = target_root / MANIFEST_FILENAME
    mf.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


@dataclass
class ActionRecord:
    action: str  # CREATE | UPDATE | SKIP | BACKUP | COLLISION | REMOVE | KEEP_USER_MODIFIED | ERROR
    path: str
    detail: str = ""


@dataclass
class InstallResult:
    ok: bool
    target_root: Path
    dry_run: bool
    actions: list[ActionRecord] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "target_root": str(self.target_root),
            "dry_run": self.dry_run,
            "actions": [a.__dict__ for a in self.actions],
            "errors": self.errors,
        }


def _collect_skill_files(skills_root: Path, selected: list[str] | None) -> tuple[list[tuple[str, Path]], list[str]]:
    available = sorted(p.name for p in skills_root.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    if selected:
        unknown = [s for s in selected if s not in available]
        if unknown:
            return [], [f"Unknown skill(s): {', '.join(unknown)}"]
        chosen = selected
    else:
        chosen = available

    pairs: list[tuple[str, Path]] = []
    for sname in chosen:
        sdir = skills_root / sname
        for fp in sorted(sdir.rglob("*")):
            if fp.is_file() and not fp.name.startswith("."):
                rel = f"{sname}/{fp.relative_to(sdir).as_posix()}"
                pairs.append((rel, fp))
    return pairs, []


def _backup_file(target_root: Path, rel: str, abs_path: Path, ts: str) -> Path:
    dest = target_root / BACKUP_DIRNAME / ts / Path(rel)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(abs_path, dest)
    return dest


def install_skills(
    *,
    skills_root: Path,
    target_root: Path,
    platform: str,
    scope: str,
    selected_skills: list[str] | None = None,
    dry_run: bool = False,
    force: bool = False,
    is_update: bool = False,
) -> InstallResult:
    """Install or update canonical skill directories safely with ownership tracking."""
    target_root = target_root.expanduser().resolve()
    res = InstallResult(ok=True, target_root=target_root, dry_run=dry_run)

    pairs, sel_errs = _collect_skill_files(skills_root, selected_skills)
    if sel_errs:
        res.ok = False
        res.errors.extend(sel_errs)
        return res

    manifest = _load_manifest(target_root)
    owned: dict[str, str] = dict(manifest.get("files", {}))
    owned_dirs: set[str] = set(manifest.get("dirs", []))
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    # Pre-check collisions before touching anything!
    planned_ops: list[tuple[str, str, Path, Path, str]] = []
    for rel, src_path in pairs:
        dest_path = target_root / Path(*rel.split("/"))
        # Refuse symlink targets or traversal outside target_root
        if dest_path.is_symlink() or (dest_path.parent.exists() and not _safe_within(target_root, dest_path)):
            res.ok = False
            msg = f"Unsafe target path (traversal or symlink): {dest_path}"
            res.errors.append(msg)
            res.actions.append(ActionRecord("ERROR", rel, msg))
            continue

        src_hash = sha256_file(src_path)
        if not dest_path.exists():
            planned_ops.append(("CREATE", rel, src_path, dest_path, src_hash))
            res.actions.append(ActionRecord("CREATE", rel, "new kit-owned file"))
        else:
            cur_hash = sha256_file(dest_path)
            if rel not in owned:
                if force:
                    planned_ops.append(("BACKUP_UPDATE", rel, src_path, dest_path, src_hash))
                    res.actions.append(ActionRecord("BACKUP", rel, "unowned file backed up (--force)"))
                    res.actions.append(ActionRecord("UPDATE", rel, "overwritten via --force"))
                else:
                    res.ok = False
                    res.errors.append(
                        f"Collision with unowned file '{dest_path}'. Use --force or an alternate --target."
                    )
                    res.actions.append(ActionRecord("COLLISION", rel, "unowned existing file"))
            else:
                recorded_hash = owned[rel]
                if cur_hash == src_hash:
                    res.actions.append(ActionRecord("SKIP", rel, "already up to date"))
                elif cur_hash != recorded_hash and not force:
                    # Preserve local user modifications unless --force!
                    res.actions.append(
                        ActionRecord("KEEP_USER_MODIFIED", rel, "user-edited kit file preserved; pass --force to replace")
                    )
                else:
                    planned_ops.append(("BACKUP_UPDATE", rel, src_path, dest_path, src_hash))
                    res.actions.append(ActionRecord("BACKUP", rel, "previous version backed up"))
                    res.actions.append(ActionRecord("UPDATE", rel, "updated to kit " + __version__))

    if not res.ok:
        return res

    if dry_run:
        return res

    target_root.mkdir(parents=True, exist_ok=True)
    for op, rel, src_path, dest_path, src_hash in planned_ops:
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        # Track only directories strictly inside target_root
        cur_d = dest_path.parent
        while cur_d != target_root and target_root in cur_d.parents:
            owned_dirs.add(cur_d.relative_to(target_root).as_posix())
            cur_d = cur_d.parent
        if op == "BACKUP_UPDATE" and dest_path.exists():
            _backup_file(target_root, rel, dest_path, ts)
        shutil.copy2(src_path, dest_path)
        owned[rel] = src_hash

    manifest.update(
        {
            "kit": KIT_NAME,
            "version": __version__,
            "platform": platform,
            "scope": scope,
            "updated_at": ts,
            "mode": "update" if is_update else "install",
            "files": owned,
            "dirs": sorted(owned_dirs),
        }
    )
    _save_manifest(target_root, manifest)
    return res


def uninstall_skills(
    *,
    target_root: Path,
    selected_skills: list[str] | None = None,
    dry_run: bool = False,
    force: bool = False,
) -> InstallResult:
    """Conservatively remove only files/directories owned by this kit."""
    target_root = target_root.expanduser().resolve()
    res = InstallResult(ok=True, target_root=target_root, dry_run=dry_run)
    mf = target_root / MANIFEST_FILENAME
    if not mf.is_file():
        res.ok = False
        res.errors.append(f"No ownership manifest found at {mf}; refusing to remove unowned files.")
        return res

    manifest = _load_manifest(target_root)
    owned: dict[str, str] = dict(manifest.get("files", {}))
    owned_dirs: list[str] = list(manifest.get("dirs", []))

    to_remove: list[tuple[str, Path]] = []
    remaining_owned: dict[str, str] = {}

    for rel, rec_hash in sorted(owned.items()):
        skill_top = rel.split("/", 1)[0]
        if selected_skills and skill_top not in selected_skills:
            remaining_owned[rel] = rec_hash
            continue

        fp = target_root / Path(*rel.split("/"))
        if fp.is_symlink() or not _safe_within(target_root, fp):
            res.ok = False
            res.errors.append(f"Refusing to remove unsafe path: {fp}")
            remaining_owned[rel] = rec_hash
            continue
        if not fp.exists():
            res.actions.append(ActionRecord("SKIP", rel, "already absent"))
            continue
        cur_hash = sha256_file(fp)
        if cur_hash != rec_hash and not force:
            res.actions.append(
                ActionRecord("KEEP_USER_MODIFIED", rel, "modified after install; pass --force to delete")
            )
            remaining_owned[rel] = rec_hash
            continue
        to_remove.append((rel, fp))
        res.actions.append(ActionRecord("REMOVE", rel, "kit-owned file"))

    if dry_run:
        return res

    for _, fp in to_remove:
        fp.unlink()

    # Remove ONLY empty owned subdirectories deepest-first; NEVER remove target_root itself!
    remaining_dirs: list[str] = []
    for drel in sorted(owned_dirs, key=lambda x: x.count("/"), reverse=True):
        dp = target_root / Path(*drel.split("/"))
        if dp.is_dir() and _safe_within(target_root, dp):
            try:
                if not any(dp.iterdir()):
                    dp.rmdir()
                    res.actions.append(ActionRecord("REMOVE", drel + "/", "empty kit-owned directory"))
                else:
                    remaining_dirs.append(drel)
            except OSError:
                remaining_dirs.append(drel)

    if remaining_owned:
        manifest["files"] = remaining_owned
        manifest["dirs"] = sorted(remaining_dirs)
        _save_manifest(target_root, manifest)
    else:
        mf.unlink(missing_ok=True)
        res.actions.append(ActionRecord("REMOVE", MANIFEST_FILENAME, "ownership manifest cleared"))

    return res


def inspect_install(target_root: Path) -> dict[str, Any]:
    target_root = target_root.expanduser().resolve()
    mf = target_root / MANIFEST_FILENAME
    if not mf.is_file():
        return {"installed": False, "target_root": str(target_root)}
    m = _load_manifest(target_root)
    files = m.get("files", {})
    present = 0
    modified = 0
    for rel, rec_hash in files.items():
        fp = target_root / Path(*rel.split("/"))
        if fp.is_file():
            present += 1
            if sha256_file(fp) != rec_hash:
                modified += 1
    skills = sorted({rel.split("/", 1)[0] for rel in files})
    return {
        "installed": True,
        "target_root": str(target_root),
        "version": m.get("version"),
        "platform": m.get("platform"),
        "scope": m.get("scope"),
        "skill_count": len(skills),
        "owned_files": len(files),
        "present_files": present,
        "user_modified_files": modified,
        "skills": skills,
    }
