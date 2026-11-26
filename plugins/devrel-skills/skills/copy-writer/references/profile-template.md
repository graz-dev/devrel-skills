# Profile file formats

## Profiles home `README.md` (create once, on the first ingest)

```markdown
# copy-writer style profiles

Created by the copy-writer skill. `platforms/<name>/` holds a blog's or
publication's house style, `authors/<name>/` a person's voice. Each has
`profile.md` (the style guide), `metrics.json`, `sources.md`, `references/`
(one analysis card per source) and `.sources/` (full source texts: other
people's writing, keep it private).
```

## Per-profile files

Three kinds of files per profile. Keep the headings exactly as below so
`use`, `show` and incremental ingests can find things.

## `sources.md`

```markdown
# Sources: <name>

| ID | Title | Author | Date | Type | URL / file | Status |
|---|---|---|---|---|---|---|
| S01 | … | … | 2026-05-12 | tutorial | https://… | analyzed |
| S02 | … | … | 2026-03-02 | announcement | https://… | skipped: truncated |
| S03 | … | Graziano Casto | … | opinion | https://… | analyzed, excluded from house voice (own post) |
```

## `references/SNN-<slug>.md` (one card per source)

```markdown
---
id: S01
title: <title>
url: <url or file>
author: <author>
date: <YYYY-MM-DD>
type: <content type>
words: <n>
---

# S01: <title>

## Summary
<2–3 sentences in your own words: what the piece is for and who it is for.>

## Outline
1. <Heading or "(intro)"> — <job of the section>
2. …

## Opening
<Move used, length, how fast the thesis arrives.> Excerpt: "<≤30 words>"

## Closing
<Move used, CTA and its target.> Excerpt: "<≤30 words>"

## Observations by dimension
### 1. Purpose and audience
- …
### 2. Macro-structure
- …
### 3. Argumentation and rhetoric
- …
### 4. Voice and tone
- … Excerpt: "<≤30 words>"
### 5. Sentence and paragraph level
- … (metrics: mean sentence 17.2 words, 34% one-sentence paragraphs)
### 6. Lexicon
- …
### 7. Technical content
- …
### 8. Formatting
- …

## Distinctive in this source
- <what this article does that most others don't>
```

## `profile.md`

```markdown
---
name: <name>
kind: platform | author
description: <one line: whose style, for what kind of content>
sources: <n analyzed> (<n> excluded from house voice)
content_types: [tutorial: n, announcement: n, …]
confidence: low | medium | high
updated: <YYYY-MM-DD>
---

# <Name> style profile

## At a glance
<5–8 bullets: the traits that most define this style, each with prevalence and evidence ids.>

## 1. Purpose and audience
- **Rule.** <instruction> — <k/n sources> [S01, S04]
  - Example: "<≤30 words>" (S04)

## 2. Structure
### Invariants
- Title: …
- Opening: …
- Body: …
- Closing and CTA: …
- Length: median <n> words (range <a>–<b>)
### By content type
#### Tutorial
- Section sequence: …
- Typical length: …
#### Announcement
- …

## 3. Argumentation
- …
## 4. Voice and tone
- …
## 5. Sentences and paragraphs
- … (targets: sentence mean <x> words, p90 <y>; one-sentence paragraphs <z>%)
## 6. Lexicon
### Terminology and naming
| Use | Don't use | Evidence |
|---|---|---|
| Argo CD | ArgoCD | 9/9 [all] |
### Recurring phrases
- …
## 7. Technical content
- …
## 8. Formatting
- …
## 9. Signature moves
1. …
## 10. Never do
- …

## Author variance  (platform profiles only)
| Trait | Author(s) | Sources |
|---|---|---|

## Gaps and confidence
- <content types not seen, dimensions with thin evidence, sources skipped>

## Changelog
- <YYYY-MM-DD>: ingested S01–S09.
```

Rule-writing standard: every rule is an instruction someone could follow and a
reviewer could check, with its prevalence and evidence ids. Adjectives alone
("clear", "engaging") are not rules.
