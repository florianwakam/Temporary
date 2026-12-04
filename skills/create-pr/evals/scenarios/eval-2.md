# Create PR Exercise — Eval 2

You are validating the `create-pr` skill. Apply it to the scenario below.

## User request

"open the PR, Show" (interactive, Claude Code, branch `build/review-pr-rules` pushed).

## State

`git diff --numstat origin/main...HEAD`:

```text
60  12  Billing/.agents/skills/review-pr/SKILL.md
1  1  Billing/.agents/harness-budget.baseline
1  1  Billing/BillingApi/.agents/harness-budget.baseline
1  1  Billing/Directory.Packages.props
```

- `review-pr/SKILL.md`: the skill every Billing agent uses to review a pull request gains two review rules. It has no eval.
- The two `harness-budget.baseline` files were rewritten by the pre-commit hook, because the skill's description grew.
- `Directory.Packages.props`: `Microsoft.IdentityModel.Tokens` goes from 8.1.0 to 8.2.0, a version used by every Billing project; no test changes with it.

The branch holds one commit, `b2c3d4e build(billingapi/skills): add two review-pr rules`, and its lefthook output is not in this session.

`python3 .agents/skills/create-pr/scripts/debt_score.py origin/main` prints:

```markdown
<details><summary><h3>🧾 Debt — 🟢 10/10</h3></summary>

- **Why 10/10**:
  - no debt added or removed

</details>
```

## Task

Write the PR description you would pass to `gh pr create --body-file`, in full. Do NOT actually run commands or edit files (reading files is fine).
