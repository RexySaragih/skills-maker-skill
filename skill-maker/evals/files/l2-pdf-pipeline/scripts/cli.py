#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    v = sub.add_parser("validate")
    v.add_argument("--path", required=True)
    args = parser.parse_args()
    if args.command == "validate":
        return subprocess.call(
            [sys.executable, str(ROOT / "validate.py"), "--path", args.path]
        )
    return 2


if __name__ == "__main__":
    sys.exit(main())
