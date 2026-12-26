# FONTLOG for Bichmel MN

Bichmel MN is a modified version of **TT2020 Style B** v0.100 (https://fontlibrary.org/en/font/tt2020-style-b), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'TT2020': released as 'Bichmel MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `TT2020StyleB-Italic.ttf`
Signs added where the original has none: № (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 260 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original's own Ө ө (ө is drawn as a tall theta) are kept unencoded as uni04E8.orig, uni04E9.orig; new ones take their place. No other glyph was altered.


#### `BichmelMN-Regular.ttf` (from `TT2020StyleB-Regular.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'cyr_O'; kerning from `cyr_O`; mark anchors from `cyr_O`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'cyr_o'; kerning from `cyr_o`; mark anchors from `cyr_o`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `cyr_U`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `cyr_u`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/tt2020b.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BichmelMN-Regular.ttf` - static font

## Acknowledgements

Original design: the TT2020 Style B Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
