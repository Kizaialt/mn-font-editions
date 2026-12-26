# FONTLOG for Zuraas MN

Zuraas MN is a modified version of **Nubistria Sans** v0.900 (https://github.com/takushun-wu/nubistria-sans), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Nubistria Sans': released as 'Zuraas MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-26 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Based on WenYuan Sans and Source Han Sans. The Chinese, Japanese and Korean characters are left out: with them the file is 40 MB. No letter was altered.


#### `ZuraasMN-Regular.ttf` (from `nubistria.ttf`)

- U+04E8 Ө `uni04E8`: put together from 1 parts; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 1 parts; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 1 parts; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/nubistria.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZuraasMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Nubistria Sans Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
