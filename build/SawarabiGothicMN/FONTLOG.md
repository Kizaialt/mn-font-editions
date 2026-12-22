# FONTLOG for Sawarabi Gothic MN

Sawarabi Gothic MN is a modified version of **Sawarabi Gothic** v10565.000 (https://fonts.google.com/specimen/Sawarabi+Gothic), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Sawarabi Gothic MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `SawarabiGothicMN-Regular.ttf` (from `SawarabiGothic-Regular.ttf`)

Contour direction: the original's outlines of `T`, `Y`, `afii10031`, `afii10032`, `afii10079`, `afii10080`, `afii10082`, `v` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 83.0, centre y=362.5, x 89..665 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 82.0, centre y=261.0, x 67..469 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 94, x=252, down to y=-200; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 60.8 (= 0.78 x crossbar 78), angle 20 deg, x 135..491 (62% of the crossbar), centre lines cross the stem axis at y=191.9 and y=413.0; white gaps baseline/between/crossbar = (97.7, 156.3, 136.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/sawarabigothic.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SawarabiGothicMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Sawarabi Gothic Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
