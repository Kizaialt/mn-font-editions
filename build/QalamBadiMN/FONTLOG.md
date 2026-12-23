# FONTLOG for Qalam Badi MN

Qalam Badi MN is a modified version of **Qalam Badi** v1.000 (https://github.com/LaPingvino/qalam-badi), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Qalam Badi MN' so it never clashes with the original.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Compiled from the maker's UFO source.


#### `QalamBadiMN-Regular.ttf` (from `qalam-badi_QalamBadi-Regular.ttf`)

- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 112.3 (= 0.78 x crossbar 144), angle 20 deg, x 228..716 (62% of the crossbar), centre lines cross the stem axis at y=297.6 and y=671.8; white gaps baseline/between/crossbar = (159.1, 254.6, 222.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/qalambadi.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `QalamBadiMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Qalam Badi Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
