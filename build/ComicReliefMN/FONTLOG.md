# FONTLOG for Comic Relief MN

Comic Relief MN is a modified version of **Comic Relief** v1.200 (https://fonts.google.com/specimen/Comic+Relief), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Comic Relief MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Bold: `ComicRelief-Bold.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
In the original Bold о and ю run into the next letter; here they have the white of the Latin o.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ComicReliefMN-Regular.ttf` (from `ComicRelief-Regular.ttf`)

Contour direction: the original's outlines of `I`, `T`, `V`, `afii10031`, `afii10032`, `afii10079`, `afii10080`, `afii10082`, `v` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

Italic: new outlines constructed upright and re-slanted by 1.5 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 209.0, centre y=724.5, x 235..1434 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 192.6, centre y=500.0, x 186..874 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 196, x=654; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 195, x=517, down to y=-571; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 150.4 (= 0.78 x crossbar 193), angle 20 deg, x 363..1199 (62% of the crossbar), centre lines cross the stem axis at y=365.3 and y=818.5; white gaps baseline/between/crossbar = (183.2, 293.2, 256.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/comicrelief.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ComicReliefMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Comic Relief Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
