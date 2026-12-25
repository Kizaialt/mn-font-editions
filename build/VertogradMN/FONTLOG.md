# FONTLOG for Vertograd MN

Vertograd MN is a modified version of **Vertograd** v1.002 (https://github.com/slavonic/Vertograd), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Vertograd MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Repaired № of the original (only the missing-letter box): the character now shows a new glyph, the old one stays unused.
Added « », drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `VertogradMN-Regular.ttf` (from `Vertograd-Regular.ttf`)

- U+04E8 Ө `uni04E8`: put together from 3 parts on 'afii10032'; kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: put together from 3 parts on 'afii10080'; kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning from `afii10037`; mark anchors from `afii10037`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `afii10085`; mark anchors from `afii10085`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'afii10036'; kerning: `afii10036`'s values against digits and punctuation only.

## Method

tools/build_mn.py with tools/families/vertograd.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `VertogradMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Vertograd Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
