#!/usr/bin/env python3
"""Measurable writing-style metrics for Markdown articles. Standard library only.

Usage:
  text_stats.py analyze FILE [FILE ...] [--out metrics.json]
      Per-file metrics plus an aggregate (mean/median/min/max) across files.
  text_stats.py compare DRAFT --profile metrics.json [--json]
      Compare a draft with a profile's aggregate and flag values outside the
      observed range.

Input is Markdown (or plain text). A leading block delimited by lines of
`---` (front matter / source header) is ignored. Code blocks are measured
separately and excluded from prose metrics.
"""
import argparse
import json
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

STOPWORDS = set("""
a about above after again against all also am an and any are as at be because been before being below
between both but by can could did do does doing down during each few for from further had has have having
he her here hers herself him himself his how i if in into is it its itself just let me more most my myself
no nor not now of off on once only or other our ours ourselves out over own same she should so some such
than that the their theirs them themselves then there these they this those through to too under until up
very was we were what when where which while who whom why will with would you your yours yourself
yourselves s t don doesn isn aren wasn weren won can't don't it's that's you're we're they're i'm let's
what's there's here's via one two new use using used get gets also may might much many like
""".split())

WORD_RE = re.compile(r"[A-Za-z][A-Za-z0-9'’\-]*")
SENT_SPLIT_RE = re.compile(r"(?<=[.!?])[\"'”’)\]]*\s+(?=[\"'“‘(\[]?[A-Z0-9])")
ABBREV_RE = re.compile(r"\b(e\.g|i\.e|etc|vs|Mr|Mrs|Dr|approx|cf)\.", re.I)
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✅]")
CONTRACTION_RE = re.compile(r"\b\w+(?:'|’)(?:s|t|re|ve|ll|d|m)\b", re.I)
HEDGES = {"might", "may", "could", "perhaps", "possibly", "arguably", "likely", "probably", "somewhat", "generally"}
PRON = {
    "first_singular": {"i", "me", "my", "mine", "myself"},
    "first_plural": {"we", "us", "our", "ours", "ourselves"},
    "second": {"you", "your", "yours", "yourself", "yourselves"},
}


def strip_front_matter(text):
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[i + 1:])
    return text


def parse_blocks(text):
    """Split Markdown into typed blocks: heading, code, list, table, quote, image, para."""
    blocks, buf, code, lang = [], [], None, ""
    lines = text.splitlines()

    def flush():
        if buf:
            blocks.append(("para", " ".join(s.strip() for s in buf)))
            buf.clear()

    for line in lines:
        s = line.strip()
        if code is not None:
            if s.startswith("```") or s.startswith("~~~"):
                blocks.append(("code", (lang, code)))
                code = None
            else:
                code.append(line)
            continue
        if s.startswith("```") or s.startswith("~~~"):
            flush()
            code, lang = [], s.strip("`~ ").split(" ")[0].lower() or "none"
            continue
        if not s:
            flush()
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            flush()
            blocks.append(("heading", (len(m.group(1)), m.group(2).strip("# ").strip())))
            continue
        if re.match(r"^([-*+]|\d+[.)])\s+", s):
            flush()
            blocks.append(("list", re.sub(r"^([-*+]|\d+[.)])\s+", "", s)))
            continue
        if s.startswith("|"):
            flush()
            if not blocks or blocks[-1][0] != "table":
                blocks.append(("table", 1))
            continue
        if s.startswith(">"):
            flush()
            blocks.append(("quote", s.lstrip("> ")))
            continue
        if re.match(r"^!\[[^\]]*\]\([^)]*\)$", s):
            flush()
            blocks.append(("image", s))
            continue
        buf.append(line)
    flush()
    if code is not None:
        blocks.append(("code", (lang, code)))
    return blocks


def plain(md):
    md = re.sub(r"!\[([^\]]*)\]\([^)]*\)", "", md)
    md = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md)
    md = re.sub(r"`([^`]*)`", r"\1", md)
    md = re.sub(r"[*_]{1,3}([^*_]+)[*_]{1,3}", r"\1", md)
    return md


