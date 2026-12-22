# FONTLOG for Zen Kurenaido MN

Zen Kurenaido MN is a modified version of **Zen Kurenaido** v1.001 (https://fonts.google.com/specimen/Zen+Kurenaido), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Zen Kurenaido MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ZenKurenaidoMN-Regular.ttf` (from `ZenKurenaido-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 50.0, centre y=351.0, x 91..537 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 47.0, centre y=204.0, x 71..389 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 47, x=215, down to y=-223; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 39.0 (= 0.78 x crossbar 50), angle 20 deg, x 139..469 (62% of the crossbar), centre lines cross the stem axis at y=182.1 and y=407.9; white gaps baseline/between/crossbar = (115.2, 184.3, 161.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/zenkurenaido.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZenKurenaidoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Zen Kurenaido Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
