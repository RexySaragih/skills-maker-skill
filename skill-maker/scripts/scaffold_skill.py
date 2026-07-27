#!/usr/bin/env python3
"""Scaffold a tier-appropriate Cursor skill tree."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from string import Template

from common import NAME_RE, VALID_TIERS, eprint

CONSTRAINTS_TMPL = Template(
    """# Agent Constraints — $title

**Skill:** `$name`. When in doubt, follow SKILL.md evidence rules and finish
with the quality pipeline.

---

## Golden rules

| # | Rule |
|---|------|
| 1 | Read domain sources before acting |
| 2 | Follow the default workflow checklist |
| 3 | Do not invent outputs absent from inputs/contracts |
| 4 | Ask only when a wrong choice is costly |
| 5 | Never claim done until the Final quality gate PASSes |

---

## What NOT to do

| Anti-pattern | Why |
|--------------|-----|
| Skipping discovery | Wrong structure / wrong defaults |
| Placeholder deliverables | Ships broken work |
| Skipping the quality gate | Silent defects reach the user |
"""
)

QC_TMPL = Template(
    """# QC Checklist — $title

## Before done

- [ ] Core workflow completed
- [ ] Outputs match templates/contracts
- [ ] Constraints respected
- [ ] Final quality gate PASS (see SKILL.md)
- [ ] User received paths + next steps
"""
)

PROMPTS_TMPL = Template(
    """# $title — Prompt Examples

## Minimal

```text
@$name
<user intent>
```
"""
)

QUALITY_GATE_BLOCK = """
## Final quality gate (required)

Never tell the user the skill/task is done until this gate PASSes.

```text
Quality Progress:
- [ ] Deliverables exist at stated paths
- [ ] Constraints / must-not rules respected
- [ ] Run the skill's validate/QC command (or manual QC checklist for L0)
- [ ] Fix failures and re-run until PASS
- [ ] Hand off: paths, verdict, open questions
```
"""

SKILL_L0 = Template(
    """---
name: $name
description: >-
  $description
disable-model-invocation: true
---

# $title

**Core principle:** $principle

## Instructions

1. Clarify the user goal if ambiguous
2. Perform the workflow
3. Return the deliverable in the expected format
4. Run the Final quality gate below before claiming done

## Examples

Add concrete input → output pairs here.
$quality_gate
"""
)

SKILL_L1 = Template(
    """---
name: $name
description: >-
  $description
disable-model-invocation: true
---

# $title

**Core principle:** $principle

### Reference loading

| When | Read |
|------|------|
| **Always** | [agent-constraints.md](references/agent-constraints.md), [qc-checklist.md](references/qc-checklist.md) |
| **As needed** | [prompt-examples.md](references/prompt-examples.md) |

## Quiet defaults

State defaults in one line when the user omits options.

## Default workflow

```text
Task Progress:
- [ ] Discover inputs
- [ ] Apply workflow
- [ ] Produce deliverables
- [ ] Final quality gate
- [ ] Report outputs
```

## Evidence rules

1. Follow [agent-constraints.md](references/agent-constraints.md)
2. Complete [qc-checklist.md](references/qc-checklist.md) before done
$quality_gate
## Additional resources

- Prompt examples: [prompt-examples.md](references/prompt-examples.md)
"""
)

SKILL_L2 = Template(
    """---
name: $name
description: >-
  $description
disable-model-invocation: true
---

# $title

**Core principle:** $principle

### Reference loading

| When | Read |
|------|------|
| **Always** | [agent-constraints.md](references/agent-constraints.md), [qc-checklist.md](references/qc-checklist.md) |
| **As needed** | [prompt-examples.md](references/prompt-examples.md) |

**CLI:** `python3 scripts/cli.py validate --path <artifact>`

## Default workflow

```text
Task Progress:
- [ ] Discover inputs
- [ ] Produce artifacts
- [ ] python3 scripts/validate.py --path …
- [ ] Final quality gate (must PASS)
- [ ] Report outputs
```

## Utility scripts

**validate.py** — execute as the ship gate (do not skip):

```bash
python3 scripts/validate.py --path ./out
```

## Evidence rules

1. Follow [agent-constraints.md](references/agent-constraints.md)
2. Do not ship on validate FAIL
$quality_gate
"""
)

VALIDATE_PY = '''#!/usr/bin/env python3
"""Validate skill artifacts (fail-closed). Extend checks for your domain."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def domain_checks(path: Path) -> list[str]:
    """Return human-readable errors. Empty list means PASS."""
    errors: list[str] = []
    if not path.exists():
        errors.append(f"missing path: {path}")
        return errors
    if path.is_dir() and not any(path.iterdir()):
        errors.append(f"directory is empty: {path}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate skill artifacts (fail-closed).")
    parser.add_argument("--path", type=Path, required=True)
    args = parser.parse_args()
    errors = domain_checks(args.path)
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''

