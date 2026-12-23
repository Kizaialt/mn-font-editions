# FONTLOG for Yesdugeer MN

Yesdugeer MN is a modified version of **Septemvri** v1.000 (https://github.com/YasenVN/septemvri), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Septemvri': released as 'Yesdugeer MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `YesdugeerMN-Regular.ttf` (from `Septemvri.ttf`)

Contour direction: the original's outlines of `T`, `Y`, `uni041d`, `uni041e`, `uni043d`, `uni043e`, `y` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'uni041e' + bar from uni041d crossbar: thickness 143.0, centre y=368.5, x 123..1577 (default); kerning from `uni041e`; mark anchors from `uni041e`.
- U+04E9 ө `uni04E9`: 'uni043e' + bar from uni043d crossbar: thickness 143.0, centre y=368.5, x 123..1577 (default); kerning from `uni043e`; mark anchors from `uni043e`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 83.9 (= 0.59 x crossbar 143), angle 19.0 deg, x 348..1352 (62% of the crossbar), centre lines cross the stem axis at y=234.9 and y=352.0; white gaps baseline/between/crossbar = (17.8, 28.4, 24.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/septemvri.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `YesdugeerMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Septemvri Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
