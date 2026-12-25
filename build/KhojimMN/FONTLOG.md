# FONTLOG for Khojim MN

Khojim MN is a modified version of **Some Time Later** v3.200 (https://fontlibrary.org/en/font/some-time-later), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'SOME TIME LATER': released as 'Khojim MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № – — “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KhojimMN-Regular.ttf` (from `Some Time Later.ttf`)

- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 148, x=259; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 100, x=261, down to y=-304; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 130.6 (= 0.62 x crossbar 210), angle 20 deg, x 61..338 (62% of the crossbar), centre lines cross the stem axis at y=142.7 and y=326.2; white gaps baseline/between/crossbar = (27.8, 44.5, 38.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/sometimelater.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhojimMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Some Time Later Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
