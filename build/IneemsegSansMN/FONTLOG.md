# FONTLOG for Ineemseg Sans MN

Ineemseg Sans MN is a modified version of **Smiley Sans** v2.000 (https://github.com/atelier-anchor/smiley-sans), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Smiley': released as 'Ineemseg Sans MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `IneemsegSansMN-Regular.ttf` (from `SmileySans-Oblique.ttf`)

Italic: new outlines constructed upright and re-slanted by 8.0 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 95.0, centre y=374.0, x 102..449 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 91.0, centre y=275.0, x 89..364 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'uni0440''s terminal: stem width 103.5 ('uni0440' 96.8, deslanted), down to y=-230.0; outer arm edges extended to meet a stem of 'uni0440''s width at y=-57.5; stem widened where the join would sit deeper than 0.25 x descender; italic slant 8.0 deg; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 74.1 (= 0.78 x crossbar 95), angle 20 deg, x 47..313 (62% of the crossbar), centre lines cross the stem axis at y=172.5 and y=434.7; white gaps baseline/between/crossbar = (114.6, 183.4, 160.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/smileysans.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `IneemsegSansMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Smiley Sans Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
