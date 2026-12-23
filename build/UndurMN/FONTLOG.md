# FONTLOG for Undur MN

Undur MN is a modified version of **Kazmann Sans One** v1.000 (https://github.com/jovannylemonad/Kazmann-Sans-One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Kazmann Sans': released as 'Undur MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Compiled from the UFO source in the maker's repository.


#### `UndurMN-Regular.ttf` (from `Kazmann-Sans-One.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 60.0, centre y=350.0, x 80..240 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 60.0, centre y=200.0, x 70..210 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 60, x=126, down to y=-200; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 46.8 (= 0.78 x crossbar 60), angle 20 deg, x 46..194 (62% of the crossbar), centre lines cross the stem axis at y=173.5 and y=417.8; white gaps baseline/between/crossbar = (121.6, 194.5, 170.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/kazmann.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `UndurMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Kazmann Sans One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
