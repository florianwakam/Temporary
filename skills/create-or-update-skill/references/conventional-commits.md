# RFC: Adopt Conventional Commits Specification

## Revision History

| Date       | Author          | Description                                                                 | Approved   |
|------------|-----------------|-----------------------------------------------------------------------------|------------|
| 2025-06-12 | Quentin PAUTRAT | Initial version                                                             | 2025-06-20 |
| 2026-02-26 | Florian METOZ   | Added canonical type definitions; added Known Inconsistencies               | 2026-03-03 |
| 2026-03-11 | Florian METOZ   | Clarified `build` covers AI agent/tooling files                             | 2026-03-12 |
| 2026-04-01 | Kévin LE DU     | Clarified `!` placement: must follow scope, before `:`                      | 2026-04-02 |
| 2026-03-03 | Florian METOZ   | Clarified scope separator semantics: `/` for hierarchy, `,` for enumeration | 2026-04-14 |
| 2026-09-15 | Arthur ISNARD   | Narrowed `build`; dependency version bumps are `chore`                      | 2026-09-17 |

_Worth to note: Even tho Conventional Commits is already adopted I wrote this RFC as it was brand new. Why ? Because it provides a lot of useful informations about why it matters and how we could do differently/better, for knowledge purpose._

## Executive Summary

This RFC proposes adopting the Conventional Commits specification as the standard for all Git commit messages across our monorepo. This lightweight convention will create an explicit, machine-readable commit history that improves cross-team communication and provides better project traceability.

## Context and Motivation

### Current Issues

* __Inconsistent commit messages:__ Teams use different formats, making it difficult to understand the nature and scope of changes across the monorepo
* __Poor cross-team visibility:__ Unclear commit messages make it challenging for teams to understand changes in shared dependencies or cross-cutting concerns
* __Inefficient code reviews:__ Reviewers spend time deciphering what changes actually do rather than focusing on implementation quality
* __Difficult project navigation:__ New team members and existing developers struggle to understand project history and evolution

### Pain Points

* Teams struggle to identify breaking changes in dependencies
* Cross-team coordination suffers from unclear change communication
* New team members find it difficult to understand project history and evolution
* Code reviewers cannot quickly understand the scope and intent of changes

## Proposed Standard

### Scope

__System Perspective:__

* The entire monorepo - all packages, applications, and shared libraries
* All file types and technologies within the monorepo
* All development workflows including feature development, bug fixes, and maintenance

__People Perspective:__

* Global impact (entire monorepo) - affects all developers and teams
* Cross-cutting impact on release management, DevOps, and documentation teams

## Specification

### Commit Message Format

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

### Required Types

> **Core rule**: `feat` and `fix` target the users of the software (application users or library consumers). A change to build tooling that "adds a feature" to the developer workflow is a `build`, not a `feat`.

* __feat__ — Introduces a new feature. For the user, not for build scripts. _(SemVer: MINOR)_
* __fix__ — Patches a bug. For the user, not a fix to a build script or configuration. _(SemVer: PATCH)_
* __perf__ — A performance improvement in production code. For the user, not build or tooling speed. _(SemVer: PATCH)_
* __docs__ — Documentation changes only. No production code modified.
* __style__ — Formatting changes only (whitespace, semicolons, indentation). No change to code meaning or behavior.
* __refactor__ — Refactoring of production code that neither fixes a bug nor adds a feature (e.g. renaming a variable, extracting a method).
* __test__ — Adding or correcting tests. No production code change.
* __build__ — Changes to the system used to develop and build the software, not to what runs for the user: build configuration, analyzers, formatters, git hooks, dependency-management setup, AI agent configuration and skills (`AGENTS.md`, `.agents/skills/`). Dependency version bumps are `chore`, not `build`.
* __ci__ — Changes to CI/CD configuration files and scripts.
* __ops__ — Operational changes: infrastructure, deployment, monitoring, backup, recovery.
* __chore__ — Miscellaneous maintenance that fits no other type. Includes dependency and toolchain version bumps, Renovate or manual (`chore(wakamapi/deps): update dependency wolverinefx to v6`).
* __revert__ — Reverts a previous commit.

#### `build` vs `chore`

`build` is reserved for the build and development system. Bumping a version — application dependency, dev tool, `mise.toml`, base image, GitHub Action — is `chore`. Changing how the software is built or how dependencies are resolved (`.csproj`, `Dockerfile`, central package management, lock-file mode, Renovate rules) is `build`. Adding or removing a dependency belongs to the `feat`/`refactor` that needs it.

