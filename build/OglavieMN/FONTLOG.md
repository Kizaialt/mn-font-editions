# FONTLOG for Oglavie MN

Oglavie MN is a modified version of **Oglavie** v1.001 (https://github.com/slavonic/Oglavie), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Oglavie MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `OglavieMN-Regular.ttf` (from `Oglavie-Regular.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'afii10032'; kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'afii10080'; kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning from `uni0423`; mark anchors from `uni0423`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `uni0443`; mark anchors from `uni0443`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'afii10036'; kerning: `afii10036`'s values against digits and punctuation only.

## Method

tools/build_mn.py with tools/families/oglavie.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `OglavieMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Oglavie Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
