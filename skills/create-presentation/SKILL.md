---
name: create-presentation
description: "[Acme] Build an impactful talk deck: sourced figures, fact-checked studies, timed speaker notes, shipped as a static PDF + a presenter PPTX on its Notion Talk, never an AI artifact or a commit. Invoke on: make a presentation, prepare a talk, a 20-minute talk, slides on topic X."
effort: high
category: tooling
company: acme
---

# Create Presentation

Turn a topic into a deck people remember: one idea per slide, every number sourced, every study cited, rendered and checked before handing it over.

## When to use

The user asks for a presentation, talk, deck or slides on a topic, often with an angle ("parallèle avec l'IA", "des métriques", "impactant"), or to revise a deck already given (Revise, below).

Every command is a mise task of the skill, run from the repository root as `mise -C Billing/.agents/skills/create-presentation run <task>` (written `run <task>` below); a task always runs inside the skill folder.

## Steps

1. **Frame** — ask the duration first, offering 10, 20, 30 or 45 minutes; it sets the slide count (≈ 1 content slide per minute: 10, 20, 28, 40), leaving a minute or two for questions. Then the slide language (French, English, or both), audience, angle, and whether it is a TechTalk talk (it decides where the files go, step 10); propose show-of-hands polls only when the topic invites the room to answer from its own practice. Ask only what changes the deck; state the rest as assumptions in one line. The presenter and team are never placeholders: infer the name with `gh api user --jq .name` and the team from the context folder (its `AGENTS.md` title, e.g. Billing) or `gh api user/teams --jq '.[].name'`, then put them in the same question for the user to confirm; ask outright only for what gh cannot give. The cover shows the title, then the presenter's first and last name and team (`Prénom Nom · Équipe <team>`) and the date. That is all the room sees when the screen is shared: the hook and the takeaways come on click (`class="fragment"`), the hook's source inside its fragment.
2. **Start the deck first** — one working folder outside every repository, whatever the agent: `~/talks/<YYYY-MM-DD>-<topic>/` holds `slides.html`, `facts.md` and `out/` (the export refuses a path inside a git work tree). `slides.html` is never an AI artifact (Claude, Notion AI or other): every `<body>` child is a `<section id="sN" aria-label="<title>">` at 1920×1080, its speaker notes in an `<aside>` inside it; its one `<style>` starts with [references/design.css](references/design.css) pasted verbatim (fonts, colours, `dark` / `light` / `accent` slides, `eyebrow`, `source`), then only the deck's own additions; a click step is `class="fragment"`. It is never presented: it rides along on the Talk as the source of the next revision. Cover first, then the rest.
3. **Research** — in parallel when the agent can run workers, one after another otherwise; same output either way. Read every source the user gives (article, site; a video through its transcript or captions) and the primary source it cites; a source you cannot read is listed as unverified, never summarised from its title; search scientific studies (arXiv, ACM, IEEE, journals) and reference authors for the topic. Bring back for each figure: exact value, wording, authors, year, venue, URL.
4. **Outline** — propose 5 titles on 5 different prisms (the key figure, the anomaly, the decision at stake, the promise, the counter-intuitive claim), each with what it promises and whom it serves; the user picks one before a slide is written. The chosen title is echoed by the cover, the hook, the first poll, the key-figure slide and the close (recheck all five after a retitle); hook (a story or a dictionary-style definition) → understand (definition, model, 2–3 big numbers, causes, self-diagnosis) → parallel (AI or the asked angle: promise vs measures, the mechanism) → act (5 actions, a benchmark) → close (one quote, one punchline) → references.
5. **Write slides** — one idea per slide; big numbers, charts (inline SVG), timelines, tables, before/after; no bullet walls. A picture may start from an article's figure or a web image, but it ships as ours: verify the claim it carries against the primary source, describe it in text, redraw it in the deck's design system, credit the author — [references/illustrations.md](references/illustrations.md). A "wow" figure gets its own slide with a click reveal (`class="fragment"`): perception first, then the measure.
6. **Cite on the slide** — every figure carries a footer source `Authors (year), Title, venue/arXiv id` (or `Sources : …`, `d'après …`); the export flags a figure without one, and an illustrative value (a demo screen) marks its section `data-no-source`. Label each source type honestly: peer-reviewed study, arXiv preprint, industry report, vendor blog (the vendor sells the remedy: say so), survey, field observation; a total summed by the press is credited to the press, or replaced by the primary figures. Never invent a statistic, quote or author; a missing figure is a bracketed placeholder listed to the user.
7. **Speaker notes** — every presented slide (not the appendix): `(≈ N s)` or `(≈ N min)` timing, the total within the last two minutes of the duration (the export checks it), what to say, where to pause and click.
8. **Fact-check** — a fresh pass, separate from the writing (a worker if the agent has one), re-opens every URL and re-verifies every number against its primary source into `facts.md` in the working folder: claim, verdict, exact source wording, URL, correction. Apply every correction; the appendix is built from `facts.md`. The sources go in appendix slides after the close (`class="appendix"`), never presented: they stay in the PDF and are hidden in the PPTX slideshow, outside the timing. First the references slide (peer-reviewed work in the left column, industry, standards and inquiry reports on the right), then the sources table — claim, source, licence, verdict, caveat — on as many slides as it takes at ≥ 24 px.
9. **Export and fix** — `run export <name> <minutes> "<First Last>" <team>` (`<name>` = `<YYYY-MM-DD>-<topic>`; presenter and team as confirmed in step 1; Chrome runs headless and never asks for the OS keychain) writes two static files, readable by anyone without AI (it needs the network: design.css loads its typefaces from Google Fonts, and an offline run prints a typeface FIX):
   - `<name>.pdf` — to project and to read: one 1920×1080 page per slide, every click step shown.
   - `<name>-presenter.pptx` — to present: one full-bleed image per click step (a slide with two fragments gives three PPTX slides, so each reveal is a click), fading in, alt text = the slide title, the `<aside>` notes in the notes pane, so PowerPoint, Keynote or Teams show notes, timer and next slide.

   Both files number the slides after the cover `n / total`, top right; the appendix is not numbered.

   Fix every `FIX:` line it prints — page count ≠ slide count, a slide pasted twice, a click that reveals nothing, missing notes or timing, a notes total off the duration, a figure without a source, text under 24 px, outside the slide or under 4.5:1 contrast, a typeface that did not load, a cover without the presenter or team, a file over the 20 MiB Notion upload limit (lighten the images or split the deck) — then look at the renders for what a script cannot judge ([references/preview.md](references/preview.md)); run it again until it prints none.

