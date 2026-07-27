# Anti-Patterns

| Anti-pattern | Fix |
|--------------|-----|
| Megadoc SKILL.md (500+ lines) | Split to `references/` + load table |
| Speculative `scripts/` | Drop to L1 until transforms exist |
| Empty reference stubs | Delete or write real content |
| Nested reference chains from SKILL.md | Link SKILL.md → ref only |
| Vague skill name (`helper`) | Rename to domain verb/noun |
| First-person description | Rewrite third person WHAT+WHEN |
| Too many tool options | One default + one escape hatch |
| Time-sensitive forks | “Current method” + collapsed legacy |
| Windows paths | Use `/` paths only |
| Install into `skills-cursor` | Use `~/.cursor/skills` |
| Copy create-skill as deliverable | Baseline → refine |
| Multiple unrelated jobs in one skill | Split skills |
| Force L3 for leaf skills | Match packaging to share intent |
| Skip Final quality gate | Embed gate + run `qc --ship` |
| Unfinished validate stubs | Implement fail-closed checks |
| Secrets in skill tree | Remove; follow security.md |
| Claiming done without qc | Run `skill-maker qc --ship` |
| Overwriting eval fixtures as scratch | Write to a temp/out directory |

---

## create-skill drifts to correct

| create-skill baseline | Enterprise refine |
|-----------------------|-------------------|
| Simple `skill/` folder | Tiered L0–L3 + optional package root |
| Optional scripts mention | Mandatory complexity gate before scripts |
| Summary checklist only | `validate` + `qc --ship` + evals |
| Single complete example | Tier templates + worked example + fixtures |
