# Evidence gate

On a competitive topic, several proposals describe the same problem well. The
one that gets in usually shows that the speaker has been there. The gate checks
this before writing, while there is still time to do something about it.

## Ask

Look first at what already exists: the talk note, repos, demos and posts the user
points to. Then ask only for what's missing, in one short round:

- What did you build, run, break, measure or contribute?
- What surprised you, or turned out wrong?
- What can the audience take and use the next day?
- Who else could tell this from experience?

## Classify

| Level | Evidence | Example |
|---|---|---|
| 5 | Lived in production, with outcomes | a migration, an incident, before and after |
| 4 | Contributed upstream | the maintainer or author of the feature |
| 3 | Measured in a reproducible experiment | N failures injected, tools compared |
| 2 | Working demo or reference implementation | it runs, nothing measured |
| 1 | Informed opinion or synthesis | experience across teams, survey reading |
| 0 | An idea | nothing exists yet |

Level 1 can carry an opinion talk if the claim is sharp and arguable. An invented
scenario adds no evidence: it frames the evidence.

## Report and ask

State the level, what it rests on, and what similar accepted talks brought. Then
recommend one option and ask how strict to be **this time**:

- **Go**: evidence matches the event.
- **Spike first**: the smallest experiment that would raise the level, with what
  to measure and what would count as a finding. Check it fits before the deadline.
- **Add a co-speaker**: an end user or maintainer who has the experience.
- **Go with the gap**: write it honestly, as a question the talk will answer.
- **Another event**: where this level is enough.

Consider how competitive the event is, the time left, and what the evidence would
cost. The user decides. Carry their choice, and any promise it creates ("the
experiment must exist by March"), into the final delivery.

## Never

Invent results, percentages, users or production experience, or phrase a plan as
something already done.
