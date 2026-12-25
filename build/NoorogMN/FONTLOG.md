# FONTLOG for Noorog MN

Noorog MN is a modified version of **Hakgyoansim Sketchbook** v1.000 (https://copyright.keris.or.kr/wft/fntDwnldView?fntGrpId=GFT202509240000000000005), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of KERIS: released as 'Noorog MN'.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added –, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. И and Й had a hole after them; they now have the same space on the right as Н. No letter shape was altered.


#### `NoorogMN-Regular.ttf` (from `Hakgyoansim_SketchbookR.ttf`)

Italic: new outlines constructed upright and re-slanted by 2.8 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 90.0, centre y=276.5, x 131..519 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 90.0, centre y=116.5, x 125..473 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/sketchbook.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `NoorogMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hakgyoansim Sketchbook Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
