# FONTLOG for Bamboo Gothic MN

Bamboo Gothic MN is a modified version of **Bamboo Gothic** v1.000 (https://fontforge.org/archive/sfds/), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Bamboo Gothic MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Compiled from the maker's FontForge source. It already had Ө ө.


#### `BambooGothicMN-Regular.ttf` (from `GothicBamboo.ttf`)

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'afii10036'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/bamboogothic.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BambooGothicMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Bamboo Gothic Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
