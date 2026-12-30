# devrel-skills

Claude skills for Developer Relations work, packaged as a Claude Code plugin
marketplace and as plain skill folders you can upload to Claude.

| Skill | What it does |
|---|---|
| [`visuals-generator`](plugins/devrel-skills/skills/visuals-generator/SKILL.md) | Turns a wireframe, a description, reference images or an article paragraph into a publication-ready diagram (PNG + SVG) in the house style or the Akuity brand, builds the Cloud Native LA "Pods & Platform" event and speaker cards and events-card speaker banners for talks, webinars and panels from a JSON spec, and anonymizes and annotates product screenshots, with a mandatory technical-accuracy and readability review. |
| [`shorts-generator`](plugins/devrel-skills/skills/shorts-generator/SKILL.md) | Cuts short social clips (LinkedIn 4:5, Shorts/Reels 9:16, 1:1, 16:9) from a talk or webinar recording: transcript, clip shortlist, branded frame (Akuity, house style or Cloud Native LA) with cards that light up when the speaker names them, word-highlighted subtitles, and a review of subtitles, speech and technical accuracy. |
| [`copy-writer`](plugins/devrel-skills/skills/copy-writer/SKILL.md) | Learns a platform's or an author's writing style from sample articles into a named, evidence-backed profile (`ingest`), then writes, rewrites or reviews pieces in that style (`use`, optionally layered: `akuity-blog+graz`). |
| [`cfp-writer`](plugins/devrel-skills/skills/cfp-writer/SKILL.md) | Researches a topic you choose (the event's CFP and the wider community), checks the evidence behind the talk, drafts a story-driven proposal, has a separate agent review it as a program committee member, and checks it against past submissions in your vault (read-only). |

## Repository layout

```
devrel-skills/
├── .claude-plugin/
│   └── marketplace.json          # makes this repo a Claude Code plugin marketplace
├── plugins/
│   └── devrel-skills/            # one plugin that bundles all skills
│       ├── .claude-plugin/
│       │   └── plugin.json
│       └── skills/
│           ├── visuals-generator/
│           │   ├── SKILL.md      # entry point (frontmatter + workflow)
│           │   ├── references/   # style guide, Akuity brand, screenshots, review checklist
│           │   ├── scripts/      # visuals.py library + renderer, akuity_brand.py, cnla_brand.py + cnla_cards.py, events_cards.py + events_motifs.py, screenshot_tools.py
│           │   ├── examples/     # finished visuals + their generators
│           │   └── assets/       # style references, official logos, Lucide icons, fonts (OFL)
│           ├── shorts-generator/
│           │   ├── SKILL.md      # workflow: transcribe, pick clips, build, review
│           │   ├── references/   # formats, brand in video, clip selection, ASR fixes, review checklist
│           │   ├── scripts/      # transcribe.py, tools.py, make_short.py (+ fonts.py, vendored visuals/akuity_brand/cnla_brand)
│           │   ├── examples/     # spec + frame of a finished clip
│           │   └── assets/       # same logos, Lucide icons and fonts as visuals-generator
│           ├── cfp-writer/
│           │   ├── SKILL.md
│           │   ├── references/   # scout, evidence gate, draft guide, reviewer brief, portfolio
│           │   └── scripts/      # vault reader, schedule reader, draft checks
│           └── copy-writer/
│               ├── SKILL.md      # ingest / use / review / list / show
│               ├── references/   # analysis framework, profile template, review checklist
│               └── scripts/      # text_stats.py style metrics (analyze, compare)
├── scripts/
│   └── package-skill.sh          # zips a skill for upload to Claude
├── LICENSE
└── NOTICE.md                     # third-party logos
```

New skills go in `plugins/devrel-skills/skills/<skill-name>/` with a `SKILL.md`.
They're picked up automatically by the plugin.

## Install

### Claude (web, desktop, mobile)

```bash
scripts/package-skill.sh visuals-generator   # -> dist/visuals-generator.zip
```

Then in Claude: **Customize → Skills → + → Upload a skill**, and pick the zip.
Skills you upload are private to your account until you share them.

### Claude Code

```text
/plugin marketplace add graz-dev/devrel-skills
/plugin install devrel-skills@devrel-skills
```

Update later with `/plugin marketplace update devrel-skills`.

## Share with a team

- **Claude Team/Enterprise:** share the uploaded skill from Customize → Skills →
  *Share* (specific people, groups, or the whole organization, depending on what
  your org owner enabled). An org owner can also *provision* it for everyone from
  Organization settings, which also makes it load in Claude Code for users signed
  in with their Claude account.
- **Claude Code:** teammates run the two `/plugin` commands above. To have it
  suggested automatically in a shared project, add the marketplace to that
  project's `.claude/settings.json` (`extraKnownMarketplaces`).

## Requirements for visuals-generator

- Python 3 with Pillow
- Chrome/Chromium (headless) **or** `pip install cairosvg`
- The [Inter](https://rsms.me/inter/) font installed system-wide (house style), DM Sans for the Akuity brand; the Cloud Native LA profile bundles its fonts

## Cloud Native LA event kit

```bash
python3 plugins/devrel-skills/skills/visuals-generator/scripts/cnla_cards.py spec.json out/
```

The spec has the event title, date, time, time zone and the speakers (name, job title,
company, photo); see `visuals-generator/examples/cnla_gitops_in_2027.json` and
`visuals-generator/references/brand-cnla.md`. Clips of the same episodes use
`"brand": "cnla"` in shorts-generator.


## Events-card banners

Speaker banners (1920x1080) for any talk, webinar or panel, in a neutral palette
with orange, with layouts for 1, 2 and 3–6 speakers and a line-art city skyline
(London, Barcelona) or an online motif:

```bash
python3 plugins/devrel-skills/skills/visuals-generator/scripts/events_cards.py spec.json out/
```

The spec holds event, format, title, date, time, location and speakers (name,
role, photo); see `visuals-generator/examples/events_*.json` and
`visuals-generator/references/brand-events.md`. Add a city in `events_motifs.py`.

## Using copy-writer

```text
/copy-writer ingest platform akuity-blog source: <url> <url> ...
/copy-writer ingest author graz source: <url> ...
/copy-writer use akuity-blog write <idea>          # house voice only
/copy-writer use akuity-blog+graz write <idea>     # platform structure, author voice
/copy-writer review akuity-blog draft.md
```

Profiles are personal and never live in this repo: each user's Claude saves them in
`~/.copy-writer/` (override with `COPY_WRITER_HOME`, or name a folder in the chat;
`/copy-writer where` shows the one in use). Point it at a private repo or a synced
folder if you want backup. `scripts/text_stats.py` needs only Python 3.

## Using cfp-writer

```text
/cfp-writer new <topic> for <event or CFP url>   # scout, gate, draft, blind review, portfolio
/cfp-writer scout <topic> [for <event>]          # research and three angles only
/cfp-writer review <text, file or talk> for <event>
/cfp-writer adapt <existing talk> for <event>
/cfp-writer portfolio <event>
/cfp-writer history [<topic or talk>]
```

You choose the topic; the skill never suggests one. Talks, submissions and outcomes
are read from an Obsidian vault with `work/cfp` and `work/talks` folders (format in
`cfp-writer/references/portfolio.md`) and never written. Name the vault in the chat,
connect its folder, or set `CFP_WRITER_VAULT`. The scripts need only Python 3.

## Contributing

1. Edit or add a skill under `plugins/devrel-skills/skills/`.
2. Bump `version` in `plugins/devrel-skills/.claude-plugin/plugin.json`.
3. Re-package and re-upload the zip if you use it in Claude.
