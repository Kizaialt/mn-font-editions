# FONTLOG for Great Vibes MN

Great Vibes MN is a modified version of **Great Vibes** v1.103 (https://fonts.google.com/specimen/Great+Vibes), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Great Vibes MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `GreatVibesMN-Regular.ttf` (from `GreatVibes-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 30, centre y=360, x 121..742; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 20, centre y=176, x 92..364; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 60, x=517; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 42, x=97, down to y=-273; kerning from `uni0443`; mark anchors from `v`.
- `uni04E9.alt2`: composite of `uni043E.alt2` - the font's heavy-weight ('BRACKET') alternate, swapped in by the same GSUB FeatureVariations rule as its base.
- `uni04E9.alt05`: composite of `uni043E.alt05` - the font's heavy-weight ('BRACKET') alternate, swapped in by the same GSUB FeatureVariations rule as its base.

## Method

tools/build_mn.py with tools/families/greatvibes.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `GreatVibesMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Great Vibes Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
