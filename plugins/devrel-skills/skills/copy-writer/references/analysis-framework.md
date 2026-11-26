# Analysis framework

The ten dimensions every reference card and every profile covers. For each,
the questions to answer and what to look for. Answer with observations backed
by evidence (counts, source ids, short excerpts), never with adjectives alone:
"confident" says nothing, "states conclusions without hedges; 'might' or
'could' appear 0.4 times per 1000 words" says something.

Use `metrics.json` (from `scripts/text_stats.py`) where a dimension is
measurable; the metric names are given in brackets.

## 1. Purpose and audience

- What is the piece for? (educate, announce, persuade, document a release, tell a customer story, take a position)
- Content type label (tutorial, how-to, concept explainer, announcement, release notes, opinion/thought leadership, case study, comparison, event recap, community update, other).
- Who is the reader? Role, seniority, what they already know. Which terms go undefined (assumed known) and which get explained?
- What does the reader walk away able to do or believe?

## 2. Macro-structure

- **Title**: length in words, pattern (how-to, question, statement, "X vs Y", number list, announcement "Introducing…", colon subtitle), capitalization (title case or sentence case), product name present or not.
- **Dek / subtitle / TL;DR**: present? what form?
- **Opening** (first 1–3 paragraphs): the move used (problem/pain, scenario, story, bold claim, news, question, definition, context/history, quote, number). How long before the thesis appears? [`opening.words`]
- **Body**: section sequence and the job of each section; typical number of sections; heading levels used; heading style (noun phrase, imperative, question, gerund) [`headings.*`]; length of sections.
- **Closing**: the move used (summary, next steps, CTA, invitation to community, link to docs, teaser of what's next, open question). CTA wording and targets (docs, GitHub, demo, Slack/Discord, sign-up). [`closing.words`]
- **Length** in words by content type [`words`].
- Fixed furniture: author bio, "Prerequisites", "What's next", "Further reading", disclaimers.

## 3. Argumentation and rhetoric

- How are claims supported? (data, code, demos, diagrams, customer stories, personal experience, appeals to best practice, references to docs/specs/CNCF)
- Problem → solution framing? How much space goes to the problem before the product appears?
- Use of analogies and metaphors: how often, from which domains.
- Storytelling: first-person anecdotes, fictional personas ("Imagine you're a platform engineer…"), real customers.
- Treatment of alternatives and competitors: named, unnamed, compared fairly, ignored.
- Opinion strength and hedging: how often the text takes a position; hedge words (might, could, perhaps, arguably) vs assertive statements.
- How objections or limitations are handled: acknowledged, deferred, absent.

## 4. Voice and tone

- Formality (contractions, slang, idioms) [`contractions_per_1k`].
- Person: I / we / you and how each is used ("we" = the company? the community? writer + reader?) [`pronouns.*`].
- Relationship to the reader: peer, teacher, vendor, fellow practitioner.
- Enthusiasm and marketing intensity: superlatives, exclamation marks [`exclamations_ratio`], hype words ("revolutionary", "seamless", "game-changing").
- Humor: present? what kind?
- How the product is mentioned: early or late, how often, with or without features-as-benefits language, neutral or promotional.
- Emotional register when describing pain (sympathetic, matter-of-fact, dramatic).

## 5. Sentence and paragraph level

- Sentence length: mean, median, spread, p90 [`sentence_len.*`]; does it vary deliberately (short punchy sentence after long ones)?
- Paragraph length in sentences and words; share of one-sentence paragraphs [`paragraph_len.*`, `one_sentence_paragraph_ratio`].
- Typical sentence openers and transitions ("So,", "That said,", "In practice,", "Here's the thing:").
- Questions in the body [`questions_ratio`]: rhetorical, reader-voice, none.
- Punctuation habits: em dashes, colons, semicolons, parentheses [`punct_per_1k.*`].
- Prose vs lists: how much content lives in bullets [`list_item_ratio`], when lists are used, how list items are written (fragments or sentences, bold lead-ins, end punctuation).
- Readability [`flesch_reading_ease`, `avg_word_len`].

## 6. Lexicon

- Recurring terms and phrases [`top_terms`, `top_bigrams`]: which are domain terms, which are verbal tics.
- Product and project naming conventions: exact spelling and capitalization (Argo CD not ArgoCD, Kargo, Kubernetes not K8s?), first mention vs later mentions, trademarks, "open source" vs "open-source".
- Preferred terms vs avoided synonyms (for example "promotion" vs "deployment", "environment" vs "stage").
- Acronym handling: expanded on first use? which ones never expanded?
- Jargon density and how new terms are introduced (inline definition, link, glossary).
- Banned or never-seen words (useful for the never-do list).

## 7. Technical content

- Code blocks: frequency [`code.blocks`, `code.lines`], languages [`code.languages`], length, complete vs excerpted, comments inside code, placeholders style (`<your-repo>`, `$REPO`, `example.com`).
- Commands: shell prompt shown (`$`) or not, output shown or not.
- YAML/manifests: full resources or snippets, `apiVersion` included, versions pinned.
- Inline code usage [`inline_code_per_1k`] for what (field names, commands, file names).
- Diagrams, screenshots, GIFs: how many, where, captions, alt text.
- Links [`links_per_1k`]: to own docs, GitHub, external sources, previous posts; link text style.
- Prerequisites, versions, "tested with" notes.
- Accuracy conventions: caveats, "at the time of writing", feature-state labels (alpha/beta).

## 8. Formatting

- Heading capitalization and punctuation.
- Bold and italic [`bold_per_1k`, `italic_per_1k`]: what gets emphasized.
- Callouts/admonitions (Note, Tip, Warning), blockquotes [`blockquotes`], tables [`tables`].
- Emoji [`emoji`].
- Images per article [`images`] and placement.
- SEO signals: keyword in title and first paragraph, meta-like summary, internal links.

## 9. Signature moves

The few recognizable things that make a reader say "this is clearly from X":
a recurring opening device, a closing ritual, a stock section, a phrase, a
diagram style, a way of framing the product. List at most 5, with evidence.

## 10. Never-do list

Things absent across the sources that a generic writer (or a language model)
would likely do: words, structures, tones, formatting. Only list what is
plausibly a deliberate absence (seen 0 times in a corpus where it would
naturally appear).

## Platform-specific: house voice vs author variance

For platform profiles, tag every observation with the author(s) it was seen
in. A trait enters the house voice only when it appears across several
authors (or the platform has a single author). Traits seen in one author only
go in "Author variance", so `use <platform>` without an author stays neutral.
