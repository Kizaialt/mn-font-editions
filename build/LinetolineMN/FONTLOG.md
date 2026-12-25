# FONTLOG for Linetoline MN

Linetoline MN is a modified version of **Linetoline** v1.000 (https://mutno.me/fonts), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Linetoline MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Denis Ignatov's own font.


#### `LinetolineMN-Regular.ttf` (from `linetoline.ttf`)

Contour direction: the original's outlines of `T`, `V`, `uni041E`, `uni043E`, `v` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'uni043E'; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 56.2 (= 0.78 x crossbar 72), angle 20 deg, x 269..822 (62% of the crossbar), centre lines cross the stem axis at y=331.8 and y=713.7; white gaps baseline/between/crossbar = (201.4, 322.2, 281.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/linetoline.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `LinetolineMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Linetoline Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
