# FONTLOG for Cathisma MN

Cathisma MN is a modified version of **Cathisma** v1.001 (https://github.com/slavonic/Cathisma), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Cathisma MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original has no Я я, only a crossed box in their place: they were put together from its own Р and К, mirrored.


#### `CathismaMN-Regular.ttf` (from `Cathisma-Regular.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'afii10032'; kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'afii10080'; kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning from `uni0423`; mark anchors from `uni0423`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `uni0443`; mark anchors from `uni0443`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'afii10036'; kerning: `afii10036`'s values against digits and punctuation only.

## Method

tools/build_mn.py with tools/families/cathisma.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `CathismaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Cathisma Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