def sentences(paragraph):
    t = ABBREV_RE.sub(lambda m: m.group(0).replace(".", "§"), plain(paragraph))
    out = [s.replace("§", ".").strip() for s in SENT_SPLIT_RE.split(t)]
    return [s for s in out if WORD_RE.search(s)]


def words(text):
    return WORD_RE.findall(plain(text))


def syllables(word):
    w = word.lower().strip("'’-")
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))


def pct(values, p):
    if not values:
        return 0.0
    v = sorted(values)
    k = (len(v) - 1) * p
    lo, hi = int(k), min(int(k) + 1, len(v) - 1)
    return v[lo] + (v[hi] - v[lo]) * (k - lo)


def per_k(n, total):
    return round(1000.0 * n / total, 2) if total else 0.0


def title_case(h):
    ws = [w for w in WORD_RE.findall(h) if len(w) > 3]
    return bool(ws) and sum(w[0].isupper() for w in ws) / len(ws) >= 0.8


def analyze_text(raw):
    text = strip_front_matter(raw)
    blocks = parse_blocks(text)
    paras = [b[1] for b in blocks if b[0] == "para"]
    items = [b[1] for b in blocks if b[0] == "list"]
    heads = [b[1] for b in blocks if b[0] == "heading"]
    codes = [b[1] for b in blocks if b[0] == "code"]
    quotes = [b[1] for b in blocks if b[0] == "quote"]
    prose_md = "\n".join(paras + items + quotes)

    w_all = words(prose_md)
    n_words = len(w_all)
    lw = [w.lower().replace("’", "'") for w in w_all]

    sents = [s for p in paras for s in sentences(p)]
    s_len = [len(words(s)) for s in sents]
    p_sents = [len(sentences(p)) for p in paras]
    p_words = [len(words(p)) for p in paras]

    content_blocks = len(paras) + len(items)
    code_lines = sum(len(c[1]) for c in codes)
    syl = sum(syllables(w) for w in w_all)
    n_s = max(1, len(sents))
    fre = 206.835 - 1.015 * (n_words / n_s) - 84.6 * (syl / max(1, n_words)) if n_words else 0.0

    content_words = [w for w in lw if w not in STOPWORDS and len(w) > 2 and not w.isdigit()]
    bigrams = Counter()
    for p in paras + items:
        toks = [w.lower() for w in words(p)]
        for a, b in zip(toks, toks[1:]):
            if a not in STOPWORDS and b not in STOPWORDS and len(a) > 2 and len(b) > 2:
                bigrams[f"{a} {b}"] += 1

    first_p = paras[0] if paras else ""
    last_p = paras[-1] if paras else ""
    head_texts = [h[1] for h in heads]

    return {
        "words": n_words,
        "paragraphs": len(paras),
        "sentences": len(sents),
        "sentence_len": {
            "mean": round(statistics.mean(s_len), 2) if s_len else 0,
            "median": round(statistics.median(s_len), 2) if s_len else 0,
            "stdev": round(statistics.pstdev(s_len), 2) if s_len else 0,
            "p10": round(pct(s_len, 0.1), 2),
            "p90": round(pct(s_len, 0.9), 2),
        },
        "paragraph_len": {
            "sentences_mean": round(statistics.mean(p_sents), 2) if p_sents else 0,
            "words_mean": round(statistics.mean(p_words), 2) if p_words else 0,
            "words_p90": round(pct(p_words, 0.9), 2),
        },
        "one_sentence_paragraph_ratio": round(sum(1 for n in p_sents if n == 1) / len(p_sents), 3) if p_sents else 0,
        "headings": {
            "count": len(heads),
            "per_1k": per_k(len(heads), n_words),
            "by_level": {f"h{lvl}": sum(1 for h in heads if h[0] == lvl) for lvl in sorted({h[0] for h in heads})},
            "question_ratio": round(sum(t.endswith("?") for t in head_texts) / len(heads), 3) if heads else 0,
            "title_case_ratio": round(sum(title_case(t) for t in head_texts) / len(heads), 3) if heads else 0,
            "avg_words": round(statistics.mean(len(words(t)) for t in head_texts), 2) if heads else 0,
            "texts": head_texts,
        },
        "list_items": len(items),
        "list_item_ratio": round(len(items) / content_blocks, 3) if content_blocks else 0,
        "code": {
            "blocks": len(codes),
            "lines": code_lines,
            "blocks_per_1k": per_k(len(codes), n_words),
            "languages": dict(Counter(c[0] for c in codes)),
        },
        "inline_code_per_1k": per_k(len(re.findall(r"`[^`\n]+`", prose_md)), n_words),
        "links_per_1k": per_k(len(re.findall(r"(?<!!)\[[^\]]+\]\([^)]+\)", text)), n_words),
        "images": len(re.findall(r"!\[[^\]]*\]\([^)]*\)", text)),
        "tables": sum(1 for b in blocks if b[0] == "table"),
        "blockquotes": len(quotes),
        "pronouns_per_1k": {k: per_k(sum(1 for w in lw if w in v), n_words) for k, v in PRON.items()},
        "hedges_per_1k": per_k(sum(1 for w in lw if w in HEDGES), n_words),
        "contractions_per_1k": per_k(len(CONTRACTION_RE.findall(prose_md)), n_words),
        "questions_ratio": round(sum(s.rstrip("\"'”’)").endswith("?") for s in sents) / n_s, 3),
        "exclamations_ratio": round(sum(s.rstrip("\"'”’)").endswith("!") for s in sents) / n_s, 3),
        "punct_per_1k": {
            "em_dash": per_k(len(re.findall(r"—|\s--\s|\s–\s", prose_md)), n_words),
            "colon": per_k(len(re.findall(r":(?!//)", plain(prose_md))), n_words),
            "semicolon": per_k(prose_md.count(";"), n_words),
            "parentheses": per_k(len(re.findall(r"\((?![^)]*\]\()", plain(prose_md))), n_words),
        },
        "bold_per_1k": per_k(len(re.findall(r"\*\*[^*]+\*\*|__[^_]+__", prose_md)), n_words),
        "italic_per_1k": per_k(len(re.findall(r"(?<![*\w])\*[^*\n]+\*(?!\*)|(?<![_\w])_[^_\n]+_(?!_)", prose_md)), n_words),
        "emoji": len(EMOJI_RE.findall(text)),
        "flesch_reading_ease": round(fre, 1),
        "avg_word_len": round(statistics.mean(len(w) for w in w_all), 2) if w_all else 0,
        "opening": {"words": len(words(first_p)), "sentences": len(sentences(first_p))},
        "closing": {"words": len(words(last_p)), "sentences": len(sentences(last_p))},
        "top_terms": Counter(content_words).most_common(25),
        "top_bigrams": [b for b in bigrams.most_common(15) if b[1] > 1],
    }


