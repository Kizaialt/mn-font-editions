# FONTLOG for Tenuulch MN

Tenuulch MN is a modified version of **Freeride One** v1.000 (https://github.com/jovannylemonad/Freeride-One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Freeride': released as 'Tenuulch MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Compiled from the UFO source in the maker's repository.


#### `TenuulchMN-Regular.ttf` (from `Freeride-One_FreerideOne.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 16.0, centre y=342.0, x 101..541 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 27.6, centre y=236.9, x 84..431 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 14.5 (= 0.81 x crossbar 18), angle 20 deg, x 106..429 (62% of the crossbar), centre lines cross the stem axis at y=183.3 and y=409.7; white gaps baseline/between/crossbar = (131.8, 210.9, 184.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/freeride.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TenuulchMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Freeride One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
