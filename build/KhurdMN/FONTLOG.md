# FONTLOG for Khurd MN

Khurd MN is a modified version of **Rueck** v1.002 (https://www.peter-wiegel.de/Fonts/RuEck.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Khurd MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KhurdMN-Regular.ttf` (from `Rueck right.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

Italic: new outlines constructed upright and re-slanted by 12.0 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'Ocyril' + bar from En crossbar: thickness 121.0, centre y=302.5, x 144..498 (default); kerning from `Ocyril`; mark anchors from `Ocyril`.
- U+04E9 ө `uni04E9`: 'ocyril' + bar from en crossbar: thickness 96.0, centre y=242.0, x 119..403 (default); kerning from `ocyril`; mark anchors from `ocyril`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucyril`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `ucyril`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 89.1 (= 0.78 x crossbar 114), angle 20 deg, x 108..403 (62% of the crossbar), centre lines cross the stem axis at y=148.3 and y=317.2; white gaps baseline/between/crossbar = (46.3, 74.0, 64.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/rueck.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhurdMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Rueck Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
