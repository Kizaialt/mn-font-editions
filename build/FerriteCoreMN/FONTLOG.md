# FONTLOG for Ferrite Core MN

Ferrite Core MN is a modified version of **Ferrite Core DX** v2.000 (https://github.com/froyotam/ferrite-core), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Ferrite Core MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Thin: `FerriteCoreDX-Light.ttf`
- Light: `FerriteCoreDX-Regular.ttf`
- Book: `FerriteCoreDX-Medium.ttf`
Signs added where the original has none: № (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
П was missing in the original; it is the font's own п with longer legs. The Regular of this edition is the maker's Bold: Thin, Light and Book are his Light, Regular and Medium.
Left out: Black of the original (as heavy as our Regular, which is the maker's Bold).
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 1 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. П was missing in the original; it is drawn here like the font's own п.


#### `FerriteCoreMN-Regular.ttf` (from `FerriteCoreDX-Bold.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 150.0, centre y=337.5, x 78..778 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 86.4, centre y=250.0, x 78..778 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 109.8 (= 0.71 x crossbar 155), angle 20 deg, x 162..693 (62% of the crossbar), centre lines cross the stem axis at y=178.2 and y=332.4; white gaps baseline/between/crossbar = (23.4, 37.4, 32.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/ferritecore.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `FerriteCoreMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Ferrite Core DX Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
