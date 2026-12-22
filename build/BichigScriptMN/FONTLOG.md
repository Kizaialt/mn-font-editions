# FONTLOG for Bichig Script MN

Bichig Script MN is a modified version of **Marck Script** v1.002 (https://fonts.google.com/specimen/Marck+Script), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Marck Script': released as 'Bichig Script MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-10-13 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `BichigScriptMN-Regular.ttf` (from `MarckScript-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 162, centre y=325, x 127..456; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 48, centre y=180, x 39..323; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 84, x=114; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 59, x=146, down to y=-342; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 42.0 (= 0.78 x crossbar 54), angle 20 deg, x 93..484 (62% of the crossbar), centre lines cross the stem axis at y=171.8 and y=335.6; white gaps baseline/between/crossbar = (74.4, 119.1, 104.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/marckscript.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BichigScriptMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Marck Script Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
