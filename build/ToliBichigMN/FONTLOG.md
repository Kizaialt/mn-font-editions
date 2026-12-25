# FONTLOG for Toli Bichig MN

Toli Bichig MN is a modified version of **Erya Mincho** v1.000 (https://github.com/Kaohaaa/EryaMincho), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Erya Mincho': released as 'Toli Bichig MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № –, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ToliBichigMN-Regular.ttf` (from `EryaMincho.ttf`)

- U+04AE Ү `uni04AE`: composite of 'uni0059' (offset 0,0); kerning: Latin `uni0059`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `uni0059`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (58.8235294117647 units), 9 rows from y=411.7647058823529; kerning from `uni0443`; mark anchors from `uni0076`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (58.8235294117647 units), 10 rows from y=588.2352941176471; kerning: `uni0054`'s values against digits and punctuation only (capped: uni0034).

## Method

tools/build_mn.py with tools/families/eryamincho.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ToliBichigMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Erya Mincho Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
