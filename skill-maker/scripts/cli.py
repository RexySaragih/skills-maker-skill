#!/usr/bin/env python3
"""Unified CLI entrypoint for skill-maker."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def _run(script: str, args: list[str]) -> int:
    cmd = [sys.executable, str(SCRIPTS / script), *args]
    return subprocess.call(cmd)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="skill-maker",
        description="Author and validate enterprise Cursor Agent Skills.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("doctor", help="Check environment and self-validate")

    p_val = sub.add_parser("validate", help="Validate a skill directory")
    p_val.add_argument("--skill-dir", required=True)
    p_val.add_argument("--strict", action="store_true")
    p_val.add_argument("--expect-tier", choices=["L0", "L1", "L2", "L3"])
    p_val.add_argument("--package-root", default=None)

    p_qc = sub.add_parser(
        "qc",
        help="Final quality gate (validate + gate markers + ship reminders)",
    )
    p_qc.add_argument("--skill-dir", required=True)
    p_qc.add_argument("--strict", action="store_true")
    p_qc.add_argument("--ship", action="store_true")
    p_qc.add_argument("--expect-tier", choices=["L0", "L1", "L2", "L3"])
    p_qc.add_argument("--package-root", default=None)

    sub.add_parser(
        "evals",
        help="Run mechanical evals; list agent-only evals",
    )

    p_sc = sub.add_parser("scaffold", help="Scaffold a tiered skill tree")
    p_sc.add_argument("--name", required=True)
    p_sc.add_argument(
        "--tier",
        required=True,
        choices=["L0", "L1", "L2", "L3"],
        help="L0–L2 content; L3=content L2+package; use L1 --package for L1+pkg",
    )
    p_sc.add_argument("--out", required=True)
    p_sc.add_argument("--description", default=None)
    p_sc.add_argument("--force", action="store_true")
    p_sc.add_argument(
        "--package",
        action="store_true",
        help="Add README + install.sh (L1+pkg / L0+pkg / L2+pkg)",
    )

    args = parser.parse_args(argv)

    if args.command == "doctor":
        return _run("doctor.py", [])

    if args.command == "validate":
        forward = ["--skill-dir", args.skill_dir]
        if args.strict:
            forward.append("--strict")
        if args.expect_tier:
            forward.extend(["--expect-tier", args.expect_tier])
        if args.package_root:
            forward.extend(["--package-root", args.package_root])
        return _run("validate_skill.py", forward)

    if args.command == "qc":
        forward = ["--skill-dir", args.skill_dir]
        if args.strict:
            forward.append("--strict")
        if args.ship:
            forward.append("--ship")
        if args.expect_tier:
            forward.extend(["--expect-tier", args.expect_tier])
        if args.package_root:
            forward.extend(["--package-root", args.package_root])
        return _run("qc_skill.py", forward)

    if args.command == "evals":
        return _run("run_evals.py", [])

    if args.command == "scaffold":
        forward = [
            "--name",
            args.name,
            "--tier",
            args.tier,
            "--out",
            args.out,
        ]
        if args.description:
            forward.extend(["--description", args.description])
        if args.force:
            forward.append("--force")
        if args.package:
            forward.append("--package")
        return _run("scaffold_skill.py", forward)

    return 2


if __name__ == "__main__":
    sys.exit(main())
