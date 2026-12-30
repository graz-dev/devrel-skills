# Scout

Two questions, both limited to the user's topic: **what does this event want?**
and **what is the community arguing about right now?** The best angle is where
they meet and nobody has answered yet.

## Scope the topic

Write down the topic, 3–6 synonyms and the projects that belong to it (GitOps →
Argo CD, Flux, Kargo, promotion, drift, rendered manifests). Search with these.
A neighbouring subject counts only when the topic stays the protagonist: "agents
under GitOps" is a GitOps talk, "agent memory" is not.

## Half 1: the event

From the CFP page:

- dates, deadline, formats and lengths, tracks, audience, levels;
- every form field with its limit, and submission limits per speaker;
- scoring criteria or reviewer guidelines, if published;
- what they ask for and what they say they reject;
- rules on AI-written text, product pitches and talks given before.

From the last two editions, sessions **on the topic**: title, abstract, level,
speaker type (end user, maintainer, vendor), format. Note what was covered, how,
and what is missing. If there are no published abstracts, titles still show
themes; say that's all you had.

Linux Foundation events (KubeCon and its co-located events) publish sessions and
abstracts inside their schedule pages:

```bash
python3 scripts/lf_schedule.py <schedule url | saved .html> --match "argo,gitops,flux,promot"
```

If the shell can't reach the site, open the page in a browser tool and read the
`<script type="application/json">` element that contains `"sessions"`. Other
events: their agenda page, the public Sessionize schedule, or the recordings
playlist. If a site shows a human check or refuses access, don't work around it:
use another publisher of the same programme or tell the user what's missing.

## Half 2: the wider community

This half matters as much as the first. A CFP describes what organizers wanted
months ago; the community shows what will feel current when the talk is given.
Look beyond this event, mostly at the last 6–12 months:

- releases, roadmaps and design proposals of the topic's projects;
- long or heated issues, discussions and proposals;
- other conferences' recent programmes on the topic;
- surveys and reports (check who ran them and on how many people);
- engineering blogs and postmortems from people operating it;
- community forums, for questions that keep coming back without a good answer.

Sort what you find:

| Signal | Meaning |
|---|---|
| Rising | several independent sources, recent, more than a few months ago |
| Contested | credible people disagree; often the best talks |
| Unanswered | the question recurs, answers are partial |
| Saturated | many accepted talks say the same thing; needs a new result to get in |
| Fading | settled, or nobody asks any more |

Call something a trend only with at least three independent sources; one vendor's
posts are one source. Give dates and links. Consider timing too: what will have
shipped or changed by the event date?

## Output

1. **The event in five lines**: audience, what they reward, limits, deadline.
2. **On this topic there**: what was accepted, and the gap.
3. **On this topic elsewhere**: signals from the table, with sources and dates.
4. **Three angles**, in the format given in SKILL.md, made genuinely different
   (a measured comparison, a failure story, a contested claim), not three titles
   for one talk.

Summarize other people's abstracts in your own words; don't copy phrasing into
the angles or the draft.
