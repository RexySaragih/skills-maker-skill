#!/usr/bin/env python3
"""Environment and self-check for skill-maker."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from common import eprint

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent
SCRIPTS = ROOT / "scripts"
MIN_PY = (3, 9)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="skill-maker doctor")
    parser.parse_args(argv)

    errors = 0
    if sys.version_info < MIN_PY:
        eprint(
            f"ERROR python: {sys.version.split()[0]} "
            f"(need {MIN_PY[0]}.{MIN_PY[1]}+)"
        )
        errors += 1
    else:
        print(f"OK python {sys.version.split()[0]}")

    skill_md = ROOT / "SKILL.md"
    if skill_md.is_file():
        print(f"OK skill root {ROOT}")
    else:
        eprint(f"ERROR missing {skill_md}")
        errors += 1

    for name in (
        "common.py",
        "validate_skill.py",
        "scaffold_skill.py",
        "qc_skill.py",
        "run_evals.py",
        "cli.py",
    ):
        path = SCRIPTS / name
        if path.is_file():
            print(f"OK scripts/{name}")
        else:
            eprint(f"ERROR missing scripts/{name}")
            errors += 1

    install = REPO / "install.sh"
    if install.is_file():
        print(f"OK install.sh")
    else:
        eprint(f"ERROR missing {install}")
        errors += 1

    bin_wrap = REPO / "bin" / "skill-maker"
    if bin_wrap.is_file():
        print(f"OK bin/skill-maker")
    else:
        eprint(f"ERROR missing {bin_wrap}")
        errors += 1

    readme = REPO / "README.md"
    if readme.is_file():
        print("OK README.md")
    else:
        eprint(f"ERROR missing {readme}")
        errors += 1

    version = REPO / "VERSION"
    changelog = REPO / "CHANGELOG.md"
    if version.is_file() and changelog.is_file():
        print(f"OK VERSION {version.read_text(encoding='utf-8').strip()}")
    else:
        eprint("ERROR missing VERSION or CHANGELOG.md")
        errors += 1

    sys.path.insert(0, str(SCRIPTS))
    try:
        import qc_skill  # noqa: F401
        import scaffold_skill  # noqa: F401
        import validate_skill  # noqa: F401

        print("OK imports validate_skill, scaffold_skill, qc_skill")
    except Exception as exc:  # noqa: BLE001
        eprint(f"ERROR import failed: {exc}")
        errors += 1

    try:
        from qc_skill import run_qc

        code = run_qc(ROOT, strict=True, package_root=REPO)
        if code != 0:
            eprint("ERROR self-qc failed")
            errors += 1
        else:
            print("OK self-qc --ship")
    except Exception as exc:  # noqa: BLE001
        eprint(f"ERROR self-qc crashed: {exc}")
        errors += 1

    try:
        from run_evals import main as evals_main

        code = evals_main([])
        if code != 0:
            eprint("ERROR mechanical evals failed")
            errors += 1
        else:
            print("OK mechanical evals")
    except Exception as exc:  # noqa: BLE001
        eprint(f"ERROR evals crashed: {exc}")
        errors += 1

    if errors:
        eprint(f"FAIL doctor ({errors} issues)")
        return 1
    print("PASS doctor")
    return 0


if __name__ == "__main__":
    sys.exit(main())
