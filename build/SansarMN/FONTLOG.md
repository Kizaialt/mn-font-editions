# FONTLOG for Sansar MN

Sansar MN is a modified version of **SynapseNode Orbit** v1.300 (https://github.com/SynapseNode/Orbit), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'SynapseNode Orbit': released as 'Sansar MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `SansarMN-Regular.ttf` (from `SynapseNode-Orbit.ttf`)

Contour direction: the original's outlines of `T`, `Y`, `uni041D`, `uni041E`, `uni043D`, `uni043E`, `uni0443` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 132.0, centre y=367.5, x 138..924 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 99.0, centre y=274.5, x 118..698 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 106.8 (= 0.78 x crossbar 137), angle 20 deg, x 210..876 (62% of the crossbar), centre lines cross the stem axis at y=209.8 and y=374.4; white gaps baseline/between/crossbar = (31.8, 50.9, 44.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/synapseorbit.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SansarMN-Regular.ttf` - static font

## Acknowledgements

Original design: the SynapseNode Orbit Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
