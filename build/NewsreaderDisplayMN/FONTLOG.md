# FONTLOG for Newsreader Display MN

Newsreader Display MN is a modified version of **Newsreader 72pt** v1.005 (https://github.com/alexburba/Newsreader-Cyrillic-Typeface), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Newsreader Display MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Light Italic: `NewsreaderCyr72pt-LightItalic.otf`
Line height is that of the Regular in every style. The embedding flag is 0.
The maker offers no other Italic of this size than the Light one.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `NewsreaderDisplayMN-Regular.ttf` (from `NewsreaderCyr72pt-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 60.0, centre y=715.0, x 199..1399 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 58.0, centre y=512.0, x 175..963 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 184, x=576, down to y=-445; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 46.8 (= 0.78 x crossbar 60), angle 20 deg, x 300..1142 (62% of the crossbar), centre lines cross the stem axis at y=419.1 and y=854.5; white gaps baseline/between/crossbar = (241.0, 385.6, 337.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/newsreader72.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `NewsreaderDisplayMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Newsreader 72pt Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
