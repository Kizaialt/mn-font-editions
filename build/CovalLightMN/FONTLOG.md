# FONTLOG for Coval Light MN

Coval Light MN is a modified version of **Coval Light** v1.000 (https://github.com/StefanPeev/coval), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Coval Light MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `Coval-LightItalic.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
Compiled from the maker's UFO source, as the Regular.
The Regular file is unchanged.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Compiled from the UFO source in the maker's repository, which holds no ready font.


#### `CovalLightMN-Regular.ttf` (from `Coval-Light.ttf`)

- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 42.9 (= 0.78 x crossbar 55), angle 20 deg, x 144..546 (62% of the crossbar), centre lines cross the stem axis at y=195.9 and y=401.2; white gaps baseline/between/crossbar = (99.8, 159.7, 139.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/covallight.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `CovalLightMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Coval Light Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
