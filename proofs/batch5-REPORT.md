# Batch 5: 20 more display, script and Japanese fonts (2026-12-22)

All static, one style each. Settings: `tools/make_batch5.py` (safe to re-run). Sheet: `proofs/batch5-contact.png`. Every font passes `tools/verify_mn.py` with 0 failures.

| Edition | From | Designer | Added | Passed checks |
|---|---|---|---|---|
| Khurts MN | Sacco | Chris M. Hughes | Ө ө Ү ү ₮ | 45 |
| Baatar MN | Fyodor | Chris M. Hughes | Ө ө Ү ү ₮ | 45 |
| Triod Postnaja MN | Triod Postnaja | Daniel Johnson | Ө ө Ү ү ₮ | 45 |
| Nariin MN | Marapfhont | Tim Larson | Ө ө ү ₮ | 37 |
| Cramaten MN | Cramaten | Denis Ignatov | Ү ү | 14 |
| Erdene MN | Indira K | Peter Wiegel | Ө ө Ү ү ₮ | 43 |
| WDXL Lubrifont MN | WDXL Lubrifont JP N | NightFurySL2001 | Ө ө Ү ү ₮ | 43 |
| Salkhi MN | Certege | Sergey Slyusarev | Ө ө Ү ү ₮ | 43 |
| Ineemseg Sans MN | Smiley Sans | atelierAnchor | Ө ө Ү ү ₮ | 44 |
| Galmuri11 MN | Galmuri11 | Lee Minseo | Ү ү ₮ | 28 |
| Galmuri9 MN | Galmuri9 | Lee Minseo | Ө ө Ү ү ₮ | 36 |
| Yuji Mai MN | Yuji Mai | Kinuta Font Factory | Ө ө Ү ү ₮ | 38 |
| Yuji Syuku MN | Yuji Syuku | Kinuta Font Factory | Ө ө Ү ү ₮ | 38 |
| Zen Antique MN | Zen Antique | Yoshimichi Ohira | Ө ө Ү ү ₮ | 43 |
| Zen Antique Soft MN | Zen Antique Soft | Yoshimichi Ohira | Ө ө Ү ү ₮ | 43 |
| Zen Kurenaido MN | Zen Kurenaido | Yoshimichi Ohira | Ө ө Ү ү ₮ | 43 |
| Klee One MN | Klee One | Fontworks | Ө ө Ү ү ₮ | 48 |
| Neucha MN | Neucha | Jovanny Lemonad | Ө ө Ү ү ₮ | 43 |
| Kiwi Maru MN | Kiwi Maru | Hiroki-Chan | Ө ө Ү ү ₮ | 48 |
| Comforter MN | Comforter | Robert Leuschke | Ө ө Ү ү ₮ | 43 |

Renamed for Reserved Font Names: Sacco → Khurts MN, Fyodor → Baatar MN, Marapfhont → Nariin MN, Indira K → Erdene MN, Certege → Salkhi MN, Smiley Sans → Ineemseg Sans MN.

Dropped: Helvetia Verbundene (school cursive). Its own н is drawn so that it reads as ж, so Mongolian text is misread. WDXL Lubrifont took its place.

## Also fixed in batch 4

- Train One, Reggae One, DotGothic16, Stick, Hachi Maru Pop, Yuji Boku, Kaisei Decol and Yomogi space Cyrillic at one em per letter, but their Ү ү had the narrower Latin width, so words looked uneven. Ү ү now match У у. (Replaced the same day by proportional Cyrillic, see MN 0.2 below.)
- Yuji Boku's ү had a short, wide tail; it now has the stem weight of the font's own Y.

## Checks

- `verify_mn.py` counted pixels that touch at a corner as overlaps (it flagged Galmuri's own letters too); fixed, and every merged-outline font re-verified.

## MN 0.2: proportional Cyrillic in 12 Japanese fonts (2026-12-22)

Train One, Reggae One, DotGothic16, Stick, Hachi Maru Pop, Yuji Boku, Yuji Mai, Yuji Syuku, Kaisei Decol, Yomogi, Klee One and Kiwi Maru set every Cyrillic letter one em wide. `tools/tighten.py` gives those letters proportional widths, with the side gaps of the font's own Latin; Yuji and Yomogi use set values because their Latin is spaced for another width, DotGothic16 one pixel each side. verify_mn compares each build with the untouched original: same outlines (only moved sideways), every non-Cyrillic glyph identical, no letter left full width. All 12 pass.
