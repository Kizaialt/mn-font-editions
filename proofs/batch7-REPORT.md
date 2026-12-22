# Batch 7: 19 more styles (2026-12-22)

One style each, Allo MN is variable. Settings: `tools/make_batch7.py` (safe to re-run). Sheet: `proofs/batch7-contact.png`. Every font passes all checks of `tools/verify_mn.py`, and real Mongolian words were read in each.

| Edition | From | Designer | Added | Passed checks |
|---|---|---|---|---|
| Bedstead MN | Bedstead | Ben Harris | Ө ө Ү ү ₮ | 35 |
| Synthax MN | Synthax | Seva Varfolomeev | Ө ө Ү ү ₮ | 39 |
| FSD Pixel MN | FSD Pixel | Mexanik95 | Ө ө Ү ү ₮ | 36 |
| Bone Pixel MN | Bone Pixel | ekolga, Jason Kottke | Ө ө Ү ү ₮ | 36 |
| Mondealy MN | Mondealy | uglycoal | Ө ө Ү ү ₮ | 36 |
| Putnik MN | Putnik | la-ninpre | Ө ө Ү ү ₮ | 42 |
| Indiction MN | Indiction Unicode | Vladislav Dorosh, Aleksandr Andreev | Ө ө Ү ү ₮ | 42 |
| Triodion MN | Triodion | Aleksandr Andreev | Ө ө Ү ү ₮ | 43 |
| Pochaevsk MN | Pochaevsk | Aleksandr Andreev | Ө ө Ү ү ₮ | 43 |
| Monomakh MN | Monomakh | Aleksandr Andreev, Nikita Simmons | Ө ө Ү ү ₮ | 41 |
| Khatan MN | Elisabethische | Oleg Matison | Ө ө Ү ү ₮ | 43 |
| Splav MN | Splav | Igor Kupchinenko, Dan Sayers | Ө ө Ү ү ₮ | 41 |
| Devter MN | Ledger | Denis Masharov | Ө ө Ү ү ₮ | 43 |
| Kaisei Tokumin MN | Kaisei Tokumin | Font-Kai | Ө ө Ү ү ₮ | 46 |
| Hina Mincho MN | Hina Mincho | Satsuyako | Ө ө Ү ү ₮ | 48 |
| Huninn MN | Huninn | justfont | Ө ө Ү ү ₮ | 43 |
| Ur Sans MN | LINE Seed JP | LY Corporation, RixFont, Fontworks | Ө ө Ү ү ₮ | 43 |
| Emine MN | Emine | Stefan Peev | Ү ү | 21 |
| Allo MN | AlloRU | Josh Puckett, 0nigiris | Ө ө Ү ү ₮ | 47 |

Renamed: Elisabethische → Khatan MN and Ledger → Devter MN (Reserved Font Names), LINE Seed JP → Ur Sans MN (LINE is a company trademark).

## Drawn by hand

- Indiction: Ү ү are the arms of its Х on the lower stem of its Т; Ө ө and ₮ carry a ribbon drawn the way the font draws its own bands.
- Indiction, Pochaevsk: the originals have no Я я, only their "missing letter" sign in that place. Indiction's was put together from its own Р and К, mirrored; Pochaevsk's comes from Monomakh (same project, same license, credited in the font).
- Putnik (no Latin letters): Ү ү from its Х and Т, bars from its hyphen strokes.
- Triodion, Pochaevsk: their Latin is a light book face, so Ү ү come from the izhitsa ѵ, with the foot of Т and a tapered straight tail.
- FSD Pixel, Bone Pixel, Mondealy: set on each font's own pixel grid.
- Bone Pixel: the original draws every letter two pixels to the right of its own width; all were moved back. Shapes are unchanged.
- Indiction: its Graphite tables are left out, because they point at glyph numbers; the OpenType rules stay.

Not used: Misto. Its licence allows free commercial use but forbids changing the font file. Emine took its place.

## Builder changes

- `parts`: `clip`, `contours` and `cut`. `shift_x`. `fill` (letters the original lacks). MIT originals (`LICENSE-MIT.txt`).
- New `tools/check_letters.py`: finds letters that are mapped but only show the "missing letter" box. Run over all 124 editions: none left.

## Fixes to earlier editions

- `verify_mn.py` stopped halfway on fonts without a GPOS table, and the batch scripts still counted those runs as passed. Fixed; a run now counts only if it ends in "N/N checks passed". All 124 editions were tested again from start to finish: 121 pass everything, and the three others (Pattaya, Pixelify Sans, Ulaan One) only show the exceptions already explained in `batch4-REPORT.md`.
- Great Vibes MN 0.2: ө took its word-ending form everywhere, because the font first gives every letter that form and takes it back inside words, and the "take it back" rules did not know ө. It now follows о in all 1,521 tested letter contexts.
- AVA MN: the licence file and FONTLOG said OFL; the font is CC0.
