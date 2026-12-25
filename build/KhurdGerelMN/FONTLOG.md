# FONTLOG for Khurd Gerel MN

Khurd Gerel MN is a modified version of **Rueck Licht** v1.002 (https://www.peter-wiegel.de/Fonts/RuEck.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Khurd Gerel MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KhurdGerelMN-Regular.ttf` (from `Rueck Licht.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

- U+04E8 Ө `uni04E8`: composite of 'Theta' (offset 0,0); kerning from `Ocyril`; mark anchors from `Ocyril`.
- U+04E9 ө `uni04E9`: composite of 'theta' (offset 0,0); kerning from `ocyril`; mark anchors from `ocyril`.
- U+04AE Ү `uni04AE`: composite of 'Upsilon' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucyril`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `ucyril`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 2 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/ruecklicht.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhurdGerelMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Rueck Licht Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
