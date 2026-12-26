# Batch 32: 9 more styles (2026-12-26)

One style each. Settings: `tools/make_batch32.py` (safe to re-run). Sheet: `proofs/batch32-contact.png`. Every font passes all checks of `tools/verify_mn.py`, and Mongolian words and the whole alphabet were looked at in each.

| Edition | From | Designer | Added | Passed checks |
|---|---|---|---|---|
| Khadan MN | RunaUni | Igor Voloshin | Ө ө Ү ү ₮ | 37 |
| Chancery Cursive Inline MN | Chancery Cursive Inline | vonglurt | Ө ө Ү ү ₮ | 37 |
| Teleindicadores MN | Teleindicadores 1 | 440EMU, rellikmil | Ө ө Ү ү ₮ | 41 |
| Khuyag MN | Har8 Black Ops One | James Grieshaber, Eben Sorkin, Harutyun Soghomonyan, damnxa | Ө ө Ү ү ₮ | 41 |
| Linja Enki MN | linjaEnki | kije Enki | Ө ө Ү ү ₮ | 39 |
| Tulkhuur MN | Gewtymol | Bryndan W Meyerholt | Ө ө Ү ү ₮ | 39 |
| Khuchtei MN | Strong | Roman Shchyukin, Cyreal | Ө ө Ү ү ₮ | 42 |
| Royalty Mono MN | Royalty Mono | SpicyGame Studios | Ү ү | 25 |
| Rune Mono MN | Rune Mono | SpicyGame Studios | Ө ө Ү ү | 37 |

Renamed because of Reserved Font Names: RunaUni → Khadan MN, Har8 Black Ops One → Khuyag MN, Gewtymol → Tulkhuur MN, Strong → Khuchtei MN.

## Notes

- **Khadan MN** is RunaUni: Cyrillic letters in the shapes of runes, capitals only (small letters repeat them). The new name is because RunaU is a Reserved Font Name.
- **Khuyag MN** is Black Ops One with the Cyrillic of damnxa, from Har8 Black Ops One. Both names are Reserved Font Names, Black Ops is a trademark of Sorkin Type Co.
- **Tulkhuur MN** is Gewtymol and **Khuchtei MN** is Strong, both Reserved Font Names.
- **Teleindicadores MN** has the 5 x 7 lamps of Spanish train signs. The original's № was squeezed into five columns and could not be read: it is kept unencoded and a new one, nine lamps wide, takes its place.
- **Chancery Cursive Inline MN**: Ө is the font's own Θ; the bars of ₮ and № are its own outlined hyphen.
- In four fonts ү is the font's own Y pressed to the height of the small letters and set below the line; the lamp letters have no room below the line, so ү stands on it.
- The embedding flag (OS/2 fsType) is 0 in every font.
- **Royalty Mono MN** and **Rune Mono MN** come from the SG Font Collection of SpicyGame Studios, https://spicygame.itch.io/fonts, which says "Licensed under CC0"; so does the licence field of both fonts. Their settings are in `tools/make_batch31.py` (a batch of its own was planned; three more pixel fonts of it were left out because Ө read as 8, A or В).
- **Royalty Mono MN**: the original has Ө ө already; Ү ү are new, and № is redrawn on two cells because the original's could not be read.
- **Rune Mono MN** has capitals only: small letters repeat them, so Ө ө and Ү ү look the same. Its О is a square; Ө has cut corners, so it is not taken for В or 8.
