# FONTLOG for Glass TTY VT220 MN

Glass TTY VT220 MN is a modified version of **Glass TTY VT220** v1.300 (http://sensi.org/~svo/glasstty/), released under the The Unlicense, a public domain dedication (see LICENSE-Unlicense.txt). It is renamed so that it never clashes with the original.

Unlicense: public domain, no conditions.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № – — “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `GlassTTYVT220MN-Regular.ttf` (from `Glass_TTY_VT220.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'NameMe.270'; kerning from `NameMe.270`; mark anchors from `NameMe.270`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'NameMe.302'; kerning from `NameMe.302`; mark anchors from `NameMe.302`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `NameMe.275`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `NameMe.307`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/glasstty.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `GlassTTYVT220MN-Regular.ttf` - static font

## Acknowledgements

Original design: the Glass TTY VT220 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