CLI_PY = Template(
    '''#!/usr/bin/env python3
"""Thin CLI entry for this skill."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> int:
    parser = argparse.ArgumentParser(prog="$name")
    sub = parser.add_subparsers(dest="command", required=True)
    v = sub.add_parser("validate", help="Validate artifacts")
    v.add_argument("--path", required=True)
    args = parser.parse_args()
    if args.command == "validate":
        return subprocess.call(
            [sys.executable, str(ROOT / "validate.py"), "--path", args.path]
        )
    return 2


if __name__ == "__main__":
    sys.exit(main())
'''
)

INSTALL_SH = Template(
    """#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$$(cd "$$(dirname "$${BASH_SOURCE[0]}")" && pwd)"
CURSOR_SKILLS="$${HOME}/.cursor/skills"
KIRO_SKILLS="$${HOME}/.kiro/skills"
CLAUDE_SKILLS="$${HOME}/.claude/skills"
CODEX_SKILLS="$${HOME}/.agents/skills"
LOCAL_BIN="$${HOME}/.local/bin"
PROJECT_SKILLS=""
MODE="symlink"
TARGET="cursor"
SKIP_BIN=0

for arg in "$$@"; do
  case "$$arg" in
    --copy) MODE="copy" ;;
    --kiro) TARGET="kiro"; MODE="copy" ;;
    --claude) TARGET="claude"; MODE="copy" ;;
    --codex) TARGET="codex"; MODE="copy" ;;
    --project)
      TARGET="project"
      PROJECT_SKILLS="$${PWD}/.cursor/skills"
      MODE="copy"
      ;;
    --no-bin) SKIP_BIN=1 ;;
    --help|-h)
      echo "Usage: ./install.sh [--copy] [--project] [--kiro] [--claude] [--codex] [--no-bin]"
      echo "  --no-bin  Skip bin/ CLI install when bin/<name> exists"
      exit 0
      ;;
    *)
      echo "Unknown option: $$arg" >&2
      exit 1
      ;;
  esac
done

SKILLS=($name)

install_skills() {
  local skills_dir="$$1"
  mkdir -p "$$skills_dir"
  for skill in "$${SKILLS[@]}"; do
    local src="$${SCRIPT_DIR}/$${skill}"
    local dest="$${skills_dir}/$${skill}"
    if [[ ! -d "$$src" ]]; then
      echo "Missing: $$src" >&2
      exit 1
    fi
    rm -rf "$$dest"
    if [[ "$$MODE" == "copy" ]]; then
      cp -R "$$src" "$$dest"
      echo "Copied  $$skill -> $$dest"
    else
      ln -sfn "$$src" "$$dest"
      echo "Linked  $$skill -> $$dest"
    fi
  done
}

install_bin_if_present() {
  local src="$${SCRIPT_DIR}/bin/$name"
  local dest="$${LOCAL_BIN}/$name"
  if [[ ! -f "$$src" ]]; then
    return 0
  fi
  if [[ "$$SKIP_BIN" -eq 1 || "$$TARGET" == "project" ]]; then
    return 0
  fi
  chmod +x "$$src"
  mkdir -p "$$LOCAL_BIN"
  ln -sfn "$$src" "$$dest"
  echo "Linked  CLI -> $$dest"
}

case "$$TARGET" in
  claude) install_skills "$$CLAUDE_SKILLS" ;;
  codex)  install_skills "$$CODEX_SKILLS" ;;
  kiro)   install_skills "$$KIRO_SKILLS" ;;
  project) install_skills "$$PROJECT_SKILLS" ;;
  *)      install_skills "$$CURSOR_SKILLS" ;;
esac

install_bin_if_present

echo "Done. Restart the agent or start a new chat."
"""
)

README_TMPL = Template(
    """# $title Skills

Installable agent skill: **$name**.

## Install

```bash
./install.sh
./install.sh --copy
./install.sh --project   # into ./.cursor/skills
./install.sh --kiro
./install.sh --claude
./install.sh --codex
./install.sh --no-bin    # skip bin/ CLI when present
```

## Usage

```text
@$name
<describe the task>
```

Every run must finish with the skill's **Final quality gate**.

## Directory layout

```text
.
├── README.md
├── install.sh
└── $name/
    ├── SKILL.md
    ├── references/
    ├── scripts/
    └── evals/
```
"""
)


def titleize(name: str) -> str:
    return " ".join(part.capitalize() for part in name.split("-"))