10. **Publish** — the files live on the talk's page, never in the monorepo: no commit, no branch, no PR.
    - Not a TechTalk talk → hand the two files over and ask where they go; stop there.
    - TechTalk talk → Notion goes through `ntn` (pinned with the Chrome for Testing installer in the skill's own `.mise.toml`; Node in `Billing/.mise.toml`, Python and uv in the root one; `ntn` authenticated by `NOTION_API_TOKEN` or `ntn login`), never an agent's own Notion tool. Search the **Talks** data source with `run find-talk "<title words>"` (filter `{"property":"Title","title":{"contains":"<words>"}}` on `00000000-0000-0000-0000-000000000000`); pick by owner and recent `Created time`. Always ask the user to confirm: show the candidate (title, owner, link) and ask "Is this the right TechTalk topic?", offering to create a new Talk instead. With no candidate, propose one (Title `[Category] <cover h1>`, Description = the pitch, Format from the duration, Owned By = the presenter) and create it only on a yes: `mise -C Billing/.agents/skills/create-presentation exec -- python3 scripts/create_talk.py "<title>" "<pitch>" <minutes>` prints its URL (owner = the account of `ntn login`, so the presenter logs in: an integration token cannot create a Talk).
    - Write `~/talks/<name>/summary.md`: a Markdown table `| Slide | Time |` from the notes timings, then the questions to expect as bullets (`- question`); the sources are already in the appendix slides.
    - `run publish <name> <talk-url>` appends `summary.md` under the page's `Summary` heading and puts three files under `Ressources` (each heading created if missing): the PDF as a pdf block (Notion previews it inline), the PPTX and `slides.html` as file blocks (download only). A republish swaps a file of the same name inside its block, so the size set in Notion stays; the previous summary goes to the Notion trash. No `ntn` or no token → hand the files over instead.
11. **Hand over** — the Notion Talk link (or the two files), the outline in a few lines, the placeholders to fill, and the sources not verified.

## Revise

A deck already given: confirm its Talk (`run find-talk`), take `~/talks/<name>/slides.html`, else download `slides.html` from the Talk's Ressources into `~/talks/<name>/`; never a copy found in a repository. Bring an older deck up to the current rules first — sources and lexicon as `class="appendix"`, presenter and team on the cover — then change the slides, keep the notes total within the duration, export (step 9) and republish on the same Talk (step 10).

## Rules

- No deck in the monorepo and no AI artifact at any step: the deliverable is a PDF to read and project, and a PPTX with notes to present, both static and readable later without AI; `slides.html` goes with them on the Talk as their source, never presented.
- Never attach to a Notion Talk the user has not confirmed as the right topic.
- Each language reads as written in it, never translated word for word: "garder la main sur ses skills", not "posséder ses skills".
- Expand every acronym where it first appears on screen (`seL4 · un noyau de système`), and gloss a term of art in the copy itself, not in a footnote: one unexplained word loses half the room.
- The deck states the premises the room cannot contest, together on one slide, and argues from them: a premise you never state comes back as an objection you answer too late.
- Users' corrections on facts and wording win; recheck a date or figure they give before using it.
- A title states the thesis the deck defends, never the anecdote or the hook story it opens with.
- No unsourced superlative or causal claim ("the richest studio", "it took 13 years"); a lesson drawn from facts says so.
- A translated quote is marked `(trad.)`; a redrawn chart or sourced illustration says `schéma d'après <author>`; a hypothesis stays conditional.
- No downloaded image in the deck: no hotlink, no unlicensed photograph, no near-copy of one. The image we ship is drawn by us, from a verified source, credited on the slide and in the appendix sources table with its licence.
- Reuse a figure with the exact range of its source everywhere it appears.
- A chart's highlighted point (crossing, threshold) sits where the drawn curves really meet: check it on the render.
- The design system is [references/design.css](references/design.css), for every agent: add to it, never swap its palette or typefaces.
- Text ≥ 24 px and contrast ≥ 4.5:1 (the export measures both, SVG labels excepted: check those on the render); color never carries meaning alone.
- A render is checked, never assumed: `export_deck.py` prints no `FIX:` and each render shows its own slide.
