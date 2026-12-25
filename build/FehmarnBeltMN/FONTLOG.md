# FONTLOG for Fehmarn Belt MN

Fehmarn Belt MN is a modified version of **Fehmarn Belt** v1.005 (https://www.peter-wiegel.de/Fonts/Baltic_Fonts.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Baltic': released as 'Fehmarn Belt MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `FehmarnBeltMN-Regular.ttf` (from `Baltic Belt.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'Ocyr' + bar from En crossbar: thickness 167.0, centre y=349.5, x 121..553 (default); kerning from `Ocyr`; mark anchors from `Ocyr`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 167.0, centre y=349.5, x 121..553 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucyr`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 128.7 (= 0.78 x crossbar 165), angle 20 deg, x 109..391 (62% of the crossbar), centre lines cross the stem axis at y=159.5 and y=359.7; white gaps baseline/between/crossbar = (39.5, 63.3, 55.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/fehmarnbelt.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `FehmarnBeltMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Fehmarn Belt Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