def flatten(d, prefix=""):
    out = {}
    for k, v in d.items():
        key = f"{prefix}{k}"
        if isinstance(v, dict) and k not in ("languages", "by_level"):
            out.update(flatten(v, key + "."))
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            out[key] = v
    return out


def aggregate(per_file):
    flat = [flatten(m) for m in per_file.values()]
    keys = sorted(set().union(*flat)) if flat else []
    agg = {}
    for k in keys:
        vals = [f.get(k, 0) for f in flat]
        agg[k] = {
            "mean": round(statistics.mean(vals), 3),
            "median": round(statistics.median(vals), 3),
            "min": min(vals),
            "max": max(vals),
        }
    terms, bigr, langs = Counter(), Counter(), Counter()
    for m in per_file.values():
        terms.update(dict(m["top_terms"]))
        bigr.update(dict(m["top_bigrams"]))
        langs.update(m["code"]["languages"])
    return {
        "files": len(per_file),
        "numeric": agg,
        "top_terms": terms.most_common(40),
        "top_bigrams": bigr.most_common(25),
        "code_languages": dict(langs),
    }


# Metrics worth flagging in `compare` (absolute counts like words/headings.count
# depend on length and content type, so per-1k or ratio versions are used).
COMPARE_KEYS = [
    "words",
    "sentence_len.mean", "sentence_len.p90", "sentence_len.stdev",
    "paragraph_len.sentences_mean", "paragraph_len.words_mean",
    "one_sentence_paragraph_ratio",
    "headings.per_1k", "headings.question_ratio", "headings.title_case_ratio",
    "list_item_ratio", "code.blocks_per_1k", "inline_code_per_1k", "links_per_1k",
    "pronouns_per_1k.first_singular", "pronouns_per_1k.first_plural", "pronouns_per_1k.second",
    "hedges_per_1k", "contractions_per_1k", "questions_ratio", "exclamations_ratio",
    "punct_per_1k.em_dash", "punct_per_1k.colon", "punct_per_1k.semicolon", "punct_per_1k.parentheses",
    "bold_per_1k", "emoji", "flesch_reading_ease", "opening.words",
]


