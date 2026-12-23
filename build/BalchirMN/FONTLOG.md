# FONTLOG for Balchir MN

Balchir MN is a modified version of **Hakgyoansim Ggooreogi** v1.000 (https://copyright.keris.or.kr/wft/fntDwnldView?fntGrpId=GFT202301120000000000004), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of KERIS: released as 'Balchir MN'.

## Changelog

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `BalchirMN-Regular.ttf` (from `ggooreogi.ttf`)

Italic: new outlines constructed upright and re-slanted by -1.8 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 76.0, centre y=330.0, x 91..547 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 75.8, centre y=209.8, x 88..381 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'uni0059' (offset 0,0); kerning: Latin `uni0059`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `uni0059`.
- U+04AF ү `uni04AF`: 'uni0076' merged with a straight stem (union) from uni0440: width 76, x=230, down to y=-135; kerning from `uni0443`; mark anchors from `uni0076`.
- U+20AE ₮ `uni20AE`: 'uni0054' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 53.8 (= 0.78 x crossbar 69), angle 20 deg, x 150..523 (62% of the crossbar), centre lines cross the stem axis at y=175.2 and y=342.7; white gaps baseline/between/crossbar = (68.9, 110.2, 96.4) (default); kerning: `uni0054`'s values against digits and punctuation only (capped: uni0034).

## Method

tools/build_mn.py with tools/families/ggooreogi.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BalchirMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hakgyoansim Ggooreogi Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
