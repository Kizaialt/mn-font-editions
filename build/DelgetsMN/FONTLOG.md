# FONTLOG for Delgets MN

Delgets MN is a modified version of **Tokeely Brookings** v2.001 (https://www.peter-wiegel.de/Fonts/Tokeely_Brookings.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Tokeely Brookings': released as 'Delgets MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. A few rare signs had a broken width of about 64 000 units in the original; they now have a normal one. No letter was altered.


#### `DelgetsMN-Regular.ttf` (from `Tokeely_Brookings.ttf`)

Removed the optional per-glyph device tables `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 100.0, centre y=250.0, x 150..550 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 100.0, centre y=250.0, x 150..550 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 78.0 (= 0.78 x crossbar 100), angle 20 deg, x 164..536 (62% of the crossbar), centre lines cross the stem axis at y=133.8 and y=256.3; white gaps baseline/between/crossbar = (24.6, 39.4, 34.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/tokeely.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `DelgetsMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Tokeely Brookings Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
