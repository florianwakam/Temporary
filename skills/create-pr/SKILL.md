---
name: create-pr
description: "[Acme] Create a Pull Request with a structured description (why, impact, safety, confidence and debt scores, next steps, approach in details) and apply Ship/Show/Ask; PRs from AI workflow skills are always Ask. Use when the user asks to open a PR, create a pull request, or push for review."
effort: low
category: delivery
company: acme
---

# Create PR

## References

- `references/ship-show-ask.md` — integration strategy: all three modes go through a PR. **Ship** and **Show** need no review; **Ask** waits for one.
- `references/trunk-based-development.md` — `main` only takes changes through a pull request; no approving review is required.
- `references/score-legend.md` — the Score legend fold: thresholds, File kinds and every criterion of the four scores.
- `scripts/debt_score.py` — computes the Debt fold from the diff.

## PR title

Follow the Conventional Commits format: `type(project/area): description`.

Example: `feat(billingapi/domain): add premium calculation`

## Labels

Add a label to identify the PR's nature at a glance :

- `feat` → `enhancement`
- `fix` → `bug`
- `docs` → `documentation`
- `build` → `tool`
- scope `standards` → `standard`

No match? Skip the label. Only labels that already exist on acme/monorepo (`GH_HOST=github.example.com gh label list`) are listed here: `gh pr create` fails on an unknown label, so never add one that is not in that list. The caller can pass extra labels with additional `--label` flags.

Always add the strategy label, on top of the nature label: `ship`, `show` or `ask`. It records the strategy chosen when the PR is opened and is never changed afterwards, even if the PR ends up merged differently.

## Merging

This skill merges **Ship** and **Show** PRs right after creating them, without asking again and without waiting for the GitHub status checks. It never merges an **Ask** PR — it waits for a manual review and the user merges it.

**AI workflow skills always Ask.** A PR opened on behalf of `specify`, `implement`, `review-spec-implementation`, the build-feature program, `run-migration-workflow`, `fix-mutants`, `learn` or `improve-workflow` is always **Ask**, whatever the size of the change.

**Merge only a finished implementation (Ship and Show).** The gate is local, not GitHub's: the pre-commit hook already built and tested every commit. Merge right after `gh pr create` when the implementation is done — every commit pushed, the work complete, nothing left to add on the branch. Not done yet → keep committing on the branch and merge once it is. Don't wait for the PR status checks (`main` requires none, see `references/ship-show-ask.md`); if one turns red after the merge, fix it forward with a new PR.

Merge with `GH_HOST=github.example.com gh pr merge <number> --squash --delete-branch` — `--delete-branch` removes the branch on the remote and locally.

## Strategy badge

The first line of every PR description is the strategy badge, so the reader sees the expected attention before anything else. It mirrors the strategy label and is never changed afterwards:

- Ship → `> 🚢 **Ship** — merged right away, no review needed`
- Show → `> 👀 **Show** — merged right away, feedback welcome after the fact`
- Ask → `> 🤙 **Ask** — waiting for a manual review before merging`

## PR description structure

A caller with its own PR template (`deliver-increment`, `fix-mutants`, `fix-nullable-files`) replaces this structure; only the strategy badge stays.

Every section heading has the same size and starts with its emoji, in an `<h3>` inside a `<summary>`, so every section can fold: Why, Review focus and Next steps are `<details open>`, unfolded by default; the score folds are closed, their score in the heading (`<summary><h3><emoji> <name> — <score></h3></summary>`). 🔽 Details is a plain `### 🔽 Details` heading; the folds under it are smaller, a bold `<summary>`.

