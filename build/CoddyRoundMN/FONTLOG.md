# FONTLOG for Coddy Round MN

Coddy Round MN is a modified version of **Coddy Round** v2.001 (https://github.com/coddytech/coddy-round), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Coddy Round MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Medium: `CoddyRound-Medium.ttf`
- SemiBold: `CoddyRound-SemiBold.ttf`
- Bold: `CoddyRound-Bold.ttf`
- ExtraBold: `CoddyRound-ExtraBold.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `CoddyRoundMN-Regular.ttf` (from `CoddyRound-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 262.0, centre y=717.0, x 236..1526 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 255.0, centre y=540.5, x 230..1168 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'Y' (offset 0,-353); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 202.8 (= 0.78 x crossbar 260), angle 20 deg, x 308..1180 (62% of the crossbar), centre lines cross the stem axis at y=372.9 and y=758.6; white gaps baseline/between/crossbar = (106.2, 169.9, 148.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/coddyround.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `CoddyRoundMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Coddy Round Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
