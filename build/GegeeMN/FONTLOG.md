# FONTLOG for Gegee MN

Gegee MN is a modified version of **Hangeuljaemin 6.0** v1.000 (https://gongu.copyright.or.kr/gongu/wrt/wrt/view.do?wrtSn=13382163), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of Jae-gahb Park, Min Kim, Yoon Jeong Park and Huang-jia Chen: released as 'Gegee MN'.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `GegeeMN-Regular.ttf` (from `Hangeuljaemin6_TTF.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 50.0, centre y=303.0, x 90..592 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 50.0, centre y=189.5, x 51..439 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'Y' (offset 0,-222); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/jaemin6.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `GegeeMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hangeuljaemin 6.0 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
