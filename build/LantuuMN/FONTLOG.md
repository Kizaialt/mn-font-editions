# FONTLOG for Lantuu MN

Lantuu MN is a modified version of **Doergon** v1.000 (https://www.peter-wiegel.de/Fonts/Doergon.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Doergon': released as 'Lantuu MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. A few rare signs had a broken width of about 64 000 units in the original; they now have a normal one. No letter was altered.


#### `LantuuMN-Regular.ttf` (from `Doergon.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 295.0, centre y=787.5, x 176..987 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 295.0, centre y=787.5, x 176..987 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 280.0 (= 0.62 x crossbar 450), angle 20 deg, x 285..1056 (62% of the crossbar), centre lines cross the stem axis at y=353.9 and y=747.2; white gaps baseline/between/crossbar = (59.6, 95.3, 83.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/doergon.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `LantuuMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Doergon Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
