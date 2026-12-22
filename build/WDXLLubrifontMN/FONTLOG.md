# FONTLOG for WDXL Lubrifont MN

WDXL Lubrifont MN is a modified version of **WDXL Lubrifont JP N** v2.001 (https://fonts.google.com/specimen/WDXL+Lubrifont+JP+N), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'WDXL Lubrifont MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `WDXLLubrifontMN-Regular.ttf` (from `WDXLLubrifontJPN-Regular.ttf`)

Contour direction: the original's outlines of `cid00054`, `cid00059`, `cid00088`, `cid00354`, `cid00355`, `cid00386`, `cid00387`, `cid00389` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'cid00355' + bar from cid00354 crossbar: thickness 91.0, centre y=351.0, x 96..400 (default); kerning from `cid00355`; mark anchors from `cid00355`.
- U+04E9 ө `uni04E9`: 'cid00387' + bar from cid00386 crossbar: thickness 91.0, centre y=238.0, x 96..332 (default); kerning from `cid00387`; mark anchors from `cid00387`.
- U+04AE Ү `uni04AE`: composite of 'cid00059' (offset 0,0); kerning: Latin `cid00059`'s values via the Latin look-alike of each partner, other partners from `cid00360`; mark anchors from `cid00059`.
- U+04AF ү `uni04AF`: 'cid00088' merged with a straight stem (union) from cid00389: width 91, x=188, down to y=-214; kerning from `cid00392`; mark anchors from `cid00088`.
- U+20AE ₮ `uni20AE`: 'cid00054' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 71.0 (= 0.78 x crossbar 91), angle 20 deg, x 78..323 (62% of the crossbar), centre lines cross the stem axis at y=171.1 and y=401.3; white gaps baseline/between/crossbar = (96.6, 154.6, 135.3) (default); kerning: `cid00054`'s values against digits and punctuation only (capped: cid00022).

## Method

tools/build_mn.py with tools/families/wdxllubrifontjpn.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `WDXLLubrifontMN-Regular.ttf` - static font

## Acknowledgements

Original design: the WDXL Lubrifont JP N Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
