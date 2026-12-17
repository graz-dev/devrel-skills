# Brand in video

The palettes, fonts, logos and colour = meaning rules come from the
`visuals-generator` skill (`brand-akuity.md`, `style-guide.md`). This file says
how they translate to a video frame. `make_short.py` applies them (`BRANDS`).

## Akuity (`"brand": "akuity"`)

Use for anything Akuity publishes or presents: Akuity webinars (also
co-hosted, e.g. with DZone), Akuity talks, the Akuity LinkedIn page, and the
user's own posts about Akuity work.

| Element | Value |
|---|---|
| Background | vertical gradient AK Dark Purple `#1B0C3B` → AK Purple `#614CF7` |
| Glow | AK Orange `#F04F25` circle, 22 % opacity, top-right corner, partly off-canvas (never behind the title) |
| Title | DM Sans 700, white; accented words (product names, the two sides of a comparison) in a light AK Orange tint `#FF8A66` for contrast on dark |
| Cards | white, radius 14, soft shadow; header band in the zone colour with white ALL-CAPS label (letter-spacing 3); title DM Sans 700 AK Black; thin divider in the zone colour; description DM Sans 400 |
| Zone colours | AK Orange = "the other side" / what the user has today (CI tools, scripts, manual steps, the person or pipeline); AK Purple = Akuity, Argo CD, Kargo. Same mapping as the article diagrams |
| Dimmed card | the whole card at 28 % opacity until the speaker names it |
| Speaker window | rounded 22 px, 4 px white frame at 18 % opacity; no name tag |
| Subtitles | DM Sans Bold (static instance from `fonts.py`), white, AK Dark Purple 5 px outline, current word in `#FF8A66` |
| Logo | the bundled Akuity logomark on a white pill at the bottom centre. Never on the dark background, never recoloured, never next to typed "Akuity" |
| Mascots | `kargo-mascot` / `argocd-mascot` on the matching card's top-right corner, only on the card for that product |

Co-host logos (DZone, a conference): only from an official file the user
gives you, on its own white chip next to the Akuity one. Never crop a logo out
of the video frame and never retype a wordmark.

## House style (`"brand": "house"`)

For the user's personal content outside Akuity: light background
(`#F5F5F5` → white), Inter, ORANGE `#FF4B16` and PURPLE `#4E3DDA` as zone
colours (orange = source/"before", purple = target/"after"), black title with
orange accents, no logo footer (`"footer": "none"`).

## Cloud Native LA (`"brand": "cnla"`)

For clips of the **Pods & Platform** episodes Graziano runs with Cloud Native
LA. Same look as the event and speaker cards (`visuals-generator`,
`references/brand-cnla.md`), so a clip posted next to the cards reads as the
same series. `cnla_brand.py` is the same file as in visuals-generator.

| Element | Value |
|---|---|
| Background | vertical gradient navy `#0E1A33` → `#16244A`, no glow |
| Title | Inter Tight 800, white; accented words (product names, the two sides of a comparison, the year) in gold `#F7A541` |
| Cards | cream `#F4F1EA`, radius 14; header band in the zone colour with white ALL-CAPS label |
| Zone colours | `orange` `#F15A24`, `purple` (plum) `#5B2A6E`, `magenta` `#A8336C`, `blue` `#326CE5` (only for Kubernetes itself). Pick one per side of a comparison and keep it for the whole episode |
| Speaker window | as in the other brands: rounded, faint white frame, no name tag |
| Subtitles | Inter Tight Bold (bundled), white, navy outline, current word in gold `#F7A541` |
| Footer | `"footer": "cnla"`: the Pods & Platform seal at the bottom centre and the five sunset bands along the bottom edge. No other logos (guests' companies included) unless the user gives an official file and asks |

Episode clips are conversations: several speakers can talk in one clip. Crop
the person who speaks for most of the clip, or split the clip where the
speaker changes; don't leave a crop on someone who is silent.

## What goes in the visual

- One message: the one the clip makes. If the speaker contrasts two things,
  two cards; three steps, three cards. More than three → the clip is too long
  or the visual is a slide.
- The words are the speaker's, condensed. Don't add claims, numbers or
  features the speaker doesn't say. "Tracks every parcel and what can move on"
  condenses "knows which parcel is in which warehouse, which one passed
  inspection and which can move on"; fine. "Kargo deploys your apps" would be
  wrong (Kargo promotes; Argo CD deploys).
- Card `at`: the timestamp of the word where the speaker introduces the
  concept ("courier", "Kargo is like…"), from `words.json`.
- No title on the slide variant if the slide already has one that says the same.
