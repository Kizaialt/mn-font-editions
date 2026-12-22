# Batch 6: 30 more styles (2026-12-22)

One style each, Lapidar Ewallee MN is variable. Settings: `tools/make_batch6.py` (safe to re-run). Sheets: `proofs/batch6-contact-1.png`, `batch6-contact-2.png`. Every font passes `tools/verify_mn.py` with 0 failures, and real Mongolian words were read in each.

| Edition | From | Designer | Added | Passed checks |
|---|---|---|---|---|
| KJV1611 MN | KJV1611 | Fredrick R. Brennan | Ө ө Ү ү ₮ | 43 |
| Lisa la Grande MN | Lisa la Grande | Grigoriy Semenenkov, Crystal Kluge | Ө ө Ү ү ₮ | 40 |
| Crosspath Hand MN | Crosspath Hand | Victor Popov | Ө ө Ү ү ₮ | 41 |
| Temdeglel MN | Tedeev | AR | Ө ө Ү ү ₮ | 42 |
| Zakhia MN | Pirogov | AR | Ө ө Ү ү ₮ | 43 |
| Great Vibes MN | Great Vibes | Robert Leuschke, Viktoriya Grabowska | Ө ө Ү ү | 34 |
| Comic Relief MN | Comic Relief | Jeff Davis | Ө ө Ү ү ₮ | 35 |
| Iansui MN | Iansui | But Ko, Fontworks | Ө ө Ү ү ₮ | 48 |
| Bichmel MN | TT2020 Style B | Fredrick R. Brennan | Ө ө Ү ү ₮ | 40 |
| Zurag MN | GOSTRUS Type A | Yuriy & Tatyana Krivoguz | Ө ө Ү ү ₮ | 33 |
| Tsegen MN | 5by7 | Peter Wiegel | Ө ө Ү ү ₮ | 30 |
| Pix Cyrillic MN | Pix Cyrillic | zedseven, lotva | Ө ө Ү ү ₮ | 40 |
| Selyodka MN | Selyodka | Wendy | Ө ө Ү ү ₮ | 40 |
| Talst MN | Hooskai Chamfered Square | Hooskai | Ө ө Ү ү ₮ | 41 |
| Gran MN | Gran | ungurenko | Ө ө Ү ү ₮ | 43 |
| Tovch MN | Pusto Pin | Pustota | Ө ө Ү ү ₮ | 31 |
| Coddy Round MN | Coddy Round | Coddy, Brian J. Bonislawsky | Ө ө Ү ү ₮ | 41 |
| Shalymenov Block MN | Shalymenov Block | Alexander Shalymenov | Ө ө Ү ү ₮ | 41 |
| Banana Brick MN | Banana Brick | artmaker | Ө ө Ү ү ₮ | 41 |
| Boxfont Round MN | Boxfont Round | mold | Ө ө Ү ү ₮ | 43 |
| MeloType MN | MeloType | Project MeloDRAMa | Ө ө Ү ү ₮ | 43 |
| Nambli MN | Nambli | Yurii Tor | Ө ө Ү ү ₮ | 43 |
| Barilga MN | Baumans | Henadij Zarechnjuk (Cyreal) | Ө ө Ү ү ₮ | 33 |
| Zen Maru Gothic MN | Zen Maru Gothic | Yoshimichi Ohira | Ө ө Ү ү ₮ | 43 |
| RocknRoll One MN | RocknRoll One | Fontworks | Ө ө Ү ү ₮ | 48 |
| Khosgar MN | Ambidexter | Egor Belozerov | Ө ө Ү ү ₮ | 43 |
| Shafarik MN | Shafarik | Aleksandr Andreev | Ө ө Ү ү ₮ | 43 |
| Nimgen MN | Znikomit No25 | gluk | Ү ү ₮ | 29 |
| Khaan MN | Constantine | Dukom Design | Ө ө Ү ү ₮ | 43 |
| Lapidar Ewallee MN | Lapidar-Ewallee | Ewallee | Ө ө Ү ү ₮ | 46 |

Renamed for Reserved Font Names: Tedeev → Temdeglel MN, Pirogov → Zakhia MN, TT2020 Style B → Bichmel MN, GOSTRUS Type A → Zurag MN, 5by7 → Tsegen MN, Hooskai Chamfered Square → Talst MN, Pusto Pin → Tovch MN, Baumans → Barilga MN, Ambidexter → Khosgar MN, Znikomit No25 → Nimgen MN, Constantine → Khaan MN.

## Drawn by hand

- KJV1611: its У у are closed bowls with a tail, so Ү ү are two broken strokes that meet in a straight stem with a pointed foot.
- Tedeev: its Т ends in a long flourish, so ₮ is made of the pen's own slash and dashes.
- Shafarik: its Latin is a light serif, so Ү ү come from the bold Cyrillic izhitsa (Ѵ ѵ).
- TT2020 Style B: its own Ө ө are misdrawn (ө is a tall theta); they stay in the font unencoded and new ones are used.
- Great Vibes: ө also has the two word-ending and joining shapes that о has.

Not used: RusFraktur (blackletter). Its Cyrillic is patched together (Ж Ц Н are broken); KJV1611 took its place.

## Builder changes

- `parts`: letters put together from listed pieces of the font, polygons or dots.
- `v_stem_serif`: ү for variable fonts whose v has curved sides.
- `stem_slant` and `round_end` also for Ү; `alternates` for connected scripts; `redo` for misdrawn originals.
- Sacco, Neucha, Comforter, Jura and Galmuri9 were rebuilt with the changed tools: identical files.
