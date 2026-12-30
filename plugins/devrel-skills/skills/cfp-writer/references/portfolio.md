# Portfolio

Which proposals should go to this event, given its rules and everything already
written and sent?

## Find the vault

In this order: a path the user names; a connected folder containing `work/cfp` and
`work/talks`; the `CFP_WRITER_VAULT` environment variable; otherwise ask. In a
cloud session linked to the user's computer, run the script there with the device
shell; if the skill isn't on that machine, write the script to a temporary folder
there, never into the vault.

## Vault format (Obsidian, read-only)

- `work/cfp/<year>/<event>.md`, frontmatter: `name`, `location`, `event_date`,
  `cfp_url`, `cfp_deadline`, `applied`, `accepted`, `not_delivered`,
  `talks_applied`, `talks_accepted` (links to talk notes).
- `work/talks/<talk>.md`, frontmatter: `title`, `status` (`active` can be
  submitted, `expired` is retired), `co_speakers`; sections `## Abstract` and
  `## Ecosystem benefit`.

There is no "rejected" field, because events often never send that feedback. The
script works it out:

- `accepted`: listed in `talks_accepted`.
- `not accepted`: no acceptance recorded and the event is less than 30 days away
  or already held. Treat it as final; don't ask the user to confirm or flag it.
- `open`: no acceptance recorded and the event is 30 or more days away, or has no
  date.

A talk note holds its latest text, which may differ from what an older event
received.

```bash
python3 scripts/vault_talks.py --vault <v> stats [--year 2026]
python3 scripts/vault_talks.py --vault <v> event "kcd texas"      # every edition
python3 scripts/vault_talks.py --vault <v> topic "gitops,argo,kargo"
python3 scripts/vault_talks.py --vault <v> talk "health checks"   # full history and text
python3 scripts/vault_talks.py --vault <v> similar draft.md       # closest existing talks
python3 scripts/vault_talks.py --vault <v> open                   # still undecided
```

Search sibling events separately: KubeCon, its CNCF-hosted co-located events,
Maintainer Summit and Rejekts are different notes with different names.

## Check

1. **Limits.** From this CFP, not from memory: proposals per speaker (co-speakers
   usually count too), sessions selected per speaker, panel composition, whether
   co-located events count separately. Compare with what's already applied. Going
   over a limit can remove every proposal, the co-speakers' included.
2. **Internal competition.** If an event selects one talk per speaker, more
   proposals add options, not slots. Keep those that differ in topic and format;
   drop the weaker of two that answer the same question.
3. **Overlap.** Run `similar`, then read the closest ones: word overlap finds
   candidates, only reading shows whether it's the same talk. Look at scenario and
   opening too.
4. **Freshness.** Given or accepted at a related event in the past year? Check the
   re-presentation rule and state what's new.
5. **Co-speakers.** Would this conflict with something submitted together, or use
   up a co-speaker's quota? The vault only knows the user's side, so ask.
6. **Dates.** Clashes with accepted events around the same days.
7. **History.** How this talk and this kind of event have gone, as counts. Many
   submissions without an acceptance is a reason to rework, not proof that the
   talk is bad.

## Verdict

One line per candidate: **submit**, **submit instead of X**, **adapt first** or
**hold**, with the reason. If the event's limit is reached, say which to withdraw
and let the user decide.
