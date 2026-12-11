# Illustrate a slide from a source

A picture can come from an article's figure or a web image, but the file never ships: we verify it, describe it in text, draw our own version, and credit the source.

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
- In the appendix sources table (SKILL.md step 8): the original link and its licence, in the same table as the figures, with the usual verdict.
- The credit names the source of the idea even though the file is ours. Never imply the original author drew our version.
