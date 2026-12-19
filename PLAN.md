# Plan: Free brain-training mini game

Goal: a small browser game that answers the complaints found in `report.md`.

| Complaint (1-2★ reviews)            | Design decision                          |
|-------------------------------------|------------------------------------------|
| Paywall / few free games (45% / 8%) | All 3 games open and free                |
| Login / account problems (18%)      | No account; best scores in localStorage  |
| Bugs / crashes (12%)                | One static page, no dependencies, no build |
| Ads                                 | None                                     |
| Cannot swap games I dislike         | User picks any game at any time          |
| Unfair scoring                      | Simple visible scoring, best score shown |

Games: Memory sequence, Quick math (30 s), Color reflex (Stroop, 30 s).
Stack: plain HTML/CSS/JS in `docs/index.html` (served by GitHub Pages from `/docs`).
Done when: all 3 games playable, best scores persist, README explains the link
between feedback analysis and design.
