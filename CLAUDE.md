# Permiya design – instructions for Claude Code

## What this repo is
The design of Permiya (Moroccan driving-theory app, NARSA, Darija, RTL).
The live design is a Claude Design canvas artifact:
https://claude.ai/code/artifact/884bfe13-3249-43ce-9c56-da265a7172c4
`design/` mirrors the artifact's `project/` folder file by file (`design/X.dc.html` = `project/X.dc.html`, `design/canvas.json` = `project/canvas.json`).

## Sync rules
- **Pull (canvas → repo):** read the current artifact files from the URL above, overwrite `design/` with them, then show `git status` and `git diff --stat`.
- **Commit a version:** after a pull, commit with a short message that names the screens that changed (by S-number from the index), tag the next version (`v1.1`, `v1.2`, …) and add a line to `CHANGELOG.md`.
- **Push (repo → canvas):** only when asked. Pull first; if the canvas changed since the last commit, stop and show the difference before publishing. Publish only the changed files, with the same paths under `project/`.
- Never delete screens on the canvas without asking. Screens that are no longer used go to the ideas section (x < 0 on the canvas), not the bin.

## Design rules
- Phone artboards 390×844, `dir="rtl"`, Darija text, font Readex Pro (Google Fonts link in each `<helmet>`).
- Colors: green #03473F, light green #0A5A4F, lime #CAED4F, ink #171716, background #F5F4EE, mint #EAF3EE, red #B8321F / #FBE4DF.
- Flat inline SVG icons, no emoji. Write numbers as "8 من 10", not "8/10" (bidi). Wrap times like 0:24 in `dir="ltr"` with `unicode-bidi:isolate`.
- New versions of a screen go next to the current one, with the version in the title. Every screen keeps its index label (S00…S59) in `canvas.json`.
- Exam: forward only, no answers shown until the end; S07 answer review opens only from the numbers on S06.
- `tools/gen.py` has the shared head, bottom bar (`nav()`), fuel chip (`fuel()`) and back button. Reuse them for new screens.

## Useful commands
- History: `git log --oneline --decorate`
- One screen's history: `git log -p design/HomeV3.dc.html`
- Compare versions: `git diff v1.0 v1.1 -- design/`
## System rule · Lesson structure (Learning v2, replaces the old S51 intro screen)
- Every lesson = 4 stages in this order: شوف (guess) → فهم (rule) → طبّق (do it) → علاش؟ (explain), then 1 question from an older lesson. About 2 minutes.
- No intro screen: "بدا الدرس" on the route map opens stage 1 (S52) directly. Lesson title and "المرحلة X من 4" sit at the top of every stage.
- The step bar is the lesson map: done stages are tappable, future ones greyed.
- First lesson only: a one-time tip on stage 1 explains the 4 stages; dismissed with "فهمت", never shown again.
- Mistakes in lessons never cost fuel; only practice questions use fuel.
- Every understood rule goes to the rule book (S58) and comes back in review after 3 days, then 1 week.
- Every 4 lessons: checkpoint (S59), 10 exam-style questions, 8 to pass.
- Every element on a screen must do something (navigate, filter, toggle, give feedback). No decoration-only elements.
