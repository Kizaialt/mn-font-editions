# FONTLOG for Garamonto Code MN

Garamonto Code MN is a modified version of **Garamonto Code** v1.000 (https://github.com/rizese/garamonto-code), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Garamonto Code MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `GaramontoCode-Italic.ttf`
- Bold: `GaramontoCode-Bold.ttf`
- Bold Italic: `GaramontoCode-BoldItalic.ttf`
- Medium: `GaramontoCode-Medium.ttf`
- Medium Italic: `GaramontoCode-MediumItalic.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The small ч of the Bold is torn in the original; here it is its own Ч in the size of the small letters.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `GaramontoCodeMN-Regular.ttf` (from `GaramontoCode.ttf`)

- U+04E8 Ө `uni04E8`: 'Ocyrillic' + bar from Encyrillic crossbar: thickness 44.0, centre y=325.0, x 60..490 (default); kerning from `Ocyrillic`; mark anchors from `Ocyrillic`.
- U+04E9 ө `uni04E9`: 'ocyrillic' + bar from encyrillic crossbar: thickness 33.0, centre y=200.0, x 104..445 (default); kerning from `ocyrillic`; mark anchors from `ocyrillic`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucyrillic`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from ercyrillic: width 70, x=272, down to y=-285; kerning from `ucyrillic`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 32.2 (= 0.79 x crossbar 41), angle 20 deg, x 113..445 (62% of the crossbar), centre lines cross the stem axis at y=178.9 and y=381.8; white gaps baseline/between/crossbar = (105.4, 168.6, 147.6) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/garamontocode.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `GaramontoCodeMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Garamonto Code Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
