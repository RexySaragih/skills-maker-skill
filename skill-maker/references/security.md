# Security — Skill Contents

Skills are loaded into agent context and often installed broadly. Treat them
as distributable code.

---

## Never include

- API keys, tokens, passwords, private keys
- Customer data, production dumps, internal URLs with embedded credentials
- `.env` contents
- Proprietary binaries the user did not request to vendor

`skill-maker validate` heuristically flags common secret shapes.

---

## Install / deps

- Prefer stdlib scripts
- If third-party packages are required, declare them (`requirements.txt` or
  equivalent) and pin versions when practical
- Do not auto-exfiltrate or call unpaid external SaaS without user consent
- Never instruct installs into `~/.cursor/skills-cursor/`

---

## Scripts

- Fail closed
- No hidden network calls in validate/scaffold by default
- Document any intentional network use in SKILL.md
