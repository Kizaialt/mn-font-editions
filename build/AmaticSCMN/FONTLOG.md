# FONTLOG for Amatic SC MN

Amatic SC MN is a modified version of **Amatic SC** v2.505 (https://fonts.google.com/specimen/Amatic+SC), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Amatic SC MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Bold: `AmaticSC-Bold.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-10-13 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `AmaticSCMN-Regular.ttf` (from `AmaticSC-Regular.ttf`)

Italic: new outlines constructed upright and re-slanted by -2.1 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 21.2, centre y=373.0, x 77..287 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 26.5, centre y=322.0, x 75..271 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 30, x=172; kerning from `uni0443`; mark anchors from `v`.

## Method

tools/build_mn.py with tools/families/amaticsc.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `AmaticSCMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Amatic SC Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
