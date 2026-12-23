# FONTLOG for Common Sans Condensed Black MN

Common Sans Condensed Black MN is a modified version of **Common Sans Condensed Black** v1.000 (https://github.com/StefanPeev/Common-Sans), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Common Sans Condensed Black MN' so it never clashes with the original.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Compiled from the UFO source in the maker's repository, which holds no ready font.


#### `CommonSansCondensedBlackMN-Regular.ttf` (from `CommonSans-CondensedBlack.ttf`)

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'uni0440''s terminal: stem width 148.0 ('uni0440' 148.0, deslanted), down to y=-200.0; outer arm edges extended to meet a stem of 'uni0440''s width at y=-33.3; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 117.0 (= 0.78 x crossbar 150), angle 20 deg, x 80..308 (62% of the crossbar), centre lines cross the stem axis at y=153.3 and y=356.9; white gaps baseline/between/crossbar = (49.5, 79.2, 69.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/commonsanscond.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `CommonSansCondensedBlackMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Common Sans Condensed Black Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
