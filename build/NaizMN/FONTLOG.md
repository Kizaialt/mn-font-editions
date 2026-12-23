# FONTLOG for Naiz MN

Naiz MN is a modified version of **Matias One** v1.000 (https://github.com/jovannylemonad/Matias-One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Matias': released as 'Naiz MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Compiled from the UFO source in the maker's repository.


#### `NaizMN-Regular.ttf` (from `Matias-One.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 100.0, centre y=350.0, x 111..459 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 90.0, centre y=265.0, x 96..384 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 90, x=205, down to y=-170; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 78.0 (= 0.78 x crossbar 100), angle 20 deg, x 86..334 (62% of the crossbar), centre lines cross the stem axis at y=172.6 and y=393.1; white gaps baseline/between/crossbar = (85.9, 137.5, 120.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/matias.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `NaizMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Matias One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
