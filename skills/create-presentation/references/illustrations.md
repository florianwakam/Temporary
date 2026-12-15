# Illustrate a slide from a source

A chart or diagram from an article never ships as is: we verify it, describe it in text, draw our own version, and credit the source (steps 1–5). A real place, object or scene ships as a freely licensed photograph (Photographs, below).

## When it applies

Only when a picture carries something data cannot: a mechanism, a historical scene, a place, a product, a before/after. If a chart, a table or a big number already carries the idea, there is no picture to source.

## 1. Choose the source

- The article's own figure, or the primary document it cites (central bank, regulator, company filing, statistical office, museum archive). Search the web only to reach one of those, never to settle for an aggregator.
- Record the reference now: author, title, date, URL, and the figure number when there is one.
- Check the licence before spending more time on the image. Public domain, CC0, CC-BY, institutional press kit: usable as a reference. Unknown or all rights reserved: reference only, and no near-copy of a photograph — a redrawn chart or diagram is ours and stays legitimate.
- A social-media image with no accessible origin: no slide.

## 2. Verify the claim before the picture

An image is an assertion, so it goes through the same gate as a figure.

- The claim or figure it illustrates matches the primary source word for word: value, unit, date, perimeter.
- Press and primary disagree: the primary wins and the slide says so.
- List every label and number the redrawn image will carry, each with its source. A label without a source is removed, not softened.
- Verification fails: the slide loses the illustration, not the caveat.

## 3. Describe it in text (image-to-text brief)

Write the brief that lets the image be rebuilt from scratch, without the original:

- composition: what sits where, relative sizes, reading order, focal point;
- subjects: how many, posture, framing, and the level of abstraction — a photo becomes a schematic;
- marks: axes, arrows, labels, thresholds, highlighted point, with the exact text of each label;
- palette and typeface mapped to the deck's design system, not the original's;
- what the original leaves ambiguous, and what we decide.

The brief is what we take from the source; the drawing is ours. Never trace a photograph's pixels.

## 4. Draw it

Rebuild it with `illustrate-it` (scene, flowchart, mechanism) or as inline SVG in `slides.html`, in the deck's palette and type. Same drawing rules as any slide: one focus, ≤ 12 nodes, ≥ 24 px text, contrast ≥ 4.5:1, no meaning carried by colour alone. Every label from step 2 is present and unchanged.

## 5. Credit

- On the slide: `schéma d'après <author>, <title>, <year>`, or `d'après <institution>` for an institutional figure.
- On the references slide (SKILL.md step 8): the original link, with its licence when it has an open one; the verdict goes in `facts.md`.
- The credit names the source of the idea even though the file is ours. Never imply the original author drew our version.

## Photographs

Use one when the room must see the real thing (a campus, a path, a product), and pick the one that shows the slide's message: for "the plan turns, people go straight", a paved path turning at a right angle beside a dirt track going straight.

1. **Find** in [image-sources.md](image-sources.md), Wikimedia Commons first. A search engine only leads to a page: the licence is read on the image's own page, never taken from a search result. On Commons, list a category (`action=query&list=categorymembers&cmtitle=Category:<topic>&cmtype=file`), since the full-text search often answers `cirrussearch-too-busy-error`; read the licence, author and date from `prop=imageinfo&iiprop=url|extmetadata` in batches of 40, with a `User-Agent` and a pause between calls (HTTP 429 otherwise). Build a contact sheet of the thumbnails and look at it before choosing.
2. **Keep** public domain, CC0, CC BY or CC BY-SA; the Unsplash, Pexels or Pixabay licence when no face is recognisable; for a talk that stays inside Acme, also CC BY-NC, and CC BY-ND left uncropped. Never an image-search result, a press or social-media photo: all rights reserved, and no exception of French copyright law covers an internal talk. The photo illustrates; a claim it seems to carry ("the university paved the students' paths") is still checked against a primary source, and its caption says only what the source says.
3. **Prepare**: crop to the message, unless the licence is ND; convert to WebP at the displayed size (`mise x conda:ffmpeg@9.1.0 -- ffmpeg … -c:v libwebp -quality 80`), keep it under ~300 KB, embed it as a `data:image/webp;base64,…` `<img>` with `width`, `height` and an `alt` that describes what it shows.
4. **Credit** on the slide (`photo <author> (<year>), <licence>`) and on the references slide, linked to the image's own page with its licence; mark it cropped when it is.
