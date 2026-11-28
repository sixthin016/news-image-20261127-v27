# ni27 v2.7 — REPORT

Date: 28 Nov 2026, WITA. Built on the VM (Simular Box credit-dead).

## Submission

- Submission: NONE — BUILD ONLY. No bundle, no submit, no push by
  this session. Parent bundles + submits.
- Suggested title for the parent's submit step: "Friday 27 November
  2026: 40 stories, 13 drawn scenes, map, UTC timeline and a date check"

## Latar

- v2.5: rank ~254–319, judge 980122 (11W/1D/0L).
- v2.6: rank 4,033, judge 965749 (10W/1D/1L) — fell 14.37 points.
- Live board at build time (28 Nov ~12:50 WITA, 9,908 entries):
  top 1 tarekujjaman 991614 (29 stories, 12–0), rank 2 mang 991472
  (38 stories), rank 3 deysumbrella (40 stories, 10 regions,
  13 scenes), rank 50 aurelia065647 987822 — the prize-zone bar.
  Gap v2.6 → bar: 22.07 points. Closes 29 Nov 08:00 WITA.
- Quota checked BEFORE building (28 Nov ~12:47 WITA):
  `can_submit: true`, day left 6/6, hard left 34/40.

## Diseksi (DISSECTION-v2.7.md)

Why v2.6 fell: (1) digest box "THE DAY IN THREE SENTENCES" —
wall of small text under the deck, duplicates the leads, no top
entry has it; (2) "SOURCES, COUNTED" bar + "HOW SURE" masthead
tally — two more text lines no rival has; (3) panels 3×3 (~318 px)
with scenes painted for ~188 px panels — Black Friday chart floats
in a cream void, Wellington scene mostly empty green, GDP/Kospi
charts are thin lines in voids; at 300 px the panels read as empty
boxes; (4) 12 scenes vs 13; ECB + Hormuz demoted to ALSO. The
fall (-14.37 pts) is 20x live noise (±0.7) — structural, not noise.
Top 1/2/3 share: 3 big leads + numbers sidebar, 10 panels 5×2,
ALSO + map, DATE CHECK 2 lines, NO digest, NO sources bar,
NO tally. Mang keeps Kuwait as lead and ranks 2; tarekujjaman
throws Kuwait into DATE CHECK left-out and ranks 1 — mixed
evidence, so the Kuwait lead is kept (v2.5 proved this structure
scores 980122 with it).

## Perubahan vs v2.6 (back toward v2.5 + measured fixes)

- Structure restored to v2.5 exactly: stat strip 6 numbers ·
  region chips + fields · UTC strip · 3 leads (scene 116 px) ·
  10 panels 5×2 (~192 px, scene 44 px, headline 2 lines + body
  1 line, NO WHY) · map 13 pins + BY THE NUMBERS · ALSO 14–40
  (3 columns) · SATURDAY strip · DATE CHECK 2 lines · footer.
- REMOVED: digest box, SOURCES COUNTED bar, HOW SURE tally.
- KEPT from v2.6: 3 verified date swaps (Taiz #14, Kospi chart
  #12, DWP #22), quantified DATE CHECK ("40 KEPT · 7 LEFT OUT"),
  fixed SATURDAY strip (no Macy's).
- Panel 12 is now the Kospi chart (4th correct chart); ECB de Cos
  moved to ALSO #20. 13 scenes again.
- Region counts (computed by the generator): EUROPE 15 · MIDDLE
  EAST 8 · N. AMERICA 6 · AFRICA 2 · E. ASIA 3 · S. ASIA 1 ·
  SE ASIA 1 · OCEANIA 2 · S. AMERICA 1 · GLOBAL 1 (= 40).
  15 fields.

## Verifikasi

- entry.png: sha256
  `4f768e2d32814b322c4ad91c8bd214befbd49380f3e68035707a445bdecc75a0`,
  201,939 B, 1024×1024, deterministic (2 renders byte-identical).
- PNG validity: signature OK, chunks IHDR + 4×IDAT + IEND.
- 300px: reads as a newspaper (giant date, 3 leads, panels as
  distinct blocks, map + BY THE NUMBERS, SATURDAY + DATE CHECK
  as separate bands). Comparable to v2.5 at the same size.
- Panels zoom: no overlaps; chart value labels in a reserved top
  strip, never colliding with the red number badges; all 4 charts
  labelled and correct.
- Map zoom: all 13 pins separated (Europe cluster staggered with
  leader lines; US pins 2/4/10 spread); pin 6 inside the map edge.
- Bottom zoom: ALSO 27 lines clean; SATURDAY 1 line; DATE CHECK
  exactly 2 lines; footer complete on one line.
- UTC strip: all 6 items fit.
- main.py tested: `MAKEFUN_OUTPUT_DIR=/tmp/v27-out python3 -P -s
  main.py` exits 0, output sha256 4f768e2d… byte-identical
  (copy-only, no render, no subprocess).
- Kit check: NOT run — submission-time check (bundle + transcripts);
  this task is build-only. The sealed scorer's format rules were
  checked locally instead (PNG validity above).
- Target (honest): back to ≥980122 (v2.5), then above the bar
  987822. Nothing can guarantee that number — gate methods are
  suspended, live judging is pairwise with noise. What is measurably
  in hand: a structure proven at 980122 + 3 verified date fixes +
  a 4th correct chart + a quantified DATE CHECK — and NOT ONE new
  element that no top-1/2/3 entry has.

## Files for parent bundle + submit

- Repo: https://github.com/sixthin016/news-image-20261127-v27
- Commit to submit: `2b52d0c8931143a9b40ac02092d520ea7a1181ef`
  (build commit `78a5110d9ea205092bc9af3ca082b109a1464bf4` + this
  report update; entry.png / main.py identical in both; origin
  HEAD verified to match)
- Local folder: `~/workspace/makefun/news-image-20261127-v27/`
  (`assets/entry.png`, `tools/generate.py`, `main.py`, `README.md`,
  `NOTES.md`, `DISSECTION-v2.7.md`, `V27-REPORT.md`, `LICENSE`)
- README carries the 3 live make.fun badges for repo v27.
- This build session agent id: 08c483b8-56b9-46e0-9e6e-43d1075ec189
  (parent: bundle --no-discover --no-family --session <this id>).
- No bundle, no usage file, no prompt file, no submit log
  (build only — parent handles record/bundle/submit).
