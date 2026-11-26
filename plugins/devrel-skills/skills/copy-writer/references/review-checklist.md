# Review checklist

Run all four passes before delivering a draft (`use`, `rewrite`) and as the
whole job of `review`. Record each failure as: location, rule broken (with
evidence ids from the profile), fix.

## Pass 1: Metrics

```bash
python3 scripts/text_stats.py compare draft.md --profile <profile>/metrics.json
```

- Anything flagged `HIGH` or `LOW` either gets fixed or is listed as a
  deliberate deviation with a reason (for example a short announcement will
  have fewer headings than a tutorial-heavy corpus).
- When the profile has per-type guidance, it overrides corpus-wide ranges.
- Metrics are a smoke test. A draft can pass them and still read wrong; passes
  2–4 decide.

## Pass 2: Profile rules

Go through `profile.md` section by section (and the author's for voice,
rhythm and lexicon when layered):

- [ ] Title follows one of the headline patterns and the capitalization rule.
- [ ] Opening uses the profile's opening move for this content type and reaches the thesis within the observed range.
- [ ] Section sequence and heading style match the content-type structure.
- [ ] Closing and CTA follow the profile (wording style and target).
- [ ] Voice: person (I/we/you), formality, product mentions and marketing intensity match.
- [ ] Rhythm: sentence and paragraph shape match; prose vs list balance matches.
- [ ] Lexicon: every terminology rule is respected (product names, preferred terms); no word from the never-do list.
- [ ] Technical conventions: code block style, placeholders, prompts, versions, links.
- [ ] Formatting: emphasis, callouts, tables, images, emoji.
- [ ] At least one or two of the signature moves are present, and none is overdone.
- [ ] `use <platform>` without author: no single-author trait from "Author variance", and no trait of the user's own author profile.

## Pass 3: Generic-writer tells

Unless the profile shows the source does these, remove them:

- Openers like "In today's fast-paced world", "In the ever-evolving landscape", "Let's dive in", "Picture this".
- Words: delve, leverage (as a verb, when the source doesn't use it), seamless, robust, unlock, empower, game-changer, elevate, harness, journey, realm, tapestry, crucial, pivotal, landscape.
- Reflexive triads ("faster, safer, and more reliable") in every paragraph.
- "It's not X, it's Y" and "X isn't just Y" constructions used as a habit.
- A colon or dash reveal in every other sentence; staccato one-word fragments for drama.
- Summary conclusions that restate every section ("In conclusion, we've seen…").
- Headings that are all clever puns or all questions, when the source does neither.
- Uniform sentence and paragraph length.
- Bold lead-ins on every bullet, emoji bullets, excessive bold.

## Pass 4: Substance

- [ ] Every fact, number, version, quote, customer and product behaviour comes from the user's input, the provided material or a cited source. Anything else is a visible `[TODO: …]`.
- [ ] Code, YAML and commands are correct and consistent with each other.
- [ ] The piece makes its one point; every section serves it.
- [ ] Nothing copies a source: no sentence or distinctive phrase lifted from the reference articles beyond common terminology.
