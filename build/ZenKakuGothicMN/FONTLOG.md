# FONTLOG for Zen Kaku Gothic MN

Zen Kaku Gothic MN is a modified version of **Zen Kaku Gothic New** v1.002 (https://fonts.google.com/specimen/Zen+Kaku+Gothic+New), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Zen Kaku Gothic MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Light: `ZenKakuGothicNew-Light.ttf`
- Medium: `ZenKakuGothicNew-Medium.ttf`
- Bold: `ZenKakuGothicNew-Bold.ttf`
- Black: `ZenKakuGothicNew-Black.ttf`
The Chinese, Japanese and Korean characters are left out of these styles (they are in the Regular); the files would be several megabytes each.
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ZenKakuGothicMN-Regular.ttf` (from `ZenKakuGothicNew-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 58.0, centre y=351.0, x 79..654 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 56.0, centre y=243.0, x 78..461 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 61, x=243, down to y=-208; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 45.2 (= 0.78 x crossbar 58), angle 20 deg, x 137..462 (62% of the crossbar), centre lines cross the stem axis at y=190.0 and y=409.2; white gaps baseline/between/crossbar = (106.9, 171.1, 149.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/zenkakugothicnew.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZenKakuGothicMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Zen Kaku Gothic New Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
