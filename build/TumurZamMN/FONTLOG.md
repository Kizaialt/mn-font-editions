# FONTLOG for Tumur Zam MN

Tumur Zam MN is a modified version of **KKBahn** v1.003 (https://www.peter-wiegel.de/Fonts/KKBahn.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'KKBahn': released as 'Tumur Zam MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TumurZamMN-Regular.ttf` (from `KKBahn.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 70.0, centre y=300.0, x 65..225 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 63.0, centre y=190.0, x 60..180 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 2 parts on 'v'; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 54.6 (= 0.78 x crossbar 70), angle 20 deg, x 74..216 (62% of the crossbar), centre lines cross the stem axis at y=145.5 and y=348.3; white gaps baseline/between/crossbar = (90.5, 144.8, 126.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/kkbahn.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TumurZamMN-Regular.ttf` - static font

## Acknowledgements

Original design: the KKBahn Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
