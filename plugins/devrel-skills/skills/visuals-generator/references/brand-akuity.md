# Akuity brand

Use this brand, instead of the house style in `style-guide.md`, for every visual
that will appear in Akuity content: the Akuity blog, docs, website, newsletters,
and Akuity-branded talks or webinars. When in doubt, ask which brand to use.

Everything in `style-guide.md` about layout, components, connectors, text rules
and the review still applies. This file only overrides **colour, type, icons and
the logo**.

Sources: the press kit at https://akuity.io/press-kit (colours, fonts, logo
rules), the Lucide icon set at https://lucide.dev/icons/, and the Akuity website
icons in `assets/style-references/akuity-website-icons/` (Lucide icons adapted
to the brand). Look at those icons before drawing any icon.

## How to apply it

```python
import sys; sys.path.insert(0, "<this skill dir>/scripts")
from akuity_brand import *     # instead of: from visuals import *
```

`akuity_brand` re-exports the whole `visuals` library and, for every canvas:
switches the font to **DM Sans**, maps text colours to AK Black and the muted
slate, and makes the background flat white. It adds the `AK_*` colours,
`lucide()` and `akuity_mark()`. Start from `examples/akuity_security_architecture.py`
(three zones) or `examples/akuity_oidc_flow.py` (two-zone numbered exchange).

Rendering needs DM Sans installed (`fc-list | grep -i "dm sans"`; free from
Google Fonts). The press kit names "ABC DM Sans" (Bold, Regular, Mono) and
"ABC Inter Regular"; the public DM Sans is the stand-in.

## Palette

Press kit colours (use these hex values exactly):

| Token | Hex | Name in the press kit |
|---|---|---|
| `AK_PURPLE` | `#614CF7` | AK Purple |
| `AK_DARK` | `#1B0C3B` | AK Dark Purple |
| `AK_ORANGE` | `#F04F25` | AK Orange |
| `AK_LOGO` | `#4E3CDB` | colour of the logo artwork and of the website icon strokes |
| `AK_PURE_PURPLE` | `#8028D3` | AK Pure Purple (colourful gradient only) |
| `AK_TAN` | `#FBD7B7` | AK Tan |
| `AK_PALE_YELLOW` | `#FDF3CF` | AK Pale Yellow |
| `AK_GREY` | `#FAFAFA` | AK Grey |
| `AK_PALE_PURPLE` | `#ECE9FE` | AK Pale Purple |
| `AK_PALE_BLUE` | `#C3D8F3` | AK Pale Blue |
| `AK_BLACK` | `#0A101D` | AK Black (all text) |

Derived tints for panel fills (50% of a palette tint over white): `TAN_TINT`
`#FDEBDB`, `BLUE_TINT` `#E1ECF9`; `PURPLE_EDGE` `#C9C1FC`; muted text
`AK_MUTED` `#4A5163`. Don't invent other colours. If a third accent is needed,
take it from the palette.

## Colour = meaning (keep it the same in every figure of an article)

| Zone / concept | Panel fill / edge / top bar | Accents (arrows, numbers, pills, card edges) |
|---|---|---|
| Who connects: people, CI pipelines, AI agents, "your workload" | `TAN_TINT` / `AK_TAN` / `AK_ORANGE` | `AK_ORANGE` |
| Akuity (platform, Argo CD and Kargo instances, what Akuity does) | `AK_PALE_PURPLE` / `PURPLE_EDGE` / `AK_PURPLE` | `AK_PURPLE` |
| The customer's cluster / environment | `BLUE_TINT` / `AK_PALE_BLUE` / `AK_DARK` | `AK_DARK` |

The arrow colour is the actor that sends it: an orange arrow leaves the
workload, a purple arrow leaves Akuity, a dark-purple arrow leaves the cluster.
Once a figure in an article gives a zone a colour, every other figure in that
article uses the same colour for it.

Panel titles: ALL CAPS, 34 px, 700, **letter-spacing 4** (DM Sans is wider than
Inter; 7 looks spaced out).

## Icons

- Use **Lucide** icons only (outline, 2 px stroke at 24 px, round caps and joins).
  The bundled set is in `assets/icons/lucide/` (ISC licence). To add one, take
  the SVG from lucide.dev or `npm pack lucide-static` and drop it in that
  folder. Never hand-draw an icon or replace it with a home-made glyph.
- Draw them with `lucide(c, "bot", x, y, size=84)`: a rounded square tile in
  `AK_PALE_PURPLE` with a thin `AK_LOGO` edge and an `AK_LOGO` stroke, the same
  as the website icons. Keep that style even inside an orange or blue panel.
- One icon per item, only where it helps recognition (e.g. person, workflow,
  bot next to "People / CI pipelines / AI agents"). Don't decorate titles with
  icons; a user asked to remove one next to a panel title.

## Logo

- Use the official artwork only: `akuity_mark()` draws the bundled logomark
  (`assets/logos/akuity-mark.svg`).
- **Don't build a fake full logo** by typing "Akuity" in DM Sans next to the
  mark. The press kit says not to substitute the logo font or move the mark
  within the full logo. Instead, keep the mark separate (right-aligned in the
  panel header, like the Kubernetes logo in a cluster panel) under a plain-text
  title ("AKUITY" with "Platform" as a subtitle), or ask the user for the
  official full-logo SVG ("Copy SVG" on the press kit page or the logo ZIP).
- Don't recolour, tint, outline, stretch, rotate or crop the logo. Don't place it
  on a busy background or a colour darker than a 70% tint.
- Third-party logos (Argo CD, Kargo, Kubernetes) stay in their own colours.
