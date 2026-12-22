# FONTLOG for Ulaan One MN

Ulaan One MN is a modified version of **Semyon Soviet** v1.000 (https://fontlibrary.org/en/font/semyon-soviet), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Semyon Soviet': released as 'Ulaan One MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `UlaanOneMN-Regular.ttf` (from `Semyon Soviet.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 385.9, centre y=716.0, x 242..1014 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 248.6, centre y=512.0, x 188..740 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 361, x=645; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 285, x=441; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 255.8 (= 0.66 x crossbar 385), angle 20 deg, x 298..1078 (62% of the crossbar), centre lines cross the stem axis at y=332.5 and y=691.8; white gaps baseline/between/crossbar = (54.4, 87.1, 76.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/semyonsoviet.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `UlaanOneMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Semyon Soviet Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
