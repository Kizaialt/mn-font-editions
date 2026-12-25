# FONTLOG for Zarlal MN

Zarlal MN is a modified version of **Hakgyoansim Allimjang** v1.000 (https://copyright.keris.or.kr/wft/fntDwnldView?fntGrpId=GFT202408200000000000007), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of KERIS: released as 'Zarlal MN'.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added « » – —, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Its small з was drawn the wrong way round, like the Latin ɛ: here it is turned over. Nothing else was altered.


#### `ZarlalMN-Regular.ttf` (from `allimjangb.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 165.0, centre y=385.0, x 115..695 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 160.0, centre y=280.0, x 110..566 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'uni0422'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/allimjang.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZarlalMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hakgyoansim Allimjang Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
