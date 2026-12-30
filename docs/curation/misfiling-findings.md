# Misfiling findings — captions and translations triage

Recorded: 2026-09-23 (M4-pages wave, fleet handoff `/tmp/aii_journal_handoff.md`).
Scope: the two known misfilings called out in the handoff baseline, verified
against the real tree. Generator-owned rewrites should consult this file.

## 1. Textbook Cohort 2 Meeting 20 SRT in `ModelStream_011/captions/` — FIXED

- Symptom: `ModelStream/ModelStream_011/captions/` held
  `ActInf Textbook Group ~ Cohort 2 ~ Meeting 20 (Chapter 9, part 1).en.srt`
  alongside the item's own `youtube_captions.txt` for video `Y9hP79tBXHo`
  (ModelStream #011.1 ~ Poisson Variational Autoencoder).
- Correct home identified: `TextbookGroup/ParrPezzuloFriston2022/Cohort_2/Meeting_020`
  (canonical video `QjGcN1l6NXg`, resolved via `INDEX.json`).
- Disposition: `git mv` into that item's `captions/` (non-destructive rename,
  committed on `feat/m4-pages`).
- Context: this file was one of **58 byte-identical copies** of the same
  YouTube-derived SRT scattered across unrelated items (GuestStream 051–070,
  MathStream 006–012, ModelStream 008–013, MorphStream 001–005, Courses,
  symposium items, TextbookGroup Cohort_4). Commit `0bbc97d1` (2026-08-11)
  already deleted one copy (Insights_005) and repurposed 4 more as translation
  sources; the other 57 copies remain and are tracked as the broader J3/I10
  captions-naming work item in Journal-Utilities, not re-fixed here. The copy
  in `Meeting_020` was chosen because that item lacked a `.en.srt` variant
  (only `.eng(transcribed).srt`), so the move fills the canonical item's
  YouTube-captions slot without overwriting anything.

## 2. Robotics translations in the 2021 Symposium directory

The September review found 22 near-duplicates from the 2022 Robotics
sessions under `2021 Symposium with Karl Friston/Translations/`. Cue counts
matched, with differences in some translated lines. The review deferred the
choice of version to the migration.

On 2026-11-16, I16 commit `b3ba791e` removed the 22 misplaced copies and
migrated the 11 Tools subtitles. The [release manifest](../../data/raw-layers-2026-12-09.tsv)
lists 11 translations for each 2022 session (`zm2d9o5n0PU` and `dTVHHenms_Y`)
and 11 each for the 2021 Communication and Tools recordings (`X2GwqUVLlcs`
and `hW9IiOujS1E`). Only the 11 Education files remain in that capital-T
directory. Their source is [still under review](volunteer-transcript-tasks.md).
