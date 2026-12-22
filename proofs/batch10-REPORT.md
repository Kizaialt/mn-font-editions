# Batch 10: 16 more styles (2026-12-22)

One style each. Settings: `tools/make_batch10.py` (safe to re-run). Sheet: `proofs/batch10-contact.png`. Every font passes all checks of `tools/verify_mn.py`, and Mongolian words and the whole alphabet were looked at in each.

| Edition | From | Designer | Added | Passed checks |
|---|---|---|---|---|
| Uildver MN | PTF Neue Soviet | Boris Zhuravlev, Rasmus Andersson | Ө ө Ү ү ₮ | 43 |
| Permanent Marker MN | Permanent Marker | Font Diner, maukur | Ө ө Ү ү ₮ | 42 |
| Davalgaa MN | DouyinSans | Beijing Zitiao Network Technology | Ө ө Ү ү ₮ | 42 |
| Poppins MN | Poppins Cyr | Indian Type Foundry, Alexey Burba | Ө ө Ү ү ₮ | 44 |
| Child Fun Sans MN | Child Fun Sans | Des-Magmeta | Ө ө Ү ү ₮ | 44 |
| Libre Caslon Condensed MN | Libre Caslon Cyrillic Condensed | Impallari Type, Alexey Burba | Ө ө Ү ү ₮ | 44 |
| Newsreader Display MN | Newsreader 72pt | Production Type, Alexey Burba | Ө ө Ү ү ₮ | 44 |
| 512x16 Serif MN | 512x16Serif | Alexey Frunze | Ө ө Ү ү ₮ | 39 |
| Libre Caslon Text MN | Libre Caslon Text Cyrillic | Impallari Type, Alexey Burba | Ө ө Ү ү ₮ | 44 |
| Tomyo MN | STIX Two Text | The STIX Fonts Project | Ө ө Ү ү ₮ | 44 |
| Work Sans MN | Work Sans Cyr | Wei Huang, Alexey Burba | Ө ө Ү ү ₮ | 44 |
| Ficus MN | Ficus | Erik Kennedy, apshenichniy | Ө ө Ү ү ₮ | 44 |
| Involve MN | Involve | Stefan Peev | Ө ө Ү ү ₮ | 44 |
| Kobza Mono MN | Kobza Mono | Damien Guard, Kobza Mono Authors | Ө ө Ү ү ₮ | 42 |
| BIZ UDPGothic MN | BIZ UDPGothic | TypeBank, Morisawa | Ө ө Ү ү ₮ | 47 |
| Kosugi MN | Kosugi | MOTOYA | Ө ө Ү ү ₮ | 47 |

Renamed because of Reserved Font Names: PTF Neue Soviet → Uildver MN, DouyinSans → Davalgaa MN, STIX Two Text → Tomyo MN.

## Notes

- **Uildver MN**: the original has one set of letters for both cases and no letter shaped like T, so ₮ was drawn from straight bars at the height of the figures.
- **Permanent Marker MN**: У is a slanted Y there, so Ү is its V on an upright post.
- **Davalgaa MN**: the original file carries a cut-off GSUB table that no program can read. It was removed.
- **Newsreader Display MN**: three lookups for stacked accents pointed to a mark set the file does not have. The pointer was removed.
- **512x16 Serif MN** is CC0 (the original is in the public domain under The Unlicense). **Permanent Marker MN** and **Kosugi MN** are under Apache 2.0.
- Left out after building: Kaisei Opti, Kaisei HarunoUmi and Zen Kaku Gothic Antique (their Cyrillic is the same, point for point, as in Kaisei Tokumin and Zen Kaku Gothic New), Nobile (its й is broken in the original) and GL-NovantiquaMinamoto (Cyrillic from Source Sans).
