# FONTLOG for Architun MN

Architun MN is a modified version of **Architun** v1.000 (https://github.com/Bronnel721/Architun), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Architun MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ArchitunMN-Regular.ttf` (from `ArchitunMedium.ttf`)

- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 112, x=229; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 105, x=182, down to y=-180; kerning from `uni0443`; mark anchors from `v`.

## Method

tools/build_mn.py with tools/families/architun.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ArchitunMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Architun Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
