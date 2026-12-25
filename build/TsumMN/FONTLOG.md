# FONTLOG for Tsum MN

Tsum MN is a modified version of **Hexin Pixel Font** v1.000 (https://github.com/DWNfonts/Hexin-Pixel-Font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Hexin Pixel Font': released as 'Tsum MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter as wide as a Chinese character; here each letter has its own width and one pixel of space after it. The shapes are unchanged. « » were missing too and are new. The letters go back to k12x8 by Num Kadoma, who allows it: "Unlimited permission is granted to use, copy, and distribute them, with or without modification, either commercially or noncommercially." (https://littlelimit.net/font.htm). The Chinese characters are left out.


#### `TsumMN-Regular.ttf` (from `hexin.ttf`)

- U+04E8 Ө `uni04E8`: composite of 'mn.O' (offset 0,0); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: composite of 'mn.o' (offset 0,0); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'mn.U' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'mn.u' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: composite of 'mn.tug' (offset 0,0); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/hexinpixel.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TsumMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hexin Pixel Font Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
