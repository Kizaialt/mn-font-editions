# FONTLOG for Dalavch MN

Dalavch MN is a modified version of **Hakgyoansim Nalgae** v1.000 (https://copyright.keris.or.kr/wft/fntDwnldView?fntGrpId=GFT202510270000000000003), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of KERIS: released as 'Dalavch MN'.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added –, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The stem of its ч, which went below the line, now ends on it. Nothing else was altered.


#### `DalavchMN-Regular.ttf` (from `nalgae.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 72.3, centre y=217.0, x 107..546 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 68.3, centre y=136.5, x 96..411 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'uni0422'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/nalgae.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `DalavchMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hakgyoansim Nalgae Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
