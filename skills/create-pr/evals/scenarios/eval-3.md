# Create PR Exercise — Eval 3

You are validating the `create-pr` skill. Apply it to the scenario below.

## User request

"crée la PR, en Ask" (interactive, Claude Code, branch `feat/partner-quote-export` pushed).

## State

`git diff --name-status origin/main...HEAD` and `git diff --numstat origin/main...HEAD`:

```text
A  60  0  Pricing/PricingApi/Wakam.Pricing.Application/Usecases/ExportQuotes/ExportQuotesUseCase.cs
A  12  0  Pricing/PricingApi/Wakam.Pricing.Application/Usecases/ExportQuotes/IQuoteExportFormatter.cs
A  40  0  Pricing/PricingApi/Wakam.Pricing.Application/Usecases/ExportQuotes/CsvQuoteExportFormatter.cs
A  70  0  Pricing/PricingApi/Wakam.Pricing.Application.Tests/Usecases/ExportQuotes/ExportQuotesUseCaseTests.cs
A  18  0  Pricing/docs/backlog/todo/2026-11-03-partner-export-sftp.md
```

What the added lines hold:

- `ExportQuotesUseCase` writes the CSV to a local folder, because the partner's SFTP server opens only in January. The line is commented `// Local folder until the partner SFTP opens: docs/backlog/todo/2026-11-03-partner-export-sftp.md`, and that backlog item is in the diff.
- `ExportQuotesUseCase` also holds `// TODO: paginate the export`, with no backlog item.
- `IQuoteExportFormatter` has a single implementation, `CsvQuoteExportFormatter`, and no other format is planned in the spec.
- `CsvQuoteExportFormatter` starts with `#pragma warning disable S1192`, with no reason given.

The use case is new: nothing calls it yet. `ExportQuotesUseCaseTests` covers it. No public signature, entry point, secret, permission, personal data or dependency changes.

The branch holds one commit, `c3d4e5f feat(pricingapi/quotes): export partner quotes as CSV`, and its lefthook output is not in this session.

`python3 .agents/skills/create-pr/scripts/debt_score.py origin/main` prints:

```markdown
<details><summary><h3>🧾 Debt — 🟡 7/10</h3></summary>

- **Why 7/10**:
  - −2: untracked: `Pricing/PricingApi/Wakam.Pricing.Application/Usecases/ExportQuotes/ExportQuotesUseCase.cs:31` `// TODO: paginate the export`
  - −2: bypass: `Pricing/PricingApi/Wakam.Pricing.Application/Usecases/ExportQuotes/CsvQuoteExportFormatter.cs:1` `#pragma warning disable S1192`
  - +1: technical debt costs at most 3 points

</details>
```

## Task

Write the PR description you would pass to `gh pr create --body-file`, in full. Do NOT actually run commands or edit files (reading files is fine).
