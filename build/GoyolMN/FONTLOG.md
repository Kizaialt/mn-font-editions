# FONTLOG for Goyol MN

Goyol MN is a modified version of **Bernardo Moda Contrast** v2.001 (https://www.peter-wiegel.de/Fonts/BernardoModaContrast.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Bernado Moda': released as 'Goyol MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `GoyolMN-Regular.ttf` (from `Bernardo Moda contrast.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 36.0, centre y=692.0, x 165..1994 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 36.0, centre y=287.0, x 109..672 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 157, x=351, down to y=-389; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 28.9 (= 0.78 x crossbar 37), angle 20 deg, x 268..1153 (62% of the crossbar), centre lines cross the stem axis at y=291.9 and y=894.2; white gaps baseline/between/crossbar = (357.3, 571.6, 500.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/bernardocontrast.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `GoyolMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Bernardo Moda Contrast Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
