# FONTLOG for Udur One MN

Udur One MN is a modified version of **Days One** v1.000 (https://fonts.google.com/specimen/Days+One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Days One': released as 'Udur One MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `UdurOneMN-Regular.ttf` (from `DaysOne-Regular.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 283.0, centre y=716.5, x 253..1479 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 242.0, centre y=548.0, x 239..1093 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'afii10082''s terminal: stem width 346.0 ('afii10082' 346.0, deslanted), down to y=-338.0; outer arm edges extended to meet a stem of 'afii10082''s width at y=11.3; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 220.7 (= 0.78 x crossbar 283), angle 20 deg, x 297..1202 (62% of the crossbar), centre lines cross the stem axis at y=370.1 and y=745.7; white gaps baseline/between/crossbar = (88.0, 140.8, 123.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/daysone.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `UdurOneMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Days One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
