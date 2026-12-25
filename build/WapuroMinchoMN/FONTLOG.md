# FONTLOG for Wapuro Mincho MN

Wapuro Mincho MN is a modified version of **Wapuro Mincho** v2.001 (https://irori.github.io/wapuro-mincho/), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

Public domain: the maker says so on the font's page and in its README; the jiskan24 bitmaps it is made from are in the public domain too.

## Changelog

### 2026-12-25 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The kanji are left out: with them the file is 4 to 18 MB. The original sets every letter one em wide; here the letters stand 114 units apart. No shape was altered.


#### `WapuroMinchoMN-Regular.ttf` (from `wapuro.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'uni043E'; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 3 parts on 'v'; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 5 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/wapuromincho.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `WapuroMinchoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Wapuro Mincho Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
