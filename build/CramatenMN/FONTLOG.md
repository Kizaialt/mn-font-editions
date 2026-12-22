# FONTLOG for Cramaten MN

Cramaten MN is a modified version of **Cramaten** v1.004 (https://fontlibrary.org/en/font/cramaten), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Cramaten MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `CramatenMN-Regular.ttf` (from `Cramaten.ttf`)

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'Y' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.

## Method

tools/build_mn.py with tools/families/cramaten.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `CramatenMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Cramaten Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
