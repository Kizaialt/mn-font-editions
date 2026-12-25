# FONTLOG for Zurvas MN

Zurvas MN is a modified version of **Gochi Hand** v1.000 (https://mutno.me/fonts), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Gochi': released as 'Zurvas MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Built from Denis Ignatov's Cyrillic version of the font (https://mutno.me/fonts).


#### `ZurvasMN-Regular.ttf` (from `gochi-hand-cyrillic.ttf`)

Italic: new outlines constructed upright and re-slanted by -4.4 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 184.1, centre y=403.5, x 163..1080 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 218.6, centre y=361.5, x 201..908 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 216, x=572, down to y=-670; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 139.0 (= 0.78 x crossbar 178), angle 20 deg, x 172..772 (62% of the crossbar), centre lines cross the stem axis at y=182.6 and y=486.2; white gaps baseline/between/crossbar = (97.3, 155.7, 136.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/gochihand.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZurvasMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Gochi Hand Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
