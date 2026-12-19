# 🧠 BrainBreak – a free brain game built from Lumosity user feedback

### ▶️ [Play the live game](https://osmanalanda.github.io/lumosity-feedback-analysis/)

Two parts, one story: **first we read what users complain about, then we build a game that fixes it.**

1. **Analysis** – `analyze.py` reads ~50k Lumosity Google Play reviews and writes [`report.md`](report.md).
2. **Game** – [`docs/index.html`](docs/index.html) ([live](https://osmanalanda.github.io/lumosity-feedback-analysis/)) is a small playable brain-training site shaped by that report.

> Design notes: [`PLAN.md`](PLAN.md)

## 📊 What the reviews say

49,703 reviews (2014–2026), average **4.28★**. Among 1–2★ reviews:

| Complaint | Share of 1–2★ reviews |
|---|---:|
| Price / paywall | 45.1% |
| Login / account problems | 17.8% |
| Bugs / crashes | 12.5% |
| Too few free games | 8.0% |
| Ads | 2.2% |

Happy users (4–5★) mostly talk about **fun** (60%) and **brain benefit** (33%).
Full tables: [`report.md`](report.md).

## 🎮 The game

Three mini games, all unlocked from the start:

| Game | What you do |
|---|---|
| **Memory** | Watch a growing sequence of squares, repeat it. Score = level reached. |
| **Math** | Solve as many quick sums as you can in 30 s. |
| **Reflex** | Tap the *color* of the word, not what it says (Stroop). Wrong answer = −1. |

### Feedback → design decision

| Complaint | What BrainBreak does |
|---|---|
| Paywall, few free games | Every game is free and open |
| Login / account issues | No account; best scores live in your browser |
| Bugs and crashes | One static page, zero dependencies, no build step |
| Ads | None |
| "I can't swap games I don't like" | Switch games any time |
| Unfair scoring | Simple, visible scoring; best score always shown |

## ▶️ Run it

Game – play it live at https://osmanalanda.github.io/lumosity-feedback-analysis/ or open `docs/index.html` locally in any browser.

Analysis – Python 3.8+, standard library only:

```bash
curl -O https://raw.githubusercontent.com/seyyah/challenge1/main/lumosity-feedbacks.md
python analyze.py lumosity-feedbacks.md report.md
```

## ⚠️ Limits

- Theme detection is keyword matching: a rough signal, not a classifier.
- The game is a minimal prototype, not a clinically validated brain trainer.

## 📁 Structure

```
analyze.py    review analyzer
report.md     generated analysis
docs/         the game (static, GitHub Pages ready)
PLAN.md       design plan
```
