# FONTLOG for Ring Link MN

Ring Link MN is a modified version of **Ring Link** v1.004 (https://github.com/dsochakov/Ring), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Ring Link MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Thin: `RingLink-Thin.otf`
- Light: `RingLink-Light.otf`
- Medium: `RingLink-Medium.otf`
- Bold: `RingLink-Bold.otf`
Signs added where the original has none: № (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `RingLinkMN-Regular.ttf` (from `RingLink-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 90.0, centre y=730.5, x 80..396 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 90.0, centre y=492.0, x 80..370 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 77.6 (= 0.78 x crossbar 99), angle 20 deg, x 129..427 (62% of the crossbar), centre lines cross the stem axis at y=367.5 and y=885.2; white gaps baseline/between/crossbar = (271.9, 435.1, 380.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/ringlink.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `RingLinkMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Ring Link Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
