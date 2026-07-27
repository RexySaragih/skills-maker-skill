# Discovery — Requirements Gathering

Infer from conversation first. Ask only when a wrong assumption ships the
wrong skill.

---

## Always capture (infer or ask)

1. **Purpose** — one job
2. **Triggers** — WHEN phrases for the description
3. **Domain knowledge** — non-obvious rules
4. **Output contract** — templates / must-nots
5. **Storage** — personal / project / installable package
6. **Verbatim text** — exact copy to preserve
7. **Auto-invoke?** — default `disable-model-invocation: true`

---

## AskQuestion patterns (when available)

Prefer structured choices:

- Storage: Personal (`~/.cursor/skills`) / Project (`.cursor/skills`) / Package repo
- Needs deterministic validate/convert scripts? Yes / No / Unsure
- Auto-trigger from ambient context? No (default) / Yes

If AskQuestion is unavailable, ask the same options conversationally in one
short message.

---

## Collision check

Before scaffolding name `foo`:

1. Check `~/.cursor/skills/foo`
2. Check project `.cursor/skills/foo`
3. If occupied by a different path — warn user; ask overwrite vs rename

`skill-maker qc` warns on personal-skills collisions automatically.

---

## Split when needed

If the user requests two unrelated jobs (e.g. “commit messages + image pipeline”),
propose **two skills** with names/tiers, then implement sequentially (or the
one they prioritize first).
