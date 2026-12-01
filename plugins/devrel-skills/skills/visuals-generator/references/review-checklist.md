# Review checklist

Run all passes on **every** visual before delivering it, without being
asked (passes 4 and 5 when they apply). Fix what you find, re-render, and re-check. Then report the review in the
delivery message (see SKILL.md, step 7).

## Pass 1: Technical correctness

Go element by element. For each box, arrow, label and grouping, write down the
claim it makes and check it against the source paragraph and against how the
technology actually works.

- [ ] **Every arrow's direction is right and implies the right actor.** An arrow
      from A to B reads as "A acts on / sends to B". If A does not do that, change
      the arrow or label it so the actor is explicit.
      *Lesson:* an arrow from Argo Rollouts to the config repo labelled
      "Rollback still needs a revert in Git" read as "Rollouts reverts Git", the
      opposite of the text. The fix was the label "Auto rollback restores
      traffic, not Git / The declared version is reverted separately".
- [ ] **Nothing implies a path that doesn't exist.** E.g. Kargo does not deploy
      to clusters; it commits desired state to Git. A hand-off arrow without a
      label between Kargo and Argo CD hid that, so it got one.
- [ ] **Groupings and brackets cover exactly the scope the text gives them** (what
      is "CI", what is "GitOps", what sits outside both).
- [ ] **Distinguishing labels really distinguish.** In a comparison, a pro that
      also holds for the other option is wrong. *Lesson:* "Every environment in
      one place" applied to repo-per-team too; the monorepo's real difference is
      "All teams and environments in one repo".
- [ ] **Terminology matches the domain** (desired vs live state, sync vs
      reconcile, freight, stage, Application, directory vs branch…).
- [ ] **The visual does not contradict a recommendation in the text** (e.g. show
      environments as directories when the text advises against env branches).
- [ ] **No claims the text doesn't make.** Don't add numbers, tools or features
      the paragraph doesn't support. If you add a clarifying label, it must be
      accurate on its own.
- [ ] **Typos fixed** from wireframes/references.
- [ ] Any number, version or product fact you're not sure of → search before
      drawing it.

## Pass 2: Ease of understanding

Read the image as someone who hasn't read the paragraph and has 5 seconds.

- [ ] **One message.** Can you say in one sentence what the image shows? If
      there are two messages, cut the weaker one (an "Either way" strip under a
      comparison was removed for this reason).
- [ ] **Reading order is obvious** (left→right, top→bottom, numbered).
- [ ] **Colour = meaning**, consistently; no colour used for two concepts.
- [ ] **No element can be misread** (see arrow-actor rule). Ask: "what's the
      wrong conclusion someone could draw from this?", then remove it.
- [ ] **Each arrow, bracket and callout earns its place.** If removing it loses
      nothing, remove it. If removing it creates ambiguity (e.g. the arrow
      between two options that the text ranks), keep it and label it.
- [ ] **Text is minimal**: no sentence the caption or the paragraph already says
      better; no redundant label (e.g. the same word in a header and in a bracket;
      flag it if you keep it).
- [ ] **Readable at article width** (~800 px wide, i.e. 0.4×): body ≥ 27 px,
      nothing < 24 px on the 2000 px canvas. If content doesn't fit, cut words,
      don't shrink text.

## Pass 3: Visual QA (look at the render)

Always open the PNG with the Read tool after rendering, then crop and zoom into
dense areas with `crop()`.

- [ ] No text overflowing its box or touching an edge (`fits()` warnings = 0).
- [ ] No arrow or connector crossing a label or a panel title.
- [ ] Labels don't collide with other labels or panel edges.
- [ ] Logos undistorted and sharp; aspect ratio preserved.
- [ ] Balanced whitespace: no large empty areas, no cramped clusters; things that
      should align do align (card rows, column edges).
- [ ] Canvas cropped to content (no big empty band at the bottom).
- [ ] SVG is valid: if the render shows "This page contains the following errors",
      it's almost always an unescaped `&`.
- [ ] Labels don't overclaim: each label says no more than its source sentence
      ("No need to expose the Kubernetes API" ≠ "Kubernetes API not exposed").

## Pass 4: Brand (Akuity visuals)

- [ ] Imported `akuity_brand`, not plain `visuals`; the render is in DM Sans
      (compare a crop with `examples/akuity-*.png`; DM Sans must be installed:
      `fc-list | grep -i "dm sans"`, else the script prints a warning).
- [ ] Only press-kit colours (`AK_*`) and the derived tints in `brand-akuity.md`.
      No house-style `#FF4B16` / `#4E3DDA` left (grep the SVG).
- [ ] Zone colours match the other figures in the same article (orange = who
      connects / workload, purple = Akuity, pale blue + dark purple = cluster).
- [ ] Icons are Lucide, drawn with `lucide()` in the tile style; none hand-drawn.
- [ ] The Akuity mark is the bundled artwork, untinted, not next to typed
      "Akuity" as a fake full logo, not on a dark or busy background.
- [ ] Panel titles: letter-spacing 4.

## Pass 5: Screenshots (real UI captures)

See `screenshots.md`.

- [ ] The capture proves the claim in the text (the right feature, the right
      data visible). If not, tell the user what's missing before annotating.
- [ ] Whole UI kept (logo, navigation, tabs, page title); no collage of crops.
- [ ] Every email, person's name, personal-looking repo/project/instance name,
      org ID and token internal is blurred; zoom into each and confirm it's
      illegible. Internal URLs removed.
- [ ] IPs that the screenshot is meant to show are replaced with RFC 5737
      addresses of the same length, in the UI font; no real IP left anywhere.
- [ ] Nothing fabricated: values shown in the format the product really uses;
      service accounts not dressed up as people; combined snippets titled "Example".
- [ ] 1–2 highlight boxes on exactly what the caption names; labels don't hide
      the highlighted content.
- [ ] Flag anything that may need sign-off (e.g. a visible model name).
