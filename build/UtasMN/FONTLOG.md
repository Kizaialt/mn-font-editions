# FONTLOG for Utas MN

Utas MN is a modified version of **Armata** v0.970 (https://fontlibrary.org/en/font/armata), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Armata': released as 'Utas MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № – — “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `UtasMN-Regular.ttf` (from `ArmataHL.ttf`)

- U+04E8 Ө `uni04E8`: 'O.cyr' + bar from En crossbar: thickness 36.0, centre y=274.5, x 52..558 (default); kerning from `O.cyr`; mark anchors from `O.cyr`.
- U+04E9 ө `uni04E9`: 'o.cyr' + bar from en crossbar: thickness 41.0, centre y=233.5, x 44..474 (default); kerning from `o.cyr`; mark anchors from `o.cyr`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 28.9 (= 0.78 x crossbar 37), angle 20 deg, x 97..336 (62% of the crossbar), centre lines cross the stem axis at y=149.9 and y=326.6; white gaps baseline/between/crossbar = (91.2, 146.0, 127.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/armatahl.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `UtasMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Armata Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
