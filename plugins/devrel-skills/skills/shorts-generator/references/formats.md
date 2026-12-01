# Formats

Ask where the clip will be posted, then pick the format. Recommend, don't
impose; one clip can be rendered in two formats by changing `format` in the spec.

| Platform | Format | Size | Why |
|---|---|---|---|
| LinkedIn feed (default for DevRel) | `4x5` | 1080×1350 | Tallest ratio LinkedIn shows uncropped in the feed: big on mobile, still fine on desktop |
| LinkedIn / X, also embedded in posts and articles | `1x1` | 1080×1080 | Safe everywhere, smaller |
| YouTube Shorts, Instagram Reels, TikTok | `9x16` | 1080×1920 | Full-screen vertical; the native "shorts" format |
| YouTube (normal), website, slides, article embeds | `16x9` | 1920×1080 | Landscape players |

Length: 25–60 s. Under 20 s rarely carries a whole idea; over 60 s loses most
viewers and isn't a Short on YouTube.

## Layouts (`make_short.py` FORMATS)

All formats share the same parts: title, visual (cards or slide), speaker
window with subtitles on its lower part, brand footer.

| Format | Title | Visual | Speaker window | Subtitles | Footer |
|---|---|---|---|---|---|
| 4x5 | 2 lines, 46 px, top | cards in a row, y 236–536 | fitted in 960×650 at y 600, centred | 60 px, baseline y 1200 | logo chip y 1282 |
| 1x1 | 2 lines, 40 px | cards in a row, y 170–420 | fitted in 960×520 at y 460 | 52 px, baseline y 940 | y 1006 |
| 9x16 | 2 lines, 54 px | cards in a row, y 330–660 | fitted in 1000×960 at y 740 | 66 px, baseline y 1620 | y 1790 |
| 16x9 | 2 lines, 46 px, right column | cards stacked, right column | fitted in 880×900, left | 56 px, centred under the speaker | right column |

The speaker window keeps the aspect ratio of the webcam crop and is scaled to
fit its area; a webcam tile is low resolution (≈360×400 px in a 1080p
recording), so don't push it much beyond 2×. If the crop is a lot wider than
tall, shrink the crop to the head and shoulders rather than letterboxing.

Subtitles sit on the lower part of the speaker window, centred, max ~3 words
per line, so they never cover the cards. Text sizes are minimums for a phone
screen: don't go smaller, cut words instead.
