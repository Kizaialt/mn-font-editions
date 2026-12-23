# FONTLOG for Amttan MN

Amttan MN is a modified version of **Ditasweet One** v1.000 (https://github.com/jovannylemonad/Ditasweet-One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Ditasweet': released as 'Amttan MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Compiled from the UFO source in the maker's repository.


#### `AmttanMN-Regular.ttf` (from `Ditasweet-One.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 10.0, centre y=350.0, x 115..675 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 10.0, centre y=240.0, x 108..462 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 100, x=240, down to y=-220; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 7.8 (= 0.78 x crossbar 10), angle 20 deg, x 137..453 (62% of the crossbar), centre lines cross the stem axis at y=201.3 and y=432.9; white gaps baseline/between/crossbar = (139.6, 223.3, 195.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/ditasweet.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `AmttanMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Ditasweet One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
