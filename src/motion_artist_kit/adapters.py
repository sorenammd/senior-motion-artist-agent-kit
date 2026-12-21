"""Cross-platform adapter specifications for Antigravity, Codex, and Claude Code."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

PlatformId = Literal["antigravity", "codex", "claude"]
ScopeId = Literal["project", "user"]


@dataclass(frozen=True)
class PlatformAdapter:
    platform_id: PlatformId
    display_name: str
    adapter_dir: str
    support_label: str
    project_skills_rel: tuple[str, ...]
    user_skills_rel: tuple[str, ...]
    manifest_rel: tuple[str, ...]
    cli_binary: str | None
    notes: str


ADAPTERS: dict[PlatformId, PlatformAdapter] = {
    "antigravity": PlatformAdapter(
        platform_id="antigravity",
        display_name="Google Antigravity (App / IDE / CLI)",
        adapter_dir="antigravity",
        support_label="SUPPORTED_AND_TESTED",
        project_skills_rel=(".agents", "skills"),
        user_skills_rel=(".gemini", "config", "skills"),
        manifest_rel=("plugin.json",),
        cli_binary="agy",
        notes=(
            "Discovers workspace skills under .agents/skills/ and user skills under "
            "~/.gemini/config/skills/ (also scans ~/.agents/skills/). Native plugin "
            "bundle validated with `agy plugin validate --strict`."
        ),
    ),
    "codex": PlatformAdapter(
        platform_id="codex",
        display_name="OpenAI Codex (CLI / App / IDE)",
        adapter_dir="codex",
        support_label="SUPPORTED_DOCUMENTED",
        project_skills_rel=(".agents", "skills"),
        user_skills_rel=(".codex", "skills"),
        manifest_rel=("plugin.json",),
        cli_binary="codex",
        notes=(
            "Discovers project skills under .agents/skills/ and user skills under "
            "~/.codex/skills/. Portable Agent Plugins manifest implemented per "
            "OpenAI developer docs; Codex CLI was not installed in the release host."
        ),
    ),
    "claude": PlatformAdapter(
        platform_id="claude",
        display_name="Anthropic Claude Code",
        adapter_dir="claude-code",
        support_label="SUPPORTED_AND_TESTED",
        project_skills_rel=(".claude", "skills"),
        user_skills_rel=(".claude", "skills"),
        manifest_rel=(".claude-plugin", "plugin.json"),
        cli_binary="claude",
        notes=(
            "Discovers project skills under .claude/skills/ and user skills under "
            "~/.claude/skills/. Native plugin bundle validated with "
            "`claude plugin validate`."
        ),
    ),
}

# Verified allowed top-level fields for each platform's native plugin manifest.
ANTIGRAVITY_ALLOWED_FIELDS = {
    "name",
    "description",
    "logo",
    "suggestedPrompts",
    "displayName",
    "version",
    "author",
    "homepage",
    "repository",
    "disabled",
}


def resolve_skills_target(
    platform: PlatformId,
    scope: ScopeId,
    *,
    home_dir: Path | None = None,
    project_dir: Path | None = None,
    target_dir: Path | None = None,
) -> Path:
    """Resolve installation root safely without hardcoding user home paths."""
    if target_dir is not None:
        return target_dir.expanduser().resolve()
    adapter = ADAPTERS[platform]
    if scope == "project":
        base = (project_dir or Path.cwd()).expanduser().resolve()
        return base.joinpath(*adapter.project_skills_rel)
    base = (home_dir or Path.home()).expanduser().resolve()
    return base.joinpath(*adapter.user_skills_rel)


def validate_adapter_manifests(repo_root: Path) -> list[str]:
    """Check that every platform adapter has a valid JSON manifest matching its schema."""
    errors: list[str] = []
    for pid, adapter in ADAPTERS.items():
        mpath = repo_root / "adapters" / adapter.adapter_dir / Path(*adapter.manifest_rel)
        if not mpath.is_file():
            errors.append(f"Missing manifest for {pid}: {mpath}")
            continue
        try:
            data = json.loads(mpath.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON in {pid} manifest ({mpath}): {exc}")
            continue
        if not isinstance(data, dict):
            errors.append(f"{pid} manifest must be a JSON object")
            continue
        for req in ("name", "description", "version"):
            if not data.get(req):
                errors.append(f"{pid} manifest missing required field '{req}'")
        if pid == "antigravity":
            unknown = set(data.keys()) - ANTIGRAVITY_ALLOWED_FIELDS
            if unknown:
                errors.append(
                    f"Antigravity manifest contains undocumented top-level fields: {sorted(unknown)}"
                )
        if pid == "codex":
            ext = data.get("extensions", {})
            if not isinstance(ext, dict) or "com.openai" not in ext:
                errors.append("Codex manifest missing extensions['com.openai'] metadata")
        if pid == "claude":
            if data.get("skills") and not isinstance(data["skills"], str):
                errors.append("Claude Code manifest 'skills' field must be a string path")
    return errors
