# FONTLOG for Dolgio MN

Dolgio MN is a modified version of **Baltic Nehrung** v1.005 (https://www.peter-wiegel.de/Fonts/Baltic_Fonts.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Baltic': released as 'Dolgio MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Л, Ц and µ had a stray speck that made them far too wide in the original; the speck is gone and they are spaced like the other letters.


#### `DolgioMN-Regular.ttf` (from `Baltic Nehrung.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: composite of 'Theta' (offset 0,0); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: composite of 'Theta' (offset 0,0); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Upsilon' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'Upsilon' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 2 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/balticnehrung.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `DolgioMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Baltic Nehrung Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
