# FONTLOG for Acathist MN

Acathist MN is a modified version of **Acathist** v1.001 (https://github.com/slavonic/Acathist), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Acathist MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original has no Я я, so they were put together from its own Р and К, mirrored.


#### `AcathistMN-Regular.ttf` (from `Acathist-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' merged with a bar (union): thickness 28, centre y=332, x 49..437; kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' merged with a bar (union): thickness 23, centre y=218, x 41..390; kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 2 parts on 'uni0475'; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 35.4 (= 0.79 x crossbar 45), angle 20 deg, x 126..491 (62% of the crossbar), centre lines cross the stem axis at y=182.3 and y=378.7; white gaps baseline/between/crossbar = (99.1, 158.6, 138.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/acathist.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `AcathistMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Acathist Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
