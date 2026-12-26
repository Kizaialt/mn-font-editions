# FONTLOG for Khevlel MN

Khevlel MN is a modified version of **Caslon Black** v1.000 (https://fontforge.org/archive/sfds/), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Khevlel MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Book: `CaslonBold.ttf`
- Light: `CaslonRoman.ttf`
The Chinese, Japanese and Korean characters are left out of these styles (they are in the Regular); the files would be several megabytes each.
Line height is that of the Regular in every style. The embedding flag is 0.
The original Roman has its own Ө ө Ү ү ₮ (ө is drawn as a tall theta): they are kept unencoded, new ones take their place. Ж Й й stood too far from the next letter and are spaced like the others. The Regular of this edition is the maker's Caslon Black: Book is his Caslon Bold, Light his Caslon Roman.
Left out: Regular Italic of the original (uneven spacing of the Cyrillic letters in the original).
The Regular file is unchanged.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. George Williams's Caslon, compiled from his FontForge source.


#### `KhevlelMN-Regular.ttf` (from `Caslon-Black.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 29.0, centre y=325.0, x 97..701 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 23.0, centre y=231.5, x 94..478 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 106, x=254, down to y=-147; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 36.8 (= 0.78 x crossbar 47), angle 20 deg, x 167..616 (62% of the crossbar), centre lines cross the stem axis at y=194.4 and y=382.3; white gaps baseline/between/crossbar = (93.0, 148.8, 130.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/caslonblack.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhevlelMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Caslon Black Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
