# FONTLOG for Evluuleg Khuree MN

Evluuleg Khuree MN is a modified version of **Hakgyoansim Puzzle Outline** v1.000 (https://copyright.keris.or.kr/wft/fntDwnldView?fntGrpId=GFT202408200000000000010), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of KERIS: released as 'Evluuleg Khuree MN'.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added « » – —, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The new letters are drawn like the font itself: a solid letter in the Black style with a line of 30 units around it.


#### `EvluulegKhureeMN-Regular.ttf` (from `puzzleoutline.ttf`)

- U+04E8 Ө `uni04E8`: composite of 'mn.O' (offset 0,0); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: composite of 'mn.o' (offset 0,0); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'mn.u' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: composite of 'mn.tug' (offset 0,0); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/puzzleoutline.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `EvluulegKhureeMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hakgyoansim Puzzle Outline Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
