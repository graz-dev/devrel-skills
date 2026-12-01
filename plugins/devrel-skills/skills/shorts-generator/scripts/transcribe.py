"""Word-level transcript of a talk/webinar, for picking clips and timing subtitles.

    python3 transcribe.py <audio-or-video> <out-dir> [--model-dir DIR] [--lang en]

Writes <out-dir>/words.json ([[start, end, word], ...], seconds in the source
video) and <out-dir>/transcript.txt (one line per ~20 s chunk, "123.4 text"),
which is what you read to find candidate clips.

Engine, in order:
1. sherpa-onnx + NVIDIA Parakeet TDT 0.6B v2 (English, punctuation, word
   timestamps, ~1 min of CPU for 30 min of audio). The model comes from the
   sherpa-onnx GitHub releases, which is reachable in sandboxes where
   huggingface.co is blocked:
     curl -L -o p.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2
     tar xjf p.tar.bz2      # -> sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/
     pip install sherpa-onnx soundfile
2. faster-whisper (pip install faster-whisper; downloads from Hugging Face),
   used when --lang is not en or Parakeet isn't available.

Audio is split at silences (ffmpeg silencedetect) into 12-25 s chunks so no
word is cut in half. The ASR is a draft: product names and short words are
often wrong (see references/asr-fixes.md). Never publish subtitles unchecked.
"""
import argparse
import json
import os
import re
import subprocess
import sys


def to_wav(src, out_dir):
    wav = os.path.join(out_dir, "audio16k.wav")
    if not os.path.exists(wav):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    return wav


def chunks(wav, total):
    log = subprocess.run(["ffmpeg", "-i", wav, "-af", "silencedetect=n=-35dB:d=0.3", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    sil = [(float(s) + float(e)) / 2 for s, e in zip(re.findall(r"silence_start: ([\d.]+)", log),
                                                     re.findall(r"silence_end: ([\d.]+)", log))]
    cuts = [0.0]
    while total - cuts[-1] > 25:
        c = [x for x in sil if cuts[-1] + 12 < x < cuts[-1] + 25]
        cuts.append(c[-1] if c else cuts[-1] + 20)
    cuts.append(total)
    return list(zip(cuts, cuts[1:]))


def parakeet(wav, model_dir):
    import sherpa_onnx
    import soundfile as sf
    d = model_dir.rstrip("/") + "/"
    r = sherpa_onnx.OfflineRecognizer.from_transducer(
        encoder=d + "encoder.int8.onnx", decoder=d + "decoder.int8.onnx", joiner=d + "joiner.int8.onnx",
        tokens=d + "tokens.txt", model_type="nemo_transducer", num_threads=os.cpu_count() or 2)
    a, sr = sf.read(wav, dtype="float32")
    words, lines = [], []
    for s, e in chunks(wav, len(a) / sr):
        st = r.create_stream()
        st.accept_waveform(sr, a[int(s * sr):int(e * sr)])
        r.decode_stream(st)
        res = st.result
        cur = None
        for tok, t in zip(res.tokens, res.timestamps):
            if tok.startswith(" ") or cur is None:
                if cur:
                    words.append(cur)
                cur = [s + t, s + t, tok.strip()]
            else:
                cur[2] += tok
                cur[1] = s + t
        if cur:
            words.append(cur)
        lines.append(f"{s:7.1f} {res.text.strip()}")
        print(lines[-1], flush=True)
    # end time of a word = start of the next one, capped
    for i in range(len(words) - 1):
        words[i][1] = min(max(words[i][1] + 0.25, words[i][0] + 0.1), words[i + 1][0])
    if words:
        words[-1][1] = words[-1][0] + 0.4
    return words, lines


def whisper(wav, lang):
    from faster_whisper import WhisperModel
    m = WhisperModel("small" if lang != "en" else "small.en", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(wav, language=lang, word_timestamps=True, vad_filter=True)
    words, lines = [], []
    for s in segs:
        lines.append(f"{s.start:7.1f} {s.text.strip()}")
        print(lines[-1], flush=True)
        words += [[w.start, w.end, w.word.strip()] for w in s.words]
    return words, lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out_dir")
    ap.add_argument("--model-dir", default="sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8")
    ap.add_argument("--lang", default="en")
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    wav = to_wav(a.src, a.out_dir)
    if a.lang == "en" and os.path.isdir(a.model_dir):
        words, lines = parakeet(wav, a.model_dir)
    else:
        print("[transcribe] Parakeet model not found or non-English: using faster-whisper", file=sys.stderr)
        words, lines = whisper(wav, a.lang)
    json.dump(words, open(os.path.join(a.out_dir, "words.json"), "w"))
    open(os.path.join(a.out_dir, "transcript.txt"), "w").write("\n".join(lines) + "\n")
    print(f"{len(words)} words -> {a.out_dir}/words.json, transcript.txt")


if __name__ == "__main__":
    main()
