# Cloud Native LA brand ("Pods & Platform")

Use this profile for the **Pods & Platform** online event series that Graziano
runs with Cloud Native LA: the series logo, the event cards that announce an
episode and one speaker card per guest. It is a template, not a diagram style:
the layout is fixed and `scripts/cnla_cards.py` builds every card from a short
JSON spec. Don't redesign the cards per event; change the spec.

The shorts-generator skill has the same brand for clips of these events
(`"brand": "cnla"`, see its `references/brand-video.md`).

## What you need from the user

| Input | Notes |
|---|---|
| Event title | As announced. No colon-style titles unless the user wrote one. |
| Date and time | In the organiser's time zone (default `Europe/Rome`). |
| Speakers | For each: name, job title, company, photo. |
| Location | Default `Online`. |

Ask for what's missing. **Never invent a job title, a company or a photo**: a
missing role prints a visible `[ROLE, COMPANY]` placeholder and a missing photo
an empty slot, so the user sees what to fill in. Photos: portrait or square
JPG/PNG, at least 600 px on the short side; if the face isn't near the centre
of the picture, set `focus` (fractions of width and height where the face is).

## Build

```bash
python3 scripts/cnla_cards.py spec.json out/<event-slug>/
```

Start from `examples/cnla_gitops_in_2027.json`:

```json
{
  "title": "GitOps in 2027",
  "date": "2027-01-22", "time": "18:00", "timezone": "Europe/Rome",
  "also_in": ["America/Los_Angeles"],
  "location": "Online",
  "speakers": [
    {"name": "Graziano Casto", "job_title": "Developer Advocate", "company": "Akuity",
     "photo": "photos/graziano.jpg", "focus": [0.5, 0.4]}
  ]
}
```

Output (PNG + SVG each, SVGs embed the fonts so they open the same anywhere):

| File | Size | Use |
|---|---|---|
| `event-1200x627` | 1200×627 | LinkedIn / X post image, Meetup / Luma banner |
| `event-1080x1080` | 1080×1080 | square post, Instagram, carousel cover |
| `speaker-<name>` | 1080×1080 | one per speaker, for their own announcement post |
| `logo-360`, `logo-1080` | square | series logo (360 is the size the event platforms ask for) |

`--only event,square,speakers,logo` rebuilds a subset.

## The date line

`cnla_cards.py` computes it from the spec, so don't type it:
`FRI 22 JAN 2027 ● 6:00 PM CET · 9:00 AM PST ● ONLINE`.

- The weekday and the abbreviations come from the calendar: CET in winter and
  CEST in summer for Italy, PST/PDT for Los Angeles. A user writing "18 CEST"
  for a January date means 18:00 Italian time: say that the card shows CET.
- The LA time is always shown (it's an LA community); if it falls on another
  day the weekday is added, e.g. `4:30 PM PDT (MON)`.

## Look (don't change it per event)

| Element | Value |
|---|---|
| Ground | navy `CN_NAVY` `#0E1A33`; the standalone logo sits on cream `#F4F1EA` |
| Sunset bands | plum `#5B2A6E`, magenta `#A8336C`, red `#E0484F`, orange `#F15A24`, gold `#F7A541`, top to bottom, separated by navy gaps; along the bottom edge of every card |
| Logo | the round seal (`seal()`): navy ring with "PODS & PLATFORM ✦ CLOUD NATIVE LOS ANGELES ✦", official Kubernetes logo over the sunset bands. Use the bundled `kubernetes.png`, never redraw it |
| Title type | Inter Tight 800, tight tracking (−3.5 %), white |
| Labels | JetBrains Mono 500, ALL CAPS, wide tracking, gold `#F7A541` (series name, `SPEAKER`) |
| Date line | JetBrains Mono 500, cream, red `#E0484F` dots between parts |
| Names / roles | Inter Tight 600 white / Inter Tight 500 slate `#A9B4CF` |
| Speaker photo | circle; on the speaker card with three rings: magenta, orange, gold |

Fonts are bundled in `assets/fonts/` (Inter Tight, JetBrains Mono, OFL).
Rendering needs Chrome/Chromium headless, as for every visual of this skill.

## Text rules

- The series label is just `PODS & PLATFORM`: no format tag ("fireside chat")
  on the cards; the user removed it.
- The speaker card shows the event title in the header next to the seal
  (`SPEAKER · PODS & PLATFORM` + title); the user asked for it.
- Titles shrink to fit, then wrap to two lines. If the script prints
  `[overflow]`, propose a shorter title instead of squeezing it.
- Role line: `Job Title, Company`. Keep the user's casing and company name.

## Review (in addition to `review-checklist.md`)

- Open every PNG. Check the date line against the user's message (date, time,
  weekday, both zones), every name's spelling, every role.
- Photos: face inside the circle, not cut at the forehead or chin; fix with `focus`.
- No `[ROLE, COMPANY]` or empty photo slot left unless the user knows.
- In the reply, list what is still a placeholder.
