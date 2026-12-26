# FONTLOG for Inconsolata LGC MN

Inconsolata LGC MN is a modified version of **Inconsolata LGC** v1.200 (https://fontlibrary.org/en/font/inconsolata-lgc), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Inconsolata LGC MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `Inconsolata-LGC-Italic.otf`
- Bold: `Inconsolata-LGC-Bold.otf`
- Bold Italic: `Inconsolata-LGC-BoldItalic.otf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `InconsolataLGCMN-Regular.ttf` (from `Inconsolata-LGC.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 71.0, centre y=368.5, x 86..527 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 69.0, centre y=270.0, x 104..512 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 87, x=306, down to y=-198; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 57.7 (= 0.78 x crossbar 74), angle 20 deg, x 140..458 (62% of the crossbar), centre lines cross the stem axis at y=194.6 and y=427.5; white gaps baseline/between/crossbar = (107.2, 171.4, 150.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/inconsolatalgc.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `InconsolataLGCMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Inconsolata LGC Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
