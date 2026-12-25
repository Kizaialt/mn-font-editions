# FONTLOG for Namuun MN

Namuun MN is a modified version of **Hakgyoansim Mindeulleholssi** v1.000 (https://copyright.keris.or.kr/wft/fntDwnldView?fntGrpId=GFT202509240000000000003), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of KERIS: released as 'Namuun MN'.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added –, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `NamuunMN-Regular.ttf` (from `mindeulle.ttf`)

Italic: new outlines constructed upright and re-slanted by 6.1 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 68.8, centre y=223.0, x 86..379 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 62.7, centre y=172.2, x 71..253 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 70, x=151, down to y=-138; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 52.0 (= 0.79 x crossbar 66), angle 20 deg, x 66..327 (62% of the crossbar), centre lines cross the stem axis at y=87.2 and y=238.5; white gaps baseline/between/crossbar = (60.0, 96.0, 84.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/mindeulle.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `NamuunMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hakgyoansim Mindeulleholssi Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
