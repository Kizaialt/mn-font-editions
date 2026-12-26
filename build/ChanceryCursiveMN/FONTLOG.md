# FONTLOG for Chancery Cursive MN

Chancery Cursive MN is a modified version of **Chancery Cursive** v1.700 (https://github.com/vonglurt/chancerycursive), released under the MIT License (see LICENSE-MIT.txt). It is renamed so that it never clashes with the original.

MIT License (the author also offers the OFL, without a Reserved Font Name).

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `ChanceryCursive-Italic.ttf`
Signs added where the original has none: № « » (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added № « », drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ChanceryCursiveMN-Regular.ttf` (from `ChanceryCursive-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 58.0, centre y=337.5, x 25..412 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 57.0, centre y=186.5, x 33..248 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 57, x=113, down to y=-303; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 44.4 (= 0.78 x crossbar 57), angle 20 deg, x 56..334 (62% of the crossbar), centre lines cross the stem axis at y=177.6 and y=395.3; white gaps baseline/between/crossbar = (106.5, 170.3, 149.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/chancerycursive.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ChanceryCursiveMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Chancery Cursive Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
