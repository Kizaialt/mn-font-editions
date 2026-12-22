# FONTLOG for Poiret One MN

Poiret One MN is a modified version of **Poiret One** v1.001 (https://fonts.google.com/specimen/Poiret+One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Poiret One MN' so it never clashes with the original.

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `PoiretOneMN-Regular.ttf` (from `PoiretOne-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 29.0, centre y=376.0, x 67..813 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 28.0, centre y=225.0, x 56..500 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'uni0440''s terminal: stem width 32.0 ('uni0440' 32.0, deslanted), down to y=-200.0; outer arm edges extended to meet a stem of 'uni0440''s width at y=20.4; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 22.6 (= 0.78 x crossbar 29), angle 20 deg, x 93..326 (62% of the crossbar), centre lines cross the stem axis at y=201.5 and y=460.7; white gaps baseline/between/crossbar = (146.9, 235.1, 205.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/poiretone.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `PoiretOneMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Poiret One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
