# FONTLOG for Chancery Cursive Inline MN

Chancery Cursive Inline MN is a modified version of **Chancery Cursive Inline** v1.700 (https://github.com/vonglurt/chancerycursive), released under the MIT License (see LICENSE-MIT.txt). It is renamed so that it never clashes with the original.

MIT License (the author also offers the OFL, without a Reserved Font Name).

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `ChanceryCursiveInline-Italic.ttf`
Signs added where the original has none: № « » (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added № « », drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-26 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ChanceryCursiveInlineMN-Regular.ttf` (from `ChanceryCursiveInline-Regular.ttf`)

- U+04E8 Ө `uni04E8`: composite of 'Theta' (offset 0,0); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'uni043E'; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 2 parts on 'uni0422'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/chanceryinline.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ChanceryCursiveInlineMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Chancery Cursive Inline Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
