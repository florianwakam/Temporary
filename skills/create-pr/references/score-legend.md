# Score legend

The last fold of every `create-pr` description, under 🔽 Details, after Commit hooks: the thresholds and every criterion the four scores use, nothing about the PR's own scores (each score fold holds its own Why). Copy the fold below as is; change the criteria here only.

```markdown
<details><summary><b>📏 Score legend</b> — predicted from the diff before review, out of 10, the higher the better</summary>

| Score      | 🟢   | 🟡  | 🔴  |
| ---------- | ---- | --- | --- |
| Impact     | 8–10 | 5–7 | 0–4 |
| Safety     | 8–10 | 5–7 | 0–4 |
| Confidence | 8–10 | 5–7 | 0–4 |
| Debt       | 8–10 | 5–7 | 0–4 |

- **File kinds**, each changed file is exactly one, first match wins:
  - generated: lock files and files a hook rewrites (`packages.lock.json`, `*.baseline`): never counted;
  - agent instructions: `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, and every file under `.agents/`, `.claude/` or `.github/` that steers an agent or a pipeline: counted as production;
  - test: a file of a test project or folder, or a test fixture;
  - documentation: any other Markdown file, or a file under `docs/`;
  - configuration: application or tool settings (`appsettings*.json`, `*.yml`, `*.toml`, `.mise.toml`, dependency manifests): counted as production of the project it configures;
  - production: every other file, scripts and prompt files included.
- **Impact**: the widest existing code whose lines are modified or deleted sets it:
  - 10 no existing production or test line: only new files (code or tests), or documentation;
  - 8 existing test lines only;
  - 6 production lines in one file · 5 in one project;
  - 3 several projects, shared tooling (an agent skill or tool referenced from several top-level folders of the monorepo, such as `Pricing/` and `WakamApi/`; one used only by the skills of one folder is one project), CI or configuration shared by several projects;
  - 1 a contract read outside the repository: public API, database schema, message, partner, shared infrastructure;
  - −1 more than 10 production files modified;
  - −1 more than 10 production files calling a public symbol whose signature or default behaviour the diff changes, −2 more than 50 (`git grep` of those symbols); documentation and test files are not callers, an addition (a new flag, overload or optional parameter) has none, and the deduction is not applied on top of 3 or 1, which already count the reach;
  - at least 0.
- **Safety**: 10 when the diff holds only documentation; otherwise 10, then:
  - −3 a security surface: an entry point, authentication or authorisation, a secret, a permission or role, personal or partner data, a new dependency or a dependency upgrade;
  - −3 production data, a database schema, or a change that cannot be rolled back (a migration without a way back, a deleted resource);
  - −2 a public signature removed or modified: a method, type, endpoint, message or configuration key other code reads;
  - −2 existing behaviour that changes at deploy, without a flag (new code nothing calls yet does not count);
  - −1 beyond 200 production lines added or modified, −2 beyond 1,000;
  - at least 0.
- **Confidence**: 10 when the diff holds only documentation; otherwise 10, then:
  - −3 production lines added or modified without a test added or modified in the diff;
  - −2 per consumer of the changed code (caller, reader of a changed contract) neither covered by a test nor read;
  - −2 usages that cannot be searched: reflection, configuration keys, names built at runtime;
  - −3 per consumer outside the repository not confirmed by its owner;
  - at least 0.
- **Debt**: computed by `scripts/debt_score.py` on the lines the diff adds or removes, Markdown and generated files aside, plus the accidental debt judged from the checklist below; 10, then:
  - essential complexity never counts: the rules, tables and formulas the domain itself needs;
  - **technical debt**, local and reversible, −3 at most in all:
    - −1 tracked: a task tag or a bypass whose line, or the line above, names its `docs/backlog/` item;
    - −1 test-scope: a bypass in a test file, which only relaxes the tests' own lint;
    - −1 justified: a bypass that states its reason on its line or in the comment right above;
    - −1 mitigated: accidental debt the diff brings its counter-measure for;
    - −2 untracked: a task tag (`TODO`, `FIXME`, `XXX`, `HACK`) with no backlog item;
    - −2 bypass: an analyser, coverage or hook bypass with no reason (`#pragma warning disable`, `SuppressMessage`, `ExcludeFromCodeCoverage`, `NOSONAR`, `NoWarn`, a rule severity lowered, `#[allow(`, `noqa`, `eslint-disable`, `@ts-ignore`, `shellcheck disable`, `SKIP_COVERAGE_CHECK=1`);
    - −2 skipped-test: a disabled test (`[Ignore]`, `Skip =`, `@pytest.mark.skip`, `#[ignore]`, `.skip(`, `xit(`);
  - **accidental debt**, whose interest spreads beyond the change, by reach: −3 one module (score at most 7), −4 several projects (at most 5), −6 other teams or a contract read outside the repository (at most 4); −1 more when it cannot be rolled back:
    - computed: inheritance, a new abstract class in production C#, mitigated by three subclasses in the diff · helper, a type in `Helpers/`, `Utils/` or `Utilities/`, or named `*Helper`, `*Utils`, `*Manager` · shared-code, a public type in `Common/`, `Shared/` or a `.Common` or `.Shared` project, reaching several projects, mitigated by a `CODEOWNERS` line in the diff · dependency, a new `PackageReference` in a production project, mitigated by an ADR in the diff;
    - judged, only what the diff proves, with its file and line: an abstraction with fewer than three real uses that the script misses (a generic, a base class, a framework); a technology, tool or pattern chosen without an ADR; a contract other code or a team reads with no schema, version or contract test; code another team must own or upgrade; a comment holding a business rule the code does not express;
  - +1 per marker the diff removes, only when it adds no accidental debt;
  - between 0 and 10.

</details>
```
