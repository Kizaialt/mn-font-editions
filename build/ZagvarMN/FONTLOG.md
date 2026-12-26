# FONTLOG for Zagvar MN

Zagvar MN is a modified version of **Bernardo Moda** v2.001 (https://www.peter-wiegel.de/Fonts/BernardoModa.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Bernado Moda': released as 'Zagvar MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- SemiBold: `Bernardo Moda Semibold.ttf`
- Bold: `Bernardo Moda Bold.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ZagvarMN-Regular.ttf` (from `Bernardo Moda.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 36.0, centre y=692.0, x 121..1950 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 36.0, centre y=287.0, x 84..647 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 37, x=351, down to y=-389; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 28.9 (= 0.78 x crossbar 37), angle 20 deg, x 305..1116 (62% of the crossbar), centre lines cross the stem axis at y=285.1 and y=898.3; white gaps baseline/between/crossbar = (364.0, 582.5, 509.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/bernardomoda.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZagvarMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Bernardo Moda Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
