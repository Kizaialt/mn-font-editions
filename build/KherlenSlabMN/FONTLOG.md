# FONTLOG for Kherlen Slab MN

Kherlen Slab MN is a modified version of **Kelly Slab** v1.001 (https://fonts.google.com/specimen/Kelly+Slab), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Kelly': released as 'Kherlen Slab MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KherlenSlabMN-Regular.ttf` (from `KellySlab-Regular.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 67.0, centre y=375.0, x 100..442 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 72.0, centre y=250.0, x 90..380 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'uni0440''s terminal: stem width 82.0 ('uni0440' 82.0, deslanted), down to y=-250.0; outer arm edges extended to meet a stem of 'uni0440''s width at y=-51.6; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 53.0 (= 0.78 x crossbar 68), angle 20 deg, x 116..412 (62% of the crossbar), centre lines cross the stem axis at y=197.5 and y=438.4; white gaps baseline/between/crossbar = (115.3, 184.4, 161.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/kellyslab.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KherlenSlabMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Kelly Slab Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