Decided on PR #2538 (2026-09-08): Renovate commits are `chore(<scope>/deps)`, the ecosystem default, and never `fix`, which the DORA remediation detection counts as a rollforward.

### Optional Scope

Scope provides additional contextual information about the area of change. It is optional — omit it when the change is global or hard to assign to a single component.

Examples:
* `feat(auth): add OAuth integration`
* `fix(pricing): correct premium calculation`
* `ci(docker): update base image`
* `feat(portfolio-monitoring): assess a partner`

#### Scope separator semantics

Two separators are used with distinct, complementary meanings:

* `/` **(slash) — hierarchy / application tree**: indicates a sub-area within a context
* `,` **(comma) — enumeration**: lists multiple independent contexts or areas

| Pattern | Meaning | Example |
|---|---|---|
| `(context/area)` | One area inside one context | `feat(pricingapi/commissions): ...` |
| `(context1,context2/area)` | Same area across multiple contexts | `feat(pricingapi,wakamapi/commissions): ...` |
| `(context/area1,area2)` | Multiple areas inside one context | `feat(pricingapi/commissions,taxes): ...` |

```
# Feature on commissions within the pricingapi context
feat(pricingapi/commissions): add sliding scale support

# Same feature spanning pricingapi and wakamapi contexts
feat(pricingapi,wakamapi/commissions): align commission model

# Feature touching both commissions and taxes within pricingapi
feat(pricingapi/commissions,taxes): harmonize rate application
```

> **Recommended**: Prefix the scope with the application context (e.g. `pricingapi`, `wakamapi`) to make cross-team impact immediately visible — especially valuable in a monorepo. This is not mandatory; omit it when the context is obvious or the change is truly cross-cutting.
>
> **Note**: Scope is for human readability only — no tool in our stack currently parses or enforces it. AI tools (Warp, Copilot, etc.) and automated tools like Renovate may not follow this convention when generating commit messages; correct them when reviewing.

### Breaking Changes

Breaking changes MUST be indicated by:

* Adding `!` after type/scope, and **always after the scope parentheses** when a scope is present:
  * Without scope: `feat!: remove deprecated API endpoint`
  * With scope: `feat(wakamapi,auth)!: remove deprecated API endpoint`
* Including `BREAKING CHANGE:` footer with description

> **`!` placement rule**: `!` is the last element before `:`. `feat!(scope):` is **incorrect** — the correct form is `feat(scope)!:`.

_Breaking change correlates with `MAJOR` in Semantic Versioning_

### Examples

```
# Feature with scope
feat(payment): add credit card validation

# Bug fix
fix: resolve memory leak in data processing

# Breaking change with footer
feat!: migrate to new authentication system

BREAKING CHANGE: API tokens now require additional scope parameter

# Documentation
docs: update API integration guide

# Multi-package change
feat(user-service,auth-service): implement SSO integration

Implement single sign-on functionality across user management
and authentication services with SAML 2.0 support.

Closes #123
```

## Implementation Plan

### Migration Strategy

__Phase 1: New Development (Weeks 1-2)__

* All new commits on main branch must follow Conventional Commits
* Teams continue existing practices on feature branches during transition

__Phase 2: Adoption (Weeks 3-4)__

* Follow adoption

__Phase 3: Full Adoption (Week 5+)__

* Encourage Conventional Commits for all branches
* Historical commits remain unchanged (no rewriting)

## Impact Analysis

### Affected Components

* All projects and teams in the monorepo
* Code review processes benefiting from clearer change intent

### Development Workflow Impact

* __Commit creation:__ Developers use structured format
* __Code reviews:__ Clearer understanding of change intent from commit messages
* __Debugging:__ Easier to trace when specific types of changes were introduced

### Build and CI/CD Impact

* __Positive:__ Better understanding of change scope for deployment decisions
* __Minimal:__ No immediate changes to CI/CD processes
* __Setup:__ Optional commit validation tools for individual developer use

## Benefits and Advantages

### Code Quality and Maintainability

* __Explicit change intent:__ Every commit clearly states what type of change it represents
* __Atomic commits:__ Convention encourages focused, single-purpose commits
* __Better git history:__ Structured messages make project evolution easier to understand

### Developer Experience

