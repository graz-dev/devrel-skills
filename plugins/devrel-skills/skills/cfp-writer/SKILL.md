---
name: cfp-writer
description: Research, write and review conference talk proposals (CFP submissions) on a topic the user chooses, from trend research and CFP analysis to a story-driven abstract, a blind review by an independent program-committee agent, and a portfolio check against past submissions in the user's vault. Use when the user runs /cfp-writer, or asks to write, improve, review or adapt a talk proposal, abstract, session title or "benefits to the ecosystem" text for a conference, meetup, KubeCon, KCD, Cloud Native Days or any other call for papers/proposals/speakers, to find an angle on a topic for an event, or to decide which talks to submit where. Not for slide decks, speaker notes or webinar promotion.
---

# CFP writer

Turn a topic into a proposal that a program committee would pick. Five steps:

1. **Scout**: what this event wants and what the wider community is discussing, on the user's topic.
2. **Evidence gate**: what the speaker has done, measured, broken or contributed.
3. **Draft**: a story, the work, the findings, the takeaway.
4. **Review**: a blind review by a separate agent acting as a program committee member.
5. **Portfolio**: limits, overlaps and history, read from the user's vault.

Files in this skill, each read when its step starts:

- `references/scout.md`: topic and event research.
- `references/evidence-gate.md`: evidence types and how to run the gate.
- `references/draft-guide.md`: structure, story, titles, form fields.
- `references/accepted-patterns.md`: what accepted cloud native abstracts have in common.
- `references/reviewer-brief.md`: the brief to hand to the reviewing agent.
- `references/portfolio.md`: submission limits, overlaps, vault format.
- `scripts/vault_talks.py`: reads talks, submissions and outcomes from the vault (never writes).
- `scripts/lf_schedule.py`: reads accepted sessions from Linux Foundation schedule pages.
- `scripts/check_proposal.py`: mechanical checks on a draft.

## Commands

```
/cfp-writer new <topic> for <event or CFP url>     # all five steps
/cfp-writer scout <topic> [for <event>]
/cfp-writer draft <topic or idea> for <event>
/cfp-writer review <text, file or talk> [for <event>]
/cfp-writer adapt <existing talk> for <event>
/cfp-writer portfolio <event>
/cfp-writer history [<topic or talk>]
```

Natural-language requests map onto the same commands. For a single step, run
only that step plus whatever it needs as input.

## Two rules that hold throughout

**The user sets the topic.** If it's missing, ask for it and stop: don't offer
topics. Everything the scout brings back stays inside it. For "GitOps", an angle
on agents opening pull requests against GitOps repos belongs; a Java talk does
not, even if the event is asking for one. If the topic fits the event poorly,
say so and let the user decide.

**The vault is read-only.** The user keeps submissions and outcomes up to date
themselves. Read them fresh whenever they're needed, and never write, move or
"fix" a note. If something looks out of date, mention it.

## Workflow for `new`

### 1. Load the context

Find the vault (`references/portfolio.md`), then:

```bash
python3 scripts/vault_talks.py --vault <vault> event "<event>"
python3 scripts/vault_talks.py --vault <vault> topic "<topic>, <synonym>, <project>"
```

This shows earlier submissions to the event and existing talks on the topic, so
the scout doesn't lead back to something already written. No vault available:
say so, continue, and skip what depends on it.

### 2. Scout, then stop for a choice

Follow `references/scout.md`. Present the findings and 3 angles. Each angle has
one line on the tension, one on why this event and why now, one on the evidence
it would need, and the closest talk already accepted elsewhere.

Wait for the user to pick or change an angle: everything after depends on it. If
they said to go ahead without stopping, take the strongest and say which.

### 3. Evidence gate

Follow `references/evidence-gate.md`. How strict to be is **decided case by case
by the user**. Give the finding and a recommendation, then ask how to proceed.
Don't block on your own, and don't pass a gap over in silence.

### 4. Draft

Follow `references/draft-guide.md`. Every proposal is built on a use case or a
story. **Unless the user says otherwise, invent the scenario**; if they give a
real one, use that. The scenario can be invented, the findings can't: a result
that doesn't exist yet becomes `[TODO: …]` or is worded as a question the talk
answers.

Then run:

```bash
python3 scripts/check_proposal.py draft.md --max-chars <CFP limit>
```

### 5. Blind review

Hand the draft to a **separate agent with a clean context**, following
`references/reviewer-brief.md`. You wrote the draft, so your own opinion of it is
not a review. Give the user the reviewer's verdict as it came, including when it
is negative.

Then propose the changes you'd make. Apply them if the user agrees, or straight
away if they asked for a finished proposal. A second review goes to a *new*
agent that isn't told there was a first. Stop after two rounds: polishing until
a reviewer approves measures persistence, not quality.

### 6. Portfolio check

Follow `references/portfolio.md`: the event's limits, what's already submitted
there, overlap with other talks, and re-presentation rules.

### 7. Deliver

- 3 title options, with the recommended one first.
- Every field the CFP asks for, within its limits, ready to paste.
- The reviewer's scores and main objection.
- Portfolio verdict: submit, swap or hold, and why.
- Open `[TODO]`s, and which parts of the scenario are invented.

Write the proposal in the CFP's language (English unless it says otherwise) and
talk to the user in theirs.

## Other commands

- **scout**: step 2 only. Without an event, skip the event half.
- **review**: step 5 on the text as given. Don't improve it first, and don't
  tell the reviewer where it came from.
- **adapt**: start from the talk in the vault. Re-scout for the new event, keep
  the evidence, and change angle, level, length and fields. Say what changed: if
  only the event name did, it isn't adapted.
- **portfolio**: step 6 across every candidate for the event.
- **history**: `vault_talks.py stats`, `topic` or `talk`. Report counts, not only
  percentages, and don't read a pattern into a handful of submissions.
