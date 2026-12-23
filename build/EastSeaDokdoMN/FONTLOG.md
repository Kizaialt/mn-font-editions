# FONTLOG for East Sea Dokdo MN

East Sea Dokdo MN is a modified version of **East Sea Dokdo** v1.000 (https://mutno.me/fonts), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'East Sea Dokdo MN' so it never clashes with the original.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Built from Denis Ignatov's Cyrillic version of the font (https://mutno.me/fonts).


#### `EastSeaDokdoMN-Regular.ttf` (from `east-sea-dokdo-cyrillic.ttf`)

Italic: new outlines constructed upright and re-slanted by 10.4 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 51.6 (= 0.78 x crossbar 66), angle 20 deg, x 52..283 (62% of the crossbar), centre lines cross the stem axis at y=48.1 and y=185.3; white gaps baseline/between/crossbar = (51.5, 82.4, 72.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/eastseadokdo.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `EastSeaDokdoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the East Sea Dokdo Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