```markdown
> <strategy badge: 🚢 Ship | 👀 Show | 🤙 Ask>

<details open><summary><h3>🎯 Why</h3></summary>

<!-- What triggered this PR and what problem it solves. -->

</details>

<!-- The 📦 Impact, 🛡️ Safety, 🔍 Confidence and 🧾 Debt folds, computed from the diff, see "Scores" below. -->

<details open><summary><h3>🧐 Review focus</h3></summary>

<!-- Optional. What to pay attention to, open questions, known trade-offs. -->

</details>

<details open><summary><h3>⏭️ Next steps</h3></summary>

<!-- Optional. Follow-up work or pending decisions. -->

</details>

### 🔽 Details

<!-- Folds only, each summary stating what it holds: 🧭 Approach, then 🪝 Commit hooks (always, see "Commit hooks" below), then 📏 Score legend, last (see "Score legend" below). -->

<details><summary><b>🧭 Approach</b> — <the chosen solution in a few words></summary>

<!-- Why this solution and not another — what the diff doesn't explain. -->

</details>
```

## Scores

Four predicted scores out of 10, right after Why, set from the diff of the branch before any review: a prediction of the risk, never a review verdict. Read `git diff --name-status origin/main...HEAD`, `git diff --shortstat origin/main...HEAD`, `git diff origin/main...HEAD` for the modified files, and `git grep` for the callers of the changed code, then apply the criteria of `references/score-legend.md`. All four read the same way: **the higher the better**, 10 the best.

| Fold          | Answers                                     | Holds, after its Why                                                                                                                                |
| ------------- | ------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| 📦 Impact     | how much existing code the change reaches   | **Files**: added, modified, deleted, lines `+x / −y` · **Scope**: the projects and areas modified · **Callers**: the files calling the changed code |
| 🛡️ Safety     | how little can go wrong once merged         | **Security**: the surface touched, or none · **At deploy**: what becomes active, behind which flag                                                  |
| 🔍 Confidence | how sure the reviewer can be nothing breaks | **Tests**: added and modified tests, what ran and its result (it replaces a Testing section)                                                        |
| 🧾 Debt       | how little debt the change adds             | the fold `scripts/debt_score.py` prints, as is: one line per technical or accidental debt added, and the debt removed                               |

- One folded heading per score, never a table: the colour and the value stand in the heading (`<summary><h3>📦 Impact — 🟡 5/10</h3></summary>`), so a closed fold still tells the score.
- Unfolded, the fold opens with `**Why <n>/10**`: one nested bullet per point it sets or deducts, with its reason (`5: production lines modified in BillingApi`), never one long line; then the facts of its row above.
- A score below 🟢 adds **To raise the score** right after its Why: one action per actionable point, with the points it gives back (`add a test covering the new branch (+3)`); when every point is structural, one line `none, structural: <reason>`.
- Classify each changed file with the **File kinds** of `references/score-legend.md` first: the scores count production, agent instruction, test and configuration lines, never generated files.
- Debt is computed, never guessed: from `Billing/`, run `python3 .agents/skills/create-pr/scripts/debt_score.py origin/main`, with one `--accidental <module|projects|teams>[+irreversible] "<file:line>: <reason>"` per judged item of the Score legend's checklist the diff proves, and paste the fold it prints as is, then add **To raise the score** below 🟢. Technical debt (task tags, bypasses) stays local and costs 3 points at most; accidental debt spreads beyond the change and caps the score by its reach.
- Inside `<details>`, leave a blank line after `</summary>` and before `</details>`: GitHub renders Markdown only then.

