# FONTLOG for DiTulum MN

DiTulum MN is a modified version of **DiTulum** v3.002 (https://dimka.com/fonts/ditulum/), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'DiTulum MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-25 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `DiTulumMN-Regular.ttf` (from `DiTulum3.ttf`)

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'mn.u' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.

## Method

tools/build_mn.py with tools/families/ditulum.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `DiTulumMN-Regular.ttf` - static font

## Acknowledgements

Original design: the DiTulum Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
