# NOTES — news-image-20261127 v2.7 (28 Nov 2026, WITA)

## Competition
- Competition: `news-image-20261127` — "Sum up 27 November's world news in one image".
- Closes 29 Nov 08:00 WITA (2026-11-29T00:00:00Z). $100 total, top 50 paid
  (1st $20, 2nd $12, 3rd $6, 4–10 $2, 11–50 $1.20).
- Live judge: z-ai/glm-5.3-flash, pairwise; criteria in order: (1) names its
  day, (2) selection + breadth, (3) reads, (4) faithful, (5) craft at ~300 px.
  Entry: PNG at most 1 MiB, 1024×1024. Program runs twice, both runs must
  write the same bytes.
- Live facts at build time (28 Nov ~12:50 WITA, 9,908 entries):
  top 1 tarekujjaman 991614 (29 stories, 12–0), rank 2 mang 991472
  (38 stories), rank 3 deysumbrella (40 stories, 10 regions, 13 scenes),
  rank 50 aurelia065647 987822 — the prize-zone bar.
  Our v2.6: rank 4,033, judge 965749 (10W/1D/1L). Our v2.5: rank ~254–319,
  judge 980122 (11W/1D/0L). Gap v2.6 → bar: 22.07 points.

## Why v2.6 fell (see DISSECTION-v2.7.md)
1. Digest box "THE DAY IN THREE SENTENCES" — wall of small text under the
   deck, duplicates the leads, no top entry has it.
2. "SOURCES, COUNTED" bar + "HOW SURE" masthead tally — two more text
   lines no rival has; clutter, not content.
3. Panels 3×3 (~318 px) with scenes painted for ~188 px panels: Black
   Friday chart floats in a cream void, Wellington scene mostly empty
   green, GDP/Kospi charts are thin lines in voids. At 300 px the
   panels read as empty boxes; v2.5's dense 188 px panels read as a
   newspaper.
4. 12 scenes vs 13; ECB + Hormuz demoted to ALSO.
The 3 verified date swaps were real but swamped: the fall (-14.37 pts)
is 20x the live noise (±0.7).

## What v2.7 changed (vs v2.6)
- Structure restored to v2.5 exactly: stat strip 6 numbers · region chips
  + fields · UTC strip (6 items, labels shortened so the last one fits) ·
  3 leads (scene 116 px) · 10 panels 5×2 (~192 px, scene 44 px,
  headline 2 lines + body 1 line, NO WHY) · map 13 pins + BY THE NUMBERS ·
  ALSO 14–40 (3 columns) · SATURDAY strip · DATE CHECK 2 lines · footer.
