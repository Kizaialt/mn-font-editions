# FONTLOG for Khavtan Urvuu MN

Khavtan Urvuu MN is a modified version of **CAT DyFa invers** v1.000 (https://www.peter-wiegel.de/Fonts/CATDyFa.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'CAT DyFa': released as 'Khavtan Urvuu MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KhavtanUrvuuMN-Regular.ttf` (from `CAT_DyFa_invers.ttf`)

- U+04E8 Ө `uni04E8`: put together from 1 parts on 'Ocyril'; kerning from `Ocyril`; mark anchors from `Ocyril`.
- U+04E9 ө `uni04E9`: put together from 1 parts on 'ocyril'; kerning from `ocyril`; mark anchors from `ocyril`.
- U+04AE Ү `uni04AE`: composite of 'Upsilon' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucyril`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'gamma' (offset 0,0); kerning from `ucyril`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 1 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/dyfainvers.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhavtanUrvuuMN-Regular.ttf` - static font

## Acknowledgements

Original design: the CAT DyFa invers Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
