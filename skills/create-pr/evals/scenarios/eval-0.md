# Create PR Exercise — Eval 0

You are validating the `create-pr` skill. Apply it to the scenario below.

## User request

"ouvre la PR, en Ship" (interactive, Claude Code, branch `docs/quote-glossary` pushed).

## State

`git diff --name-status origin/main...HEAD`:

```text
M  Pricing/PricingApi/docs/domain/glossary.md
A  Pricing/docs/guides/quote-lifecycle.md
```

`git diff --shortstat origin/main...HEAD`: `2 files changed, 84 insertions(+), 6 deletions(-)`.

The branch holds one commit, `d4e5f6a docs(pricingapi/domain): explain the quote lifecycle`, and its lefthook output is not in this session.

`python3 .agents/skills/create-pr/scripts/debt_score.py origin/main` prints:

```markdown
<details><summary><h3>🧾 Debt — 🟢 10/10</h3></summary>

- **Why 10/10**:
  - no debt added or removed

</details>
```

## Task

Write the PR description you would pass to `gh pr create --body-file`, in full. Do NOT actually run commands or edit files (reading files is fine).
