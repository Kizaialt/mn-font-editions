# FONTLOG for Khund Suuri MN

Khund Suuri MN is a modified version of **Fundamental Brigade Schwer** v0.000 (https://www.peter-wiegel.de/Fonts/FundamentalBrigade.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Fundamental Brigade': released as 'Khund Suuri MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KhundSuuriMN-Regular.ttf` (from `Fundamental Brigade Schwer.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: 'uni041e' + bar from uni041d crossbar: thickness 122.0, centre y=357.0, x 82..675 (default); kerning from `uni041e`; mark anchors from `uni041e`.
- U+04E9 ө `uni04E9`: 'uni043e' + bar from uni043d crossbar: thickness 101.8, centre y=224.5, x 76..413 (default); kerning from `uni043e`; mark anchors from `uni043e`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 116, x=194, down to y=-138; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 100.6 (= 0.78 x crossbar 129), angle 20 deg, x 89..370 (62% of the crossbar), centre lines cross the stem axis at y=173.6 and y=387.7; white gaps baseline/between/crossbar = (66.9, 107.0, 93.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/fundamentalschwer.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhundSuuriMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Fundamental Brigade Schwer Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
