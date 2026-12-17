# Permiya – design repository

Design files for **Permiya**, the Moroccan driving-theory (NARSA) app in Darija.
This repo is a version-controlled copy of the Claude Design canvas
"Driving theory app – design workspace".

## Folders
- `design/` – the canvas exactly as it is in Claude: one `*.dc.html` file per screen, plus `canvas.json` (positions, titles, notes, screen index).
- `tools/` – the Python scripts used to generate screens and user flows (`gen.py` holds the shared header, bottom bar and fuel component).

## Versions
Every saved version is a git commit with a tag (`v1.0`, `v1.1`, …). See `CHANGELOG.md`.

- See history: `git log --oneline`
- See what changed in a screen: `git log -p design/HomeV3.dc.html`
- Compare two versions: `git diff v1.0 v1.1 -- design/`
- Go back to a version (read only): `git checkout v1.0`

## How to save a new version
Ask Claude in the chat: "commit a new version" (optionally with a message).
Claude pulls the current canvas, commits the changes, tags it and sends the updated repo.

## Screen index (short)
S00 Main · S01–S03 start and home · S03.1–S07 exam · S08 user flow · S08b learning v2 flow · S11–S23 practice, account, extras ·
S24–S43 learning v1 · S44–S48 exam extras · S50–S59 learning v2 (طريق التعلم). The full index is the `idx` note in `design/canvas.json`.
