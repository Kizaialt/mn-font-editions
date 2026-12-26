# FONTLOG for Libre Caslon Text MN

Libre Caslon Text MN is a modified version of **Libre Caslon Text Cyrillic** v1.203 (https://github.com/alexburba/Libre-Caslon-Cyrillic), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Libre Caslon Text MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `LibreCaslonTextCyrillic-Italic.otf`
- Bold: `LibreCaslonTextCyrillic-Bold.otf`
Signs added where the original has none: № (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `LibreCaslonTextMN-Regular.ttf` (from `LibreCaslonTextCyrillic-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 40.0, centre y=385.0, x 118..718 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 39.0, centre y=265.0, x 98..518 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 95, x=285, down to y=-250; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 31.2 (= 0.78 x crossbar 40), angle 20 deg, x 150..607 (62% of the crossbar), centre lines cross the stem axis at y=224.0 and y=456.2; white gaps baseline/between/crossbar = (124.4, 199.0, 174.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/librecaslontext.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `LibreCaslonTextMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Libre Caslon Text Cyrillic Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
