# FONTLOG for Suuri Suuder MN

Suuri Suuder MN is a modified version of **Fundamental 3D Brigade** v0.000 (https://www.peter-wiegel.de/Fonts/FundamentalBrigade.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Fundamental Brigade': released as 'Suuri Suuder MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `SuuriSuuderMN-Regular.ttf` (from `Fundamental 3D Brigade.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: put together from 1 parts on 'uni041e'; kerning from `uni041e`; mark anchors from `uni041e`.
- U+04E9 ө `uni04E9`: put together from 1 parts on 'uni043e'; kerning from `uni043e`; mark anchors from `uni043e`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 2 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/fundamental3d.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SuuriSuuderMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Fundamental 3D Brigade Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
