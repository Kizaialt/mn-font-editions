# FONTLOG for AVA MN

AVA MN is a modified version of **AVA** v1.140 (https://github.com/ggbotnet/fonts-cc0), released under the CC0 1.0 public domain dedication (see LICENSE-CC0.txt). It is renamed so that it never clashes with the original.

CC0 1.0 (public domain dedication): no conditions. Named 'AVA MN'.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `AVAMN-Regular.ttf` (from `AVA__OpenType (.otf)__AVA.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 114.0, centre y=783.0, x 181..1269 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 114.0, centre y=783.0, x 181..1269 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 114, x=606; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 114, x=606; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 88.1 (= 0.78 x crossbar 113), angle 20 deg, x 647..1167 (62% of the crossbar), centre lines cross the stem axis at y=410.6 and y=934.8; white gaps baseline/between/crossbar = (269.0, 430.3, 376.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/ava.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `AVAMN-Regular.ttf` - static font

## Acknowledgements

Original design: the AVA Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
