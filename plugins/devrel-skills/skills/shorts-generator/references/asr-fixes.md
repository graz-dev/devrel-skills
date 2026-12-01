# Speech-recognition fixes

Parakeet/Whisper transcripts are drafts. These are the mistakes seen so far in
Akuity / cloud-native talks. Put whole-word ones in `fixes`, one-off ones in
`word_fixes` (by timestamp). Add new ones here when you find them.

## Product and project names

| Heard as | Is |
|---|---|
| cargo, Cargo | Kargo |
| RBCD, Argo city, Argo Cd | Argo CD |
| Acuity, Equity | Akuity |
| L chart, home chart | Helm chart |
| get ops, git ops | GitOps |
| cube, cube CTL, kube cuddle | kube / kubectl |
| one point zero point zero | 1.0.0 (merge into one token) |

## Words that change the meaning (check by listening or ask the user)

| Heard as | Was | Seen in |
|---|---|---|
| when you hold them | when you call them | courier metaphor, DZone Kargo webinar |
| a synchronous process | an asynchronous process | promotion is asynchronous |
| expection | inspection | |
| two prod | to prod | "from dev to stage to prod" |
| the breaks | it breaks | |
| Don't (after a singular subject) | doesn't | check against the audio |

## Formatting

- Capitalise the first word after a full stop (chunking loses it).
- Keep the speaker's grammar; only fix what the recogniser got wrong.
- Numbers and versions as digits (1.0.0, v1.35), product names with their
  official casing (GitHub Actions, CloudNativePG, OpenTelemetry).
