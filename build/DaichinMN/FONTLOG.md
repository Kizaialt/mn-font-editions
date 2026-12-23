# FONTLOG for Daichin MN

Daichin MN is a modified version of **Caesar Dressing** v1.000 (https://mutno.me/fonts), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Caesar Dressing': released as 'Daichin MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Built from Denis Ignatov's Cyrillic version of the font (https://mutno.me/fonts).


#### `DaichinMN-Regular.ttf` (from `caesar-dressing-cyrillic.ttf`)

Italic: new outlines constructed upright and re-slanted by -11.9 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 126.7, centre y=374.5, x 85..460 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 126.7, centre y=374.5, x 85..460 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 73.0 (= 0.78 x crossbar 93), angle 20 deg, x 105..406 (62% of the crossbar), centre lines cross the stem axis at y=176.3 and y=408.7; white gaps baseline/between/crossbar = (96.7, 154.6, 135.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/caesar.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `DaichinMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Caesar Dressing Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