```markdown
<details><summary><h3>📦 Impact — 🟡 5/10</h3></summary>

- **Why 5/10**:
  - 5: production lines modified in one project (`BillingApi`)
- **To raise the score**: none, structural: the rule lives in `BillingApi`
- **Files**: 4 changed (1 added, 3 modified), +240 / −35 lines
- **Scope**: `BillingApi` quote validation
- **Callers**: 1 file calls the changed code (`QuotesController`)

</details>

<details><summary><h3>🛡️ Safety — 🟡 7/10</h3></summary>

- **Why 7/10**:
  - −2: existing behaviour changes at deploy, without a flag: a quote accepted today is refused
  - −1: 240 production lines added or modified, beyond 200
- **To raise the score**:
  - put the new rule behind a flag off at deploy (+2)
- **Security**: none: no entry point, secret, permission, personal data or dependency changes
- **At deploy**: the new quote rule applies to every partner at once

</details>

<details><summary><h3>🔍 Confidence — 🟢 10/10</h3></summary>

- **Why 10/10**:
  - every changed path has a test in the diff
- **Tests**: +6 tests in `QuoteValidatorTests`; pre-commit build, tests and coverage green

</details>

<details><summary><h3>🧾 Debt — 🟡 4/10</h3></summary>

- **Why 4/10**:
  - −1: tracked: `Billing/BillingApi/Quotes/QuoteValidator.cs:12` `// TODO: partner limit, docs/backlog/todo/2026-11-03-partner-quote-limit.md`
  - −2: bypass: `Billing/BillingApi/Quotes/QuoteValidator.cs:30` `#pragma warning disable S1192`
  - −3: accidental, one module: inheritance: `Billing/BillingApi/Quotes/QuoteRule.cs:5` `public abstract class QuoteRule`
- **To raise the score**:
  - keep the rules as plain classes until a third one needs the base class (+3)
  - fix the S1192 finding and drop the `#pragma` (+2)

</details>
```

## Score legend

The last fold of every PR description, under 🔽 Details, after Commit hooks: copy the fold of `references/score-legend.md` as is. It holds the thresholds and every criterion the four scores use, nothing about this PR's scores.

## Commit hooks

A fold of its own under 🔽 Details, never a line inside another fold: the commit hooks are the gate of every commit, so its summary tells what ran, how long it took and whether it was green. Recap each commit hook step, so slow hooks show up PR after PR. Source: lefthook's own summaries in the output of each `git commit` run this session — the `commit-changes` skill captures it in full. Each hook (`pre-commit`, `commit-msg`, `post-commit`) prints `summary: (done in <duration>)`, then one `✔️ <step> (<duration>)` line per step that ran (`🥊` when it failed); skipped steps are not listed.

- One table per commit of the branch, in commit order: each step that ran, hook by hook in execution order, with its duration in seconds, one decimal, and its configured timeout from `lefthook dump --format toml` (`none` when it has none). The commit total is the sum of its hooks' `done in`.
- Name the steps as the output prints them; never list or hard-code hook names here, so the section stays right when hooks change.
- Bold the slowest step of each commit.
- Wrap it in `<details><summary><b>🪝 Commit hooks</b> — <total of all commits> · <n> steps green</summary>`, closed, after Approach.
- A commit whose hook output is not in this session (committed elsewhere, `--no-verify`, amended): one line `<sha> — not captured`, never a guess; the summary then says `<k> of <m> commits captured`.
- Always present: no captured output for any commit of the branch → the summary says `not captured` and the section holds one `<sha> — not captured` line per commit.

```markdown
<details><summary><b>🪝 Commit hooks</b> — <total of all commits> · <n> steps green</summary>

**`<sha>` <commit subject>** — <commit total>

| Hook   | Step   | Duration      | Timeout           |
| ------ | ------ | ------------- | ----------------- |
| <hook> | <step> | <duration>    | <timeout \| none> |
| <hook> | <step> | **<slowest>** | <timeout \| none> |

</details>
```

## Workflow

### 1. Prepare the branch

The branch should already be pushed (the post-commit git hook runs `git push -u origin HEAD`). If it is not — no hook for this project, or an amend — push it: `git push -u origin HEAD`. Never open a PR from `main`.
GitHub Enterprise: prefix `gh` commands with `GH_HOST=github.example.com`.
Self-assign the PR creator: every `gh pr create` includes `--assignee @me` (resolves to the authenticated GitHub user) so the PR author appears in Assignees.

### 2. Draft PR description

**Generate the PR body** following the structure defined above:

- **Strategy badge**: first line, one of the three above, matching the `--label` strategy
- **Why**: What triggered this PR and what problem it solves
- **Impact, Safety, Confidence, Debt**: the four score folds, from the diff (see _Scores_); how it was validated goes in Confidence's **Tests**
- **Review focus** (optional): What to pay attention to, open questions, known trade-offs
- **Next steps** (optional): Follow-up work or pending decisions
- **Details**: a `### 🔽 Details` heading holding folds only: Approach (why this solution and not another — what the diff doesn't explain), Commit hooks (always, see _Commit hooks_), then the Score legend fold, copied as is, last

