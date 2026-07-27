#!/usr/bin/env python3
"""Run mechanical skill-maker evals; list agent-only evals for manual grading."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from common import eprint
from qc_skill import run_qc

SKILL_ROOT = Path(__file__).resolve().parent.parent
EVALS_JSON = SKILL_ROOT / "evals" / "evals.json"
FILES = SKILL_ROOT / "evals" / "files"

# Mechanical checks keyed by eval id in evals.json
MECHANICAL = {
    5: {
        "kind": "qc_pass",
        "skill_dir": FILES / "l0-commit-helper",
    },
    8: {
        "kind": "qc_fail",
        "skill_dir": FILES / "broken-no-gate",
    },
    10: {
        "kind": "qc_pass",
        "skill_dir": FILES / "packaged-l1" / "packaged-l1",
        "package_root": FILES / "packaged-l1",
        "expect_tier": "L3",
    },
}


def load_evals() -> list[dict]:
    payload = json.loads(EVALS_JSON.read_text(encoding="utf-8"))
    return list(payload.get("evals", []))


def run_mechanical(eval_id: int, spec: dict) -> tuple[bool, str]:
    skill_dir = Path(spec["skill_dir"])
    package_root = Path(spec["package_root"]) if spec.get("package_root") else None
    expect = spec.get("expect_tier")
    code = run_qc(
        skill_dir,
        strict=True,
        package_root=package_root,
        expect_tier=expect,
        quiet=True,
    )
    kind = spec["kind"]
    if kind == "qc_pass":
        ok = code == 0
        return ok, "qc PASS" if ok else "expected qc PASS, got FAIL"
    if kind == "qc_fail":
        ok = code != 0
        return ok, "qc FAIL (expected)" if ok else "expected qc FAIL, got PASS"
    return False, f"unknown kind {kind}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run mechanical skill-maker evals from evals/evals.json"
    )
    parser.parse_args(argv)

    evals = load_evals()
    by_id = {int(e["id"]): e for e in evals}
    failures = 0

    print(f"Mechanical evals ({len(MECHANICAL)}):")
    for eval_id, spec in sorted(MECHANICAL.items()):
        meta = by_id.get(eval_id, {})
        name = meta.get("name", f"id-{eval_id}")
        ok, detail = run_mechanical(eval_id, spec)
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] #{eval_id} {name} — {detail}")
        if not ok:
            failures += 1

    agent_only = [e for e in evals if int(e["id"]) not in MECHANICAL]
    print(f"\nAgent-only evals ({len(agent_only)}) — not auto-executed:")
    for e in agent_only:
        print(f"  [MANUAL] #{e['id']} {e['name']}")

    if failures:
        eprint(f"FAIL evals ({failures} mechanical failures)")
        return 1
    print("PASS evals (all mechanical checks)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
