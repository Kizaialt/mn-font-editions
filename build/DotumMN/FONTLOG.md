# FONTLOG for Dotum MN

Dotum MN is a modified version of **Dotum** v2.210 (https://github.com/googlefonts/gulim), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Dotum MN' so it never clashes with the original.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `DotumMN-Regular.ttf` (from `dotum.ttf`)

Contour direction: the original's outlines of `T`, `Y`, `uni041D`, `uni041E`, `uni043D`, `uni043E`, `uni0440`, `v` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 59.0, centre y=350.5, x 92..697 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 56.0, centre y=264.5, x 98..521 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 61, x=242, down to y=-145; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 47.6 (= 0.78 x crossbar 61), angle 20 deg, x 124..451 (62% of the crossbar), centre lines cross the stem axis at y=197.7 and y=430.7; white gaps baseline/between/crossbar = (114.0, 182.4, 159.6) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/dotum.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `DotumMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Dotum Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
