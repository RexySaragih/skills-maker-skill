#!/usr/bin/env python3
"""Shared helpers for skill-maker scripts."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
FIRST_PERSON_RE = re.compile(
    r"^\s*(i can|i help|i'm|i am|you can|you should|use me to)\b",
    re.IGNORECASE,
)
WINDOWS_PATH_RE = re.compile(r"(^|[\s`])[A-Za-z0-9_\-./]+\\[A-Za-z0-9_\-.\\]+")

MAX_NAME_LEN = 64
MAX_DESCRIPTION_LEN = 1024
MAX_SKILL_MD_LINES = 500

TIER_L0 = "L0"
TIER_L1 = "L1"
TIER_L2 = "L2"
TIER_L3 = "L3"  # expect-tier shorthand: packaged=yes (any content)
CONTENT_TIERS = (TIER_L0, TIER_L1, TIER_L2)
VALID_TIERS = (TIER_L0, TIER_L1, TIER_L2, TIER_L3)


class TierInfo:
    """Content tier is orthogonal to packaging."""

    def __init__(self, content: str, packaged: bool) -> None:
        if content not in CONTENT_TIERS:
            raise ValueError(f"content must be one of {CONTENT_TIERS}")
        self.content = content
        self.packaged = packaged

    def label(self) -> str:
        if self.packaged:
            return f"{self.content}+pkg"
        return self.content

    def matches_expect(self, expected: str) -> bool:
        if expected == TIER_L3:
            return self.packaged
        if expected in CONTENT_TIERS:
            return self.content == expected
        return False


class Issue:
    def __init__(self, severity: str, code: str, message: str) -> None:
        self.severity = severity  # error | warn
        self.code = code
        self.message = message

    def format(self) -> str:
        return f"{self.severity.upper()} {self.code}: {self.message}"


def eprint(msg: str) -> None:
    print(msg, file=sys.stderr)


def parse_frontmatter(text: str) -> dict[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}
    data: dict[str, str] = {}
    current_key: str | None = None
    current_lines: list[str] = []
    folded = False

    def flush() -> None:
        nonlocal current_key, current_lines, folded
        if current_key is None:
            return
        raw = "\n".join(current_lines).strip()
        if folded:
            value = " ".join(part.strip() for part in raw.splitlines() if part.strip())
        else:
            value = raw.strip().strip("'\"")
        data[current_key] = value
        current_key = None
        current_lines = []
        folded = False

    for line in match.group(1).splitlines():
        if current_key and (line.startswith("  ") or line.startswith("\t")):
            current_lines.append(line.strip())
            continue
        if ":" not in line:
            if current_key:
                current_lines.append(line.strip())
            continue
        flush()
        key, _, rest = line.partition(":")
        key = key.strip()
        rest = rest.strip()
        current_key = key
        if rest in (">", ">-", "|", "|-"):
            folded = True
            current_lines = []
        else:
            folded = False
            current_lines = [rest] if rest else []
    flush()
    return data


def read_skill_md(skill_dir: Path) -> tuple[Path, str]:
    path = skill_dir / "SKILL.md"
    if not path.is_file():
        raise FileNotFoundError(f"Missing SKILL.md in {skill_dir}")
    return path, path.read_text(encoding="utf-8")


def list_md_links(text: str) -> list[str]:
    return re.findall(r"\[[^\]]*\]\(([^)]+)\)", text)


def is_relative_md_link(target: str) -> bool:
    if target.startswith(("http://", "https://", "mailto:", "#")):
        return False
    clean = target.split("#", 1)[0]
    return clean.endswith(".md") or clean.endswith(".MD")


def resolve_link(skill_dir: Path, skill_md: Path, target: str) -> Path:
    clean = target.split("#", 1)[0]
    return (skill_md.parent / clean).resolve()


def detect_person_violation(description: str) -> bool:
    return bool(FIRST_PERSON_RE.search(description.strip()))


def yaml_boolish(value: str | None) -> Any:
    if value is None:
        return None
    lowered = value.strip().lower()
    if lowered in {"true", "yes", "on"}:
        return True
    if lowered in {"false", "no", "off"}:
        return False
    return value
