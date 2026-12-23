# FONTLOG for Erkh MN

Erkh MN is a modified version of **KCC-Ahnchangho** v1.001 (https://gongu.copyright.or.kr/gongu/wrt/wrt/view.do?wrtSn=13366248), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of Korea Copyright Commission: released as 'Erkh MN'.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. After the handwriting of Ahn Chang-ho. У and Y are the same looped letter, so Ү ү are its V v with a straight tail.


#### `ErkhMN-Regular.ttf` (from `KCC-Ahnchangho.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'uni043E'; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 3 parts; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 95, x=101, down to y=-327; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/kccahn.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ErkhMN-Regular.ttf` - static font

## Acknowledgements

Original design: the KCC-Ahnchangho Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
