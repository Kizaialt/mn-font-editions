# FONTLOG for Laav MN

Laav MN is a modified version of **Pilowlava** v1.002 (https://github.com/chaostreff-flensburg/digital-signage), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Pilowlava': released as 'Laav MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. By Velvetyne; Cyrillic by Maksym Kobuzan. Its Y and У are the same letter, so Ү is made of its V and the stem of its Т.


#### `LaavMN-Regular.ttf` (from `Pilowlava.ttf`)

Italic: new outlines constructed upright and re-slanted by 13.9 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `uni0423`; mark anchors from `V`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'uni0422'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/pilowlava.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `LaavMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Pilowlava Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
