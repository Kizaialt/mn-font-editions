# FONTLOG for Mashinka Bambino MN

Mashinka Bambino MN is a modified version of **Mashinka Bambino Print** v1.200 (https://github.com/fishkavobla/mashinka-font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Mashinka Bambino MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `MashinkaBambinoMN-Regular.ttf` (from `MashinkaBambinoPrint.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'uni043E'; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning from `uni0423`; mark anchors from `uni0423`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `uni0443`; mark anchors from `uni0443`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'uni0422'; kerning: `uni0422`'s values against digits and punctuation only.

## Method

tools/build_mn.py with tools/families/mashinkabambino.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `MashinkaBambinoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Mashinka Bambino Print Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
