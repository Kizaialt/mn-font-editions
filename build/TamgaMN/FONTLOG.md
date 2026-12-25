# FONTLOG for Tamga MN

Tamga MN is a modified version of **GNUTypewriter** v1.000 (https://fontlibrary.org/en/font/gnutypewriter), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'GNUTypeWriter': released as 'Tamga MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № « » – —, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original has no Ё: it was put together from its own Е and the dots of ё.


#### `TamgaMN-Regular.ttf` (from `gtw.ttf`)

Contour direction: the original's outlines of `afii10080`, `afii10085` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'afii10032'; kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'afii10080'; kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/gnutypewriter.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TamgaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the GNUTypewriter Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
