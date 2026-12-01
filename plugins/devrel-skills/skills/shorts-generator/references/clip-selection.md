# Choosing clips and reviewing the speech

## What makes a good clip

A clip must make sense to someone who scrolls into it with the sound off and
never saw the talk.

Look for, in this order:

1. **Answers to audience questions.** The question gives the context for free
   (put it in the title), and answers are spoken naturally, not read from
   slides.
2. **Metaphors and analogies** ("CI tools are a courier, Kargo is the logistics
   system"). They survive without slides and are easy to visualise as cards.
3. **A contrarian or crisp claim** with its one-line justification ("Argo CD
   deploys. Who promotes?").
4. **A short list the speaker states as a takeaway** ("three questions to ask
   your pipeline").
5. **A before/after or problem/solution in under a minute.**

Avoid: agenda and intro ("Hi, I'm…"), demo segments that need the screen at
full resolution, anything that points elsewhere ("as you saw before", "on this
slide"), sponsor or housekeeping parts, clips that end mid-thought.

Shape: hook in the first 3 seconds (start on it, not on "So, um, yeah"),
25–60 s, end on the punchline (stop right after it, don't wait for "Awesome").

## Presenting candidates

A table, 3–6 rows: start–end (mm:ss), duration, first sentence (the hook),
why it works on its own, the visual you'd put on top (cards or slide). Mark
the one you'd do first.

## Reviewing the speech (always, and whenever the user asks "are there errors?")

Read the exact transcript of the clip and report, separately:

- **Language slips**: quote → correction ("are CI tools, are like a courier" →
  double "are"; "logistics systems" → "system"; "which one are allowed" →
  "which ones are"; "answered to this question" → "answered this question";
  "great for what they are built" → "built for"; "keeps the states, that give
  you" → "keeps the state, that gives you"). Say how much they matter (live
  Q&A slips are normal).
- **Technical imprecisions**: what a knowledgeable commenter could object to,
  and why. E.g. "Jenkins and GitHub Actions are CI tools": many teams deploy
  with them too, so expect "I do CD with GitHub Actions"; the point (they
  don't keep promotion state) still holds. "Building the CI scripts" reads as
  writing scripts; "running builds and tests" was meant. Say clearly when the
  claims are correct.
- **Cuts**: sentences that don't work outside the talk (bridges, references to
  earlier slides) and how many seconds removing them saves. Suggest; cut only
  if the user agrees.

Subtitles show what was said (recognition errors fixed). Cleaning the
speaker's grammar in the subtitles is an option to offer, not a default.
