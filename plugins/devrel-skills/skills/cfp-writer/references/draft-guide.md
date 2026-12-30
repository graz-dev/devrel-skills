# Draft guide

## The shape

About 130–150 words unless the CFP says otherwise, in 3 short paragraphs:

1. **Story**: someone, somewhere, something goes wrong or must be decided. Two to
   four sentences, ending on the tension.
2. **Work**: what we did about it, concretely. Name the open source projects and
   the method (compared, replayed, attacked, migrated).
3. **Findings and takeaway**: what held, what didn't, where the limits are, and
   what the audience can do afterwards.

The third paragraph is the one most often missing. A closing slogan is not a
takeaway: "a replay harness you can run on your own incidents" is.

## The story

Every proposal has a use case or a story. By default the scenario is invented.

- **Choose a domain whose constraints create the problem.** A ticket sale has a
  minute when everything must work; shops have hundreds of unreliable sites. If
  the company could be swapped for any other, the scenario is decoration.
- **One event, one consequence.** Not a list of everything that could go wrong.
- **Check the vault for reuse** of domain and opening move. Several proposals to
  one event that all open with a time of day and a failing service read as a
  template, especially to the same reviewer.
- **Vary the opening**: an incident, a decision, a disagreement between two
  people, a belief that turned out false, a number that made no sense, a rule
  everyone follows.
- **Keep fiction recognizable as a scenario.** Don't write that an invented
  company runs this in production, and answer "no" when a form asks if it's a
  case study. A reviewer who asks which company it was should get a comfortable
  answer.
- **Fictional numbers set the scene, real numbers carry the argument.** "800
  stores" is scenery. "The agent named the wrong cause in 7 of 16 failures" is a
  finding, and has to be true.
- **Say where the work happened.** After an invented opening, make clear whether
  the experiment ran in a lab, a demo environment or production, and whether it is
  done. Reviewers notice when a story sounds real and the text never says.
- **Don't announce the conclusion without support.** If results don't exist yet,
  close on what will be measured or left with the audience, not on a verdict.
- **Make the story do work in the talk**: the audience votes, the incident is
  replayed, two positions argue it out. Otherwise keep it to two sentences.

## Technical level

- State the level and match it: beginner explains why, advanced shows internals
  and assumes the basics.
- One specific mechanism beats five product names. Each project named must do
  something in the talk.
- Give one detail only someone who did it would know.
- Promise what fits in the slot.
- Vendor neutral: if the speaker works on a product or its open source project,
  lead with the problem and the pattern, and name it only where the talk needs it.

## Titles

Offer 3, in different patterns, such as:

- what we did and how much ("We Replayed 50 Real Incidents Through an Agent");
- a claim someone would dispute;
- the failure, in plain words;
- a question the talk answers.

About 8–12 words. The title must say what the talk is about to someone who hasn't
read the abstract. Avoid the "Phrase: Explanation" colon format unless the user
wants it: it's common among accepted talks but not needed.

## Other fields

- **Benefits to the ecosystem**: who gains what, beyond the room. A dataset, a
  harness, upstream feedback, a pattern. Not the abstract again. Omit vendor
  benefits.
- **Outline or notes to reviewers**: minute-by-minute plan, state of the demo,
  what exists today, link to the repo.
- **Speaker bio**: why this person for *this* talk. Add a recording if there is one.
- **Previously given**: what is new this time.
- **Person**: some CFPs ask for third person; follow the CFP.

## Language

- Plain, direct English, American spelling. Short sentences, concrete verbs.
- No em dashes. No stacked triads, "not X but Y" reveals, rhetorical one-word
  sentences, "in today's landscape", "unlock", "seamless", "game-changer",
  "journey", "deep dive into".
- Vary how proposals end. An imperative pair ("Stop X. Start Y.") works once.
- Reviewers mark down text that reads as machine-written. Read it aloud: if the
  user wouldn't say it, rewrite it. Ask them for a phrase of their own if the
  draft feels generic.
