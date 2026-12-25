# FONTLOG for NyanBlock MN

NyanBlock MN is a modified version of **NyanBlockFont** v0.020 (https://github.com/MCNeko-Forum/NyanBlockFont), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'NyanBlock MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № « », drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `NyanBlockMN-Regular.ttf` (from `NyanBlockFont-Light.ttf`)

Italic: new outlines constructed upright and re-slanted by 4.6 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'u041E'; kerning from `u041E`; mark anchors from `u041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'u043E'; kerning from `u043E`; mark anchors from `u043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `u0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `u0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'u0422'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/nyanblock.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `NyanBlockMN-Regular.ttf` - static font

## Acknowledgements

Original design: the NyanBlockFont Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
