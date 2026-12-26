# FONTLOG for Lapidar Ewallee MN

Lapidar Ewallee MN is a modified version of **Lapidar-Ewallee** v1.000 (https://github.com/Ewallee/lapidar-ewallee-font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Lapidar Ewallee MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added static files of the named weights of the variable font, for programs that do not read variable fonts: Regular, Medium, SemiBold, Bold, ExtraBold, Black (tools/styles_real.py).
In the static files the small ж of Medium to Black has the side gaps of its Regular; in the original it runs into its neighbours.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `LapidarEwalleeMN-Regular.ttf` (from `LapidarEwallee[wght].ttf`)

Contour direction: the original's outlines of `T`, `Y`, `uni041D`, `uni041E`, `uni043D`, `uni043E`, `uni0440`, `v` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 32.0, centre y=350.0, x 85..731 (default); kerning from `uni041E`; mark anchors from `uni041E`.
  - per master (normalized wght): default: ; wght=+0.599976: ; wght=+1: 
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 30.0, centre y=235.0, x 76..448 (default); kerning from `uni043E`; mark anchors from `uni043E`.
  - per master (normalized wght): default: ; wght=+0.599976: ; wght=+1: 
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' + an overlapping straight stem with a foot serif, width and depth from uni0440; kerning from `uni0443`; mark anchors from `v`.
  - per master (normalized wght): default: ; wght=+0.599976: ; wght=+1: 
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 34.0 (= 1.00 x crossbar 34), angle 20 deg, x 145..495 (62% of the crossbar), centre lines cross the stem axis at y=198.3 and y=421.0; white gaps baseline/between/crossbar = (116.6, 186.5, 163.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).
  - per master (normalized wght): default: stroke_thickness 34.0, angle 20, stroke_x (145, 495), gaps (116.6, 186.5, 163.2); wght=+0.599976: stroke_thickness 35.9, angle 20, stroke_x (162, 555), gaps (108.6, 173.8, 152.1); wght=+1: stroke_thickness 34.8, angle 19.75, stroke_x (176, 608), gaps (76.2, 169.4, 169.4)
  - heaviest master (wght=+1, heavy rule): thickness 34.8 (0.621 x crossbar), 19.75 deg, x 176..608 (protrudes 132.3 past the stem), gaps (76.2, 169.4, 169.4); family internal gaps {'e': 141.2} -> rule minimum 169.4

## Method

tools/build_mn.py with tools/families/lapidar.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `LapidarEwalleeMN-Regular.ttf` - variable font

## Acknowledgements

Original design: the Lapidar-Ewallee Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
