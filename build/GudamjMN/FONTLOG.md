# FONTLOG for Gudamj MN

Gudamj MN is a modified version of **Kanalisirung** v1.000 (https://www.peter-wiegel.de/Fonts/Kanalisirung.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Kanalisirung': released as 'Gudamj MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `GudamjMN-Regular.ttf` (from `Kanalisirung.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 95.0, centre y=396.0, x 98..390 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 95.0, centre y=396.0, x 98..390 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 74.9 (= 0.78 x crossbar 96), angle 20 deg, x 122..352 (62% of the crossbar), centre lines cross the stem axis at y=202.0 and y=451.5; white gaps baseline/between/crossbar = (106.2, 169.9, 148.6) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/kanalisirung.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `GudamjMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Kanalisirung Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
