# FONTLOG for Zamch MN

Zamch MN is a modified version of **Hitchhike One** v1.000 (https://github.com/jovannylemonad/Hitchhike-One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Hitchhike': released as 'Zamch MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Compiled from the UFO source in the maker's repository.


#### `ZamchMN-Regular.ttf` (from `Hitchhike-One.ttf`)

Italic: new outlines constructed upright and re-slanted by 9.1 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 46.4, centre y=339.5, x 133..472 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 42.2, centre y=184.0, x 78..265 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `V`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 56.9 (= 0.78 x crossbar 73), angle 20 deg, x 39..489 (62% of the crossbar), centre lines cross the stem axis at y=74.5 and y=322.8; white gaps baseline/between/crossbar = (117.3, 187.7, 164.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/hitchhike.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZamchMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hitchhike One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
