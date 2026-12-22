# FONTLOG for Emine MN

Emine MN is a modified version of **Emine** v1.018 (https://github.com/StefanPeev/Emine), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Emine MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `EmineMN-Regular.ttf` (from `Emine-Regular.ttf`)

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucyr`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 93, x=266, down to y=-210; kerning from `ucyr`; mark anchors from `v`.

## Method

tools/build_mn.py with tools/families/emine.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `EmineMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Emine Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
