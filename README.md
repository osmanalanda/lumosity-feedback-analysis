# Lumosity feedback analysis

Small Python tool that analyzes ~50k Lumosity Google Play reviews
(`lumosity-feedbacks.md` from [seyyah/challenge1](https://github.com/seyyah/challenge1))
and produces [`report.md`](report.md).

## What it does
- Parses every review (stars, date, app version, likes, text)
- Rating distribution, yearly trend, lowest-rated app versions
- Keyword-based themes: why users are unhappy (1–2★) vs. happy (4–5★)
- Most-liked complaints

## Run
Python 3.8+, standard library only.

```bash
curl -O https://raw.githubusercontent.com/seyyah/challenge1/main/lumosity-feedbacks.md
python analyze.py lumosity-feedbacks.md report.md
```

## Main finding
Average rating is 4.28★. Among 1–2★ reviews, the paywall/pricing is the most
common complaint (~45%), followed by login/account (~18%) and bugs (~12%).
Happy users mention fun and brain-training benefits.

## Limits
Theme detection is keyword matching, so it is a rough signal, not a classifier.
