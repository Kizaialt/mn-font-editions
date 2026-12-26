# FONTLOG for Pixelify Sans MN

Pixelify Sans MN is a modified version of **Pixelify Sans** v1.000 (https://fonts.google.com/specimen/Pixelify+Sans), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Pixelify Sans MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Medium: `pixelifysans-500.ttf`
- SemiBold: `pixelifysans-600.ttf`
- Bold: `pixelifysans-700.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
In the original У is drawn exactly like Y; here it has the shape of the font's own у, as in the Regular. Static instances of the variable font on Google Fonts.
The Regular file is unchanged.

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `PixelifySansMN-Regular.ttf` (from `PixelifySans-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'O' + bar from uni041D crossbar: thickness 99.0, centre y=309.5, x 110..474 (default); kerning from `O`; mark anchors from `O`.
- U+04E9 ө `uni04E9`: 'o' + bar from uni043D crossbar: thickness 100.0, centre y=219.0, x 110..474 (default); kerning from `o`; mark anchors from `o`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 101, x=282, down to y=-188; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 78.0 (= 0.78 x crossbar 100), angle 20 deg, x 148..436 (62% of the crossbar), centre lines cross the stem axis at y=127.2 and y=282.7; white gaps baseline/between/crossbar = (45.3, 72.4, 63.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

### 2026-12-25 - У told apart from Ү

- U+0423 У `uni0423`: the original draws it exactly like Y, so У and Ү could not be told apart. It now has the shape of the font's own у, raised by two pixels to the height of the capitals (`tools/fix_pixelify.py`). Width and kerning are unchanged. This is the only original letter that was altered.

## Method

tools/build_mn.py with tools/families/pixelifysans.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `PixelifySansMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Pixelify Sans Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
