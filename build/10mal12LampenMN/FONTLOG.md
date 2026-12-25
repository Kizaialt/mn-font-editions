# FONTLOG for 10mal12 Lampen MN

10mal12 Lampen MN is a modified version of **10mal12Lampen** v1.000 (https://www.peter-wiegel.de/Fonts/10mal12Lampen.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named '10mal12 Lampen MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № « », drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `10mal12LampenMN-Regular.ttf` (from `10mal12Lampen.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'Ocyril'; kerning from `Ocyril`; mark anchors from `Ocyril`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'Ocyril'; kerning from `ocyril`; mark anchors from `ocyril`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucyril`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `ucyril`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 2 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/lampen10.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `10mal12LampenMN-Regular.ttf` - static font

## Acknowledgements

Original design: the 10mal12Lampen Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
