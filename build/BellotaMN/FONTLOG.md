# FONTLOG for Bellota MN

Bellota MN is a modified version of **Bellota** v4.001 (https://fonts.google.com/specimen/Bellota), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Bellota MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Light: `Bellota-Light.ttf`
- Light Italic: `Bellota-LightItalic.ttf`
- Italic: `Bellota-Italic.ttf`
- Bold: `Bellota-Bold.ttf`
- Bold Italic: `Bellota-BoldItalic.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `BellotaMN-Regular.ttf` (from `Bellota-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 56.0, centre y=341.5, x 87..710 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 55.0, centre y=250.0, x 77..504 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'uni0440''s terminal: stem width 57.0 ('uni0440' 57.0, deslanted), down to y=-260.0; outer arm edges extended to meet a stem of 'uni0440''s width at y=-6.7; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 43.7 (= 0.78 x crossbar 56), angle 20 deg, x 142..478 (62% of the crossbar), centre lines cross the stem axis at y=187.5 and y=399.2; white gaps baseline/between/crossbar = (103.2, 165.2, 144.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/bellota.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BellotaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Bellota Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
