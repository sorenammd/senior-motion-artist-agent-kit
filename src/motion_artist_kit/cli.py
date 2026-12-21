"""CLI entrypoint for Senior Motion Artist Agent Kit."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from . import KIT_NAME, __version__
from .adapters import ADAPTERS, resolve_skills_target, validate_adapter_manifests
from .frontmatter import check_markdown_links, discover_skills
from .installer import inspect_install, install_skills, uninstall_skills
from .packager import build_release_packages
from .schema_check import validate_schemas_and_samples


def find_repo_root(explicit: Path | None = None) -> Path:
    if explicit is not None:
        return explicit.expanduser().resolve()
    cand = Path(__file__).resolve().parents[2]
    if (cand / "skills").is_dir():
        return cand
    return Path.cwd().resolve()


def cmd_validate(args: argparse.Namespace) -> int:
    root = find_repo_root(args.root)
    skills, disc_errs = discover_skills(root / "skills", repo_root=root)
    errors: list[str] = list(disc_errs)
    warnings: list[str] = []
    for sk in skills:
        for e in sk.errors:
            errors.append(f"[{sk.directory.name}] {e}")
        for w in sk.warnings:
            warnings.append(f"[{sk.directory.name}] {w}")

    errors.extend(validate_schemas_and_samples(root))
    errors.extend(validate_adapter_manifests(root))

    md_docs = [root / "README.md"] + sorted((root / "docs").glob("*.md")) if (root / "docs").is_dir() else [root / "README.md"]
    errors.extend(check_markdown_links(md_docs, root))

    report = {
        "kit": KIT_NAME,
        "version": __version__,
        "root": str(root),
        "skill_count": len(skills),
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
        "status": "pass" if not errors else "fail",
    }
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Validated {len(skills)} skills at {root}: {report['status'].upper()} ({len(errors)} errors, {len(warnings)} warnings)")
        for e in errors:
            print(f"  ERROR: {e}")
        for w in warnings:
            print(f"  WARN:  {w}")
    return 0 if not errors else 1


def cmd_list(args: argparse.Namespace) -> int:
    root = find_repo_root(args.root)
    skills, errs = discover_skills(root / "skills")
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps([{"name": s.name, "description": s.description} for s in skills], indent=2))
    else:
        print(f"{KIT_NAME} v{__version__} — {len(skills)} canonical skills:")
        for s in skills:
            print(f"  - {s.name}: {s.description}")
    return 0


def cmd_install_or_update(args: argparse.Namespace, is_update: bool) -> int:
    root = find_repo_root(args.root)
    target = resolve_skills_target(
        args.platform,
        args.scope,
        home_dir=args.home,
        project_dir=args.project,
        target_dir=args.target,
    )
    selected = [s.strip() for s in args.skills.split(",") if s.strip()] if args.skills else None
    res = install_skills(
        skills_root=root / "skills",
        target_root=target,
        platform=args.platform,
        scope=args.scope,
        selected_skills=selected,
        dry_run=args.dry_run,
        force=args.force,
        is_update=is_update,
    )
    if args.json:
        print(json.dumps(res.to_dict(), indent=2))
    else:
        verb = "UPDATE" if is_update else "INSTALL"
        mode = " (DRY-RUN)" if args.dry_run else ""
        print(f"{verb}{mode} platform={args.platform} scope={args.scope} target={target}")
        for a in res.actions:
            print(f"  [{a.action}] {a.path}" + (f" — {a.detail}" if a.detail else ""))
        for e in res.errors:
            print(f"  ERROR: {e}", file=sys.stderr)
    return 0 if res.ok else 1


def cmd_uninstall(args: argparse.Namespace) -> int:
    target = resolve_skills_target(
        args.platform,
        args.scope,
        home_dir=args.home,
        project_dir=args.project,
        target_dir=args.target,
    )
    selected = [s.strip() for s in args.skills.split(",") if s.strip()] if args.skills else None
    res = uninstall_skills(
        target_root=target,
        selected_skills=selected,
        dry_run=args.dry_run,
        force=args.force,
    )
    if args.json:
        print(json.dumps(res.to_dict(), indent=2))
    else:
        mode = " (DRY-RUN)" if args.dry_run else ""
        print(f"UNINSTALL{mode} platform={args.platform} scope={args.scope} target={target}")
        for a in res.actions:
            print(f"  [{a.action}] {a.path}" + (f" — {a.detail}" if a.detail else ""))
        for e in res.errors:
            print(f"  ERROR: {e}", file=sys.stderr)
    return 0 if res.ok else 1


def cmd_doctor(args: argparse.Namespace) -> int:
    root = find_repo_root(args.root)
    platforms = [args.platform] if args.platform else list(ADAPTERS.keys())
    tools = {t: shutil.which(t) for t in ("python3", "blender", "ffmpeg", "ffprobe", "git", "gh", "agy", "codex", "claude")}
    report = {
        "kit": KIT_NAME,
        "version": __version__,
        "python": sys.version.split()[0],
        "tools": {k: (v is not None) for k, v in tools.items()},
        "platforms": {},
    }
    for pid in platforms:
        ad = ADAPTERS[pid]
        proj_t = resolve_skills_target(pid, "project", project_dir=args.project)
        user_t = resolve_skills_target(pid, "user", home_dir=args.home)
        report["platforms"][pid] = {
            "display_name": ad.display_name,
            "support_label": ad.support_label,
            "cli_available": bool(ad.cli_binary and shutil.which(ad.cli_binary)),
            "project_install": inspect_install(proj_t),
            "user_install": inspect_install(user_t),
        }
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{KIT_NAME} v{__version__} Doctor (Python {report['python']})")
        print("  External tools:", ", ".join(f"{k}={'yes' if v else 'no'}" for k, v in report["tools"].items()))
        for pid, info in report["platforms"].items():
            print(f"\n  [{pid}] {info['display_name']} — {info['support_label']}")
            print(f"    CLI available: {info['cli_available']}")
            for sk in ("project_install", "user_install"):
                ins = info[sk]
                if ins["installed"]:
                    print(f"    {sk}: v{ins['version']} ({ins['skill_count']} skills, {ins['user_modified_files']} user-modified) at {ins['target_root']}")
                else:
                    print(f"    {sk}: not installed ({ins['target_root']})")
    return 0


def cmd_package(args: argparse.Namespace) -> int:
    root = find_repo_root(args.root)
    report = build_release_packages(root, dist_dir=args.out)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Built {len(report['artifacts'])} artifacts in {report['dist_dir']}:")
        for a in report["artifacts"]:
            print(f"  - {a['name']} ({a['size_bytes']} bytes) sha256={a['sha256'][:16]}...")
        print(f"  Checksums: {report['checksums_file']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="motion-artist-kit", description="Senior Motion Artist Agent Kit CLI")
    p.add_argument("--root", type=Path, default=None, help="Override kit repository root")
    p.add_argument("--version", action="version", version=f"{KIT_NAME} {__version__}")
    sub = p.add_subparsers(dest="command", required=True)

    pv = sub.add_parser("validate", help="Validate skills, schemas, samples, adapters, and links")
    pv.add_argument("--json", action="store_true")

    pl = sub.add_parser("list", help="List canonical portable skills")
    pl.add_argument("--json", action="store_true")

    for name, help_txt in [("install", "Install skills for a platform"), ("update", "Update kit-owned skills safely")]:
        pi = sub.add_parser(name, help=help_txt)
        pi.add_argument("--platform", required=True, choices=list(ADAPTERS.keys()))
        pi.add_argument("--scope", default="project", choices=["project", "user"])
        pi.add_argument("--skills", default=None, help="Comma-separated subset of skill names")
        pi.add_argument("--project", type=Path, default=None, help="Project directory (for project scope)")
        pi.add_argument("--home", type=Path, default=None, help="Override home directory (for user scope / testing)")
        pi.add_argument("--target", type=Path, default=None, help="Explicit alternate destination directory")
        pi.add_argument("--dry-run", action="store_true")
        pi.add_argument("--force", action="store_true")
        pi.add_argument("--json", action="store_true")

    pu = sub.add_parser("uninstall", help="Conservatively uninstall kit-owned skills")
    pu.add_argument("--platform", required=True, choices=list(ADAPTERS.keys()))
    pu.add_argument("--scope", default="project", choices=["project", "user"])
    pu.add_argument("--skills", default=None, help="Comma-separated subset of skill names")
    pu.add_argument("--project", type=Path, default=None)
    pu.add_argument("--home", type=Path, default=None)
    pu.add_argument("--target", type=Path, default=None)
    pu.add_argument("--dry-run", action="store_true")
    pu.add_argument("--force", action="store_true")
    pu.add_argument("--json", action="store_true")

    pd = sub.add_parser("doctor", help="Inspect external tools and installation state")
    pd.add_argument("--platform", default=None, choices=list(ADAPTERS.keys()))
    pd.add_argument("--project", type=Path, default=None)
    pd.add_argument("--home", type=Path, default=None)
    pd.add_argument("--json", action="store_true")

    pp = sub.add_parser("package", help="Build reproducible source and native plugin packages")
    pp.add_argument("--out", type=Path, default=None)
    pp.add_argument("--json", action="store_true")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    cmd = args.command
    if cmd == "validate":
        return cmd_validate(args)
    if cmd == "list":
        return cmd_list(args)
    if cmd == "install":
        return cmd_install_or_update(args, is_update=False)
    if cmd == "update":
        return cmd_install_or_update(args, is_update=True)
    if cmd == "uninstall":
        return cmd_uninstall(args)
    if cmd == "doctor":
        return cmd_doctor(args)
    if cmd == "package":
        return cmd_package(args)
    return 2
