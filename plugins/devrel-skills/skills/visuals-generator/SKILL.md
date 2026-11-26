---
name: visuals-generator
description: Create technical diagrams and article visuals (blog, docs, newsletter) in the DevRel house style — orange/purple palette, Inter, minimal English text — from a wireframe, a description, reference images, or the paragraph the image will sit next to. Use whenever the user asks to create, redo, restyle or fix a visual/diagram/figure/asset for an article, or asks which paragraphs need a visual. Always runs a technical-accuracy and ease-of-understanding review before delivering.
---

# Visuals generator

Produce publication-ready article visuals (PNG + editable SVG) that look exactly
like the house style and say exactly what the text says, nothing more and
nothing misleading.

Files in this skill:

- `references/style-guide.md`: palette, typography, components, connector rules, layout patterns. **Read it every time before drawing.**
- `references/review-checklist.md`: the mandatory three-pass review. **Run it every time before delivering.**
- `scripts/visuals.py`: the component library (`Canvas`, panels, cards, arrows, logos, `fits()`, `render()`, `crop()`).
- `examples/*.py` + `examples/*.png`: five finished visuals with their generators. Reuse their layouts.
- `assets/style-references/`: the original style references. Look at them.
- `assets/logos/`: official logos/mascots (Kubernetes, Kargo, Argo CD). The Git mark is in `visuals.GIT_PATH`.

## Inputs

Any combination of the following. Use everything provided.

- **Wireframe**: a rough or existing image to redo. Keep its structure unless it is wrong or unclear; it is a starting point, not a spec.
- **Description**: what the image should show.
- **Reference images**: visuals to draw inspiration from. You don't have to rebrand them; if a clearer layout fits the text better, use it.
- **Paragraph(s)**: the text the image sits next to. When present, this is the source of truth for content.

If the user only pastes article text and asks where visuals are needed, do step 1b instead of drawing.

## Workflow

### 1. Understand the content

Read the paragraph (or description) and write down, for yourself:

- the **one message** the visual must carry;
- the **claims** it must show (actors, steps, flows, scopes, comparisons, caveats), each traced to a sentence in the text;
- what the visual must **not** imply.

If a wireframe or reference contradicts the text, the text wins; say so in your reply.

### 1b. (When asked) decide where visuals are needed

For a whole article, recommend visuals only where text alone is weak:
spatial or flow structure, responsibilities along a chain, comparisons of 2–3
options, layered systems. Don't recommend visuals for bullet lists, short
prose, or sections that link to a dedicated article. Suggest reusing existing
assets when they already say the right thing. Keep the set small, and give for
each: the section, why, and the layout pattern.

### 2. Choose the layout

Pick the pattern from the style guide's "Layout patterns" table that matches the
content shape, and open the matching `examples/*.py` as a starting point. Map
one colour per concept/zone (orange and purple first; teal only for a third).

### 3. Draft the text

English, minimal: labels ≤ 4 words, descriptions ≤ 2 short lines. Reuse the
article's terms. Fix typos from the inputs. No title in the image unless asked.

### 4. Build

Write one generator script per asset in the working directory:

```python
import sys; sys.path.insert(0, "<this skill dir>/scripts")
from visuals import *
c = Canvas(2000, 1200)
...                                   # components from the style guide
c.save("out/<kebab-name>.svg")
render("out/<kebab-name>.svg")        # -> out/<kebab-name>.png
```

Use library components so the style stays exact; use `fits()` / `max_w=` on
every text that sits in a box. Embed logos with `c.logo(...)` / `c.git_logo(...)`;
never hand-draw a logo or mascot. If a logo isn't bundled, ask for the official
file and use a neutral glyph meanwhile.

Rendering needs Chrome/Chromium (headless) or `cairosvg`, plus the Inter font
installed. Check quickly with `fc-list | grep -i inter`.

### 5. Look at it

Open the PNG with the Read tool. Crop and zoom (`crop()`) into every dense area:
arrow/label crossings, text near edges, logo quality. Fix and re-render until
clean. Crop the canvas height to the content.

### 6. Review (mandatory, unprompted)

Run all three passes in `references/review-checklist.md`:
**technical correctness**, **ease of understanding**, **visual QA**.
Apply fixes, re-render, re-check. Never skip this, even for "small" edits;
re-run it after every revision the user asks for.

### 7. Deliver

Send PNG + SVG together. In the reply (in the user's language), briefly:

1. how the visual maps the content (2–4 bullets, not a description of every box);
2. **Review**: what you checked and what you changed because of it; for
   wording changes, quote the old and new text. Flag anything you deliberately left
   (e.g. a redundant label) so the user can decide;
3. where to place it in the article and a suggested caption
   (`Figure: …`), when the paragraph context is known;
4. any missing official logo you'd swap in.

## Rules learned from real feedback

- No title inside the image; the article heading and caption do that job.
- Subtitles go under names (e.g. "DEVOPS" / "Culture & practices"), never inline.
- Feedback/annotation connectors are orthogonal (squared), never curved.
- An arrow implies an actor. Make sure it's the right one, or label it so it is.
- One message per image. Remove side blocks that restate the paragraph.
- In comparisons, keep an arrow between options only if the text ranks them, and label the condition ("Split when teams block each other").
- Official logos only; the hand-drawn Git logo was rejected.
- When restyling a reference, keep what's correct, fix typos, and add the one label that removes ambiguity (e.g. "Commits each stage's desired state to Git").
