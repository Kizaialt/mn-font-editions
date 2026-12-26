# FONTLOG for Xueluo MN

Xueluo MN is a modified version of **Xueluo** v1.000 (https://github.com/srotn/xueluo-font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Xueluo MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Its letters are Noto Sans SC with snow lying on them, made by the author's own program. The Chinese, Japanese and Korean characters are left out: with them the file is 13 MB. “ ” ‘ ’ and · get normal room around them; the original sets them as wide as a Chinese character. No letter was altered.


#### `XueluoMN-Regular.ttf` (from `xueluo.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'uni043E'; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/xueluo.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `XueluoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Xueluo Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