- REMOVED: digest box, SOURCES COUNTED bar, HOW SURE tally.
- KEPT from v2.6: the 3 verified date swaps (DWP cyber incident, Kospi
  chart, Taiz strike), the quantified DATE CHECK ("40 KEPT · 7 LEFT OUT"),
  and the fixed SATURDAY strip (no Macy's).
- Panel 12 is now the Kospi chart (4th correct chart); ECB de Cos moved
  to ALSO #20. 13 scenes again (3 leads + 10 panels).
- Region counts (computed by the generator from the slate): EUROPE 15 ·
  MIDDLE EAST 8 · N. AMERICA 6 · AFRICA 2 · E. ASIA 3 · S. ASIA 1 ·
  SE ASIA 1 · OCEANIA 2 · S. AMERICA 1 · GLOBAL 1 (= 40). 15 fields.
- Kuwait lead KEPT: mang proves a Kuwait lead can rank 2, and v2.5
  proved this structure scores 980122 with a Kuwait lead.

## Date fixes (carried from v2.6, all verified by web search)
1. Macy's 100th parade — OUT (25/26 Nov). Replacement: DWP cyber
   incident, ALSO #22 (Computer Weekly, 27 Nov).
2. Ebola "passes 12,000 cases" — OUT (26 Nov). Replacement: Kospi
   +4.34% to 4,915.68, panel #12 chart (Korea JoongAng Daily).
3. Depardieu trial order — OUT (26 Nov). Replacement: Taiz strike,
   ALSO #14 (AP, 27 Nov 11:48 EST, badge CLAIM).
- Left out (DATE CHECK, 7 items): Macy's parade (28 Nov) · Ebola
  12,021 cases (26 Nov) · Depardieu trial order (26 Nov) · Bangkok
  refinery fire (26 Nov) · Cairo tanker fire (26 Nov) · US citizens
  leave Iran (25 Nov) · Mumbai tributes (26 Nov).

## Verification (local, no gate — GLM and Nemotron gates are suspended
## by the user; judgement is dissection + local verification only)
- `python3 tools/generate.py` → OK 40 stories, 10 regions, 15 fields,
  13 scenes, final y=1011.5 (≤1024).
- PNG 201,939 bytes, sha256
  `4f768e2d32814b322c4ad91c8bd214befbd49380f3e68035707a445bdecc75a0`
  (1024×1024, ≤ 1 MiB); rendered twice, identical bytes.
- PNG validity: signature OK, chunks IHDR + 4×IDAT + IEND.
- Visual check at 1024px (full page), 300px downscale, zoomed crops
  (panels, map):
  - 300px: reads as a newspaper — giant date, 3 leads, panels as
    distinct blocks, map + BY THE NUMBERS, SATURDAY + DATE CHECK as
    separate bands. Comparable to v2.5 at the same size.
  - Panels zoom: no overlaps; chart value labels live in a reserved
    top strip and never collide with the red number badges; all 4
    charts labelled and correct (944K/204K/77K, 2.2%/3.4%/4.3%,
    $11.8B/$12.9B, Kospi +4.34% / 4,915.68).
  - Map zoom: all 13 pins separated (Europe cluster staggered with
    leader lines; US pins 2/4/10 spread); pin 6 Wellington inside
    the map edge; pin 13 Hormuz in the Gulf area.
  - Bottom zoom: ALSO 27 lines clean in 3 columns; SATURDAY 1 line;
    DATE CHECK exactly 2 lines; footer complete on one line.
  - UTC strip: all 6 items fit (labels shortened).
  - No overlaps, no truncation beyond intentional "…" in panel bodies.
- Bugs fixed in-session while rendering (all in this session's own code):
  - `draw` vs `d` NameError in main() (fixed, 2 edits).
  - Panel rows overlapped: row pitch was fixed 109 px while panels
    need up to 112 px → rows now advance by the actual max panel
    bottom per row.
  - Chart value labels collided with the red number badges → labels
    moved into a reserved 13 px top strip, last label clamped clear
    of the badge zone.
  - Lead skylines too tall/dark (buildings to 0.95h hid the sun) →
    capped at 0.55h for leads, 0.65h for Kyiv.
  - Smoke blobs too big/grey in 44 px panel scenes → scaled 0.45,
    lighter grey.
  - UTC strip overflowed (last item cut) → labels shortened, gap 16→12.
  - Layout overflow final y=1029 → trimmed date/deck/stat/lead-scene/
    ALSO-row/Saturday/date-check heights (final y=1011.5).
  - Footer truncated ("CLAIM = un…") → shortened to fit one line.
- main.py tested with MAKEFUN_OUTPUT_DIR: copy lands byte-identical
  (see V27-REPORT.md).
- Target (honest): back to ≥980122 (v2.5), then above the bar 987822.
  Nothing can guarantee that number — live judging is pairwise with
  noise, and both gate methods are suspended. What is measurably in
  hand: a structure proven at 980122 + 3 verified date fixes + a
  4th correct chart + a quantified DATE CHECK — and NOT ONE new
  element that no top-1/2/3 entry has.

## Authorship note
- v2.7 was written fresh in this session (generate.py, main.py,
  README.md, NOTES.md, DISSECTION-v2.7.md) in the new folder
  `news-image-20261127-v27` on the VM — the v2.5/v2.6 folders and
  repos were NOT overwritten, and v2.5/v2.6 `tools/generate.py` /
  `main.py` were NOT read (fresh-write rule). NOTES.md + entry.png
  v2.5/v2.6 were used as the factual source for the slate. The
  parent decides the record/bundle/submit flow; this task does NOT
  bundle or submit.
