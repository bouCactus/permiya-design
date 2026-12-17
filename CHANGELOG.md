# Changelog

## v1.0 – 2026-12-17
First version under git. It includes everything designed so far:
- Brand (green #03473F, lime #CAED4F, Readex Pro), logo, splash, onboarding (licence types), fuel intro, sign in, notifications.
- Home v3 (streak, fuel, readiness); Home v1/v2 kept in the ideas section.
- Exam: start, question (all NARSA formats, night and video), quit, time up, results passed and failed, answer review, mistakes by topic, history, readiness.
- Practice and extras: practice question, out of fuel, my mistakes, signs, sign detail, streak, account, progress, badges, offline lessons, reminder time, search.
- Learning v1 (S24–S43): NARSA course bites, card types, daily review, streak rescue.
- Learning v2 (S50–S59): road-trip lessons with 4 stages (شوف، فهم، طبّق، علاش؟), rule book and checkpoint.
- User flows: S08 main flow and S08b learning v2 flow.

Earlier changes before this point exist only in the canvas history, not in git.

## v1.1 – 2026-12-17
- Learning v2: every element on S50–S59 is interactive (route stations with action card, stage pills, audio, replay on S53, hint on S54, reminder switch on S57, rule book filters).
- S51 lesson intro retired; its content is now the "Lesson structure" system rule. "بدا الدرس" opens S52 directly; one-time tip on S52 for new users only.
- S08b learning flow updated; edits on S02b FuelIntro and S03 Home.
- Added CLAUDE.md (Claude Code instructions) and save-version.sh.

## v1.2 – 2026-12-17
- Learning v2 system screens: S60 review, S61 rule card, S62–S64 checkpoint (question, passed, not yet), S65 all 6 axes, S66 first day, S67 fact-lesson sort, S68 leave lesson.
- Fixes: S53 wrong-guess state + photo thumbnail, S54 show answer after 2 tries + exit sheet, S55 wrong → review, S56 review marker, S50 streak instead of fuel, S57 streak card, S58 → S60/S61, S59 → S62.
- S08b learning flow updated.

## v1.3 – 2026-12-17
- Learning v2 animations on S50–S68: rising/popping options, shake on wrong answers, pulsing route ring, moving road dashes, cars driving away on S54, stamp and confetti on S57 (all switched off when the phone asks for reduced motion).
- Walkthrough video of Learning v2 (media/, 42 s, 1080p) and its render scripts (tools/video/).
- Ideas section, "small image" problem: ideas B, C and D removed; idea A kept as A v1 and developed into Idea A v2 – A1 turn-the-phone entry, A2 landscape full-screen tap-to-answer (tap grid that snaps to the nearest object, confirm step, result panel), A3 landscape review with arrows and rule card.
