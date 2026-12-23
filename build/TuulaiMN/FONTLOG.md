# FONTLOG for Tuulai MN

Tuulai MN is a modified version of **Osterbar** v1.004 (https://www.peter-wiegel.de/Fonts/Osterbar.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Osterbar': released as 'Tuulai MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TuulaiMN-Regular.ttf` (from `Osterbar.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'Ocyril' + bar from En crossbar: thickness 90.0, centre y=359.5, x 93..335 (default); kerning from `Ocyril`; mark anchors from `Ocyril`.
- U+04E9 ө `uni04E9`: 'ocyril' + bar from en crossbar: thickness 95.0, centre y=243.0, x 81..267 (default); kerning from `ocyril`; mark anchors from `ocyril`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucyril`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from er: width 95, x=152, down to y=-138; kerning from `ucyril`; mark anchors from `v`.

## Method

tools/build_mn.py with tools/families/osterbar.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TuulaiMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Osterbar Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
