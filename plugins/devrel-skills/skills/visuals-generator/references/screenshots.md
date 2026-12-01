# Product screenshots

Some visuals must be real UI screenshots (audit log, logs tab, an AI report),
because they prove that a feature exists. You can't generate those: ask the user
for them, tell them exactly what to capture, then anonymize and annotate what
they send. Diagrams explain; screenshots prove. Don't redraw a UI as a diagram.

## Ask for the right capture

For each screenshot, tell the user:

- **where to find it** (navigation path). If you can't verify the path in public
  docs, say it's a guess to confirm;
- **what must be visible** for the screenshot to back up the claim in the text,
  e.g. "client IP next to the actor", "a refused request", "the risk level and
  at least one reason";
- **how to generate the data** when the demo org doesn't have it yet (make a
  request, attempt a failed login, filter by a search term).

Then check what arrives against the text. Say plainly when a capture doesn't
prove the claim yet and what's missing, instead of annotating it anyway.
*Lessons:*
- A logs screenshot full of "invalidated cache" lines didn't show "who did
  what"; the user had to generate real requests first.
- The open conversation was the On-Call Agent, not the Promotion Advisor that
  the paragraph was about.
- A better entry point beat a technically correct one: the Promotion Advisor
  report inside the "Promote" dialog, above the Promote button, shows "before it
  ships" directly; the same report in the chat history did not.

## Keep the UI recognisable

- Use the **whole screenshot** (logo, sidebar, tabs, page title, filters). That
  context is what makes it read as the product.
- **Don't cut a screenshot into fragments and collage them** on a styled
  background. That was rejected: it looked like mock-ups, it detached a details
  pop-up from the row it belongs to, and it mixed two sections' messages in
  one image.
- One screenshot = one message = one section of the article. If a capture also
  proves a point in another section, reference it from there; don't merge.

## Anonymize

Before annotating, find and handle every personal or internal value. Zoom into
each one to check that nothing is legible afterwards.

| Value | Treatment |
|---|---|
| People's emails and names, personal-looking repo or project names (`nk-87/smol`, `team-namho`), instance names with a person's name, org IDs | **Blur** (Gaussian, 2 passes, radius ≈ 5–6) on the exact text box |
| Token internals (`jti`, `at_hash`, `aud`, client IDs) | Blur, or drop them from an expanded snippet |
| Internal URLs (staging hosts, internal Dex issuers) | Remove; never publish them |
| IP addresses that the screenshot is meant to show | **Replace**, don't blur, with a documentation address (RFC 5737: `203.0.113.x`, `198.51.100.x`) of the same length, redrawn in the UI font (monospace columns stay aligned) |
| Example identities in a snippet | Fake but realistic (`alex.morgan@example.com`, `Alex Morgan`), used consistently across all figures of the article |

Leave system accounts (`akuity-mcp (Akuity MCP)`, `admin (Kargo User)`) and demo
project names readable. Flag for the user anything that may need sign-off but
isn't personal, e.g. a model name ("Powered by …").

## Never fabricate a format

- Show values in the shape the product really logs them. If you only have a
  system account (`"iss":"argocd","sub":"system-kubevision"`), don't rename it to a
  person: that presents a service account as a human login. Ask the user for a
  real line from a logged-in user, or show the service account honestly.
- *Lesson:* the human SSO actor lives in `grpc.request.claims` (`email`,
  `name`, Dex `iss`), not in `sub` of a local token. The real line came from the
  reviewer; the expanded snippet now shows only `email` and `name` plus `...`.
- When an expanded snippet combines real fields from two log lines, title it
  "Example …" and say so to the user.

## Annotate

- Highlight with rounded rectangles in the brand accent (orange for the house
  and Akuity brands), stroke 3–6 px depending on resolution, a few px of padding.
  Box only what the caption talks about (usually 1–2 boxes).
- Short pill labels ("Refused request") only when the box alone is ambiguous.
  Place them where they cover the least important content.
- To expand a truncated log line, add a white card with a monospace,
  pretty-printed JSON snippet, the key fields in bold orange on a pale tint, and
  a short dashed orthogonal connector from the highlighted row.
- Deliver the annotated PNG at the original resolution (no SVG needed), plus a
  caption and alt text.
