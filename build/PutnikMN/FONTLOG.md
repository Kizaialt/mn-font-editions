# FONTLOG for Putnik MN

Putnik MN is a modified version of **Putnik** v1.022 (https://github.com/la-ninpre/Putnik), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Putnik MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № « » – — “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `PutnikMN-Regular.ttf` (from `Putnik.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'uni043E'; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning from `uni0423`; mark anchors from `uni0423`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `uni0443`; mark anchors from `uni0443`.
- U+20AE ₮ `uni20AE`: put together from 2 parts on 'uni0422'; kerning: `uni0422`'s values against digits and punctuation only.

## Method

tools/build_mn.py with tools/families/putnik.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `PutnikMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Putnik Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
