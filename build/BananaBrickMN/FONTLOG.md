# FONTLOG for Banana Brick MN

Banana Brick MN is a modified version of **Banana Brick** v4.000 (https://fontlibrary.org/en/font/banana-brick), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Banana Brick MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `BananaBrickMN-Regular.ttf` (from `BBrick.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 113.6, centre y=319.5, x 142..557 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 113.6, centre y=319.5, x 142..557 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'Y' (offset 0,0); kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 115.7 (= 0.58 x crossbar 199), angle 15.0 deg, x 149..540 (62% of the crossbar), centre lines cross the stem axis at y=136.2 and y=294.3; white gaps baseline/between/crossbar = (24.0, 38.3, 33.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/bananabrick.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BananaBrickMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Banana Brick Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
