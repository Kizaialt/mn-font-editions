# FONTLOG for Chill Reunion Round MN

Chill Reunion Round MN is a modified version of **Chill Reunion Round** v2.700 (https://github.com/Warren2060/ChillReunion), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Chill Reunion Round MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Based on Smiley Sans. The Chinese, Japanese and Korean characters are left out: with them the file is 2 MB. No letter was altered.


#### `ChillReunionRoundMN-Regular.ttf` (from `chillreunion.ttf`)

Italic: new outlines constructed upright and re-slanted by 2.9 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'cid00285'; kerning from `cid00285`; mark anchors from `cid00285`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'cid00317'; kerning from `cid00317`; mark anchors from `cid00317`.
- U+04AE Ү `uni04AE`: composite of 'cid00058' (offset 0,0); kerning: Latin `cid00058`'s values via the Latin look-alike of each partner, other partners from `cid00290`; mark anchors from `cid00058`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `cid00322`; mark anchors from `cid00087`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'cid00053'; kerning: `cid00053`'s values against digits and punctuation only (capped: cid00021).

## Method

tools/build_mn.py with tools/families/chillreunion.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ChillReunionRoundMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Chill Reunion Round Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
