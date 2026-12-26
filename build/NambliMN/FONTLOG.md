# FONTLOG for Nambli MN

Nambli MN is a modified version of **Nambli** v1.000 (https://github.com/Tor-Production/nambli-font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Nambli MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Light: `Nambli-Light.ttf`
- Light Italic: `Nambli-LightItalic.ttf`
- Italic: `Nambli-Italic.ttf`
- Medium: `Nambli-Medium.ttf`
- Medium Italic: `Nambli-MediumItalic.ttf`
- SemiBold: `Nambli-SemiBold.ttf`
- SemiBold Italic: `Nambli-SemiBoldItalic.ttf`
- Bold: `Nambli-Bold.ttf`
- Bold Italic: `Nambli-BoldItalic.ttf`
- ExtraBold: `Nambli-ExtraBold.ttf`
- ExtraBold Italic: `Nambli-ExtraBoldItalic.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `NambliMN-Regular.ttf` (from `Nambli-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 98.0, centre y=370.0, x 97..603 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 100.0, centre y=265.0, x 98..522 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 100, x=304, down to y=-206; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 76.4 (= 0.78 x crossbar 98), angle 20 deg, x 152..498 (62% of the crossbar), centre lines cross the stem axis at y=192.0 and y=414.7; white gaps baseline/between/crossbar = (88.3, 141.4, 123.7) (default); kerning: `T`'s values against digits and punctuation only (capped: uni0034).

## Method

tools/build_mn.py with tools/families/nambli.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `NambliMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Nambli Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
