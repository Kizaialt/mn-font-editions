# FONTLOG for Zuulun MN

Zuulun MN is a modified version of **ChillRoundM** v1.000 (https://github.com/Warren2060/ChillRound), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'ChillRoundM': released as 'Zuulun MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ZuulunMN-Regular.ttf` (from `ChillRoundM.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 85.0, centre y=351.0, x 89..640 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 79.0, centre y=246.5, x 87..451 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 90, x=250, down to y=-202; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 67.1 (= 0.78 x crossbar 86), angle 20 deg, x 133..463 (62% of the crossbar), centre lines cross the stem axis at y=183.5 and y=395.4; white gaps baseline/between/crossbar = (87.9, 140.6, 123.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/chillround.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZuulunMN-Regular.ttf` - static font

## Acknowledgements

Original design: the ChillRoundM Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
