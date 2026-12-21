"""Pure-stdlib YAML frontmatter parser, skill validator, and relative-link checker."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#\s]+)(?:#[^)]*)?\)")
BACKTICK_PATH_RE = re.compile(
    r"`((?:config|schemas|references|examples|docs|scripts|adapters)/[A-Za-z0-9_./-]+)`"
)


@dataclass
class SkillInfo:
    directory: Path
    skill_md: Path
    name: str
    description: str
    frontmatter: dict[str, str]
    body: str
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str, list[str]]:
    """Parse simple YAML frontmatter delimited by `---` using stdlib only."""
    errors: list[str] = []
    norm = text.replace("\r\n", "\n")
    if not norm.startswith("---\n"):
        return None, norm, ["Missing opening YAML frontmatter delimiter '---'"]

    end_idx = norm.find("\n---\n", 4)
    if end_idx == -1:
        return None, norm, ["Missing closing YAML frontmatter delimiter '---'"]

    raw = norm[4:end_idx]
    body = norm[end_idx + 5 :]
    data: dict[str, str] = {}
    current_key: str | None = None
    block_lines: list[str] = []

    def flush_block() -> None:
        nonlocal current_key, block_lines
        if current_key is not None:
            data[current_key] = " ".join(x.strip() for x in block_lines if x.strip())
            current_key = None
            block_lines = []

    for lineno, line in enumerate(raw.split("\n"), start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")) and current_key is not None:
            block_lines.append(line.strip())
            continue
        flush_block()
        if ":" not in line:
            errors.append(f"Malformed YAML line {lineno}: {line!r}")
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if not key or not re.match(r"^[a-zA-Z0-9_-]+$", key):
            errors.append(f"Invalid YAML key at line {lineno}: {key!r}")
            continue
        if key in data:
            errors.append(f"Duplicate frontmatter key '{key}' at line {lineno}")
            continue
        if val in (">", "|", ">-", "|-"):
            current_key = key
            block_lines = []
        else:
            if (len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"')):
                val = val[1:-1]
            data[key] = val

    flush_block()
    return data, body, errors


def load_skill(skill_dir: Path, repo_root: Path | None = None) -> SkillInfo:
    skill_md = skill_dir / "SKILL.md"
    info = SkillInfo(
        directory=skill_dir,
        skill_md=skill_md,
        name="",
        description="",
        frontmatter={},
        body="",
    )
    if not skill_md.is_file():
        info.errors.append(f"Missing SKILL.md in {skill_dir}")
        return info

    text = skill_md.read_text(encoding="utf-8")
    fm, body, parse_errs = parse_frontmatter(text)
    info.errors.extend(parse_errs)
    info.body = body
    if fm is None:
        return info

    info.frontmatter = fm
    info.name = fm.get("name", "").strip()
    info.description = fm.get("description", "").strip()

    if not info.name:
        info.errors.append("Missing required frontmatter field 'name'")
    elif not KEBAB_RE.match(info.name):
        info.errors.append(f"Skill name '{info.name}' must be lowercase kebab-case")
    elif skill_dir.name != info.name:
        info.errors.append(
            f"Directory name '{skill_dir.name}' does not match frontmatter name '{info.name}'"
        )

    if not info.description:
        info.errors.append("Missing required frontmatter field 'description'")
    elif len(info.description) < 25:
        info.warnings.append(f"Description for '{info.name}' is very short ({len(info.description)} chars)")

    for key in fm:
        if key not in ALLOWED_FRONTMATTER_KEYS:
            info.warnings.append(f"Unsupported or non-standard frontmatter field '{key}'")

    # Check relative Markdown links inside SKILL.md
    for target in MD_LINK_RE.findall(body):
        if target.startswith(("http://", "https://", "mailto:", "file://")):
            continue
        resolved = (skill_dir / target).resolve()
        if not resolved.exists():
            info.errors.append(f"Broken relative link in {skill_md.name}: {target}")

    # Check repo-relative path references (e.g., `config/style_catalog.yaml`)
    if repo_root is not None:
        for rel in set(BACKTICK_PATH_RE.findall(body)):
            if any(ch in rel for ch in ("*", "<", ">", "{")):
                continue
            cand = repo_root / rel
            if not cand.exists():
                info.errors.append(f"Missing referenced repo path in {info.name}: {rel}")

    return info


def discover_skills(skills_root: Path, repo_root: Path | None = None) -> tuple[list[SkillInfo], list[str]]:
    errors: list[str] = []
    if not skills_root.is_dir():
        return [], [f"Skills directory not found: {skills_root}"]
    skills: list[SkillInfo] = []
    seen_names: dict[str, Path] = {}
    for entry in sorted(skills_root.iterdir()):
        if not entry.is_dir() or entry.name.startswith("."):
            continue
        sk = load_skill(entry, repo_root=repo_root)
        if sk.name:
            if sk.name in seen_names:
                sk.errors.append(
                    f"Duplicate skill name '{sk.name}' also defined in {seen_names[sk.name].name}"
                )
            else:
                seen_names[sk.name] = entry
        skills.append(sk)
    if not skills:
        errors.append(f"No skills discovered in {skills_root}")
    return skills, errors


def check_markdown_links(doc_paths: list[Path], repo_root: Path) -> list[str]:
    """Validate relative markdown links across docs/README files."""
    errors: list[str] = []
    for doc in doc_paths:
        if not doc.is_file():
            continue
        text = doc.read_text(encoding="utf-8")
        for target in MD_LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "file://", "customization://")):
                continue
            if any(ch in target for ch in ("<", ">", "{")):
                continue
            if not (doc.parent / target).resolve().exists():
                errors.append(f"Broken link in {doc.relative_to(repo_root)}: {target}")
    return errors
