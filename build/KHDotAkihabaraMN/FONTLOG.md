# FONTLOG for KH Dot Akihabara MN

KH Dot Akihabara MN is a modified version of **KH Dot Akihabara 16** v9.000 (http://jikasei.me/font/kh-dotfont/), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'KH Dot Akihabara MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The kanji are left out: with them the file is 4 to 18 MB. The original sets every Cyrillic letter one em wide; here each letter has one free pixel on either side, and the Latin letters are the font's own wide ones, so both scripts match. The pixels are not changed. « » and the middle dot were missing and are drawn on the same grid; № was a small thin sign that read as Na and is drawn again.


#### `KHDotAkihabaraMN-Regular.ttf` (from `khakiba16.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (64 units), 12 rows from y=752; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (64 units), 8 rows from y=496; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (64 units), 10 rows from y=496; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (64 units), 12 rows from y=752; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/khakihabara.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KHDotAkihabaraMN-Regular.ttf` - static font

## Acknowledgements

Original design: the KH Dot Akihabara 16 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
