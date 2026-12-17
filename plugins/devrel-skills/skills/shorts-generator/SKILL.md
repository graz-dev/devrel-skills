---
name: shorts-generator
description: Cut short social video clips (LinkedIn, YouTube Shorts, Reels) from a talk or webinar recording, in the Akuity brand, the DevRel house style or the Cloud Native LA "Pods & Platform" brand — speaker window, a branded title, visual cards that light up when the speaker names them, and word-highlighted subtitles. Use when the user asks to extract shorts, clips, highlights or social videos from a talk, webinar, livestream or recording, or to restyle or fix one. Always reviews subtitles, speech and technical accuracy before delivering.
---

# Shorts generator

Turn a long recording into a few short clips that work on their own in a social
feed: the best 25–60 seconds, the speaker, one branded visual that says what the
speaker says, and subtitles you can read with the sound off.

It shares the brand, palette, logos and review discipline of the
`visuals-generator` skill (`scripts/visuals.py`, `scripts/akuity_brand.py` and `scripts/cnla_brand.py` are
copies of that skill's libraries, `assets/` holds the same logos and Lucide
icons). If you change one, change both.

Files:

- `references/formats.md`: which aspect ratio for which platform, and the layout of each. **Read it before asking the format.**
- `references/brand-video.md`: how the Akuity brand, the house style and the Cloud Native LA brand apply to video (background, cards, subtitles, logo). **Read it every time.**
- `references/clip-selection.md`: how to find clips and review the speech. **Read it before proposing clips.**
- `references/asr-fixes.md`: known speech-recognition mistakes to fix in subtitles.
- `references/review-checklist.md`: the mandatory review. **Run it before delivering.**
- `scripts/transcribe.py`: word-level transcript (`words.json`, `transcript.txt`).
- `scripts/tools.py`: `words` (exact cut points), `frames` (stills), `boxes` (webcam/slide tile positions).
- `scripts/make_short.py`: from a JSON spec, builds the branded frames, mask, subtitles and the ffmpeg `render.sh`.
- `scripts/fonts.py`: static bold DM Sans / Inter / Inter Tight for libass (used by `make_short.py`).
- `scripts/cnla_brand.py`: the Cloud Native LA brand (copy of visuals-generator's; seal, sunset bands, bundled fonts in `assets/fonts/`).
- `examples/courier-vs-logistics.json` + `examples/courier-vs-logistics.png`: a finished 4:5 LinkedIn clip. Start from it. `examples/cnla-gitops-in-2027.json`: the same in the Cloud Native LA brand.

## Inputs

- **The recording as a file** (MP4/MOV). A YouTube/Vimeo link is not enough:
  downloads from those sites are usually blocked from the sandbox and ripping
  them breaks their terms. Ask for the master file (the event organizer has it;
  asking them is also how the user gets the OK to republish clips), a local
  recording, or, last resort, a screen recording of the player.
- Optional: which moments they have in mind, the platform, the brand.

Large files (≈1 GB for a 30-min webinar) stay on the user's computer: run
ffmpeg there (device shell) and bring into the sandbox only small things (the
16 kHz audio for the transcript, a few PNG frames). Build overlays in the
sandbox, send them back, render where the video is.

## Workflow

### 1. Probe and transcribe

`ffprobe` the file (duration, resolution, fps). Extract mono 16 kHz audio and
run `scripts/transcribe.py` (Parakeet via sherpa-onnx; model from the
sherpa-onnx GitHub release, which works where Hugging Face is blocked). Pull a
handful of frames across the video (`tools.py frames`) to learn the layout
(slides + webcam tile, webcam only during Q&A, screen share…).

### 2. Propose clips

Read `transcript.txt` and pick 3–6 candidates following
`references/clip-selection.md`. Present them as a short table: start–end,
duration, the hook (first sentence), why it works on its own. Q&A answers and
metaphors usually beat slide narration. Let the user choose before you spend
time on visuals; if they're away, build the strongest one.

### 3. Ask the format and brand (once)

Ask where it will be posted (see `references/formats.md`): LinkedIn → 4:5 is
the default recommendation, Shorts/Reels/TikTok → 9:16. **Don't assume
vertical.** Brand: Akuity for anything Akuity publishes or presents (webinars,
Akuity talks), `cnla` for the Pods & Platform episodes with Cloud Native LA,
house style otherwise; ask if unclear.

### 4. Set exact cut points and crops

- `tools.py words words.json <a> <b>`: start on the first word of the hook,
  end right after the punchline. Drop bridging sentences that only make sense
  inside the full talk ("as I said during the presentation") with a second
  `keep` range.
- Pull frames at the start, middle and end of the clip; measure the speaker's
  webcam tile (`tools.py boxes`, then check visually) and the slide if you'll
  show it. Inset crops 2–4 px so tile borders don't show. If the layout changes
  inside the clip, split it or pick a crop valid for the whole clip.

### 5. Write the visual

One message per clip, the speaker's own (`references/brand-video.md`):

- **Title**: the question or claim the clip answers, ≤ 2 lines, product names
  as `*accent*`.
- **Cards** (1–3): the concepts the speaker contrasts or lists, each with a
  header (who/what), a 2–4 word title and ≤ 2 short lines, condensed from the
  speaker's words. Each card's `at` = the source time of the word where the
  speaker introduces it; it's dimmed until then.
- Or **slide**: when the slide on screen already is the visual, show it instead
  of cards.
- No name tag on the speaker window, no extra logos besides the brand footer.

### 6. Fix the subtitles

Apply `references/asr-fixes.md` (`fixes` for whole words, `word_fixes` for one
occurrence by its timestamp). Read the full `subs.txt` that `make_short.py`
writes and fix every word that's wrong. When a word is ambiguous and changes
the meaning ("hold them" vs "call them", "a synchronous" vs "asynchronous"),
ask the user rather than guess. Subtitles follow what was said: correct
recognition errors, not the speaker's grammar (offer that separately).

### 7. Build and render

```bash
python3 scripts/make_short.py spec.json build/     # states, mask, subs.ass, fonts/, render.sh, preview.png
```

Open `build/preview.png` (layout with a grey speaker placeholder) and fix the
spec until it's clean. Then copy `build/` next to the video (or set `VIDEO=`)
and run `bash build/render.sh`. It renders 1080p H.264/AAC at ~2× realtime.

### 8. Look at it

Extract frames at a few times (before the first card lights up, after each
card, near the end, and right after any cut) and open them. Check the card
timing, subtitles readable and inside the frame, face not cropped, no tile
borders.

### 9. Review (mandatory, unprompted)

Run `references/review-checklist.md`: technical accuracy of what's said and
shown, speech, subtitles, brand, visual QA. Fix what's yours to fix (visual,
subtitles, cuts); report what's the speaker's (slips, imprecise claims) so the
user decides.

### 10. Deliver

Save the MP4 next to the source (e.g. `shorts/<kebab-name>-<format>.mp4`) and
tell the user, in their language: what the clip shows (1–2 lines), the
review (subtitle words changed, quoting old → new; speech slips and technical
imprecisions with timestamps; cuts you'd suggest), and what you can change.
Keep intermediate files in a `_work/` subfolder.

## Rules learned from real feedback

- Don't default to 9:16 because it's "a short": ask the platform. For LinkedIn, 4:5.
- No name label on the speaker box ("non serve").
- Use the brand palette from the press kit, not colours sampled from the
  webinar frames; brand fonts in overlays and subtitles too.
- The Akuity mark never sits on the dark background: white chip, or leave it out.
- A visual on top beats a bare webcam: cards that light up when the speaker
  names each concept were liked.
- ASR swaps short words; "when you hold them" was really "when you call them".
  Read every subtitle line, and flag the ones you're unsure of.
- When asked "are there errors in what I say?", give both lists: language
  slips (quote and correction) and technical imprecisions (what a commenter
  could object to), and say plainly when there are none.