Write the body to a file with a heredoc (`cat > <file> <<'EOF'`) and pass `--body-file <file>`: a bare `cat > <file>` waits on stdin until the tool times out. macOS has no `timeout` command.

### 3. Apply the strategy

**Pure execution — no strategy decision here.** When invoked from `commit-changes`, the strategy was already chosen at its decision point (step 5) — execute it, don't re-decide. Invoked directly, apply the strategy the user stated; if none is stated, ask the user with your recommendation (see `commit-changes` step 5). Invoked from an AI workflow skill, the strategy is always Ask.

All three strategies open the PR the same way; `PR_FROM_SKILL=1` lets it past the hook that refuses a raw `gh pr create`:

```bash
PR_FROM_SKILL=1 GH_HOST=github.example.com gh pr create \
  --title "type(project/area): description" \
  --body "<generated PR description following the structure>" \
  --base main \
  --label <label> \
  --label <ship|show|ask> \
  --assignee @me
```

#### **Ship** — open, merge right away

1. Create the PR (above), no reviewer.
2. Implementation done (see _Merging_) → merge it right away, without waiting for the checks: `GH_HOST=github.example.com gh pr merge <number> --squash --delete-branch`.
3. No Slack message — Ship draws no attention to the change.

#### **Show** — open, merge right away, share

1. Create the PR (above), no reviewer.
2. Implementation done (see _Merging_) → merge it right away, without waiting for the checks: `GH_HOST=github.example.com gh pr merge <number> --squash --delete-branch`.
3. Generate a Slack message sharing the merged PR for after-the-fact feedback:

   ```text
   [SHOW] 👀 *type(project/area): short description*
   🔗 <PR URL>

   Context: <current situation or problem — 1 sentence>
   Why: <what this changes and why it matters now — 1 sentence, omit if obvious>
   > <context: team / area / motivation>
   ```

#### **Ask** — open and wait for a manual review

- Unsure about approach
- Broad impact
- Want explicit approval
- Always, for PRs opened by an AI workflow skill

**Actions**:

1. Create the PR (above) — no default reviewer team (see note below). Do not merge it, even once its checks are green — it waits for a manual review, and the user merges it.

2. Add a reviewer only when one is actually resolvable — a named individual, or a team confirmed (via `gh api orgs/acme/teams` and `gh api orgs/acme/teams/<slug>/repos`) to have access to this repo:
   - Team: `--reviewer acme/<team-slug>`
   - Individual: `--reviewer <username>`
   - Multiple: `--reviewer user1,user2,acme/team`

   No default team is hardcoded here — `acme/software` doesn't exist as a team, and guessing a replacement is unsafe (e.g. `ent:squad_digital_office` looked plausible but only has access to `acme/claims-mgmt-proto`, not `acme/monorepo`). If the user hasn't named a reviewer, leave the PR without one rather than guess.

3. Generate Slack message (link first, then Context + Why + Review):

   ```text
   [ASK] 🤙 *type(project/area): short description*
   🔗 <PR URL>

   Context: <current situation or problem — 1 sentence>
   Why: <what this changes and why it matters now — 1 sentence, omit if obvious>
   Review: <what to look at + open question or trade-off — 1 sentence>
   > <context: team / area / motivation>
   ```

**Slack message rules**:

- Link first, then Context, Why, (Review for Ask only), context tag.
- Context and Why are 1 sentence each — skip Why when the change is self-evident.
- Keep it scannable on mobile: no walls of text, no diff dumps. The reader should know _what_ and _why_ in 5 seconds, then click.
