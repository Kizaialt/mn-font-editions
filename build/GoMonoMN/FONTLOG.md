# FONTLOG for Go Mono MN

Go Mono MN is a modified version of **Go Mono** v2.003 (https://fontlibrary.org/en/font/go-mono), released under the BSD 3-Clause License (see LICENSE-BSD.txt). It is renamed so that it never clashes with the original.

BSD 3-Clause License: free to use, change and share; keep the copyright notice.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `Go-Mono-Italic.ttf`
- Bold: `Go-Mono-Bold.ttf`
- Bold Italic: `Go-Mono-Bold-Italic.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `GoMonoMN-Regular.ttf` (from `Go-Mono.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 124.0, centre y=740.0, x 169..1061 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 124.0, centre y=542.5, x 219..1010 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 198, x=614, down to y=-395; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 95.9 (= 0.78 x crossbar 123), angle 20 deg, x 272..958 (62% of the crossbar), centre lines cross the stem axis at y=401.6 and y=865.0; white gaps baseline/between/crossbar = (225.8, 361.3, 316.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/gomono.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `GoMonoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Go Mono Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
