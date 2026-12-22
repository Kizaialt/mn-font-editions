# FONTLOG for Surguuli MN

Surguuli MN is a modified version of **Helvetia Verbundene** v2.000 (https://fontlibrary.org/en/font/helvetia-verbundene), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Helvetia Verbundene': released as 'Surguuli MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `SurguuliMN-Regular.ttf` (from `helvetia-verbundene.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' merged with a bar (union): thickness 86, centre y=734, x 83..1142; kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' merged with a bar (union): thickness 86, centre y=390, x -59..613; kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: 'V' merged with a straight stem (union) from afii10082: width 95, x=321, down to y=-640; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 95, x=363, down to y=-640; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 101.7 (= 0.50 x crossbar 203), angle 20 deg, x 391..1204 (62% of the crossbar), centre lines cross the stem axis at y=357.1 and y=742.5; white gaps baseline/between/crossbar = (173.2, 277.1, 242.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/helvetiaverbundene.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SurguuliMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Helvetia Verbundene Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