* __Faster onboarding:__ New developers quickly understand project changes through clear commit history
* __Reduced cognitive load:__ Standardized format eliminates decision fatigue about commit message structure
* __Better tooling:__ IDE extensions and CLI tools provide guided commit creation

### Performance and Efficiency

* __Faster code reviews:__ Reviewers immediately understand change scope and intent
* __Better project navigation:__ Structured history makes it easier to find specific types of changes

### Collaboration

* __Cross-team communication:__ Clear understanding of changes affecting shared dependencies
* __Release coordination:__ Automated identification of breaking changes across packages
* __Audit trail:__ Easy to track when and why specific changes were made

### Future Possibilities

* __Automatic changelog generation:__ If needed in the future, the structured commit history will enable automated changelog creation
* __Semantic versioning:__ Foundation for automated version bumping if required later
* __Release automation:__ Structured commits can drive release processes when needed
* __CI/CD validation:__ Implement automated commit message validation if consistency becomes an issue
* __Intelligent CI/CD workflows:__ Enable automated decisions based on commit types (skip tests for docs, etc.)
* __Optional local validation:__ Implement local validation and help
* __Pre-commit hooks:__ Implement automated local validation if adoption consistency becomes an issue
* __Commit message helpers:__ Provide guided commit creation tools (commitizen)

## Risks and Mitigations

| Risk                               | Likelihood | Impact | Mitigation Strategy                                                          |
|------------------------------------|------------|--------|------------------------------------------------------------------------------|
| Developer resistance to new format | Low        | Medium | - Already adopted - Provide training, tooling, and gradual enforcement       |
| Inconsistent adoption across teams | Low        | High   | - Already adopted - Automated validation in CI/CD, pre-commit hooks       |
| Overhead in commit creation time   | Low        | Low    | - Already adopted - Commit helper tools (commitizen) make process faster     |
| Breaking existing git workflows    | Low        | Low    | - Already adopted - Maintain backward compatibility, no history rewriting    |
| Low adoption without enforcement        | Low        | Medium    | - Already adopted - Rely on team culture, training, and peer influence - Evolve the standard when needed |

## Alternatives Considered

| Alternative          | Description                                   | Pros                                                  | Cons                                                                            | Why Rejected                                               |
|----------------------|-----------------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------|------------------------------------------------------------|
| Free-form commits    | No standard                                   | * Complete flexibility * No learning curve            | * No automation possible * Inconsistent quality * Poor cross-team communication | Cannot achieve automation and consistency goals            |
| Custom commit format | Organization-specific commit message standard | * Tailored to our needs * Full control over evolution | * No existing tooling * Maintenance overhead * Reinventing the wheel            | Conventional Commits provides proven, well-tooled solution |

## Compatibility with Existing Standards

* Complements existing code review standards by providing clearer change intent
* Aligns with DevOps automation goals
* Does not conflict with any existing development standards
* Builds upon current Git workflow without requiring changes to branching strategy

## Examples and Implementation Guidance

### Before/After Examples

__Before:__

```
git commit -m "fix stuff"
git commit -m "Add new feature for users"
git commit -m "Update documentation and fix bug in auth"
```

__After:__

```
git commit -m "fix(auth): resolve token validation race condition"
git commit -m "feat(user-service): add profile picture upload"
git commit -m "docs(api): update authentication endpoints"
git commit -m "fix(auth): resolve session timeout issue"
```

### Implementation Guidelines

* __Start with type:__ Choose from the standard types (feat, fix, docs, etc.)
* __Add scope if helpful:__ Include package name or feature area in parentheses
* __Write clear description:__ Use imperative mood, present tense ("add" not "added")
* __Prefer to keep first line under 72 characters:__ Ensures readability in all Git tools
* __Add body for complex changes:__ Explain the "why" not just the "what"
* __Use footers for metadata:__ Reference issues, breaking changes, or reviewers

### Common Pitfalls


* __Wrong tense:__ Use imperative mood ("add feature" not "added feature")
* __Too vague:__ "fix: fix bug" → "fix(auth): resolve token expiration issue"
* __Multiple changes:__ Split into separate commits for different types of changes
* __Missing scope:__ For monorepo, scope helps identify affected areas
* __Inconsistent casing:__ Stick to lowercase types and consistent scope naming

## Testing and Validation

### Proof of Concept

Pilot implementation over 4 weeks showed:
* 95% developer adoption after initial training
* Improved code review efficiency (reviewers reported better understanding of changes)

### Performance Testing

