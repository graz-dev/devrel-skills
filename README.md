# devrel-skills

Claude skills for Developer Relations work, packaged as a Claude Code plugin
marketplace and as plain skill folders you can upload to Claude.

| Skill | What it does |
|---|---|
| [`visuals-generator`](plugins/devrel-skills/skills/visuals-generator/SKILL.md) | Turns a wireframe, a description, reference images or an article paragraph into a publication-ready diagram (PNG + SVG) in the house style, with a mandatory technical-accuracy and readability review. |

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
│           └── visuals-generator/
│               ├── SKILL.md      # entry point (frontmatter + workflow)
│               ├── references/   # style guide, review checklist
│               ├── scripts/      # visuals.py component library + renderer
│               ├── examples/     # finished visuals + their generators
│               └── assets/       # style references, official logos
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
- The [Inter](https://rsms.me/inter/) font installed system-wide

## Contributing

1. Edit or add a skill under `plugins/devrel-skills/skills/`.
2. Bump `version` in `plugins/devrel-skills/.claude-plugin/plugin.json`.
3. Re-package and re-upload the zip if you use it in Claude.
