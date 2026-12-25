# FONTLOG for Gan MN

Gan MN is a modified version of **okolaksMetalik** v0.600 (https://www.glukfonts.pl/font.php?font=okolaksMetalik), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'okolakfun': released as 'Gan MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `GanMN-Regular.ttf` (from `okolaksMetalik.ttf`)

- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `V`.
- U+04AF ү `uni04AF`: put together from 2 parts on 'v'; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 33.5 (= 0.78 x crossbar 43), angle 20 deg, x 201..598 (62% of the crossbar), centre lines cross the stem axis at y=217.4 and y=456.7; white gaps baseline/between/crossbar = (127.3, 203.7, 178.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/okolaksmetalik.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `GanMN-Regular.ttf` - static font

## Acknowledgements

Original design: the okolaksMetalik Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
