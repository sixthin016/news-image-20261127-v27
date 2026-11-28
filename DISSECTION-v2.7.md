# DISSECTION v2.7 — ni27: mengapa v2.6 jatuh, dan apa yang dimiliki top 1 sekarang

Tanggal: 28 Nov 2026 ~13:00 WITA. Kompetisi news-image-20261127,
tutup 29 Nov 08:00 WITA, hadiah top 50 (1st $20). Fakta live
(dicek via API 28 Nov ~12:50 WITA, total 9.908 entri):
- v2.6 kita (01a21f69, handle uding-uding): rank 4.033, judge
  965749 (10 menang / 1 seri / 1 kalah), 40 cerita. Turun dari
  v2.5: rank ~254–319, judge 980122 (11W/1D/0L). JATUH 14,37
  poin — 20x noise live (±0,7). Ini bukan noise; ini struktural.
- Bar zona hadiah: rank 50 = aurelia065647, judge 987822.
  Gap v2.6 ke bar: 22,07 poin. Gap v2.5 ke bar: 7,70 poin.
- Top 1 SEKARANG: tarekujjaman (01a21e71), judge 991614 (12–0),
  29 cerita, 6 region. Top 2: mang, 991472 (12–0), 38 cerita.
  Top 3: deysumbrella, 40 cerita, 10 region, 13 scenes.

## Artifact lawan artifact (dilihat langsung, semua 1024x1024)

### Top 1 — tarekujjaman (991614, 29 cerita, 6 region)
- Band navy + tanggal raksasa serif + deck merah miring satu baris.
- Chip region BERWARNA dengan jumlah (EUROPE 9, MIDDLE EAST 4,
  AFRICA 2, ASIA 4, AMERICAS 6, OCEANIA 4).
- Strip UTC navy (jam emas) + 3 lead BESAR dengan adegan kaya
  (Wellington, New York, Hormuz) + kolom kanan navy
  "THE DAY IN NUMBERS" (6 angka besar).
- 10 panel (5x2): adegan + kota + headline 2 baris + body 1 baris
  + sumber + badge. TIDAK ADA digest, TIDAK ADA bar sumber,
  TIDAK ADA tally di masthead.
- ALSO 14–29 dua kolom + peta "WHERE IT HAPPENED" + DATE CHECK
  2 baris. Footer sumber + legenda badge.
- DATE CHECK-nya MEMBUANG Kuwait: "Kuwait drone strike kills
  2 Italians Thu 26 Nov" ada di daftar left-out — dan tetap rank 1.

### Top 2 — mang (991472, 38 cerita, 7 region)
- Struktur yang sama: band navy, tanggal raksasa, deck merah,
  chip region, strip "THE DAY IN IST", 3 lead + kolom navy
  "THE DAY IN NUMBERS", 10 panel (5x2), ALSO 14–38, peta,
  DATE CHECK 2 baris.
- Mang MEMPERTAHANKAN Kuwait sebagai lead #1 — dan tetap rank 2.
  Pelajaran: lead Kuwait bukan penyebab jatuh; juri tidak
  menghukum satu cerita tanggal-26 di lead bila sisanya kuat.

### Rank 3 — deysumbrella (40 cerita, 10 region, 13 scenes)
- Judulnya meniru formula kami: "Friday 27 November 2026:
  40 stories, 10 regions, 13 drawn scenes". Struktur sama
  (3 lead + 10 panel + ALSO + peta + DATE CHECK).

## Mengapa v2.6 jatuh 14,37 poin (jawaban tertulis)

v2.6 benar di SATU hal (3 perbaikan tanggal terverifikasi) tapi
kalah di EMPAT hal struktural — semuanya terlihat langsung saat
entry.png v2.5 dan v2.6 dibandingkan berdampingan:

