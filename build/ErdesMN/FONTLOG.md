# FONTLOG for Erdes MN

Erdes MN is a modified version of **Chill Inorganic (Tanhei)** v1.000 (https://github.com/Warren2060/ChillTanHei), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Tanhei': released as 'Erdes MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Based on Source Han Sans. The Chinese, Japanese and Korean characters are left out: with them the file is 8 MB. No letter was altered.


#### `ErdesMN-Regular.ttf` (from `inorganic.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'cid00321'; kerning from `cid00321`; mark anchors from `cid00321`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'cid00353'; kerning from `cid00353`; mark anchors from `cid00353`.
- U+04AE Ү `uni04AE`: composite of 'cid00058' (offset 0,0); kerning: Latin `cid00058`'s values via the Latin look-alike of each partner, other partners from `cid00326`; mark anchors from `cid00058`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `cid00358`; mark anchors from `cid00087`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'cid00053'; kerning: `cid00053`'s values against digits and punctuation only (capped: cid00021).

## Method

tools/build_mn.py with tools/families/chillinorganic.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ErdesMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Chill Inorganic (Tanhei) Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
