# FONTLOG for Bogd Display MN

Bogd Display MN is a modified version of **Ruslan Display** v1.001 (https://fonts.google.com/specimen/Ruslan+Display), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Ruslan': released as 'Bogd Display MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `BogdDisplayMN-Regular.ttf` (from `RuslanDisplay-Regular.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

Italic: new outlines constructed upright and re-slanted by 1.5 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 76.8, centre y=250.5, x 140..516 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 76.8, centre y=250.5, x 140..516 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 248, x=324; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 248, x=324; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 83.0 (= 0.58 x crossbar 144), angle 15 deg, x 112..543 (62% of the crossbar), centre lines cross the stem axis at y=118.0 and y=231.3; white gaps baseline/between/crossbar = (17.2, 27.5, 24.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/ruslandisplay.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BogdDisplayMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Ruslan Display Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
