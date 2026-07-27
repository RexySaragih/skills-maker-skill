#!/usr/bin/env python3
"""Validate a Cursor skill directory against skill-maker contracts."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from common import (
    MAX_DESCRIPTION_LEN,
    MAX_NAME_LEN,
    MAX_SKILL_MD_LINES,
    NAME_RE,
    TIER_L0,
    TIER_L1,
    TIER_L2,
    TierInfo,
    VALID_TIERS,
    WINDOWS_PATH_RE,
    Issue,
    detect_person_violation,
    eprint,
    is_relative_md_link,
    list_md_links,
    parse_frontmatter,
    read_skill_md,
    resolve_link,
)

# Require a real gate section — not merely mentioning "quality gate" in prose.
QUALITY_GATE_RE = re.compile(
    r"(?im)^#{1,6}\s+final quality gate\b|"
    r"(?im)^#{1,6}\s+quality progress\b|"
    r"(?im)^\s*quality progress\s*:|"
    r"(?im)final quality gate\s*\(required\)"
)
# Keep markers split/constructed so this file does not match itself.
_STUB_PARTS = ("example validate ", "stub", "|", "FIXME_SHIP", "|", "raise NotImplementedError")
STUB_MARKERS = re.compile("".join(_STUB_PARTS), re.IGNORECASE)
SHEBANG_RE = re.compile(r"^#!")
META_SCRIPTS = {
    "common.py",
    "__init__.py",
    "validate_skill.py",
    "scaffold_skill.py",
    "qc_skill.py",
    "cli.py",
    "doctor.py",
    "run_evals.py",
}


def classify_tier(skill_dir: Path, package_root: Path | None = None) -> TierInfo:
    skill_dir = skill_dir.resolve()
    has_refs = (skill_dir / "references").is_dir() and any(
        (skill_dir / "references").glob("*.md")
    )
    has_scripts = (skill_dir / "scripts").is_dir() and any(
        p for p in (skill_dir / "scripts").iterdir() if p.is_file()
    )
    if has_scripts:
        content = TIER_L2
    elif has_refs:
        content = TIER_L1
    else:
        content = TIER_L0

    root = (package_root or skill_dir.parent).resolve()
    # Packaging is signaled by install.sh (README alone is not enough).
    packaged = (root / "install.sh").is_file()
    return TierInfo(content=content, packaged=packaged)


def infer_tier(skill_dir: Path, package_root: Path | None = None) -> str:
    """Backward-compatible label: L0|L1|L2 or L0+pkg|L1+pkg|L2+pkg."""
    return classify_tier(skill_dir, package_root).label()


def _strip_fenced_blocks(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def validate_skill(
    skill_dir: Path,
    *,
    strict: bool = False,
    expect_tier: str | None = None,
    package_root: Path | None = None,
) -> list[Issue]:
    issues: list[Issue] = []
    skill_dir = skill_dir.resolve()

    if not skill_dir.is_dir():
        return [Issue("error", "dir.missing", f"Not a directory: {skill_dir}")]

    try:
        skill_md_path, text = read_skill_md(skill_dir)
    except FileNotFoundError as exc:
        return [Issue("error", "skillmd.missing", str(exc))]

    lines = text.splitlines()
    if len(lines) > MAX_SKILL_MD_LINES:
        issues.append(
            Issue(
                "error",
                "skillmd.too_long",
                f"SKILL.md has {len(lines)} lines (max {MAX_SKILL_MD_LINES})",
            )
        )

    fm = parse_frontmatter(text)
    if not fm:
        issues.append(
            Issue("error", "frontmatter.missing", "SKILL.md needs YAML frontmatter")
        )
        return issues

    name = fm.get("name", "").strip()
    description = fm.get("description", "").strip()

    if not name:
        issues.append(Issue("error", "name.missing", "Frontmatter name is required"))
    else:
        if len(name) > MAX_NAME_LEN:
            issues.append(
                Issue(
                    "error",
                    "name.too_long",
                    f"name length {len(name)} > {MAX_NAME_LEN}",
                )
            )
        if not NAME_RE.match(name):
            issues.append(
                Issue(
                    "error",
                    "name.charset",
                    "name must be lowercase letters/numbers/hyphens "
                    "(no leading/trailing hyphen)",
                )
            )
        if skill_dir.name != name:
            sev = "error" if strict else "warn"
            issues.append(
                Issue(
                    sev,
                    "name.folder_mismatch",
                    f"folder '{skill_dir.name}' != name '{name}'",
                )
            )

    if not description:
        issues.append(
            Issue("error", "description.missing", "Frontmatter description is required")
        )
    else:
        if len(description) > MAX_DESCRIPTION_LEN:
            issues.append(
                Issue(
                    "error",
                    "description.too_long",
                    f"description length {len(description)} > {MAX_DESCRIPTION_LEN}",
                )
            )
        if detect_person_violation(description):
            issues.append(
                Issue(
                    "error",
                    "description.person",
                    "description must be third person (avoid I/you openers)",
                )
            )
        lower_desc = description.lower()
        if "use when" not in lower_desc and "when the user" not in lower_desc:
            sev = "error" if strict else "warn"
            issues.append(
                Issue(
                    sev,
                    "description.when",
                    "description should include WHEN triggers "
                    "('Use when …' / 'when the user …')",
                )
            )

    if "disable-model-invocation" not in fm:
        sev = "error" if strict else "warn"
        issues.append(
            Issue(
                sev,
                "frontmatter.invocation",
                "Set disable-model-invocation (default true) or omit only for "
                "intentional ambient auto-invoke — prefer explicit true",
            )
        )

    lower_text = text.lower()
    if "core principle" not in lower_text:
        sev = "error" if strict else "warn"
        issues.append(
            Issue(
                sev,
                "skillmd.core_principle",
                "SKILL.md should state a Core principle",
            )
        )

    if not QUALITY_GATE_RE.search(text):
        sev = "error" if strict else "warn"
        issues.append(
            Issue(
                sev,
                "skillmd.quality_gate",
                "SKILL.md must include a Final quality gate section "
                "(heading 'Final quality gate' or 'Quality Progress:')",
            )
        )

    if "skills-cursor" in text and "Never" not in text and "never" not in text:
        issues.append(
            Issue(
                "warn",
                "path.skills_cursor",
                "Mentions skills-cursor without a Never rule — "
                "do not install into ~/.cursor/skills-cursor/",
            )
        )

    for match in WINDOWS_PATH_RE.finditer(text):
        issues.append(
            Issue(
                "error",
                "path.windows",
                f"Windows-style path in SKILL.md near: {match.group(0)!r}",
            )
        )

    # Link checks — ignore fenced examples so template samples don't false-fail
    link_scan_text = _strip_fenced_blocks(text)
    for target in list_md_links(link_scan_text):
        if not is_relative_md_link(target):
            continue
        resolved = resolve_link(skill_dir, skill_md_path, target)
        if not resolved.is_file():
            issues.append(
                Issue(
                    "error",
                    "link.missing",
                    f"Broken markdown link: {target}",
                )
            )
            continue
        try:
            resolved.relative_to(skill_dir.resolve())
        except ValueError:
            issues.append(
                Issue(
                    "warn",
                    "link.outside",
                    f"Link escapes skill dir: {target}",
                )
            )
        rel = Path(target.split("#", 1)[0])
        if len(rel.parts) > 2:
            issues.append(
                Issue(
                    "warn",
                    "link.deep",
                    f"Prefer one-level links from SKILL.md: {target}",
                )
            )

    info = classify_tier(skill_dir, package_root)
    content = info.content
    if expect_tier:
        if expect_tier not in VALID_TIERS:
            issues.append(
                Issue(
                    "error",
                    "tier.invalid",
                    f"Invalid --expect-tier {expect_tier}; use {VALID_TIERS}",
                )
            )
        elif not info.matches_expect(expect_tier):
            issues.append(
                Issue(
                    "error",
                    "tier.mismatch",
                    f"Expected {expect_tier} but layout looks like {info.label()} "
                    f"(content={info.content}, packaged={info.packaged})",
                )
            )

    refs_dir = skill_dir / "references"
    scripts_dir = skill_dir / "scripts"
    evals_json = skill_dir / "evals" / "evals.json"

    if content in (TIER_L1, TIER_L2):
        if not refs_dir.is_dir():
            issues.append(
                Issue(
                    "error",
                    "tier.refs_missing",
                    f"content {content} requires references/",
                )
            )
        elif not any(refs_dir.glob("*.md")):
            issues.append(
                Issue("error", "tier.refs_empty", "references/ has no .md files")
            )
        if "reference loading" not in lower_text:
            sev = "error" if strict else "warn"
            issues.append(
                Issue(
                    sev,
                    "tier.load_table",
                    "L1+ skills should include a Reference loading table",
                )
            )

    if content == TIER_L2:
        if not scripts_dir.is_dir() or not any(
            p for p in scripts_dir.iterdir() if p.is_file()
        ):
            issues.append(
                Issue(
                    "error",
                    "tier.scripts_missing",
                    "content L2 requires scripts/ with files",
                )
            )

    if content == TIER_L0:
        if refs_dir.is_dir() and any(refs_dir.glob("*.md")):
            issues.append(
                Issue(
                    "warn",
                    "tier.l0_has_refs",
                    "L0 leaf has references/; consider calling it L1",
                )
            )
        if scripts_dir.is_dir() and any(
            p for p in scripts_dir.iterdir() if p.is_file()
        ):
            issues.append(
                Issue(
                    "warn",
                    "tier.l0_has_scripts",
                    "Leaf layout includes scripts/; this is content L2",
                )
            )

    if scripts_dir.is_dir():
        script_files = [p for p in scripts_dir.iterdir() if p.is_file()]
        if not script_files:
            issues.append(
                Issue("error", "scripts.empty", "scripts/ exists but has no files")
            )
        for script in script_files:
            if script.name in META_SCRIPTS:
                continue
            body = script.read_text(encoding="utf-8", errors="replace")
            if STUB_MARKERS.search(body):
                issues.append(
                    Issue(
                        "error" if strict else "warn",
                        "scripts.stub",
                        f"{script.name} still looks unfinished — "
                        "implement real fail-closed checks before shipping",
                    )
                )
            if script.suffix in {".py", ".sh"} and not SHEBANG_RE.match(body):
                issues.append(
                    Issue(
                        "warn",
                        "scripts.shebang",
                        f"{script.name} missing shebang",
                    )
                )

    if evals_json.is_file():
        try:
            payload = json.loads(evals_json.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            issues.append(
                Issue("error", "evals.json_invalid", f"evals.json: {exc}")
            )
        else:
            if not isinstance(payload, dict) or "evals" not in payload:
                issues.append(
                    Issue(
                        "error",
                        "evals.shape",
                        "evals.json must be an object with an 'evals' array",
                    )
                )
            elif not isinstance(payload["evals"], list) or not payload["evals"]:
                issues.append(
                    Issue("error", "evals.empty", "evals.json 'evals' array is empty")
                )
    elif content in (TIER_L1, TIER_L2):
        sev = "error" if strict else "warn"
        issues.append(
            Issue(
                sev,
                "evals.missing",
                f"content {content} should include evals/evals.json",
            )
        )

    if refs_dir.is_dir():
        for md in refs_dir.glob("*.md"):
            body = md.read_text(encoding="utf-8")
            if WINDOWS_PATH_RE.search(body):
                issues.append(
                    Issue(
                        "error",
                        "path.windows_ref",
                        f"Windows-style path in {md.relative_to(skill_dir)}",
                    )
                )
            if re.search(
                r"^\s*(#\s*)?(TODO|TBD)\b|^\s*-\s*\[ \]\s*(TODO|TBD)\b",
                body,
                re.MULTILINE,
            ):
                issues.append(
                    Issue(
                        "warn" if not strict else "error",
                        "stub.todo",
                        f"Possible stub content in {md.name}",
                    )
                )

    # Package checks (orthogonal to content tier)
    root = (package_root or skill_dir.parent).resolve()
    if info.packaged or package_root is not None:
        if not info.packaged and package_root is not None:
            issues.append(
                Issue(
                    "error" if strict else "warn",
                    "package.missing",
                    f"--package-root given but no install.sh/README package at {root}",
                )
            )
        if info.packaged:
            if not (root / "install.sh").is_file():
                issues.append(
                    Issue(
                        "error" if strict else "warn",
                        "package.install_missing",
                        f"Packaged skill missing install.sh at {root}",
                    )
                )
            else:
                install_txt = (root / "install.sh").read_text(encoding="utf-8")
                if "set -euo pipefail" not in install_txt:
                    issues.append(
                        Issue(
                            "error" if strict else "warn",
                            "package.install_unsafe",
                            "install.sh should use set -euo pipefail",
                        )
                    )
            if not (root / "README.md").is_file():
                issues.append(
                    Issue(
                        "error" if strict else "warn",
                        "package.readme_missing",
                        f"Packaged skill missing README.md at {root}",
                    )
                )

    # Secret heuristics
    secretish = re.compile(
        r"(api[_-]?key\s*=\s*['\"][^'\"]+['\"]|BEGIN (RSA |OPENSSH )?PRIVATE KEY|"
        r"sk-[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]+)",
        re.IGNORECASE,
    )
    for path in skill_dir.rglob("*"):
        if not path.is_file():
            continue
        if "evals/files" in path.parts:
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".pyc"}:
            continue
        try:
            sample = path.read_text(encoding="utf-8", errors="ignore")[:20000]
        except OSError:
            continue
        if secretish.search(sample):
            issues.append(
                Issue(
                    "error",
                    "security.secret",
                    f"Possible secret material in {path.relative_to(skill_dir)}",
                )
            )

    return issues


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate a Cursor skill directory (skill-maker contracts)."
    )
    parser.add_argument(
        "--skill-dir",
        required=True,
        type=Path,
        help="Path to the skill directory containing SKILL.md",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Promote selected warnings to errors (ship gate)",
    )
    parser.add_argument(
        "--expect-tier",
        choices=VALID_TIERS,
        default=None,
        help=(
            "L0/L1/L2 = expect content tier; L3 = expect packaged "
            "(any content, e.g. L1+pkg)"
        ),
    )
    parser.add_argument(
        "--package-root",
        type=Path,
        default=None,
        help="Repo root for L3 checks (README/install.sh)",
    )
    args = parser.parse_args(argv)

    issues = validate_skill(
        args.skill_dir,
        strict=args.strict,
        expect_tier=args.expect_tier,
        package_root=args.package_root,
    )

    errors = [i for i in issues if i.severity == "error"]
    warns = [i for i in issues if i.severity == "warn"]

    for issue in issues:
        eprint(issue.format())

    label = infer_tier(
        args.skill_dir.resolve(),
        args.package_root.resolve() if args.package_root else None,
    )
    if errors:
        eprint(f"FAIL ({len(errors)} errors, {len(warns)} warnings) tier~{label}")
        return 1

    print(f"PASS ({len(warns)} warnings) tier~{label}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
