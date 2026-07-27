#!/usr/bin/env python3
"""End-to-end quality gate for a skill directory (ship checklist)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from common import Issue, eprint
from validate_skill import infer_tier, validate_skill


def run_qc(
    skill_dir: Path,
    *,
    strict: bool = True,
    package_root: Path | None = None,
    expect_tier: str | None = None,
    quiet: bool = False,
) -> int:
    skill_dir = skill_dir.resolve()
    pkg = package_root.resolve() if package_root else None

    if not quiet:
        print(f"QC skill-dir: {skill_dir}")
    issues = validate_skill(
        skill_dir,
        strict=strict,
        expect_tier=expect_tier,
        package_root=pkg,
    )

    # Name collision advisory (non-fatal)
    name = skill_dir.name
    cursor_dest = Path.home() / ".cursor" / "skills" / name
    if cursor_dest.exists() or cursor_dest.is_symlink():
        try:
            same = cursor_dest.resolve() == skill_dir.resolve()
        except OSError:
            same = False
        if not same:
            issues.append(
                Issue(
                    "warn",
                    "qc.name_collision",
                    f"~/.cursor/skills/{name} already exists and points elsewhere — "
                    "confirm overwrite before install",
                )
            )

    errors = [i for i in issues if i.severity == "error"]
    warns = [i for i in issues if i.severity == "warn"]
    if not quiet:
        for issue in issues:
            eprint(issue.format())

    tier = infer_tier(skill_dir, pkg)
    if not quiet:
        print("")
        print("Manual QC reminders:")
        print("  [ ] Tier rationale recorded (authoring runs)")
        print("  [ ] No secrets / private customer data in skill files")
        print("  [ ] Example @skill prompt ready for handoff")
        print("  [ ] Install/usage paths stated")

    if errors:
        if not quiet:
            eprint(
                f"FAIL qc ({len(errors)} errors, {len(warns)} warnings) tier~{tier}"
            )
        return 1

    if not quiet:
        print(f"PASS qc ({len(warns)} warnings) tier~{tier}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run the skill-maker quality gate (validate + gate markers)."
    )
    parser.add_argument("--skill-dir", required=True, type=Path)
    parser.add_argument("--strict", action="store_true", default=False)
    parser.add_argument(
        "--ship",
        action="store_true",
        help="Ship mode: implies --strict",
    )
    parser.add_argument("--expect-tier", choices=["L0", "L1", "L2", "L3"])
    parser.add_argument("--package-root", type=Path, default=None)
    args = parser.parse_args(argv)
    strict = args.strict or args.ship
    return run_qc(
        args.skill_dir,
        strict=strict,
        package_root=args.package_root,
        expect_tier=args.expect_tier,
    )


if __name__ == "__main__":
    sys.exit(main())
