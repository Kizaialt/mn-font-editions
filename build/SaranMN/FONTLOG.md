# FONTLOG for Saran MN

Saran MN is a modified version of **Hakgyoansim Bandal** v1.000 (https://copyright.keris.or.kr/wft/fntDwnldView?fntGrpId=GFT202508260000000000001), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of KERIS: released as 'Saran MN'.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added –, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The stem of its ч, which went below the line, now ends on it. Nothing else was altered.


#### `SaranMN-Regular.ttf` (from `bandal.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 40.0, centre y=348.0, x 66..390 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 40.0, centre y=246.5, x 50..272 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 31.2 (= 0.78 x crossbar 40), angle 20 deg, x 85..299 (62% of the crossbar), centre lines cross the stem axis at y=228.5 and y=394.3; white gaps baseline/between/crossbar = (82.9, 132.6, 116.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/bandal.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SaranMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hakgyoansim Bandal Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