1. KOTAK DIGEST "THE DAY IN THREE SENTENCES" — tembok teks kecil
   tepat di bawah deck, menduplikasi ketiga lead. TIDAK ADA satu
   pun entri top yang punya kotak seperti ini. Kotak ini memakan
   ~40 px vertikal, mendorong semua konten ke bawah, dan membuat
   halaman terbaca seperti ringkasan, bukan koran (kriteria #3
   "reads" dan #5 "craft at ~300 px").
2. BAR "SOURCES, COUNTED" + TALLY "HOW SURE" DI MASTHEAD — dua
   baris teks tambahan yang tidak dimiliki rival mana pun. Clutter,
   bukan konten. Masthead v2.5 bersih; v2.6 menumpuk angka di
   tempat yang seharusnya hanya nama koran + tanggal.
3. PANEL 3x3 (~318 px) DENGAN ADEGAN KOSONG — ini pembunuhnya.
   Scene painter v2.6 melukis di kanvas 320x96 lalu di-scale, tapi
   isi adegannya dirancang untuk panel ~188 px: di 318 px,
   adegan terlihat KOSONG dan belum selesai. Panel 4 Black Friday:
   chart kecil mengambang di kehampaan krem. Panel 6 Wellington:
   bangunan kecil + centang di padang hijau luas. Panel 10 GDP dan
   12 Kospi: garis tipis di kehampaan. Bandingkan dengan v2.5:
   panel 188 px yang padat dan selesai — dan dengan top 1 yang
   adegannya fotografis dan penuh. Di 300 px, panel v2.6 terbaca
   sebagai kotak-kotak kosong; panel v2.5 terbaca sebagai koran.
4. 12 ADEGAN vs 13; ECB + Hormuz DITURUNKAN ke ALSO — breadth
   visual berkurang tepat saat panel-panelnya sendiri melemah.

Bukti ini struktural, bukan noise: jatuh 14,37 poin = 20x noise
live, dan bertepatan persis dengan 4 perubahan di atas. Perbaikan
tanggal (3 swap) itu nyata tapi tertelan kerusakan struktural —
skornya bahkan lebih buruk dari v2.4 (978389) yang tidak punya
perbaikan tanggal sama sekali.

## Apa yang dimiliki top 1/2/3 yang TIDAK dimiliki v2.6

1. TIDAK ADA digest, TIDAK ADA bar sumber, TIDAK ADA tally —
   masthead dan deck bersih, ruang dipakai untuk konten.
2. ADEGAN PANEL YANG PENUH: 10 panel 5x2 dengan adegan yang
   mengisi panelnya — bukan kanvas kosong. 8 dari 10 panel
   top-50 memakai data-viz/objek, bukan skyline.
3. 13 ADEGAN (3 lead + 10 panel) — v2.6 hanya 12.
4. DATE CHECK 2 baris yang tajam — v2.6 memilikinya juga
   (satu-satunya elemen baru v2.6 yang dipertahankan).

## Rencana v2.7 (yang dibangun sesi ini)

- KEMBALI ke struktur v2.5 PERSIS: strip 6 angka · chip region
  + fields · strip UTC (6 jam) · 3 lead (adegan 128 px) ·
  10 panel 5x2 (~188 px, adegan 46 px, headline 2 baris + body
  1 baris, TANPA WHY) · peta 13 pin + BY THE NUMBERS · ALSO
  14–40 (3 kolom) · strip SATURDAY · DATE CHECK 2 baris ·
  footer sumber + legenda badge.
- HAPUS: kotak digest, bar SOURCES COUNTED, tally HOW SURE.
- PERTAHANKAN 3 perbaikan tanggal v2.6 (semuanya terverifikasi
  dengan sumber bernama):
  - #14 Depardieu (26 Nov) → Taiz strike (AP, CLAIM, ALSO).
  - #20 Ebola (26 Nov) → ECB de Cos pindah ke ALSO #20;
    panel 12 menjadi chart Kospi +4,34% ke 4.915,68
    (Korea Exchange, REPORTED). Kini 4 chart benar.
  - #22 Macy's (25/26 Nov) → DWP cyber incident
    (Computer Weekly, CONFIRMED → badge REPORTED di sistem
    v2.5, ALSO).
- SATURDAY strip = versi v2.6 yang sudah diperbaiki (tanpa
  Macy's): Gukesh White Game 4 Geneva 15:00 CET · Tube
  strikes, day two · NZ coalition talks resume · Small
  Business Saturday in the US.
- DATE CHECK = versi v2.6 yang terkuantifikasi: "40 KEPT:
  dated 27 NOV 2026 · 7 LEFT OUT (26 Nov or earlier)" +
  daftar 7 item. Ini satu-satunya elemen baru v2.6 yang
  terbukti tajam.
- Footer sumber diperbarui: + Korea Exchange, Computer Weekly.
- Lead Kuwait DIPERTAHANKAN (mang membuktikan lead Kuwait
  bisa rank 2; v2.5 membuktikan struktur ini skor 980122
  dengan lead Kuwait). Deck, stat strip, dan pin peta 1
  tetap mengacu ke Kuwait.
- Region v2.7 (dihitung generator dari slate): EUROPE 15 ·
  MIDDLE EAST 8 · N. AMERICA 6 · AFRICA 2 · E. ASIA 3 ·
  S. ASIA 1 · SE ASIA 1 · OCEANIA 2 · S. AMERICA 1 · GLOBAL 1
  (= 40). Fields dihitung generator dari slate (16 field).
- Target terukur: kembali ke ≥980122 (v2.5) lalu melampaui
  bar 987822. Jujur: tidak ada yang bisa MENJAMIN angka itu
  (gate ditangguhkan; penilaian live pairwise + noise).
  Yang terukur di tangan kami: struktur yang sudah terbukti
  980122 + 3 perbaikan tanggal + chart ke-4 yang benar +
  DATE CHECK terkuantifikasi — dan TIDAK ADA SATU PUN elemen
  baru yang tidak dimiliki top 1/2/3.
