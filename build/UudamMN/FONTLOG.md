# FONTLOG for Uudam MN

Uudam MN is a modified version of **Nathan Expandet** v0.001 (https://www.peter-wiegel.de/Fonts/Nathan.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Nathan': released as 'Uudam MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `UudamMN-Regular.ttf` (from `NathanE.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 102.0, centre y=684.5, x 182..1571 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 101.0, centre y=447.5, x 184..1209 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 103, x=880; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 113, x=717, down to y=-264; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/nathanexpandet.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `UudamMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Nathan Expandet Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
