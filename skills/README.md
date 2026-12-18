# Skills

The files of the four skills that the decks in [`../docs/presentations/`](../docs/presentations) talk about, so the slides can be read next to their source. Each folder below is the whole skill: `SKILL.md` plus its `references/`, `scripts/` and `evals/`.

Source: a private monorepo, commit `17d7c52b2e`, 2026-12-04; `create-presentation` from commit `d95abacab6`, 2026-12-11.

| Skill                                            | Context | Effort | Category | Source path                                  | Deck                                                                            |
| ------------------------------------------------ | ------- | ------ | -------- | -------------------------------------------- | ------------------------------------------------------------------------------- |
| [create-presentation](create-presentation)       | Billing | high   | tooling  | `Billing/.agents/skills/create-presentation` | [2026-12-09](../docs/presentations/2026-12-09-amdahl-ia/README.md)              |
| [create-or-update-skill](create-or-update-skill) | root    | low    | tooling  | `.agents/skills/create-or-update-skill`      | [2026-11-06](../docs/presentations/2026-11-06-create-or-update-skill/README.md) |
| [create-pr](create-pr)                           | Billing | low    | delivery | `Billing/.agents/skills/create-pr`           | [2026-11-12](../docs/presentations/2026-11-12-create-pr/README.md)              |
| [illustrate-it](illustrate-it)                   | root    | medium | tooling  | `.agents/skills/illustrate-it`               | [2026-11-12](../docs/presentations/2026-11-12-illustrate-it/README.md)          |

## What each one does

**`create-presentation`** — turns a topic into a timed talk deck in a folder outside every repository: sourced figures, cited studies, a hook, an AI parallel, timed speaker notes, fact-checking, then `export_deck.py` renders a static PDF and a presenter PPTX and lists what to fix (overflow, unsourced figure, timing), and `publish_talk.py` attaches them to the talk's Notion page.

**`create-or-update-skill`** — the monorepo's skill-authoring standard: where a skill lives, the five mandatory frontmatter fields and why each is weighed by its use, the three tiers, the reference-symlinking rule, the source, dependency, endpoint and ownership review required before activation, and the validation checklist.

**`create-pr`** — opens every Billing pull request the same way: strategy badge (Ship / Show / Ask), Why, four scores computed from the diff against written thresholds (Impact, Safety, Confidence, Debt), Review focus, Next steps, details folds, labels.

**`illustrate-it`** — draws what prose would force a reader to rebuild: Mermaid, SVG, WebP or WebM picked by destination, with charts from bars to radar, donut, gauge, sunburst, nine-box, waterfall, funnel, treemap and EventStorming, change diagrams for a pull request (colour and shape per kind, border per change, a folded chip legend, two bends per arrow at most), accessible, readable on light and dark, rendered and checked before use.

## Anonymization

The files are the source ones, with every name that could identify the company, the team or an internal system replaced:

- the company is `Acme`, the context is `Billing` (was its quote-pricing API), and the repository is `acme/monorepo`;
- the context and product names follow in the content: `Billing/.agents/skills/`, `BillingApi`, `Acme.Billing.*` namespaces;
- the Notion data source and page ids in `create-presentation` are zeroed, and the internal talk series is `TechTalk`;
- three `references/` files are symlinks to adopted standards in the monorepo (`conventional-commits.md`, `trunk-based-development.md`, `ship-show-ask.md`). They are copies here, so the export stands alone.

The rules, the structure and the examples are untouched; only the names changed.

## Using a skill with an agent

Copy the folder into the `skills/` directory your agent reads, then restart the session:

```bash
# Claude Code, Codex, Warp, Gemini CLI: per project
mkdir -p .agents/skills && cp -R create-pr .agents/skills/

# Claude Code: personal skills
cp -R create-pr ~/.claude/skills/
```

A skill only carries instructions: the commands it runs (Azure CLI, `gh`, `dotnet`, Terraform) and the repository layout it assumes stay those of the Acme monorepo.
