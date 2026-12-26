# Batch 33: 7 more styles (2026-12-26)

One style each. Settings: `tools/make_batch33.py` (safe to re-run). Sheet: `proofs/batch33-contact.png`. Every font passes all checks of `tools/verify_mn.py`, and Mongolian words and the whole alphabet were looked at in each.

| Edition | From | Designer | Added | Passed checks |
|---|---|---|---|---|
| Nocturne Serif MN | Nocturne Serif | Mateusz Machalski | Ө ө Ү ү ₮ | 41 |
| AVHershey Complex MN | AVHershey Complex | Allen V. Hershey, Stewart C. Russell | Ө ө Ү ү ₮ | 37 |
| Zuragt Nom MN | Gobo Caps | Terhi Makinen | Ө ө Ү ү ₮ | 39 |
| Phi Chancery MN | Phi Chancery | AmII609 | Ө ө Ү ү ₮ | 42 |
| Nooluur MN | LT Fuzz | Daniel Lyons (LyonsType) | Ө ө Ү ү ₮ | 41 |
| Khicheel MN | LT Generic Print | Daniel Lyons (LyonsType) | Ө ө Ү ү ₮ | 41 |
| Muzei MN | LT Museum Bold | Daniel Lyons (LyonsType) | Ө ө Ү ү ₮ | 41 |

Renamed because of Reserved Font Names: Gobo Caps → Zuragt Nom MN, LT Fuzz → Nooluur MN, LT Generic Print → Khicheel MN, LT Museum Bold → Muzei MN.

## Notes

- **Nocturne Serif MN**: made for the Warsaw Types project, after the lettering of stone memorial tablets and prewar shop signs. The OFL is stated in the README of the project's repository.
- **AVHershey Complex MN** is made of Allen V. Hershey's plotter letters of 1967. The original has no Ё ё № « » and dashes – —; they are new, Ё ё with its own two dots.
- **Zuragt Nom MN** is Gobo Caps, a Reserved Font Name. Its small letters are small capitals; ү gets a longer stem so it is not taken for у.
- **Phi Chancery MN**: the original has no # $ % & * + < = > @; they are still missing.
- In these four ү is the font's own Y pressed to the height of the small letters, with the stroke weight put back.
- **Nooluur MN** (LT Fuzz), **Khicheel MN** (LT Generic Print) and **Muzei MN** (LT Museum Bold) have new names because the original ones are Reserved Font Names.
- In these three Ү is the font's own Y and ү is that Y pressed to the height of the small letters, with the stroke weight put back. № is new in all three.
- Nooluur MN, Khicheel MN and Muzei MN come from https://lyonstype.neocities.org/fonts and were planned as batch 35: their settings are in `tools/make_batch35.py`.
- The embedding flag (OS/2 fsType) is 0 in every font.
