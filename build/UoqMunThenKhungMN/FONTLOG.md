# FONTLOG for UoqMunThenKhung MN

UoqMunThenKhung MN is a modified version of **UoqMunThenKhung** v1.197 (https://fonts.google.com/specimen/UoqMunThenKhung), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'UoqMunThenKhung MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `UoqMunThenKhungMN-Regular.ttf` (from `UoqMunThenKhung-Regular.ttf`)

Contour direction: the original's outlines of `uni0054`, `uni0059`, `uni0076`, `uni041D`, `uni041E`, `uni043D`, `uni043E`, `uni0440` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 52.0, centre y=379.5, x 123..752 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 37.0, centre y=254.0, x 109..552 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'uni0059' (offset 0,0); kerning: Latin `uni0059`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `uni0059`.
- U+04AF ү `uni04AF`: 'uni0076' merged with a straight stem (union) from uni0440: width 118, x=289, down to y=-168; kerning from `uni0443`; mark anchors from `uni0076`.
- U+20AE ₮ `uni20AE`: 'uni0054' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 24.5 (= 0.77 x crossbar 32), angle 20 deg, x 135..555 (62% of the crossbar), centre lines cross the stem axis at y=205.0 and y=430.5; white gaps baseline/between/crossbar = (124.7, 199.5, 174.5) (default); kerning: `uni0054`'s values against digits and punctuation only (capped: uni0034).

## Method

tools/build_mn.py with tools/families/uoqmunthenkhung.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `UoqMunThenKhungMN-Regular.ttf` - static font

## Acknowledgements

Original design: the UoqMunThenKhung Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