* __Developer productivity:__ Initial 2-week adjustment period, then neutral to positive impact

## Documentation Requirements

* __Update CONTRIBUTING.md:__ Add Conventional Commits guidelines and examples

## Training and Communication Plan

### Knowledge Sharing Sessions

* __Week 1:__ All-hands presentation introducing Conventional Commits
* __Week 3:__ Office hours for questions and troubleshooting

### Documentation and Resources

* __CONTRIBUTING.md:__ Conventional Commits guidelines and examples

### Ongoing Support

* __Slack channel:__ #software-engineering for questions and discussion

## Questions and Open Issues

* __Question 1:__ Should we define additional custom types specific to our domain (e.g., security:, data:)?
* __Question 2:__ How should we handle commits that affect multiple packages with different types of changes?
* __Question 3:__ Should we enforce specific scope naming conventions or allow teams to define their own?
* __Question 4:__ What's our policy on squashing commits during merge - preserve individual conventional commits or create a single conventional commit for the PR?
* __Question 5:__ Should we implement automated validation?

## Known Inconsistencies

None open. The AGENTS.md type lists and per-project Lefthook regexes reported in the 2026-02-26 revision were resolved when commit-message validation moved to the single root `lefthook.yml` (see `docs/architecture decision record/012-enforce-commit-message-convention-at-monorepo-level.md`).

## References and Resources

* [Conventional Commits Specification v1.0.0](https://www.conventionalcommits.org/en/v1.0.0/)
* [Angular Commit Message Guidelines](https://github.com/angular/angular/blob/main/CONTRIBUTING.md#-commit-message-guidelines)
* [@commitlint/config-conventional type definitions](https://github.com/conventional-changelog/commitlint/tree/master/%40commitlint/config-conventional#type-enum)

## Decision Log

| Date       | Decision      | Rationale                  | Participants     |
|------------|---------------|----------------------------|------------------|
| 2025/06/20 | Adopted | TBD | TBD |

## Approval

### Revision 2025-06-12 — Initial version — Approved on 2025-06-20

Comments: —

| Approved By              |
|--------------------------|
| Arthur Isnard            |
| Florian Metoz            |
| François-Xavier Bouffant |
| Kévin LE DU              |
| Mathieu Lioret           |
| Quentin Pautrat          |

### Revision 2026-02-26 — Canonical type definitions — Approved on 2026-03-03

Comments: —

| Approved By      |
|------------------|
| Florian METOZ    |
| Gaël LAURENT     |
| Kevin LE DÛ      |
| Lin LI           |
| Quentin PAUTRAT  |
| Tony AMIRAULT    |

### Revision 2026-03-11 — Build type clarification for AI tooling — Approved on 2026-03-12

Comments: Approved in JeuDev (2026-03-12) by Software Engineers and Platform Engineers.

| Approved By                  |
|------------------------------|
| Alexis RECLUS                |
| Antoine TEHIO                |
| Arthur ISNARD                |
| Dary DE JAHAM                |
| Florian METOZ                |
| François-Xavier BOUFFANT     |
| Gaël LAURENT                 |
| Geoffroy BOCCON-LIAUDET      |
| Julien THOMAS                |
| Kevin LE DÛ                  |
| Lin LI                       |
| Marc ALEXANDRE               |
| Mathieu LIORET               |
| Quentin PAUTRAT              |
| Tony AMIRAULT                |

### Revision 2026-04-01 — Clarified `!` placement — Approved on 2026-04-02

Comments: —

| Approved By     |
|-----------------|
| Florian METOZ   |
| Quentin PAUTRAT |
| Tony AMIRAULT   |

### Revision 2026-03-03 — Clarified scope separator semantics — Approved on 2026-04-14

Comments: Approved by Software Engineers (no opposition on Slack message, 2026-04-14 and 2026-02-26).

| Approved By     |
|-----------------|
| Arthur ISNARD   |
| Dary DE JAHAM   |
| Florian METOZ   |
| Mathieu LIORET  |
| Quentin PAUTRAT |

### Revision 2026-09-15 — Narrowed `build`; dependency bumps are `chore` — Approved on 2026-09-17

Comments: Follows the review of PR #2538 and the #software-engineering thread of 2026-09-08. Approved on PR #2708.

| Approved By     |
|-----------------|
| Arthur ISNARD   |
| Florian METOZ   |
| Mathieu LIORET  |
| Tony AMIRAULT   |
