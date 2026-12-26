# FONTLOG for Kaisei Tokumin MN

Kaisei Tokumin MN is a modified version of **Kaisei Tokumin** v5.003 (https://fonts.google.com/specimen/Kaisei+Tokumin), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Kaisei Tokumin MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Medium: `KaiseiTokumin-Medium.ttf`
- Bold: `KaiseiTokumin-Bold.ttf`
- ExtraBold: `KaiseiTokumin-ExtraBold.ttf`
The Chinese, Japanese and Korean characters are left out of these styles (they are in the Regular); the files would be several megabytes each.
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `KaiseiTokuminMN-Regular.ttf` (from `KaiseiTokumin-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'Ocy' + bar from Ency crossbar: thickness 46.0, centre y=368.0, x 107..723 (default); kerning from `Ocy`; mark anchors from `Ocy`.
- U+04E9 ө `uni04E9`: 'ocy' + bar from ency crossbar: thickness 32.0, centre y=267.5, x 95..528 (default); kerning from `ocy`; mark anchors from `ocy`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucy`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from ercy: width 92, x=296, down to y=-120; kerning from `ucy`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 20.0 (= 0.77 x crossbar 26), angle 20 deg, x 137..555 (62% of the crossbar), centre lines cross the stem axis at y=211.2 and y=436.7; white gaps baseline/between/crossbar = (127.6, 204.2, 178.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/kaiseitokumin.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KaiseiTokuminMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Kaisei Tokumin Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
