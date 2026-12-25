# FONTLOG for Menaion MN

Menaion MN is a modified version of **Menaion** v2.002 (https://github.com/slavonic/Menaion), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Menaion MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `MenaionMN-Regular.ttf` (from `Menaion-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 87, centre y=300, x 55..716; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 63, centre y=224, x 53..538; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `uni0059`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `uni0059`.
- U+04AF ү `uni04AF`: put together from 2 parts on 'uni0475'; kerning from `uni0443`; mark anchors from `uni0076`.
- U+20AE ₮ `uni20AE`: 'uni0054' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 33.6 (= 0.78 x crossbar 43), angle 20 deg, x 136..476 (62% of the crossbar), centre lines cross the stem axis at y=185.7 and y=390.9; white gaps baseline/between/crossbar = (105.9, 169.4, 148.3) (default); kerning: `uni0054`'s values against digits and punctuation only (capped: uni0034).

## Method

tools/build_mn.py with tools/families/menaion.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `MenaionMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Menaion Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
