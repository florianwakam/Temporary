# Skills

The files of the four Wakam skills that the decks in [`../docs/presentations/`](../docs/presentations) talk about, exported as they are so the slides can be read next to their source.

Source: `wakam/Wakam` at commit `8c22e769e7`, 2026-12-04. Each folder below is the whole skill: `SKILL.md` plus its `references/`, `scripts/` and `evals/`.

| Skill                                            | Context | Effort | Category | Source path                                  | Deck                                                                            |
| ------------------------------------------------ | ------- | ------ | -------- | -------------------------------------------- | ------------------------------------------------------------------------------- |
| [create-presentation](create-presentation)       | Pricing | high   | tooling  | `Pricing/.agents/skills/create-presentation` | — (new)                                                                         |
| [create-or-update-skill](create-or-update-skill) | root    | low    | tooling  | `.agents/skills/create-or-update-skill`      | [2026-11-06](../docs/presentations/2026-11-06-create-or-update-skill/README.md) |
| [create-pr](create-pr)                           | Pricing | low    | delivery | `Pricing/.agents/skills/create-pr`           | [2026-11-12](../docs/presentations/2026-11-12-create-pr/README.md)              |
| [illustrate-it](illustrate-it)                   | root    | medium | tooling  | `.agents/skills/illustrate-it`               | [2026-11-12](../docs/presentations/2026-11-12-illustrate-it/README.md)          |

## What each one does

**`create-presentation`** — turns a topic into a timed talk deck: sourced figures, cited studies, a hook, an AI parallel, speaker notes, fact-checking, then the archived `slides.html`, one PNG per slide and the README.

**`create-or-update-skill`** — the monorepo's skill-authoring standard: where a skill lives, the five mandatory frontmatter fields and why each is weighed by its use, the three tiers, the reference-symlinking rule and the validation checklist.

**`create-pr`** — opens every Pricing pull request the same way: strategy badge (Ship / Show / Ask), Why, four scores computed from the diff against written thresholds (Impact, Safety, Confidence, Debt), Review focus, Next steps, details folds, labels.

**`illustrate-it`** — draws what prose would force a reader to rebuild: Mermaid or SVG picked by destination, accessible, readable on light and dark, rendered and checked before use.

## Differences from the exported source

- Three `references/` files are symlinks to adopted standards in the monorepo (`conventional-commits.md`, `trunk-based-development.md`, `ship-show-ask.md`). They are copies here, so the export stands alone.
- Nothing else was edited: paths, frontmatter and content are those of commit `8c22e769e7`.

## Using a skill with an agent

Copy the folder into the `skills/` directory your agent reads, then restart the session:

```bash
# Claude Code, Codex, Warp, Gemini CLI: per project
mkdir -p .agents/skills && cp -R create-pr .agents/skills/

# Claude Code: personal skills
cp -R create-pr ~/.claude/skills/
```

A skill only carries instructions: the commands it runs (Azure CLI, `gh`, `dotnet`, Terraform) and the repository layout it assumes stay those of the Wakam monorepo.
