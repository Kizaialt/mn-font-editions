# FONTLOG for Elastre MN

Elastre MN is a modified version of **Elastre** v1.000 (https://github.com/hofaschen/elastre), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Elastre MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Mega: `Elastre-Mega.ttf`
- Ultra: `Elastre-Ultra.ttf`
- Expressive: `Elastre-SuperExpressive.ttf`
- Mega Expressive: `Elastre-MegaExpressive.ttf`
- Ultra Expressive: `Elastre-UltraExpressive.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
Mega and Ultra are wider, Expressive has deeper ink traps: the maker's own variants of one weight. The Regular is the maker's Super.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ElastreMN-Regular.ttf` (from `Elastre-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 205.0, centre y=896.0, x 227..2097 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 200.0, centre y=640.0, x 205..1624 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 204, x=861, down to y=-512; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 159.9 (= 0.78 x crossbar 205), angle 20 deg, x 406..1532 (62% of the crossbar), centre lines cross the stem axis at y=499.1 and y=1004.1; white gaps baseline/between/crossbar = (209.3, 334.8, 293.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/elastre.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ElastreMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Elastre Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
