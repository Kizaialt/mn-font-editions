# FONTLOG for Eurofurence MN

Eurofurence MN is a modified version of **eurofurence** v4.000 (https://packages.debian.org/sid/fonts-eurofurence), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Eurofurence MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `EurofurenceMN-Regular.ttf` (from `eurof55.ttf`)

Removed the optional per-glyph device tables `hdmx` (they have no entries for the new glyphs; renderers compute these values themselves).

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 145.0, centre y=726.5, x 123..1427 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 145.0, centre y=508.5, x 123..991 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 146, x=558, down to y=-436; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 113.1 (= 0.78 x crossbar 145), angle 20 deg, x 241..873 (62% of the crossbar), centre lines cross the stem axis at y=384.4 and y=839.8; white gaps baseline/between/crossbar = (209.4, 335.0, 293.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/eurofurence.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `EurofurenceMN-Regular.ttf` - static font

## Acknowledgements

Original design: the eurofurence Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
