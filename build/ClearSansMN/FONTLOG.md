# FONTLOG for Clear Sans MN

Clear Sans MN is a modified version of **Clear Sans** v1.000 (https://fontlibrary.org/en/font/clear-sans), released under the Apache License 2.0 (see LICENSE-Apache.txt). It is renamed so that it never clashes with the original.

Apache License 2.0: free to use, change and share; keep the notices.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `ClearSans-Italic.ttf`
- Bold: `ClearSans-Bold.ttf`
- Bold Italic: `ClearSans-BoldItalic.ttf`
- Thin: `ClearSans-Thin.ttf`
- Light: `ClearSans-Light.ttf`
- Medium: `ClearSans-Medium.ttf`
- Medium Italic: `ClearSans-MediumItalic.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ClearSansMN-Regular.ttf` (from `ClearSans-Regular.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 168.0, centre y=692.0, x 217..1147 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 139.0, centre y=524.0, x 207..950 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 172, x=503, down to y=-395; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 130.3 (= 0.78 x crossbar 167), angle 20 deg, x 250..934 (62% of the crossbar), centre lines cross the stem axis at y=366.4 and y=781.5; white gaps baseline/between/crossbar = (172.8, 276.4, 241.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/clearsans.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ClearSansMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Clear Sans Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
