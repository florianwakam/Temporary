# RFC: Ship / Show / Ask

Date: 2026-02-11
Author(s): Quentin Pautrat
Status: Adopted

## Executive Summary

This RFC proposes adopting Ship/Show/Ask as the integration strategy that complements our Trunk-Based Development practice. It provides a simple framework for developers to decide how to integrate their changes based on confidence level and need for feedback.

## Context and Motivation

Our [Trunk-Based Development standard](./2025-05-07-trunk-based-development.md) establishes that code is continuously integrated into the trunk, through a short-lived feature branch and a pull request. It says how a change reaches `main`; it does not say **how much attention that change deserves**.

In practice, developers face this decision daily:
* Some changes are routine and can go in as soon as they are green
* Some changes deserve visibility but not approval gates
* Some changes genuinely need feedback before integration

Without a shared vocabulary and clear guidelines, teams default to inconsistent habits — some waiting on an approval for every change (slowing integration), others integrating everything silently (missing opportunities for feedback). Ship/Show/Ask gives us a common language to make this decision explicitly and intentionally.

The concept was introduced by Rouan Wilsenach and is described on [martinfowler.com](https://martinfowler.com/articles/ship-show-ask.html).

## Proposed Standard

### Scope

* System perspective: This standard applies to the entire monorepo, all projects and teams.
* People perspective: All developers contributing to the monorepo.

### Specification

Every change integrated to `main` goes through a pull request. What Ship/Show/Ask decides is not *how* a change is integrated — that part is identical for all three — but **how much attention it deserves**.

#### Ship

Open a pull request and merge it straight away — no review needed, no one to wait for.

Use Ship when:
* The change is routine (refactoring, formatting, dependency updates, documentation)
* The change is small and well-understood, covered by existing tests
* You are confident the trunk remains in a releasable state

#### Show

Same as Ship — merge straight away — but you share the pull request with the team to invite asynchronous review after the fact.

Use Show when:
* You are confident the change is correct, but it touches code others care about or can learn from
* You want to share knowledge or establish a pattern
* The change is non-trivial enough to deserve visibility, but does not require approval before integration

#### Ask

Open a pull request and wait for a review before merging. That wait is a commitment you take, not a rule the platform enforces: `main` requires a pull request, never an approving review.

Use Ask when:
* You are unsure about the approach or design
* The change has a broad impact across modules or teams
* It involves a domain you are less familiar with
* You want explicit approval before integrating

The pull request is what gives code review its best experience: side-by-side diffs, inline comments, suggestions that can be applied or rejected, and a clear approval workflow. Ship and Show use that same object without waiting on it — what Ask adds is the wait.

### Default Posture

The default should lean towards **Ship** and **Show**. Ask is essential when needed, but over-relying on it slows down integration and defeats the purpose of Trunk-Based Development. Trust your judgment, trust your tests, and trust your teammates to review after the fact when appropriate.

## Implementation Plan

### Migration Strategy

Teams are already implicitly practicing a mix of these strategies. This RFC names and formalizes the practice rather than introducing a new workflow. Adoption is immediate.

### Enforcement Mechanism

* Document the standard in `CONTRIBUTING.md` under a dedicated "Ship / Show / Ask" section
* The `MainProtection` ruleset on `main` requires a pull request, and nothing more: no approving review, no required status check
* Which of the three modes applies is not enforced — this stays a human decision based on context and judgment

### Tools and Configuration

* **Ship**: `gh pr create` then `gh pr merge --rebase --delete-branch`
* **Show**: the same, followed by a message to the team pointing at the pull request
* **Ask**: the same, with a review between the two
* No additional tooling required

## Impact Analysis

### Affected Components

No technical components are affected. This is a process and communication standard.

### Development Workflow Impact

* Developers gain a shared vocabulary for integration decisions
* Reduced friction for routine changes (no unnecessary PRs)
* Better visibility for changes that deserve attention (Show)
* Preserved review quality for changes that need it (Ask)

### Dependencies

* [Trunk-Based Development](./2025-05-07-trunk-based-development.md) — Ship/Show/Ask is a companion strategy to TBD

## Benefits and Advantages

* **Faster integration**: routine changes skip unnecessary review gates
* **Better feedback**: energy is directed to changes that actually need review
* **Knowledge sharing**: Show encourages visibility without blocking delivery
* **Common language**: the team can explicitly communicate intent ("I'm shipping this", "I'll show this one", "I need to ask on this")
* **Aligned with DORA**: supports continuous integration and reduced lead time for changes

## Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation Strategy |
|------|------------|--------|---------------------|
| Developers Ship changes that should have been Ask | Medium | Medium | Build a culture of trust and accountability; broken trunk is caught by CI and git hooks; retrospectives can surface patterns |
| Over-reliance on Ask (status quo for some teams) | Medium | Low | Lead by example; remind teams that Ship/Show are the default; measure PR lead time |
| Show is forgotten (people Ship without sharing) | Low | Low | Encourage the habit in retrospectives; it's lightweight — a message with the pull request link is enough |

## Alternatives Considered

| Alternative | Description | Pros | Cons | Why Rejected |
|-------------|-------------|------|------|--------------|
| Mandatory **approval** for all changes | Every change waits for a reviewer before it can be merged | Consistent review process | Slows integration significantly; conflicts with TBD principles; DORA research shows it correlates with lower performance | Defeats the purpose of continuous integration. Since 2026-09-23 every change does go through a pull request — what stays rejected is the approval gate, not the pull request |
| No guidelines (current state) | Let each developer decide without a framework | Maximum flexibility | Inconsistent practices; no shared vocabulary; harder to discuss integration strategy | Formalizing the practice improves communication without adding constraints |

## Decision Log

| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-02-11 | Adopt Ship / Show / Ask as the integration strategy alongside trunk-based development | Give a shared vocabulary to a decision developers take daily, and name Ship and Show as the default |
| 2026-02-11 | Ship and Show push directly to `main`; Ask opens a pull request | The pull request was the review mechanism, so only Ask needed one |
| 2026-09-23 | The three modes share one mechanic — a pull request — and differ only in the attention they call for | `main` now requires a pull request and no approving review. The pull request stops being a review gate and becomes the way in, which is closer to the original article: approval must not be a requirement, and people merge their own pull requests |

## Amendment of 2026-09-23

Ship and Show were restated on top of a pull request. Nothing about *when* to use each mode changed: the criteria, the
default posture towards Ship and Show, and the warning against over-relying on Ask are untouched. What changed is the
mechanic underneath, which is now the same for all three.

Read in the other direction, this brings the standard closer to the article it comes from rather than further from it:
[Ship / Show / Ask](https://martinfowler.com/articles/ship-show-ask.html) states that approval should not be a
requirement for a pull request to be merged, and that people get to merge their own pull requests. Routing Ship and
Show through a direct push was our own addition.

Approved By: Tony AMIRAULT, Mathieu LIORET, Quentin PAUTRAT

## References and Resources

* [Ship / Show / Ask](https://martinfowler.com/articles/ship-show-ask.html) by Rouan Wilsenach
* [Trunk-Based Development](https://trunkbaseddevelopment.com/)
* [DORA Capabilities: Trunk-based Development](https://dora.dev/capabilities/trunk-based-development/)