def compare(draft_metrics, profile):
    flat = flatten(draft_metrics)
    agg = profile["aggregate"]["numeric"]
    rows = []
    for k in COMPARE_KEYS:
        if k not in agg or k not in flat:
            continue
        a, v = agg[k], flat[k]
        span = a["max"] - a["min"]
        tol = max(span * 0.15, abs(a["median"]) * 0.1, 0.05)
        status = "ok"
        if v < a["min"] - tol:
            status = "LOW"
        elif v > a["max"] + tol:
            status = "HIGH"
        rows.append({"metric": k, "draft": v, "median": a["median"], "min": a["min"], "max": a["max"], "status": status})
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("analyze")
    a.add_argument("files", nargs="+")
    a.add_argument("--out")
    c = sub.add_parser("compare")
    c.add_argument("draft")
    c.add_argument("--profile", required=True)
    c.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.cmd == "analyze":
        per_file = {}
        for f in args.files:
            p = Path(f)
            per_file[p.name] = analyze_text(p.read_text(encoding="utf-8", errors="replace"))
        result = {"per_file": per_file, "aggregate": aggregate(per_file)}
        out = json.dumps(result, indent=2, ensure_ascii=False)
        if args.out:
            Path(args.out).write_text(out + "\n", encoding="utf-8")
            agg = result["aggregate"]["numeric"]
            print(f"{len(per_file)} files -> {args.out}")
            for k in ("words", "sentence_len.mean", "paragraph_len.sentences_mean", "headings.per_1k",
                      "list_item_ratio", "code.blocks_per_1k", "pronouns_per_1k.second", "flesch_reading_ease"):
                if k in agg:
                    m = agg[k]
                    print(f"  {k:32} median {m['median']:>8}  range {m['min']}–{m['max']}")
        else:
            print(out)
    else:
        profile = json.loads(Path(args.profile).read_text(encoding="utf-8"))
        draft = analyze_text(Path(args.draft).read_text(encoding="utf-8", errors="replace"))
        rows = compare(draft, profile)
        if args.json:
            print(json.dumps(rows, indent=2))
        else:
            print(f"{'metric':34} {'draft':>9} {'median':>9} {'range':>17}  status")
            for r in rows:
                rng = f"{r['min']}–{r['max']}"
                print(f"{r['metric']:34} {r['draft']:>9} {r['median']:>9} {rng:>17}  {r['status']}")
            flagged = [r for r in rows if r["status"] != "ok"]
            print(f"\n{len(flagged)} metric(s) outside the profile's range.")
        sys.exit(0)


if __name__ == "__main__":
    main()
