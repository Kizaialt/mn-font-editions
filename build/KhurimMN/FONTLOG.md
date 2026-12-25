# FONTLOG for Khurim MN

Khurim MN is a modified version of **Civil Manuscript** v1.000 (https://github.com/StefanPeev/civilmanuscript), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Civil Manuscript': released as 'Khurim MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added « » – —, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Compiled from the UFO source in the makers' repository. ү is the font's own v with the straight tail of its р (у has a looped tail); Ү is its own V on a stem.


#### `KhurimMN-Regular.ttf` (from `civil.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'uni043E'; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'uni0422'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/civil.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhurimMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Civil Manuscript Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
