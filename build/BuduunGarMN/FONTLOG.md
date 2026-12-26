# FONTLOG for Buduun Gar MN

Buduun Gar MN is a modified version of **NaniFont** v1.000 (https://github.com/max32002/nanifont), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Buduun Gar MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- ExtraLight: `NaniFont-ExtraLight.ttf`
- Light: `NaniFont-Light.ttf`
- Book: `NaniFont-Regular.ttf`
The Chinese, Japanese and Korean characters are left out of these styles (they are in the Regular); the files would be several megabytes each.
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular of this edition is the maker's Bold; Book is his Regular.
Left out: SemiBold of the original (as heavy as our Regular, which is the maker's Bold).
The Regular file is unchanged.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The Chinese, Japanese and Korean characters are left out: with them the file is 10 to 30 MB. No letter was altered.


#### `BuduunGarMN-Regular.ttf` (from `nanifont.ttf`)

Italic: new outlines constructed upright and re-slanted by -6.2 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 122.7, centre y=346.5, x 115..650 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 117.6, centre y=238.5, x 124..470 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/nanifont.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BuduunGarMN-Regular.ttf` - static font

## Acknowledgements

Original design: the NaniFont Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
