# Batch 29: 6 more styles (2026-12-26)

One style each. Settings: `tools/make_batch29.py` (safe to re-run). Sheet: `proofs/batch29-contact.png`. Every font passes all checks of `tools/verify_mn.py`, and Mongolian words and the whole alphabet were looked at in each.

| Edition | From | Designer | Added | Passed checks |
|---|---|---|---|---|
| Xueluo MN | Xueluo | srotn, Noto Sans SC team | Ө ө Ү ү ₮ | 41 |
| Zuraas MN | Nubistria Sans | Takushun Wu, Paul D. Hunt | Ө ө Ү ү ₮ | 41 |
| Chill Reunion Round MN | Chill Reunion Round | Warren2060, atelierAnchor | Ө ө Ү ү ₮ | 41 |
| Galube MN | Galube | galoreporter | Ө ө Ү ү ₮ | 31 |
| Cadens Light MN | Cadens Light | Alexander Sperl | Ө ө Ү ү ₮ | 42 |
| Best Summer Ever MN | Best Summer Ever | Poiqz | Ө ө Ү ү ₮ | 39 |

Renamed because of Reserved Font Names: Nubistria Sans → Zuraas MN.

## Notes

- Xueluo, Zuraas and Chill Reunion Round are fonts of Chinese makers under the SIL Open Font License. The Chinese, Japanese and Korean characters are left out (with them the files are 2 to 40 MB); no letter was altered.
- Xueluo is Noto Sans SC with snow on it. The bars of its Ө ө are the snow-covered crossbars of its Н н, the bars of ₮ its snow-covered top bar. “ ” ‘ ’ and · were as wide as a Chinese character and now have normal room around them.
- Zuraas (Mongolian for "line") is Nubistria Sans under a new name, because that name is reserved. Its letters are filled with slanted lines that swell and taper; the new letters were first drawn as full shapes and then filled with the same lines.
- In Zuraas … — – and the quotation marks are the ones the font itself uses in Latin and Cyrillic text, not the Chinese ones.
- Chill Reunion Round is a rounder and more upright relative of Smiley Sans.
- Galube, Cadens Light and Best Summer Ever come from https://github.com/FontStruct/google-fonts-contributions, where FontStruct put fonts of its members with one OFL.txt per font. No Reserved Font Names.
- **Galube MN** is an outline font with capitals only (small letters repeat them). Ө and ₮ are built the same way as its other letters: first the whole letter, then the line inside its edge.
- **Best Summer Ever MN**: the bars of Ө ө ₮ are the maker's own hyphen; № is new.
- In Cadens Light and Best Summer Ever ү is the font's own Y pressed to the height of the small letters and set below the line.
- Galube MN, Cadens Light MN and Best Summer Ever MN were planned as batch 34: their settings are in `tools/make_batch34.py`.
- The embedding flag (OS/2 fsType) is 0 in every font: installing, embedding and editing are allowed, as the licences say.
