# FONTLOG for Go MN

Go MN is a modified version of **Go** v2.004 (https://fontlibrary.org/en/font/go), released under the BSD 3-Clause License (see LICENSE-BSD.txt). It is renamed so that it never clashes with the original.

BSD 3-Clause License: free to use, change and share; keep the copyright notice.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `Go-Italic.ttf`
- Medium: `Go-Medium.ttf`
- Medium Italic: `Go-Medium-Italic.ttf`
- Bold: `Go-Bold.ttf`
- Bold Italic: `Go-Bold-Italic.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `GoMN-Regular.ttf` (from `Go-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 157.0, centre y=740.0, x 207..1387 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 148.0, centre y=542.5, x 194..944 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 197, x=503, down to y=-395; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 122.5 (= 0.78 x crossbar 157), angle 20 deg, x 250..1000 (62% of the crossbar), centre lines cross the stem axis at y=399.0 and y=845.1; white gaps baseline/between/crossbar = (197.3, 315.7, 276.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/go.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `GoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Go Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
