# FONTLOG for Zakhidal MN

Zakhidal MN is a modified version of **NanumBarunpen** v1.000 (https://hangeul.naver.com/font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of NAVER: released as 'Zakhidal MN'.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ZakhidalMN-Regular.ttf` (from `NanumBarunpenB.ttf`)

- U+04E8 Ө `uni04E8`: '_1035' + bar from _1034 crossbar: thickness 85.0, centre y=340.5, x 89..426 (default); kerning from `_1035`; mark anchors from `_1035`.
- U+04E9 ө `uni04E9`: '_1068' + bar from _1067 crossbar: thickness 79.0, centre y=182.5, x 85..365 (default); kerning from `_1068`; mark anchors from `_1068`.
- U+04AE Ү `uni04AE`: composite of '_58' (offset 0,0); kerning: Latin `_58`'s values via the Latin look-alike of each partner, other partners from `_1040`; mark anchors from `_58`.
- U+04AF ү `uni04AF`: '_87' merged with a straight stem (union) from _1070: width 88, x=229, down to y=-270; kerning from `_1073`; mark anchors from `_87`.
- U+20AE ₮ `uni20AE`: '_53' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 65.9 (= 0.78 x crossbar 84), angle 20 deg, x 87..362 (62% of the crossbar), centre lines cross the stem axis at y=123.7 and y=385.3; white gaps baseline/between/crossbar = (119.6, 191.4, 167.5) (default); kerning: `_53`'s values against digits and punctuation only (capped: ).

## Method

tools/build_mn.py with tools/families/barunpen.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZakhidalMN-Regular.ttf` - static font

## Acknowledgements

Original design: the NanumBarunpen Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
