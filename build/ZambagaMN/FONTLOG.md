# FONTLOG for Zambaga MN

Zambaga MN is a modified version of **Magnolia Script** v2.008 (http://jovanny.ru/), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of Tanya Cherkiz & Jovanny Lemonad: released as 'Zambaga MN'.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ZambagaMN-Regular.ttf` (from `magnolia.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 55.0, centre y=375.0, x 128..571 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'afii10080'; kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `afii10085`; mark anchors from `afii10085`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 85.0 (= 0.78 x crossbar 109), angle 20 deg, x 71..544 (62% of the crossbar), centre lines cross the stem axis at y=198.9 and y=397.7; white gaps baseline/between/crossbar = (67.7, 108.3, 94.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).
- `uni04E9.alt`: composite of `afii10080.alt` - the font's heavy-weight ('BRACKET') alternate, swapped in by the same GSUB FeatureVariations rule as its base.
- `uni04E9.alt2`: composite of `afii10080.alt2` - the font's heavy-weight ('BRACKET') alternate, swapped in by the same GSUB FeatureVariations rule as its base.
- `uni04E9.alt3`: composite of `afii10080.alt3` - the font's heavy-weight ('BRACKET') alternate, swapped in by the same GSUB FeatureVariations rule as its base.
- `uni04E9.end`: composite of `afii10080.end` - the font's heavy-weight ('BRACKET') alternate, swapped in by the same GSUB FeatureVariations rule as its base.
- `uni04AF.end`: composite of `afii10085.end` - the font's heavy-weight ('BRACKET') alternate, swapped in by the same GSUB FeatureVariations rule as its base.

## Method

tools/build_mn.py with tools/families/magnolia.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZambagaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Magnolia Script Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
