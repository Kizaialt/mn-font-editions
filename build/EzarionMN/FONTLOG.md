# FONTLOG for Ezarion MN

Ezarion MN is a modified version of **Ezarion** v1.001 (https://fontlibrary.org/en/font/ezarion), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Ezarion MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Thin: `Ezarion-Thin.ttf`
- ExtraLight: `Ezarion-ExtraLight.ttf`
- Light: `Ezarion-Light.ttf`
- Medium: `Ezarion-Medium.ttf`
- SemiBold: `Ezarion-SemiBold.ttf`
- Bold: `Ezarion-Bold.ttf`
- ExtraBold: `Ezarion-ExtraBold.ttf`
- Black: `Ezarion-Black.ttf`
- Thin Italic: `Ezarion-ThinItalic.ttf`
- ExtraLight Italic: `Ezarion-ExtraLightItalic.ttf`
- Light Italic: `Ezarion-LightItalic.ttf`
- Medium Italic: `Ezarion-MediumItalic.ttf`
- SemiBold Italic: `Ezarion-SemiBoldItalic.ttf`
- Bold Italic: `Ezarion-BoldItalic.ttf`
- ExtraBold Italic: `Ezarion-ExtraBoldItalic.ttf`
- Black Italic: `Ezarion-BlackItalic.ttf`
- Italic: `Ezarion-Italic.ttf`
Signs added where the original has none: № (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `EzarionMN-Regular.ttf` (from `Ezarion-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 76.0, centre y=345.0, x 108..560 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 65.0, centre y=243.0, x 100..469 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 84, x=264, down to y=-201; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 60.8 (= 0.78 x crossbar 78), angle 20 deg, x 125..455 (62% of the crossbar), centre lines cross the stem axis at y=183.1 and y=392.7; white gaps baseline/between/crossbar = (90.6, 144.9, 126.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/ezarion.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `EzarionMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Ezarion Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
