# Presentation: the create-or-update-skill skill

Date: 2026-11-06 · Audience: every team writing agent skills in the monorepo · Language: each slide shows English on the left and French on the right.

Why the monorepo keeps its own skill-authoring skill instead of following one from the market: convergence, the Acme context, collective improvement, a frontmatter whose every field is weighed by its use, pros and cons, and agent-agnostic invocation. The skill itself lives at `.agents/skills/create-or-update-skill/SKILL.md`.

## Slides

1. Cover

   ![Cover](01-cover.webp)

2. The skill market is crowded

   ![The skill market is crowded](02-market.webp)

3. What create-or-update-skill does

   ![What create-or-update-skill does](03-what.webp)

4. Why our own: five reasons

   ![Why our own: five reasons](04-reasons.webp)

5. Convergence: a mix, not a choice

   ![Convergence](05-convergence.webp)

6. Fitted to Acme

   ![Fitted to Acme](06-context.webp)

7. In the monorepo, we improve it together

   ![Collaboration](07-collab.webp)

8. Mandatory fields: use, pros, cons

   ![Mandatory fields](08-frontmatter.webp)

9. Optional fields: use, pros, cons

   ![Optional fields](09-optional.webp)

10. Agent-agnostic

    ![Agent-agnostic](10-agnostic.webp)

11. Invocable by any agent: three tiers

    ![Three tiers](11-invocable.webp)

12. Takeaway

    ![Takeaway](12-close.webp)

## Limits checked against the tooling

The skills linter is `Billing/.agents/scripts/validate-skills.py`; the pre-commit hook runs it on Billing skills (`billing-skills-lint`) and on root skills (`monorepo-skills-lint`).

| Limit                                   | Where it is enforced                                                                                              |
| --------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `name` ≤ 64 chars, equal to its folder  | skills linter (E4)                                                                                                |
| `description` ≤ 1,024 chars             | skills linter (E5) and `Billing/.agents/scripts/harness-budget.sh` (Billing scope), from `description-limits.env` |
| `description` over 500 chars            | skills linter warning (W1), from `description-limits.env`                                                         |
| `description` aim ~300 chars            | convention only (`create-or-update-skill` checklist)                                                              |
| `category` one of seven families        | skills linter (E16); a root skill without one also fails `monorepo-skills-overview`                               |
| `company` equal to `acme`              | skills linter (E17)                                                                                               |
| `effort` low, medium or high            | convention only (`create-or-update-skill` checklist)                                                              |
| Any field outside the allowed list      | skills linter (E12)                                                                                               |
| Body < 200 lines                        | convention only; `harness-budget.sh` warns past 500 lines or 5,000 tokens (Billing scope)                         |
| Always-on harness ≤ 15,000 tokens/app   | `harness-budget.sh` pre-commit, root and Billing nodes                                                            |
| ≤ 500 always-on tokens moved per commit | `harness-budget.sh` pre-commit, root and Billing nodes                                                            |

The linter checks the value of `category` and `company` when present; the presence of `category`, `company` and `effort` is checked by the checklist and review.
