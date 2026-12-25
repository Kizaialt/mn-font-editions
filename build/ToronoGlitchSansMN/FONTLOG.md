# FONTLOG for Torono Glitch Sans MN

Torono Glitch Sans MN is a modified version of **ToronoGlitchSans H2** v1.000 (https://github.com/amazusa/ToronoGlitch), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Torono Glitch Sans MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The kanji are left out: with them the file is 4 to 18 MB. 


#### `ToronoGlitchSansMN-Regular.ttf` (from `toronosans.ttf`)

- U+04E8 Ө `uni04E8`: 'O-cyrl' + bar from En-cyrl crossbar: thickness 155.0, centre y=372.0, x 166..657 (default); kerning from `O-cyrl`; mark anchors from `O-cyrl`.
- U+04E9 ө `uni04E9`: 'o-cyrl' + bar from en-cyrl crossbar: thickness 137.8, centre y=284.5, x 117..483 (default); kerning from `o-cyrl`; mark anchors from `o-cyrl`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `U-cyrl`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `u-cyrl`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 7 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/toronosans.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ToronoGlitchSansMN-Regular.ttf` - static font

## Acknowledgements

Original design: the ToronoGlitchSans H2 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
