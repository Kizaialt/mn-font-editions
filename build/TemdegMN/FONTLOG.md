# FONTLOG for Temdeg MN

Temdeg MN is a modified version of **Marginalis** v1.002 (https://github.com/Bloorgard/marginalis), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Marginalis': released as 'Temdeg MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Bold: `Marginalis-Bold.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TemdegMN-Regular.ttf` (from `Marginalis-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 110.0, centre y=350.0, x 110..687 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni041E' + bar from uni041D crossbar: thickness 110.0, centre y=350.0, x 110..687 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'Y' (offset 0,0); kerning from `uni0423`; mark anchors from `V`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 85.8 (= 0.78 x crossbar 110), angle 20 deg, x 108..460 (62% of the crossbar), centre lines cross the stem axis at y=179.5 and y=382.5; white gaps baseline/between/crossbar = (69.8, 111.7, 97.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/marginalis.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TemdegMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Marginalis Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
