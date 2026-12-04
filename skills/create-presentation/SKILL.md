---
name: create-presentation
description: "[Acme] Build an impactful talk deck (Artifact Slides) on a topic: sourced figures, cited and fact-checked studies, a hook, an AI parallel, timed speaker notes, rendered and checked. Invoke on: fais une présentation, prépare un talk, talk de 20 min, slides sur X."
effort: high
category: tooling
company: acme
---

# Create Presentation

Turn a topic into a deck people remember: one idea per slide, every number sourced, every study cited, rendered and checked before handing it over.

## When to use

The user asks for a presentation, talk, deck or slides on a topic, often with an angle ("parallèle avec l'IA", "des métriques", "impactant").

## Steps

1. **Frame** — ask the duration first, offering 10, 20, 30 or 45 minutes; it sets the slide count (≈ 1 content slide per minute: 10, 20, 28, 40), leaving a minute or two for questions. Then the slide language (French, English, or both), audience and angle; propose show-of-hands polls only when the topic invites the room to answer from its own practice. Ask only what changes the deck; state the rest as assumptions in one line.
2. **Start the deck first** — `Artifact` quickstart `intent: "slides"`, create from the Slides type, follow its instructions (files under `project/`, `deck.json` → `deck.css` + cover first, then the rest). The artifact is the workshop where you draw the images, curves, illustrations and slides; it is never the deliverable, and no artifact link ships (see Rules).
3. **Research in parallel** (subagents, background): read every source the user gives (article, video, site) and the primary source it cites; search scientific studies (arXiv, ACM, IEEE, journals) and reference authors for the topic. Bring back for each figure: exact value, wording, authors, year, venue, URL.
4. **Outline** — a title that teases the key figure or the story, echoed by the cover, the hook, the first poll, the key-figure slide and the close (recheck all five after a retitle); hook (a story or a dictionary-style definition) → understand (definition, model, 2–3 big numbers, causes, self-diagnosis) → parallel (AI or the asked angle: promise vs measures, the mechanism) → act (5 actions, a benchmark) → close (one quote, one punchline) → references.
5. **Write slides** — one idea per slide; big numbers, charts (inline SVG), timelines, tables, before/after; no bullet walls. A "wow" figure gets its own slide with a click reveal (`class="fragment"`): perception first, then the measure.
6. **Cite on the slide** — every figure carries a footer source `Authors (year), Title, venue/arXiv id`. Label each source type honestly: peer-reviewed study, arXiv preprint, industry report, vendor blog (the vendor sells the remedy: say so), survey, field observation; a total summed by the press is credited to the press, or replaced by the primary figures. Never invent a statistic, quote or author; a missing figure is a bracketed placeholder listed to the user.
7. **Speaker notes** — every slide: `(≈ N s)` timing summing to the duration, what to say, where to pause and click.
8. **Fact-check** — one background subagent re-verifies every number against its primary source (table: claim, verdict, exact source wording, URL, correction). Apply every correction, then add the reference slides (studies / books / articles and reports).
9. **Render and fix** — [references/preview.md](references/preview.md): screenshot every slide, look four per image, fix overflow, empty halves (scale content up to fill ~70 %), unreadable text; republish only the changed files.
10. **Archive** — in `Billing/docs/presentations/<YYYY-MM-DD>-<topic>/`, three kinds of file:
    - `slides.html` — the whole deck in one self-contained page: `deck.css` and the Google Fonts links of `deck.json`, then every slide in order as `<section id="sN" aria-label="<title>">` at 1920×1080, speaker notes hidden, every click step shown, no animation, readable without script; then [references/present.html](references/present.html) pasted as is before `</body>`, which plays it as a presentation (→ / Space next, ← back, F full screen, `#sN` opens slide N).
    - `NN-<slide>.webp` — one 1920×1080 headless Chrome render of each `slides.html#sN`, converted to WebP with ffmpeg (`-c:v libwebp -quality 90`), then delete the PNG: a still raster in a doc is WebP, lighter at the same quality.
    - `README.md` — `# Presentation: <topic>`, a `Date · Length · Audience · Language` line and the pitch, then in order: `## Accessibility`, `## Slides` (per slide: minutes, the WebP with its alt text, its message), `## Sources` (claim, source link), `## Timing`, `## Questions to expect`, `## Rendering` (the presentation keys and the command that re-renders the WebP images from `slides.html` under their committed `NN-<slide>.webp` names).

    Commit with `docs(billingapi/docs): add the <topic> presentation`.

11. **Hand over** — the deck folder and how it plays (`slides.html`), the outline in a few lines, the placeholders to fill, and the sources not verified.

## Rules

- No claude.ai artifact link in the repository, the deck, a PR or a message: the artifact is a workshop for images, curves, illustrations and slides, the committed `slides.html` is the deliverable.
- Each language reads as written in it, never translated word for word: "garder la main sur ses skills", not "posséder ses skills".
- Users' corrections on facts and wording win; recheck a date or figure they give before using it.
- No unsourced superlative or causal claim ("the richest studio", "it took 13 years"); a lesson drawn from facts says so.
- A translated quote is marked `(trad.)`; a redrawn chart says `schéma d'après <author>`; a hypothesis stays conditional.
- Reuse a figure with the exact range of its source everywhere it appears; the timings in the notes add up to the duration, or the README says what to skip.
- A chart's highlighted point (crossing, threshold) sits where the drawn curves really meet: check it on the render.
- Keep a design system if the account has a default; otherwise one dark/light pair, one or two accents, two typefaces.
- Text ≥ 24 px; contrast ≥ 4.5:1; color never carries meaning alone.