def write(path: Path, content: str, *, force: bool) -> None:
    if path.exists() and not force:
        eprint(f"skip existing {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"wrote {path}")


def scaffold(
    *,
    name: str,
    tier: str,
    out: Path,
    description: str | None,
    force: bool,
    as_package: bool,
) -> int:
    if not NAME_RE.match(name):
        eprint("ERROR: --name must be lowercase letters/numbers/hyphens")
        return 2
    if tier not in VALID_TIERS:
        eprint(f"ERROR: --tier must be one of {VALID_TIERS}")
        return 2

    # Content tier is L0–L2. L3 means "package + content L2" (scripts).
    # Use --tier L1 --package for installable markdown/reference skills.
    if tier == "L3":
        content_tier = "L2"
        package_mode = True
    else:
        content_tier = tier
        package_mode = as_package

    title = titleize(name)
    desc = description or (
        f"Performs {title.lower()} workflows for coding agents. "
        f"Use when the user asks for {name.replace('-', ' ')} or mentions @{name}."
    )
    principle = (
        "Prefer reliable, checkable steps over ad-hoc improvisation; "
        "always finish with the quality gate."
    )

    out = out.expanduser().resolve()

    if package_mode:
        pkg_root = out
        skill_dir = pkg_root / name
        pkg_root.mkdir(parents=True, exist_ok=True)
    elif out.name == name:
        skill_dir = out
        pkg_root = None
    else:
        skill_dir = out / name
        pkg_root = None

    skill_dir.mkdir(parents=True, exist_ok=True)
    mapping = {
        "name": name,
        "title": title,
        "description": desc,
        "principle": principle,
        "quality_gate": QUALITY_GATE_BLOCK,
    }

    if content_tier == "L0":
        write(
            skill_dir / "SKILL.md",
            SKILL_L0.substitute(mapping),
            force=force,
        )
    else:
        body = (
            SKILL_L1.substitute(mapping)
            if content_tier == "L1"
            else SKILL_L2.substitute(mapping)
        )
        write(skill_dir / "SKILL.md", body, force=force)
        refs = skill_dir / "references"
        write(
            refs / "agent-constraints.md",
            CONSTRAINTS_TMPL.substitute(name=name, title=title),
            force=force,
        )
        write(
            refs / "qc-checklist.md",
            QC_TMPL.substitute(title=title),
            force=force,
        )
        write(
            refs / "prompt-examples.md",
            PROMPTS_TMPL.substitute(name=name, title=title),
            force=force,
        )

    if content_tier == "L2":
        scripts = skill_dir / "scripts"
        write(scripts / "validate.py", VALIDATE_PY, force=force)
        write(
            scripts / "cli.py",
            CLI_PY.substitute(name=name),
            force=force,
        )

    if content_tier != "L0":
        evals_dir = skill_dir / "evals"
        evals_dir.mkdir(parents=True, exist_ok=True)
        payload = {
            "skill_name": name,
            "evals": [
                {
                    "id": 1,
                    "name": "minimal-happy-path",
                    "prompt": f"Using @{name}, complete a minimal happy-path task.",
                    "expected_output": (
                        "Follows SKILL.md workflow, runs Final quality gate, PASS"
                    ),
                    "files": [],
                    "expectations": [
                        "Agent read SKILL.md",
                        "Agent followed the default workflow",
                        "Agent ran the Final quality gate before claiming done",
                        "Agent did not produce placeholder deliverables",
                    ],
                }
            ],
        }
        write(
            evals_dir / "evals.json",
            json.dumps(payload, indent=2) + "\n",
            force=force,
        )

    if package_mode and pkg_root is not None:
        write(
            pkg_root / "README.md",
            README_TMPL.substitute(name=name, title=title),
            force=force,
        )
        install_path = pkg_root / "install.sh"
        write(install_path, INSTALL_SH.substitute(name=name), force=force)
        install_path.chmod(install_path.stat().st_mode | 0o111)

    pkg_label = "packaged=yes" if package_mode else "packaged=no"
    print(
        f"scaffold complete: {skill_dir} "
        f"(content {content_tier} {pkg_label})"
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scaffold a Cursor skill tree.")
    parser.add_argument("--name", required=True, help="Skill name (kebab-case)")
    parser.add_argument(
        "--tier",
        required=True,
        choices=VALID_TIERS,
        help=(
            "Content tier L0–L2, or L3 (= content L2 + package). "
            "For installable L1 use: --tier L1 --package"
        ),
    )
    parser.add_argument(
        "--out",
        required=True,
        type=Path,
        help="Output directory (skill dir or package root when packaging)",
    )
    parser.add_argument(
        "--description",
        default=None,
        help="Optional description override",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing files",
    )
    parser.add_argument(
        "--package",
        action="store_true",
        help="Write README.md + install.sh at --out (implied for --tier L3)",
    )
    args = parser.parse_args(argv)
    return scaffold(
        name=args.name,
        tier=args.tier,
        out=args.out,
        description=args.description,
        force=args.force,
        as_package=args.package or args.tier == "L3",
    )


if __name__ == "__main__":
    sys.exit(main())
