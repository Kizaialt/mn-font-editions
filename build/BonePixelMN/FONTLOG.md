# FONTLOG for Bone Pixel MN

Bone Pixel MN is a modified version of **Bone Pixel** v1.000 (https://github.com/ekolga/bone-pixel), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Bone Pixel MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original draws every letter two pixels to the right of its own width; all of them were moved back by that amount. No letter shape was altered.


#### `BonePixelMN-Regular.ttf` (from `BonePixel-Regular.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (125 units), 5 rows from y=625; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (125 units), 5 rows from y=625; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'uni0059' (offset 0,0); kerning: Latin `uni0059`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `uni0059`.
- U+04AF ү `uni04AF`: composite of 'uni0059' (offset 0,0); kerning from `uni0443`; mark anchors from `uni0076`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (125 units), 5 rows from y=625; kerning: `uni0054`'s values against digits and punctuation only (capped: uni0034).

## Method

tools/build_mn.py with tools/families/bonepixel.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BonePixelMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Bone Pixel Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
