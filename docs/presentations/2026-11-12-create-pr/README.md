# Presentation: the create-pr skill

Date: 2026-11-12 · Length: 10 minutes · Audience: the Billing team and everyone reviewing its PRs · Language: English on the left, French on the right, or English title with its French line under it.

Why Billing opens every PR through one skill, a Billing skill (`Billing/.agents/skills/`), not a monorepo root one, owned and read by every agent rather than each vendor's own PR habits: one PR shape, four scores predicted from the diff against written thresholds (Impact, Safety, Confidence, Debt) so the reviewer knows where to look before reading, and automatic labels on every PR. The skill itself lives at `Billing/.agents/skills/create-pr/SKILL.md`.

## Slides

| #   | Slide                          | Minutes |
| --- | ------------------------------ | ------- |
| 1   | Cover                          | 0.5     |
| 2   | Why a PR skill in Billing      | 1       |
| 3   | Why own it, for every agent    | 1       |
| 4   | From the diff to a scored PR   | 0.5     |
| 5   | Anatomy of a PR                | 1       |
| 6   | Four predicted scores          | 1       |
| 7   | Every point has a written rule | 1       |
| 8   | Debt is computed, not guessed  | 1       |
| 9   | A real PR, scored              | 1       |
| 10  | In practice: 49 PRs            | 1       |
| 11  | Why trust the scores           | 0.5     |
| 12  | Takeaway                       | 0.5     |

1. Cover

   ![Cover](01-cover.webp)

2. Why a PR skill in Billing

   ![Why a PR skill in Billing](02-why.webp)

3. Why own it, for every agent

   ![Why own it, for every agent](03-agnostic.webp)

4. From the diff to a scored PR

   ![From the diff to a scored PR](04-how.webp)

5. Anatomy of a PR

   ![Anatomy of a PR](05-anatomy.webp)

6. Four predicted scores

   ![Four predicted scores](06-scores.webp)

7. Every point has a written rule

   ![Every point has a written rule](07-criteria.webp)

8. Debt is computed, not guessed

   ![Debt is computed, not guessed](08-debt.webp)

9. A real PR, scored

   ![A real PR, scored](09-example.webp)

10. In practice: 49 PRs

    ![In practice: 49 PRs](10-numbers.webp)

11. Why trust the scores

    ![Why trust the scores](11-trust.webp)

12. Takeaway

    ![Takeaway](12-close.webp)

## Sources of the numbers

The thresholds and criteria are those of `Billing/.agents/skills/create-pr/references/score-legend.md`. The reading guide of slide 6 (what to do with a 🟡 or a 🔴) is a suggestion of this deck, not a rule of the skill.

| Figure                          | Source                                                                                                                       |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| 49 scored PRs, 4–12 Nov 2026    | the last 500 PRs of `acme/monorepo` (`gh pr list --state all --limit 500`), those whose body holds a `Confidence —` fold       |
| Score distribution and averages | the score in each fold heading of those 49 PRs                                                                               |
| Real PR                         | [#5432](https://github.example.com/acme/monorepo/pull/5432), `fix(sessions): restore the Graph session renewal` |
| 44 unit tests                   | `test_*` functions of `scripts/tests/test_debt_score.py`                                                                     |
| 4 eval scenarios, 25 rubrics    | `evals/promptfoo.yaml`                                                                                                       |
| 30 commits on the skill         | `git log --oneline -- Billing/.agents/skills/create-pr`                                                                      |

## Vendor practices behind slide 3

Checked on 2026-11-12; vendor features move fast, so re-check before presenting.

| Agent                | PR description it writes by default                                                                                                                                               |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Claude Code          | `/commit-push-pr` (commit-commands plugin): Summary bullets and a Test plan checklist                                                                                             |
| Codex Cloud          | its own body: its Create PR button skips `gh pr create`, so the repository PR template is not applied ([openai/codex#6750](https://github.com/openai/codex/issues/6750))          |
| GitHub Copilot agent | follows the repository's `pull_request_template.md` ([changelog, 2025-11-05](https://github.blog/changelog/2025-11-05-copilot-coding-agent-now-supports-pull-request-templates/)) |
| Gemini CLI           | no PR-writing convention found; its GitHub Action and extensions review PRs                                                                                                       |

None predicts the risk of the change: the four scores, their thresholds, the Billing commit scopes and the labels come only from `create-pr`. Codex and Gemini CLI read `.agents/skills/` natively, Claude through the `.claude/skills` symlink.
