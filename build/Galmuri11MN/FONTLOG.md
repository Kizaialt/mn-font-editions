# FONTLOG for Galmuri11 MN

Galmuri11 MN is a modified version of **Galmuri11** v2.404 (https://github.com/quiple/galmuri), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Galmuri11 MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `Galmuri11MN-Regular.ttf` (from `Galmuri11.ttf`)

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (100 units), 10 rows from y=800; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (100 units), 11 rows from y=1100; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/galmuri11.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `Galmuri11MN-Regular.ttf` - static font

## Acknowledgements

Original design: the Galmuri11 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
