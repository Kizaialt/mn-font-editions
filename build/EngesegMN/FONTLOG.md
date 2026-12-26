# FONTLOG for Engeseg MN

Engeseg MN is a modified version of **LT Cosmetic** v3.000 (https://lyonstype.neocities.org/fonts), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'LT Cosmetic': released as 'Engeseg MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-26 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original draws Y like У; Ү ү are made of its own V v and a straight stem.


#### `EngesegMN-Regular.ttf` (from `LTCosmetic.ttf`)

Italic: new outlines constructed upright and re-slanted by 11.0 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 87.5, centre y=366.0, x 157..575 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 28.5, centre y=227.0, x 97..264 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'mn.U' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'mn.u' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'uni0422'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/ltcosmetic.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `EngesegMN-Regular.ttf` - static font

## Acknowledgements

Original design: the LT Cosmetic Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
