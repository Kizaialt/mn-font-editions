# FONTLOG for Selenge Sans MN

Selenge Sans MN is a modified version of **Sansation** v1.000 (https://github.com/googlefonts/googlefontdirectory-hg), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME: the original OFL.txt reserves the name 'Sansation' (Copyright (c) 2011 by Bernd Montag, with Reserved Font Name 'Sansation'). A modified version may not use the reserved name, so this edition is released as 'Selenge Sans MN' (files SelengeSansMN-*.ttf) and its font names (family, full, PostScript, unique ID) no longer contain the word 'Sansation'; the original author is credited in the copyright notice and below. NameID 0 (the copyright notice) keeps the original line verbatim, including its Reserved-Font-Name declaration, because the OFL requires the copyright notice to be retained; every other name record is renamed. The unique IDs (nameID 3), identical in all six original files, are made distinct per style.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-10-19 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `SelengeSansMN-Light.ttf` (from `Sansation-Light.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 90.0, centre y=715.0, x 168..1477 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 90.0, centre y=525.0, x 153..1047 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'afii10082''s terminal: stem width 105.0 ('afii10082' 105.0, deslanted), down to y=-380.0; outer arm edges extended to meet a stem of 'afii10082''s width at y=-20.1; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 70.2 (= 0.78 x crossbar 90), angle 20 deg, x 209..876 (62% of the crossbar), centre lines cross the stem axis at y=395.6 and y=849.6; white gaps baseline/between/crossbar = (237.0, 379.2, 331.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

#### `SelengeSansMN-LightItalic.ttf` (from `Sansation-LightItalic.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

Italic: new outlines constructed upright and re-slanted by 11.3 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 90.0, centre y=715.0, x 170..1478 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 90.0, centre y=525.5, x 127..960 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'afii10082''s terminal: stem width 105.2 ('afii10082' 105.2, deslanted), down to y=-380.0; outer arm edges extended to meet a stem of 'afii10082''s width at y=-19.9; italic slant 11.3 deg; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 70.2 (= 0.78 x crossbar 90), angle 20 deg, x 67..734 (62% of the crossbar), centre lines cross the stem axis at y=395.6 and y=849.6; white gaps baseline/between/crossbar = (237.0, 379.2, 331.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

#### `SelengeSansMN-Regular.ttf` (from `Sansation-Regular.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 150.0, centre y=715.0, x 219..1446 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 150.0, centre y=525.0, x 194..1046 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'afii10082''s terminal: stem width 185.0 ('afii10082' 185.0, deslanted), down to y=-380.0; outer arm edges extended to meet a stem of 'afii10082''s width at y=16.5; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 117.0 (= 0.78 x crossbar 150), angle 20 deg, x 256..929 (62% of the crossbar), centre lines cross the stem axis at y=381.2 and y=820.2; white gaps baseline/between/crossbar = (196.5, 314.5, 275.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

#### `SelengeSansMN-Italic.ttf` (from `Sansation-Italic.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

Italic: new outlines constructed upright and re-slanted by 11.3 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 150.0, centre y=715.0, x 221..1447 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 150.0, centre y=525.5, x 159..928 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'afii10082''s terminal: stem width 185.1 ('afii10082' 185.1, deslanted), down to y=-380.0; outer arm edges extended to meet a stem of 'afii10082''s width at y=16.7; italic slant 11.3 deg; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 117.0 (= 0.78 x crossbar 150), angle 20 deg, x 114..787 (62% of the crossbar), centre lines cross the stem axis at y=381.2 and y=820.2; white gaps baseline/between/crossbar = (196.5, 314.5, 275.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

#### `SelengeSansMN-Bold.ttf` (from `Sansation-Bold.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 230.0, centre y=715.0, x 242..1385 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 210.0, centre y=525.0, x 196..1025 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'afii10082''s terminal: stem width 265.0 ('afii10082' 265.0, deslanted), down to y=-380.0; outer arm edges extended to meet a stem of 'afii10082''s width at y=16.5; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 179.4 (= 0.78 x crossbar 230), angle 20 deg, x 206..879 (62% of the crossbar), centre lines cross the stem axis at y=361.2 and y=781.5; white gaps baseline/between/crossbar = (143.3, 229.3, 200.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

#### `SelengeSansMN-BoldItalic.ttf` (from `Sansation-BoldItalic.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

Italic: new outlines constructed upright and re-slanted by 11.3 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 230.0, centre y=715.0, x 245..1383 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 210.0, centre y=525.5, x 178..919 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'afii10082''s terminal: stem width 265.1 ('afii10082' 265.1, deslanted), down to y=-380.0; outer arm edges extended to meet a stem of 'afii10082''s width at y=16.7; italic slant 11.3 deg; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 179.4 (= 0.78 x crossbar 230), angle 20 deg, x 64..737 (62% of the crossbar), centre lines cross the stem axis at y=361.2 and y=781.5; white gaps baseline/between/crossbar = (143.3, 229.3, 200.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/sansation.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SelengeSansMN-Light.ttf` - static font
- `SelengeSansMN-LightItalic.ttf` - static font
- `SelengeSansMN-Regular.ttf` - static font
- `SelengeSansMN-Italic.ttf` - static font
- `SelengeSansMN-Bold.ttf` - static font
- `SelengeSansMN-BoldItalic.ttf` - static font

## Acknowledgements

Original design: the Sansation Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
