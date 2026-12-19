"""Lumosity feedback analyzer.

Reads lumosity-feedbacks.md (Google Play reviews) and writes report.md with:
rating distribution, yearly trend, per-version averages, complaint themes
among low ratings (1-2 stars), praise themes among high ratings (4-5 stars)
and most-liked complaints.

Usage: python analyze.py [path-to-feedbacks.md] [output.md]
Only the standard library is used.
"""
import re
import sys
from collections import Counter, defaultdict
from statistics import mean

# One review header looks like:
# [5★] Name - 2026-09-23 21:41:57 (v10.20.88, 👍0)
HEADER = re.compile(
    r"^\[(\d)★\] (.+?) - (\d{4})-(\d\d)-(\d\d) [\d:]+ \((.*?), 👍(\d+)\)$"
)
SEPARATOR = "-" * 60

# Simple keyword rules: theme -> words that signal it (lowercase).
THEMES = {
    "Price / paywall": ["subscription", "subscribe", "pay", "paid", "price", "expensive",
                        "premium", "money", "cost", "free", "refund", "charged", "trial"],
    "Bugs / crashes": ["crash", "bug", "glitch", "freez", "froze", "stuck", "not working",
                       "doesn't work", "won't", "error", "loading", "lag", "black screen"],
    "Login / account": ["login", "log in", "sign in", "account", "password", "email", "sync"],
    "Ads": [" ads", "advert", "commercial"],
    "Too few free games": ["only 3", "three games", "limited", "locked", "unlock", "daily games"],
    "Game content / difficulty": ["boring", "repetitive", "same games", "too hard", "too easy",
                                  "difficult", "new games", "variety", "levels"],
    "Scoring / unfair": ["score", "unfair", "rank", "lpi", "percentile", "cheat"],
    "Cognitive benefit": ["brain", "memory", "focus", "attention", "improve", "train", "mind"],
    "Fun / engagement": ["fun", "love", "enjoy", "addict", "great", "good", "amazing", "best"],
}


def parse(path):
    """Return a list of review dicts parsed from the feedback file."""
    reviews, current, body = [], None, []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            m = HEADER.match(line)
            if m:
                current = {"stars": int(m[1]), "year": int(m[3]), "version": m[6],
                           "likes": int(m[7])}
                body = []
            elif line == SEPARATOR and current is not None:
                current["text"] = " ".join(body).strip()
                reviews.append(current)
                current = None
            elif current is not None:
                body.append(line)
    return reviews


def themes_of(text):
    """Return the set of themes whose keywords appear in the text."""
    low = " " + text.lower() + " "
    return {t for t, words in THEMES.items() if any(w in low for w in words)}


def theme_table(reviews, title):
    """Markdown table of theme frequency within the given reviews."""
    counts = Counter(t for r in reviews for t in themes_of(r["text"]))
    rows = [f"### {title} ({len(reviews):,} reviews)", "",
            "| Theme | Reviews | Share |", "|---|---:|---:|"]
    for theme, n in counts.most_common():
        rows.append(f"| {theme} | {n:,} | {n / len(reviews):.1%} |")
    return "\n".join(rows)


def build_report(reviews):
    total = len(reviews)
    out = ["# Lumosity feedback analysis", "",
           f"Source: {total:,} Google Play reviews, "
           f"{min(r['year'] for r in reviews)}–{max(r['year'] for r in reviews)}.",
           f"Average rating: **{mean(r['stars'] for r in reviews):.2f}★**", ""]

    # Rating distribution
    dist = Counter(r["stars"] for r in reviews)
    out += ["## Rating distribution", "", "| Stars | Reviews | Share |", "|---|---:|---:|"]
    for s in range(5, 0, -1):
        out.append(f"| {s}★ | {dist[s]:,} | {dist[s] / total:.1%} |")

    # Yearly trend
    by_year = defaultdict(list)
    for r in reviews:
        by_year[r["year"]].append(r["stars"])
    out += ["", "## Average rating by year", "", "| Year | Reviews | Avg ★ |", "|---|---:|---:|"]
    for y in sorted(by_year):
        out.append(f"| {y} | {len(by_year[y]):,} | {mean(by_year[y]):.2f} |")

    # Versions with enough data to be meaningful
    by_ver = defaultdict(list)
    for r in reviews:
        by_ver[r["version"]].append(r["stars"])
    common = sorted(((v, s) for v, s in by_ver.items() if len(s) >= 200 and v != "v?"),
                    key=lambda x: mean(x[1]))
    out += ["", "## Versions with ≥200 reviews (lowest rated first)", "",
            "| Version | Reviews | Avg ★ |", "|---|---:|---:|"]
    for v, s in common[:10]:
        out.append(f"| {v} | {len(s):,} | {mean(s):.2f} |")

    # Themes
    low = [r for r in reviews if r["stars"] <= 2]
    high = [r for r in reviews if r["stars"] >= 4]
    out += ["", "## Why users are unhappy", "", theme_table(low, "1–2★ reviews")]
    out += ["", "## Why users are happy", "", theme_table(high, "4–5★ reviews")]

    # Most liked complaints = issues many people agree with
    out += ["", "## Most-liked complaints (1–2★)", ""]
    for r in sorted(low, key=lambda r: -r["likes"])[:5]:
        text = r["text"][:300] + ("…" if len(r["text"]) > 300 else "")
        out.append(f"- 👍{r['likes']} · {r['stars']}★ · {r['version']} — {text}")

    out += ["", "## Takeaways", "",
            "- Ratings are strongly positive overall, but low ratings cluster around "
            "the paywall and limited free content (see the 1–2★ table).",
            "- Theme detection is keyword-based: it is a rough signal, not a classifier.",
            ""]
    return "\n".join(out)


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "lumosity-feedbacks.md"
    dst = sys.argv[2] if len(sys.argv) > 2 else "report.md"
    data = parse(src)
    with open(dst, "w", encoding="utf-8") as fh:
        fh.write(build_report(data))
    print(f"Parsed {len(data):,} reviews -> {dst}")
