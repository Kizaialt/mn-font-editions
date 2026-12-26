# FONTLOG for Teleindicadores MN

Teleindicadores MN is a modified version of **Teleindicadores 1** v0.950 (https://github.com/rellikmil/Teleindicadores1), released under the The Unlicense, a public domain dedication (see LICENSE-Unlicense.txt). It is renamed so that it never clashes with the original.

Unlicense (public domain).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-26 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original's № is squeezed into five columns and hard to read; it is kept unencoded and a new one, nine lamps wide, takes its place.


#### `TeleindicadoresMN-Regular.ttf` (from `Teleindicadores1.ttf`)

- U+04E8 Ө `uni04E8`: put together from 19 parts; kerning from `NameMe.415`; mark anchors from `NameMe.415`.
- U+04E9 ө `uni04E9`: put together from 15 parts; kerning from `NameMe.447`; mark anchors from `NameMe.447`.
- U+04AE Ү `uni04AE`: put together from 10 parts; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `NameMe.420`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 7 parts; kerning from `NameMe.452`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 19 parts; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/teleindicadores.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TeleindicadoresMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Teleindicadores 1 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
