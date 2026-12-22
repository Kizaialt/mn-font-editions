# FONTLOG for Khuree One MN

Khuree One MN is a modified version of **Stalinist One** v3.004 (https://fonts.google.com/specimen/Stalinist+One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Stalinist': released as 'Khuree One MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KhureeOneMN-Regular.ttf` (from `StalinistOne-Regular.ttf`)

Italic: new outlines constructed upright and re-slanted by -10.1 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 142.0, centre y=350.0, x 230..1008 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 122.7, centre y=265.0, x 215..870 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'afii10082''s terminal: stem width 250.0 ('afii10082' 250.0, deslanted), down to y=-170.0; outer arm edges extended to meet a stem of 'afii10082''s width at y=7.0; italic slant -10.1 deg; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 88.9 (= 0.35 x crossbar 254), angle 15 deg, x 258..983 (62% of the crossbar), centre lines cross the stem axis at y=160.0 and y=279.2; white gaps baseline/between/crossbar = (16.9, 27.1, 23.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/stalinistone.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhureeOneMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Stalinist One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
