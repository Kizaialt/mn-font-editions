# FONTLOG for Cochineal MN

Cochineal MN is a modified version of **Cochineal** v0.900 (https://ctan.org/pkg/cochineal), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Crimson': released as 'Cochineal MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `CochinealMN-Regular.ttf` (from `Cochineal-Roman.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 45.0, centre y=320.5, x 97..634 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 32.0, centre y=216.0, x 82..421 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 75, x=235, down to y=-221; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 27.3 (= 0.78 x crossbar 35), angle 20 deg, x 125..488 (62% of the crossbar), centre lines cross the stem axis at y=183.6 and y=382.0; white gaps baseline/between/crossbar = (105.9, 169.4, 148.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/cochineal.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `CochinealMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Cochineal Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
