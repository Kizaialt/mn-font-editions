# FONTLOG for Hi Melody MN

Hi Melody MN is a modified version of **Hi Melody** v0.900 (https://mutno.me/fonts), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Hi Melody MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added – —, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Built from Denis Ignatov's Cyrillic version of the font (https://mutno.me/fonts).


#### `HiMelodyMN-Regular.ttf` (from `hi-melody-cyrillic.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 56.1, centre y=259.0, x 65..368 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 61.4, centre y=163.5, x 61..316 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 58, x=210, down to y=-181; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 44.8 (= 0.77 x crossbar 58), angle 20 deg, x 112..329 (62% of the crossbar), centre lines cross the stem axis at y=133.1 and y=290.8; white gaps baseline/between/crossbar = (68.8, 110.0, 96.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/himelody.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `HiMelodyMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hi Melody Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
