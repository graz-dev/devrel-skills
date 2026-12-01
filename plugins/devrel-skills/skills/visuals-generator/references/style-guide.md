# Style guide

The look comes from three reference images in `assets/style-references/`
(`ref-kargo-flow.png`, `ref-three-columns.png`, `ref-promotion-stack-original.png`).
Look at them before the first draft of every visual. Match them exactly: same
palette, same component shapes, same weight of text. Do not invent a new look.

> **Akuity content uses the Akuity brand** (`brand-akuity.md`, `scripts/akuity_brand.py`):
> same layouts, components and rules as below, but the press-kit palette, DM Sans,
> Lucide icons and the Akuity logo rules replace the palette, typography and
> glyph sections of this guide.

## Canvas

- Width **2000 px**. Height follows the content (typically 900–1600).
- Background: vertical gradient `#F5F5F5` → `#FFFFFF` (built into `Canvas`).
- Outer margin ≥ 60 px on every side; nothing touches the canvas edge.
- **No title inside the image by default.** The article provides the heading and
  the caption. Add a title only when the user asks for one or the image will be
  used standalone (social post, slide).
- Deliver **PNG + SVG** with kebab-case names describing the content
  (`gitops-workflow-kubernetes.png`).

## Palette

| Token | Hex | Use |
|---|---|---|
| ORANGE | `#FF4B16` | Primary warm accent: Git, Argo CD, the "source"/"before" side, step numbers in a Git zone |
| ORANGE_D | `#EA5D0B` | Header bar on peach panels |
| PURPLE | `#4E3DDA` | Primary cool accent: Kargo, agents, controllers, the "target"/"after" side |
| PURPLE_L / LAVENDER | `#8478E6` / `#A79EEE` | Later steps of a purple sequence, gradient ends, secondary arrows |
| TEAL | `#629FAA` | Third category only (e.g. CI next to Kargo and Argo CD). Never as a 1st or 2nd colour |
| PEACH / PEACH_EDGE | `#FCEBE3` / `#F6B9A1` | Orange-tinted panels |
| LAV / LAV_EDGE | `#EAE7FA` / `#BDB5F2` | Purple-tinted panels |
| TEAL_TINT / TEAL_EDGE | `#D8E7EA` / `#B9D3D8` | Teal-tinted panels |
| GREY / BORDER | `#F2F2F2` / `#D1D1D1` | Neutral containers, source circles, node borders |
| GREEN / RED | `#14B37D` / `#E3185B` | Pro (+) and con (−) icons only |
| Text | `#000` titles, `#1A1A1A` body, `#555` muted | |

Colour carries meaning. Assign one colour per concept/zone and keep it consistent
across every element of that concept (header, border, arrows, numbers, chips).
Orange→purple gradients are for arrows that cross from one zone to another.

## Typography

Inter only (the SVG uses `font-family="Inter, sans-serif"`; Inter must be
installed where you render).

| Role | Size / weight |
|---|---|
| Panel / zone name (KARGO, GIT, DEVOPS) | 34–46 px, 700, letter-spacing 7–10, ALL CAPS |
| Card title / column title | 33–44 px, 700, Title case |
| Card header band label | 27 px, 700, white |
| Body / description | 27–32 px, 400 |
| Arrow labels, annotations | 25–30 px, 700 |
| Minimum on a 2000 px canvas | **24 px**. Below that it's unreadable at article width |

Subtitles always go **under** the name, never inline next to it.

## Components (all in `scripts/visuals.py`)

| Component | Function | From reference |
|---|---|---|
| Tinted panel with thick top bar, rounded bottom corners | `panel()` | promotion stack |
| White frame + grey inner panel + white tab top-left | `frame()` | Kargo flow |
| Card with coloured header band + title + divider + description | `header_card()` | — (house) |
| Numbered step card | `step_card()` | — (house) |
| Column: number + connector on top, tinted head, white inner box, colour bar with white dot, list below | `column_card()` | three columns |
| Thick bar arrow (horizontal / vertical) | `bar_arrow()` | promotion stack |
| White circle sitting on an arrow (registry, repo…) | `white_node()` | — |
| Grey source circle | `grey_node()` | Kargo flow |
| Smooth S-curve from a source into a box | `source_curve()` | Kargo flow (inputs only) |
| Orthogonal dashed connector | `elbow()` | — (feedback/annotation) |
| Label leader with dot ends | `leader()` | three columns |
| Scope bracket with label | `bracket()` | — |
| Outline number circle | `number()` | three columns |
| Accent icon circle (white glyph on top) | `icon_circle()` | promotion stack |
| Directory chip (`/dev`) | `chip()` | — |
| Dashed callout pill | `pill()` | — |
| Pro / con row | `pro_con()` | three columns |
| Official Git mark | `git_logo()` | — |
| Bundled logos | `logo("kubernetes" \| "kargo-mascot" \| "argocd-mascot")` | — |

## Connectors and arrows

- **Main flow** = thick bar arrows (`bar_arrow`), straight, same colour as the
  zone or a gradient when crossing zones.
- **Feedback / annotation connectors** = orthogonal dashed lines (`elbow`),
  never curved. Curves are only allowed for source inputs entering a box
  (`source_curve`), as in the reference.
- Every arrow must mean one specific thing: "X does Y to Z" or "data/state flows
  from X to Z". If a label is needed to make that unambiguous, add a short
  verb-led label ("Apply via Kubernetes API", "Commits each stage's desired state to Git").
- Keep arrow labels clear of panel headers and other labels (check crops).

## Icons and logos

- Use **official logos only**: the Git path in `GIT_PATH`, the bundled PNGs in
  `assets/logos/`, or files the user provides. **Never hand-draw a logo or a
  mascot** (a hand-drawn Git mark came out deformed and had to be redone).
- If a needed logo is missing, use a neutral glyph in an `icon_circle` and tell
  the user which official file would replace it.
- Generic glyphs (document, branch, sync arrows, cloud-download, person, gear,
  shield, globe, code brackets) are simple white strokes on a filled accent
  circle; see `examples/principles.py` and `examples/workflow.py`.
  In the Akuity brand use Lucide icons with `lucide()` instead (see `brand-akuity.md`).
- Logos sit in their original colours (Kubernetes blue, Git orange), not recoloured.

## Text rules

- English, minimal. Labels ≤ 4 words; descriptions ≤ 2 lines of ≤ ~22 characters.
- Use the article's vocabulary. Paraphrase only to shorten, never to change meaning.
- Fix typos found in references or wireframes (e.g. "trackng", "cluster'").
- Escape `&` (the library does it; hand-written SVG must use `&amp;`).

## Layout patterns that worked

| Content shape | Pattern | Example |
|---|---|---|
| N parallel principles / pillars around a core idea | Ring of chevron segments + central logo + leader-line labels | `examples/principles.py` |
| Ordered steps split between two actors/zones + a control loop | Two tinted panels, step cards, hand-off arrow, two-way loop arrows to the target system | `examples/workflow.py` |
| "Where does each thing fit" / responsibilities along a chain | Frame for the umbrella concept, header cards per stage, nodes on arrows for artifacts, scope brackets underneath, dashed callout for the gap | `examples/where_fits.py` |
| 2–3 options compared | Numbered columns with inner structure diagram and pros/cons; arrow between columns only if the text recommends an order | `examples/repo_strategy.py` |
| Layered system (who does what on top of whom) | Stacked panels with logo + one-line role, flow cards inside, labelled hand-off arrow between layers | `examples/promotion_stack.py` |
