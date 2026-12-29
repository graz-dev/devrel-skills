---
name: visuals-generator
description: Create technical diagrams and article visuals (blog, docs, newsletter) in the DevRel house style or in the Akuity brand (DM Sans, Akuity palette, Lucide icons), from a wireframe, a description, reference images, or the paragraph the image will sit next to; and anonymize and annotate product screenshots for articles. Also builds the Cloud Native LA "Pods & Platform" event cards and speaker cards from an event title, date and speakers, and events-card speaker banners (neutral palette with orange, speaker photos, city skyline or online motif) for any talk, webinar or panel. Use whenever the user asks to create, redo, restyle or fix a visual/diagram/figure/screenshot/asset for an article, asks which paragraphs need a visual, asks for Cloud Native LA / Pods & Platform event or speaker cards, or asks for a speaker banner, event card or session card to promote a talk, webinar or panel. Always runs a technical-accuracy and ease-of-understanding review before delivering.
---

# Visuals generator

Produce publication-ready article visuals (PNG + editable SVG) that look exactly
like the house style and say exactly what the text says, nothing more and
nothing misleading.

Files in this skill:

- `references/style-guide.md`: palette, typography, components, connector rules, layout patterns. **Read it every time before drawing.**
- `references/brand-akuity.md`: the Akuity brand (press-kit palette, DM Sans, Lucide icons, logo rules, colour = zone mapping). **Read it for every visual that goes into Akuity content**; it overrides colour, type, icons and logo in the style guide.
- `references/brand-cnla.md`: the Cloud Native LA "Pods & Platform" event kit (event cards, speaker cards, date line rules). **Read it for any CNLA / Pods & Platform card**; it replaces the workflow below with `scripts/cnla_cards.py`.
- `references/brand-events.md`: the events-card profile, speaker/event banners for talks, webinars and panels (neutral palette with orange, 1/2/3–6 speaker layouts, city or online motif). **Read it for any speaker banner or event card that isn't CNLA**; it replaces the workflow below with `scripts/events_cards.py`.
- `references/screenshots.md`: how to request, anonymize and annotate real product screenshots. **Read it whenever a visual is a screenshot.**
- `references/review-checklist.md`: the mandatory review passes. **Run it every time before delivering.**
- `scripts/visuals.py`: the component library (`Canvas`, panels, cards, arrows, logos, `fits()`, `render()`, `crop()`).
- `scripts/akuity_brand.py`: Akuity brand layer over `visuals.py` (`AK_*` colours, DM Sans, `lucide()`, `akuity_mark()`).
- `scripts/cnla_brand.py`: CNLA brand layer over `visuals.py` (`CN_*` colours, bundled Inter Tight / JetBrains Mono, `seal()`, `bands()`, `photo()`).
- `scripts/cnla_cards.py`: builds the CNLA event and speaker cards from a JSON spec.
- `scripts/events_cards.py` + `scripts/events_motifs.py`: builds events-card banners from a JSON spec; the motifs file holds the line-art cities (london, barcelona) and the online motif.
- `scripts/screenshot_tools.py`: `blur_text()`, `replace_text()`, `segments()`, `highlight()`, `zoom()` for screenshots.
- `examples/*.py` + `examples/*.png`: finished visuals with their generators (house style, plus `akuity_*.py` in the Akuity brand). Reuse their layouts. `cnla_gitops_in_2027.json` + `cnla-*.png`: the CNLA kit for one episode. `events_*.json` + `events-*.png`: events-card banners (1 speaker in London and Barcelona, online, 2 and 5 speakers).
- `assets/style-references/`: the original house-style references, and `akuity-website-icons/` (how Akuity draws icons). Look at them.
- `assets/logos/`: official logos/mascots (Kubernetes, Kargo, Argo CD, Akuity logomark). The Git mark is in `visuals.GIT_PATH`.
- `assets/icons/lucide/`: bundled Lucide icons (ISC) for `lucide()`.
- `assets/fonts/`: Inter Tight and JetBrains Mono (OFL), used by the CNLA brand.

## Inputs

