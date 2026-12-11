# Presentation: the illustrate-it skill

Date: 2026-11-12 · Length: 11 minutes · Audience: every team writing docs, ADRs, specs or PRs in the monorepo · Language: English on the left, French on the right, or English title with its French line under it.

Why the monorepo keeps and owns one illustration skill that every agent reads (each vendor ships its own variant, and none illustrates the Acme way out of the box), how it turns a request into a picture, and every kind of picture it draws, each shown with the template it ships. The skill itself lives at `.agents/skills/illustrate-it/SKILL.md`.

## Slides

| #   | Slide                                   | Minutes |
| --- | --------------------------------------- | ------- |
| 1   | Cover                                   | 0.5     |
| 2   | Why one skill for the monorepo          | 1       |
| 3   | Why own it, for every agent             | 1       |
| 4   | How it works: seven steps               | 1       |
| 5   | The destination picks the format        | 0.5     |
| 6   | The reader's question picks the picture | 0.5     |
| 7   | Gallery 1: structure and flow           | 1       |
| 8   | Gallery 2: states, data, modelling      | 1       |
| 9   | Gallery 3: time, trade-offs, numbers    | 1       |
| 10  | Gallery 4: beyond Mermaid               | 1       |
| 11  | Gallery 5: Sankey diagrams              | 0.5     |
| 12  | Gallery 6: architecture showcase        | 0.5     |
| 13  | Readable on black and white             | 1       |
| 14  | Checked, not hoped                      | 0.5     |
| 15  | Takeaway                                | 0.5     |

1. Cover

   ![Cover](01-cover.webp)

2. Why one skill for the monorepo

   ![Why one skill for the monorepo](02-why.webp)

3. Why own it, for every agent

   ![Why own it, for every agent](03-agnostic.webp)

4. How it works: seven steps

   ![How it works: seven steps](04-how.webp)

5. The destination picks the format

   ![The destination picks the format](05-destination.webp)

6. The reader's question picks the picture

   ![The reader's question picks the picture](06-pick.webp)

7. Gallery 1: structure and flow

   ![Gallery 1: structure and flow](07-gallery-structure.webp)

8. Gallery 2: states, data, modelling

   ![Gallery 2: states, data, modelling](08-gallery-model.webp)

9. Gallery 3: time, trade-offs, numbers

   ![Gallery 3: time, trade-offs, numbers](09-gallery-time-numbers.webp)

10. Gallery 4: beyond Mermaid

    ![Gallery 4: beyond Mermaid](10-gallery-beyond.webp)

11. Gallery 5: Sankey diagrams

    ![Gallery 5: Sankey diagrams](11-gallery-sankey.webp)

12. Gallery 6: architecture showcase

    ![Gallery 6: architecture showcase](12-gallery-architecture.webp)

13. Readable on black and white

    ![Readable on black and white](13-black-and-white.webp)

14. Checked, not hoped

    ![Checked, not hoped](14-guardrails.webp)

15. Takeaway

    ![Takeaway](15-close.webp)

## Sources of the examples and numbers

Every gallery picture is a template of the skill, rendered with its own `scripts/render.sh` (Mermaid, light theme) or its own SVG, under `.agents/skills/illustrate-it/references/patterns/`. The screen recording shows the page of `recordings/quote-form.json`; the architecture showcase is `architectures/quote-request-path.json`, rendered by `scripts/arch.mjs`.

| Figure                                 | Source                                                             |
| -------------------------------------- | ------------------------------------------------------------------ |
| 134 Mermaid diagrams in 71 docs        | `git grep -c '```mermaid' -- '*.md'` on `main`, 2026-11-12         |
| 6 contexts                             | top-level folders holding those docs                               |
| 18 eval scenarios                      | `.agents/skills/illustrate-it/evals/promptfoo.yaml`                |
| Pinned Mermaid, ELK layout, `neo` look | `scripts/render.sh`, `scripts/github-mermaid-config.json`          |
| Contrast ≥ 4.5:1 text, ≥ 3:1 lines     | `SKILL.md` section 4, enforced by `scripts/check-illustration.mjs` |
| Overlaps, crossings, bends fail        | `ARCH-*` rules of `scripts/arch.mjs`, skill version 1.1            |

## Rendering

`slides.html` holds every slide. Opened in a browser, it plays as a presentation: → or Space to advance, ← to go back, `#sN` opens slide N. Each slide renders to a PNG with headless Chrome, then converts to WebP with the pinned ffmpeg of `illustrate-it`:

```bash
for f in [0-9][0-9]-*.webp; do n=${f%.webp}; i=$((10#${f%%-*})); "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=6000 --user-data-dir="$(mktemp -d)" --screenshot="$PWD/$n.png" "file://$PWD/slides.html#s$i" && mise exec -C ../../../skills/illustrate-it -- ffmpeg -y -i "$PWD/$n.png" -c:v libwebp -quality 90 "$PWD/$f" && rm "$n.png"; done
```

## Vendor practices behind slide 3

Checked on 2026-11-12; vendor features move fast, so re-check before presenting.

| Vendor            | Creating a skill                                                                                                                         | Drawing                                                                                        | Reads `.agents/skills/`                                                    |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Anthropic, Claude | its own `skill-creator` and [authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | Artifacts and inline visuals in the chat (Mermaid, HTML, SVG), not files a GitHub doc renders  | through the `.claude/skills` symlink                                       |
| OpenAI, Codex     | built-in [`$skill-creator`](https://developers.openai.com/codex/skills/create-skill), optional `agents/openai.yaml`                      | built-in `$imagegen` skill: generated raster images                                            | [natively](https://developers.openai.com/codex/skills), or `.codex/skills` |
| Google, Gemini    | built-in [`skill-creator`](https://geminicli.com/docs/cli/creating-skills/)                                                              | [Nano Banana extension](https://github.com/gemini-cli-extensions/nanobanana): generated images | as an alias of `.gemini/skills`                                            |

None draws a text diagram that diffs, renders on GitHub and holds in light and dark mode: that is what `illustrate-it` adds, and why it forbids model-generated images.
