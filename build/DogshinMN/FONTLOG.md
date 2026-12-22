# FONTLOG for Dogshin MN

Dogshin MN is a modified version of **Underdog** v1.000 (https://fonts.google.com/specimen/Underdog), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Underdog': released as 'Dogshin MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `DogshinMN-Regular.ttf` (from `Underdog-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 69.4, centre y=352.0, x 92..543 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 60.7, centre y=249.0, x 71..424 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'afii10082''s terminal: stem width 80.2 ('afii10082' 80.2, deslanted), down to y=-221.0; outer arm edges extended to meet a stem of 'afii10082''s width at y=-33.7; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 50.1 (= 0.78 x crossbar 64), angle 20 deg, x 131..463 (62% of the crossbar), centre lines cross the stem axis at y=182.1 and y=402.0; white gaps baseline/between/crossbar = (104.1, 166.5, 145.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/underdog.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `DogshinMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Underdog Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
