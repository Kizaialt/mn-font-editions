# FONTLOG for Shagnal MN

Shagnal MN is a modified version of **Hakgyoansim Sangjang** v1.000 (https://copyright.keris.or.kr/wft/fntDwnldView?fntGrpId=GFT202509240000000000004), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of KERIS: released as 'Shagnal MN'.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added –, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ShagnalMN-Regular.ttf` (from `sangjang.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 61.0, centre y=348.0, x 94..604 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 61.0, centre y=233.0, x 86..410 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 54.1 (= 0.78 x crossbar 69), angle 20 deg, x 122..471 (62% of the crossbar), centre lines cross the stem axis at y=188.3 and y=399.8; white gaps baseline/between/crossbar = (96.1, 153.8, 134.6) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/sangjang.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ShagnalMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hakgyoansim Sangjang Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
