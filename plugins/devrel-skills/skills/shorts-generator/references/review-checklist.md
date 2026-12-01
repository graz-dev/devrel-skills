# Review checklist

Run every pass before delivering, without being asked, and again after every
revision. Report what you checked and changed (quote old → new for words).

## Pass 1: Technical accuracy

- [ ] What the speaker says is correct; imprecisions listed with timestamp and
      why (see `clip-selection.md`). Correct claims stated as correct.
- [ ] Every card says no more than the speaker: no added claims, numbers,
      features. Product roles right (Argo CD syncs/deploys, Kargo promotes
      Freight through Stages by committing desired state to Git).
- [ ] Zone colours mean the same as in the article diagrams (orange = the
      user's side / other tools, purple = Akuity products).
- [ ] The clip doesn't misrepresent through cuts: a removed range must not
      change the meaning of what's left.

## Pass 2: Speech and subtitles

- [ ] Read all of `subs.txt`. Every recognition error fixed; product names
      spelled officially; sentence starts capitalised.
- [ ] Ambiguous words that change the meaning checked against the audio or
      asked (`asr-fixes.md`).
- [ ] Language slips listed for the user (not silently rewritten).
- [ ] Bridging sentences that don't work out of context flagged with the
      seconds a cut would save.

## Pass 3: Clip

- [ ] Starts on the hook (first word), no "so, um" lead-in; ends right after
      the punchline; 25–60 s.
- [ ] Makes sense without the talk; the title supplies any missing question.
- [ ] Audio fades in/out (0.15 s / 0.3 s), no clipped word at either end or at
      a cut.

## Pass 4: Brand (`brand-video.md`)

- [ ] Only press-kit / house palette colours; DM Sans (Akuity) or Inter
      (house) in overlays **and** subtitles.
- [ ] Akuity mark: bundled artwork, on its white chip, not on the dark
      background, not next to typed "Akuity". No logos cropped from the video.
- [ ] No name tag on the speaker window.

## Pass 5: Visual QA (open the frames)

- [ ] `preview.png` clean: no text overflowing a card (`fits()` warnings = 0),
      title clear of the glow and of the canvas edges.
- [ ] Frames before/after each card's `at`: the card lights up on the right word.
- [ ] Face fully in the window at the start, middle and end; no tile border or
      platform UI visible in the crop.
- [ ] Subtitles readable, inside the speaker window, never over the face's
      eyes/mouth for long, max 3 words per line.
- [ ] Frame right after each cut: no flash, subtitles continue correctly.
- [ ] Output: requested size, H.264 + AAC, duration as expected (`ffprobe`).
