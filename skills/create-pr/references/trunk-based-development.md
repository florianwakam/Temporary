# RFC: Trunk-based development

Date: 2025-05-07
Author(s): Quentin Pautrat
Status: Adopted

## Executive Summary

This RFC proposes adopting Trunk-Based Development (TBD) as the primary branching strategy for our monorepo.

## Context and Motivation

Trunk-Based Development has been [proven](https://dora.dev/capabilities/trunk-based-development/) by industry research (DORA) to correlate with high-performing engineering organizations. By adopting this approach, we aim to improve our development velocity, code quality, and release reliability.
It's part of the DORA Core Model Capabilities: Fast Flow.

Teams are already used to trunk-based development. It's not new. It was not documented nor enforced. This proposal aims to fix it.

## Proposed Standard

### Scope

* System perspective: This standard applies to the entire monorepo, including all packages, applications, and repositories.
* People perspective: Global impact affecting all development teams working within the monorepo.

### Specification

Our implementation of Trunk-Based Development will follow these core principles:

* The main branch will be our trunk and the **single source of truth**.
* Code is **continuously integrated** into the trunk, with multiple commits per day.
* All development happens through short-lived feature branches, integrated into the trunk with a pull request (refer to [Questions](#questions)).
* The trunk is **always** in a releasable state.

Trunk-based development is a required practice for [continuous integration](https://dora.dev/capabilities/continuous-integration/).
Practicing trunk-based development requires in turn that developers understand how to [break their work up into small batches](https://dora.dev/capabilities/working-in-small-batches/)

The proposed workflow, **as an example**, is as follows:

#### 1. Start Work: Create a branch from the latest trunk

```
git checkout main
git pull --rebase
git checkout -b feature/brief-description
```

*Branch naming should not matter that much due to frequent integration core principle. Nonetheless, it's the first step of many to name things correctly. So better be good from the start.*

#### 2. Develop

Make small, incremental changes with frequent commits.
Frequently run local tests to verify changes.

```
git add -p
git commit -m'feat: Concise message explaining what the feature does.'
git add -p
git commit -m'refactor: Concise message explaining what the refactor does.'
```

#### 3. Integrate: push the branch and open a pull request

```
git push -u origin feature/brief-description
gh pr create --fill
```

The pull request is the way in, not a gate: no approving review is required, and you merge your own. How much
attention you draw to the change before or after merging is the subject of
[Ship / Show / Ask](./2026-02-11-ship-show-ask.md).

#### 4. Merge and clean

Once the CI passes and you are confident the trunk stays releasable, merge your own pull request.

**Do not forget to delete the branch !**
Keep the kitchen clean, for your sake and the rest of us

```
gh pr merge --rebase --delete-branch
```

`--delete-branch` removes the branch both on the remote and locally.

Rebase is the default merge method: each commit of the branch lands on the trunk as is, so its conventional commit
message stays visible to `git log`, `git bisect` and the changelog. Squash (`gh pr merge --squash --delete-branch`) is a
per pull request choice, made deliberately when the branch commits are not worth keeping one by one — work in progress,
fixups, review back-and-forth. Ask yourself the question before merging; rebase when in doubt.

## Implementation Plan

### Migration Strategy

Teams are already familiar with trunk-based development concepts. Therefore, we propose a full roll-out of the strategy rather than a gradual migration.
The theorical implementation timeline:

* Week 1: RFC approval and communication
* Week 2: Update documentation and conduct knowledge sharing sessions
* Week 3: Full adoption across all teams

### Enforcement Mechanism

* Update `CONTRIBUTING.md` with clear guidelines for trunk-based development
* Provide in `CONTRIBUTING.md` a link towards DPF monorepo
* The `MainProtection` ruleset on `main` requires a pull request. It requires no approving review and declares no
  required status check, so the protection is enforceable without adding a wait to anyone's integration.

### Tools and Configuration

* Mob.sh for collaborative coding sessions (optional but recommended)
* Pre-commit check (optional but recommended)

## Impact Analysis

### Affected Components

All repositories and applications within the monorepo will be affected by this standard

### Development Workflow Impact

* Developers will commit code more frequently
* Teams will need to break down large features into smaller increments
* Code reviews will need to be prioritized and completed quickly
* Collaborative coding (pair programming, mob programming) will be encouraged
* Emphasis on keeping the trunk stable at all times

### Build and CI/CD Impact

* Increased frequency of builds due to more frequent commits
* Greater emphasis on automated testing and build stability
* Potential for faster feedback cycles on code quality
* Reduced complexity in release management due to always-releasable trunk

### Dependencies

This standard does not introduce new dependencies but does require:

* Robust automated testing strategy
* Collaborative development tools (optional)

## Benefits and Advantages

### Code Quality and Maintainability

* Smaller, more focused changes make code review more effective
* Continuous integration ensures issues are found and fixed quickly
* Reduced technical debt from long-lived branches

### Developer Experience

* Less time spent resolving merge conflicts
* Faster feedback on code quality and integration issues
* Clearer, more consistent workflow for all developers
* Better alignment with modern development practices

### Performance and Efficiency

* Reduced lead time for changes
* Increased deployment frequency
* Smaller batch sizes lead to faster cycle times
* Less wasted work from abandoned or delayed branches

### Collaboration

* All developers work with the most current code
* Enhanced cross-team collaboration
* Shared ownership of code quality and build health
* Better visibility into ongoing work

## Risks and Mitigations

| Risk                                                     | Likelihood | Impact | Mitigation Strategy                                                                                                                                                 |
|----------------------------------------------------------|------------|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Large features difficult to complete in small increments | Medium     | Medium | Break down large features into smaller, independently valuable increments; implement feature flags to integrate incomplete code without exposing it               |
| Code review bottlenecks                                  | Medium     | High   | Consider collaborative coding (pair/mob programming) for synchronous feedback; prioritize code reviews over other work; use Ship/Show/Ask as integration strategy |
| Build instability                                        | Medium     | High   | Enhance automated test coverage; implement pre-commit hooks; prioritize fixing broken builds above all other work; monitor build health with dedicated dashboards |
| Resistance to change                                     | Low        | Medium | Provide clear documentation and training; highlight benefits with DORA studies; Craft and XP values and principles                                                  |
| History rewrite                                          | Low        | High   | Have regular backup of the repository; Document guidelines                                                                                                          |

## Alternatives Considered

| Alternative                                              | Description                                                  | Pros                                                      | Cons                                                                     | Why Rejected                                                                                               |
|----------------------------------------------------------|--------------------------------------------------------------|-----------------------------------------------------------|--------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| GitFlow                                                  | Complex branching strategy with develop and feature branches | Clear separation of concerns   Structured release process | Complex merge patterns   Long-lived branches   Slower integration cycles | Introduces unnecessary complexity and delays feedback; research shows it correlates with lower performance |
| GitHub Flow                                              | Feature branches with pull requests                          | Simple to understand   Good for open source projects      | Can still lead to long-lived branches   Less emphasis on trunk stability | Less emphasis on continuous integration; doesn't enforce short-lived branches                              |
| Choosing between direct commits vs. short-lived branches | Standardizing on one specific approach                       | Consistency across teams   Clearer guidelines             | Doesn't account for different team sizes/needs   May be too restrictive  | Rejected in 2025 — teams had different needs. Revisited and reversed on 2026-09-23, see the Decision Log   |

## Compatibility with Existing Standards

This standard formalizes and extends existing practices rather than replacing them entirely. It:

* Complements our existing CI/CD practices
* Aligns with our DevOps and continuous delivery initiatives
* May replace team-specific branching strategies

## Examples and Implementation Guidance

### Implementation Guidelines

* Always pull latest trunk before creating a branch
* Keep branches short-lived (**ideally less than a day**)
* [Break large features into small, independently valuable increments](https://dora.dev/capabilities/working-in-small-batches/)
* Prioritize keeping the trunk stable and passing tests
* Consider pair/mob programming for complex changes

### Common Pitfalls

* Creating branches that live too long
* Not breaking features into small enough increments
* Neglecting test coverage, leading to unstable trunk
* Forgetting to delete branches after merging
* Not pulling latest trunk before starting new work

## Testing and Validation

Success can be measured using the following metrics:

* Lead Time for Changes: Time from code commit to production deployment
* Deployment Frequency: How often we deploy to production
* Change Failure Rate: Percentage of changes that result in incidents or rollbacks
* Mean Time to Recovery: Time to recover from failures
* Branch Lifespan: Average lifetime of feature branches
* Merge Conflict Rate: Frequency and complexity of merge conflicts
* Build Stability: Percentage of time trunk build is passing

While measurement is not our current strong suit, these metrics provide a framework for evaluating success in the future and serve as food for thoughts.

## Documentation Requirements

Update CONTRIBUTING.md with trunk-based development guidelines

## Training and Communication Plan

Present RFC findings and decision in an all-hands meeting

## Questions and Open Issues

<details>
    <summary>Why not choose between committing straight to the trunk and short-lived feature branches? — resolved on 2026-09-23</summary>

**Resolved on 2026-09-23: every change is integrated through a short-lived feature branch and a pull request.** The
original reasoning is kept below, unchanged, for the record.

What settled the question was not the threshold this section was waiting for, but the protection of `main`. A rule
asking for one approving review across the whole repository is too coarse to live with, so bypass permissions were
granted broadly and the rule ended up protecting nothing. Making the protection enforceable means every change arrives
through a pull request — and, in exchange, that no approval is required and you merge your own. The energy this
section wanted to spend on not breaking the trunk is untouched: nothing here adds a wait.

---

I tend to think committing straight to the main is the state of the art. It could fail not because people are too many to work together on the same trunk, but because the trunk is too often unstable, not in a releasable state which is one of the core principles of this standard. So instead of being more conservative using pull-request mechanism for example, I believe we should spend our energy to focus on how not to break the trunk.

However, even though we excel at this, maybe it falls short at a certain moment or more exactly at a certain threshold of number of people working simultaneously on the same trunk.

Nevertheless, our teams use both at the moment. We are neither too much or too few to use either. We are not facing the possible challenges, yet.

That's why I don't want to rush to choose either a more conservative approach for everyone at the risk of hurting our delivery performance or a more idealistic approach without enough maturity and hurting the delivery performance in the same fashion.

Let people evaluate their own confidence to not break things and needs for review.

I recommend to read **very carefully** [Committing straight to the trunk](https://trunkbaseddevelopment.com/committing-straight-to-the-trunk/) and [Short-Lived Feature Branches](https://trunkbaseddevelopment.com/short-lived-feature-branches/) for more information.
</details>

## Decision Log

| Date | Decision | Rationale |
|------|----------|-----------|
| 2025-05-07 | Adopt trunk-based development as the branching strategy for the monorepo | DORA research correlates it with high-performing organisations; teams already practised it without it being documented |
| 2025-05-07 | Leave the choice between committing straight to the trunk and short-lived feature branches to each team | Both were in use, neither was hurting us, and the threshold at which the first breaks down was unknown |
| 2026-09-23 | Integrate every change through a short-lived feature branch and a pull request | A ruleset on `main` that cannot be enforced protects nothing. Requiring a pull request is what makes it enforceable; in exchange it requires no approving review and no status check, so integration keeps its pace |
| 2026-10-07 | Merge pull requests with rebase by default; squash only as a deliberate per pull request choice | Small, conventional commits are what this standard asks for; squashing them by default throws that granularity away. Rebase keeps the trunk linear, as the [rebase-only synchronization standard](./2026-08-04-rebase-only-workflow.md) does for branches |

## Amendment of 2026-09-23

The workflow example, the branching principle and the enforcement mechanism were restated around the pull request. The
open question on committing straight to the trunk is marked resolved rather than deleted: the reasoning that kept it
open is still worth reading, and what closed it was a constraint on `main`, not a reversal of that reasoning.

Approved By: Tony AMIRAULT, Mathieu LIORET, Quentin PAUTRAT

## Amendment of 2026-10-07

The merge step switches its default from squash to rebase. Squash stays available, as a choice made per pull request
rather than a habit. Squash merge was only ever written in the example command; no decision recorded it, so this
amendment records the default rather than reverses one.

| Merge method | Trunk history | Branch commits | Decision |
|---|---|---|---|
| Rebase | Linear | Kept, one by one | Default |
| Squash | Linear | Collapsed into one commit | On demand, per pull request |
| Merge commit | Non-linear | Kept, plus a merge commit | Not allowed (disabled on the repository) |

Approved By: [pending]

## References and Resources

* DORA Research: Capabilities: [Trunk-based Development](https://dora.dev/capabilities/trunk-based-development/)
* Trunk-Based Development: https://trunkbaseddevelopment.com/
* Continuous Delivery by Jez Humble and David Farley
* DevOps Handbook by Gene Kim, Jez Humble, Patrick Debois, and John Willis
* Fast git handover for collaborative coding practice: [mob.sh](https://mob.sh/)