Any combination of the following. Use everything provided.

- **Wireframe**: a rough or existing image to redo. Keep its structure unless it is wrong or unclear; it is a starting point, not a spec.
- **Description**: what the image should show.
- **Reference images**: visuals to draw inspiration from. You don't have to rebrand them; if a clearer layout fits the text better, use it.
- **Paragraph(s)**: the text the image sits next to. When present, this is the source of truth for content.

If the user only pastes article text and asks where visuals are needed, do step 1b instead of drawing.

**Brand.** Use the Akuity brand (`references/brand-akuity.md`, `from akuity_brand import *`)
for anything published by Akuity (blog, docs, website, Akuity talks); the house
style otherwise. Use the Cloud Native LA profile (`references/brand-cnla.md`) for the
Pods & Platform event series: there you don't design, you fill the spec of
`scripts/cnla_cards.py` (title, date, time, speakers with photo, job title and
company) and review the output. For any other talk, webinar or panel banner use
the events-card profile (`references/brand-events.md`): fill the spec of
`scripts/events_cards.py` (event, format, title, date, time, location, speakers)
and review the output. If it isn't clear, ask. All figures of one article use the same
brand and the same colour for the same zone.

**Screenshot or diagram?** If the visual must prove that a product feature
exists (a log line, an audit entry, a UI report), it's a screenshot: ask the
user for it and follow `references/screenshots.md`. Draw a diagram only to
explain structure or flow.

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
each: the section, why, and the layout pattern (or, for a screenshot, where to
find it in the UI and what must be visible).

### 2. Choose the layout

Pick the pattern from the style guide's "Layout patterns" table that matches the
content shape, and open the matching `examples/*.py` as a starting point. Map
one colour per concept/zone (house style: orange and purple first, teal only for
a third; Akuity brand: orange = who connects / workload, purple = Akuity,
pale blue + dark purple = the customer's cluster).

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

For the Akuity brand, replace the import with `from akuity_brand import *`
and use `AK_*` colours, `lucide(c, "<icon>", x, y)` for icons and
`akuity_mark(c, x, y)` for the logomark (never type "Akuity" next to it to fake
the full logo).

Rendering needs Chrome/Chromium (headless) or `cairosvg`, plus the font
installed: Inter for the house style, DM Sans for the Akuity brand. Check with
`fc-list | grep -i -E "inter|dm sans"`.

### 5. Look at it

Open the PNG with the Read tool. Crop and zoom (`crop()`) into every dense area:
arrow/label crossings, text near edges, logo quality. Fix and re-render until
clean. Crop the canvas height to the content.

### 6. Review (mandatory, unprompted)

Run all passes in `references/review-checklist.md`:
**technical correctness**, **ease of understanding**, **visual QA**, plus
**brand** (Akuity visuals) and **screenshots** (real UI captures).
Apply fixes, re-render, re-check. Never skip this, even for "small" edits;
re-run it after every revision the user asks for.

### 7. Deliver

Send PNG + SVG together (screenshots: PNG only, at the original resolution, plus alt text). In the reply (in the user's language), briefly:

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
- Don't let a label claim more than the text: "No need to expose the Kubernetes API", not "Kubernetes API not exposed"; "Outbound connection", not "Outbound only".
- Point an arrow at the thing the text names. An agent arrow ending on the Argo CD card read as "the agent only talks to Argo CD"; it now ends on the platform, between the Argo CD and Kargo cards.
- A control that applies to one product sits on that product (web terminal lock inside the Argo CD card, not under both instances).
- When the same pattern looks similar but works differently (OIDC token exchange vs agent federation), don't reuse one diagram for both.
- Colour = actor for exchange arrows: the request arrow in the sender's colour, the response in the responder's. Avoid muddy cross-zone gradients.
- Ask for missing official logos instead of approximating them; with the Akuity mark, keep it separate from typed text.
- Don't decorate panel titles with icons; a user asked to remove one.
- Screenshots: keep the whole UI (a collage of crops read as mock-ups), blur people and internal IDs, replace shown IPs with RFC 5737 addresses, and never present a service account as a human login.
