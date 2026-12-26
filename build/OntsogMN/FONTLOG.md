# FONTLOG for Ontsog MN

Ontsog MN is a modified version of **Brutalita Rus Mono** v1.000 (https://github.com/q3vub1h/Brutalita-Rus), released under the BSD 3-Clause License (see LICENSE-BSD.txt). It is renamed so that it never clashes with the original.

BSD 3-Clause License: free to use, change and share; keep the copyright notice.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Light: `Brutalita Rus Mono-Light.otf`
- Bold: `Brutalita Rus Mono-Bold.otf`
Signs added where the original has none: № « » – — “ ” (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added № « » – — “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. In the original У у are drawn exactly like Y, so У and Ү could not be told apart. Here У у have the shape of the font's own Latin y; Ү ү are its Y. Nothing else was altered.


#### `OntsogMN-Regular.ttf` (from `BrutalitaRus.ttf`)

- U+04E8 Ө `uni04E8`: '' + bar from  crossbar: thickness 151.0, centre y=679.5, x 228..828 (default); kerning from ``; mark anchors from ``.
- U+04E9 ө `uni04E9`: '>.1' + bar from =.1 crossbar: thickness 151.0, centre y=528.5, x 235..821 (default); kerning from `>.1`; mark anchors from `>.1`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on '".1'; kerning: `T`'s values against digits and punctuation only (capped: 4).

## Method

tools/build_mn.py with tools/families/brutalitarus.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `OntsogMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Brutalita Rus Mono Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
