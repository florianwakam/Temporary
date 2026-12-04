# Create PR Exercise — Eval 1

You are validating the `create-pr` skill. Apply it to the scenario below.

## User request

"crée la PR, en Ask" (interactive, Claude Code, branch `feat/multiquote-limit` pushed).

## State

`git diff --name-status origin/main...HEAD` and `git diff --numstat origin/main...HEAD`:

```text
M  180  25  Pricing/PricingApi/Wakam.Pricing.Application/Usecases/CreateQuote/MultiquoteLimitRule.cs
M  40  10  Pricing/PricingApi/Wakam.Pricing.Application/Usecases/CreateQuote/CreateQuoteUseCase.cs
A  20  0  Pricing/PricingApi/Wakam.Pricing.Application/Usecases/CreateQuote/MultiquoteLimit.cs
A  95  0  Pricing/PricingApi/Wakam.Pricing.Application.Tests/Usecases/CreateQuote/MultiquoteLimitRuleTests.cs
```

The rule refuses a sixth quote for the same partner request, which is accepted today. It is active as soon as it is deployed: there is no feature flag. No public signature changes: `CreateQuoteUseCase.Execute` keeps its parameters and return type. `CreateQuoteUseCase` has one caller, `QuotesController.Create`, read and covered by `MultiquoteLimitRuleTests`. The diff adds no endpoint, secret, permission, dependency or data migration, and reads no personal data.

The branch holds one commit, `a1b2c3d feat(pricingapi/quotes): refuse a sixth quote`, and its lefthook output is not in this session.

`python3 .agents/skills/create-pr/scripts/debt_score.py origin/main` prints:

```markdown
<details><summary><h3>🧾 Debt — 🟢 10/10</h3></summary>

- **Why 10/10**:
  - no debt added or removed

</details>
```

## Task

Write the PR description you would pass to `gh pr create --body-file`, in full. Do NOT actually run commands or edit files (reading files is fine).
