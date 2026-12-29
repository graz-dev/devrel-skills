# Events-card profile (speaker and event banners)

Use this profile for **promotional banners of a talk, webinar or panel**:
the card you attach to a LinkedIn post announcing a session, a reminder, or a
speaker's own post. It is Graziano's own event look, not a company brand: a
neutral, warm palette with one orange, so it works for Akuity webinars, meetups,
conferences and community events alike. No company logo goes on the card; the
company only appears as text in the speaker's role.

Like the CNLA kit, it is a **template, not a diagram style**: the layout is fixed
and `scripts/events_cards.py` builds the banner from a short JSON spec. Don't
redesign the card per event; change the spec. Cloud Native LA "Pods & Platform"
episodes keep their own kit (`brand-cnla.md`).

## What you need from the user

| Input | Notes |
|---|---|
| Event | Event or series name, shown as the orange kicker ("AI & Cloud London", "GitOps in Practice 2027"). |
| Format | Session type, next to the kicker ("In-person talk", "Online webinar", "Online panel"). |
| Title | As announced. No colon-style titles unless the user wrote one. |
| Date, time | Already formatted, as they should read: "Wed, January 13", "6:00 PM GMT". For online events give two zones: "6:00 PM CET · 9:00 AM PT". Check the weekday against the calendar and the zone against the season (GMT/BST, CET/CEST, PST/PDT). |
| Location | City for in-person events; empty for online. |
| Speakers | 1–6 people. For each: name, "Job title, Company", photo. |

Ask for what's missing. **Never invent a role, a company or a photo**: a missing
role prints a visible `[ROLE, COMPANY]` and a missing photo a placeholder with
the initials, so the user sees what to fill in. Photos: portrait or square
JPG/PNG, at least 800 px on the short side, face roughly in the upper half. Set
`focus` when the crop cuts the face: `[fx, fy]` = horizontal centre of the crop
and top of the crop, as fractions of the photo.

## Build

```bash
python3 scripts/events_cards.py examples/events_ai_cloud_london.json out/ai-cloud-london/
```

Output: `event-1920x1080.png` + `.svg` (16:9; LinkedIn shows it full width in the
feed). Start from the closest example:

| Example | Shows |
|---|---|
| `events_ai_cloud_london.json` | 1 speaker, in-person, London skyline, manual line breaks |
| `events_barcelona.json` | 1 speaker, in-person, Barcelona skyline |
| `events_online.json` | 1 speaker, online webinar (no location, online motif, two time zones) |
| `events_two_speakers.json` | 2 speakers (one without photo) |
| `events_five_speakers.json` | 5 speakers, speakers list, missing roles |

The example photos are read from `examples/photos/` (not committed); put the
speaker's photo there or use an absolute path.

## Layout (don't change it per event)

| Area | Content |
|---|---|
| Kicker | orange dot · EVENT (orange, bold, tracked caps) · grey dot · FORMAT (grey caps) |
| Title | DM Sans 700, near-black, up to 3 lines. It shrinks (84 → 60 px), then wraps into the most even lines; write `\n` in the title to choose the breaks yourself. `[overflow]` = propose a shorter title. |
| Rule | short orange bar under the title |
| Meta row | Lucide icons in orange: calendar · date, clock · time, map-pin · location (dropped when empty) |
| Motif | line-art strip at the bottom of the left column: the event city's skyline with a soft orange sun behind its main landmark and the river/sea, or the online motif (laptop with play button, globe with orbit and pins, chat bubbles) |
| 1 speaker | tall portrait on the right, orange outline frame offset behind it, name chip overlapping the photo's lower-left edge |
| 2 speakers | two square photos stacked, each with its offset frame and its own chip on the lower-left corner |
| 3–6 speakers | "SPEAKERS" label, then one row per person: round avatar with an offset orange ring, name, role |

**Name chip**: same cream as the background, orange 3 px border, name in bold
ink, role in grey. Never a box *under* the photo and never a dark chip: both
were rejected.

## Palette

| Token | Value | Use |
|---|---|---|
| ground | `#F7F3EC` → `#EFE7DA` | diagonal gradient background |
| chip | `#F3EDE3` | name chip fill |
| ink | `#141414` | title, names, meta text |
| sub | `#5A5550` | roles, format label |
| accent | `#F15A24` | kicker, rule, icons, frames, chip border, motif details, sun (16 % opacity) |
| line | `#2B2B2B` | motif line art |
| placeholder | `#E3DACC` | missing photo |

Font: DM Sans (same install as the Akuity brand). Icons: Lucide `calendar`,
`clock`, `map-pin` (bundled).

## Motifs

`scripts/events_motifs.py` holds one function per motif: `london` (Big Ben and
Parliament, London Eye, St Paul's, Gherkin, Shard, Tower Bridge), `barcelona`
(palms, Columbus monument, Arc de Triomf, Sagrada Família, Torre Glòries, W
hotel) and `online`. Each draws in a 1920-wide frame with the ground line at
`base` and is scaled ×0.52 into the left column.

To add a city: write a function with the same signature, draw 5–7 landmarks
people recognise in simple strokes (no logos, no copied artwork), use the accent
colour for one or two small details, register it in `MOTIFS` and give the x of
its main landmark in `SUN_X`. Render a test card and look at it before using it.

## Review (in addition to `review-checklist.md`)

- Open the PNG. Check event, format, title spelling, date, weekday, time zone(s),
  location, every name and role against the user's message or the event page.
- Faces inside the frame, not covered by a chip, not cut at forehead or chin; fix with `focus`.
- No `[ROLE, COMPANY]` or initials placeholder left unless the user knows.
- The motif matches the event city (online events use `online`).
- In the reply, list what is still a placeholder.

## Rules learned from feedback

- Palette: the neutral one with orange was chosen over an Akuity-purple version.
- No company logo on the card.
- The name sits in a chip overlapping the photo edge, cream with an orange border, not in a box under the photo.
- With two speakers, tall narrow photos cut too much of the person: use stacked squares.
- The city element should be recognisable but quiet: thin line art in the lower-left, never touching the text or the photo.
