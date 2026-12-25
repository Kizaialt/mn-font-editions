# FONTLOG for Zakhia MN

Zakhia MN is a modified version of **Pirogov** v1.100 (https://github.com/silentbay/Pirogov), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Pirogov': released as 'Zakhia MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ZakhiaMN-Regular.ttf` (from `Pirogov.ttf`)

Italic: new outlines constructed upright and re-slanted by 33.1 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 148, centre y=944, x 404..1720; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 174, centre y=515, x 113..1407; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 160, x=135; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 160, x=174, down to y=-520; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'uni0422' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 125.9 (= 0.78 x crossbar 161), angle 20 deg, x -542..592 (62% of the crossbar), centre lines cross the stem axis at y=531.8 and y=1079.4; white gaps baseline/between/crossbar = (258.5, 413.6, 361.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/pirogov.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZakhiaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Pirogov Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
