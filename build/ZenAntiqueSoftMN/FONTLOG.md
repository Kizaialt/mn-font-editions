# FONTLOG for Zen Antique Soft MN

Zen Antique Soft MN is a modified version of **Zen Antique Soft** v1.001 (https://fonts.google.com/specimen/Zen+Antique+Soft), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Zen Antique Soft MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ZenAntiqueSoftMN-Regular.ttf` (from `ZenAntiqueSoft-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 35.0, centre y=363.0, x 131..651 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 39.0, centre y=236.5, x 99..452 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 107, x=283, down to y=-207; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 30.3 (= 0.78 x crossbar 39), angle 20 deg, x 144..550 (62% of the crossbar), centre lines cross the stem axis at y=208.2 and y=429.6; white gaps baseline/between/crossbar = (118.2, 189.1, 165.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/zenantiquesoft.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZenAntiqueSoftMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Zen Antique Soft Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
