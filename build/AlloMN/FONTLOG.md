# FONTLOG for Allo MN

Allo MN is a modified version of **AlloRU Variable** v1.003 (https://github.com/0nigiris/AlloRU), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Allo MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Regular: `AlloRU-Regular.otf`
- Thin: `AlloRU-Thin.otf`
- ExtraLight: `AlloRU-ExtraLight.otf`
- Light: `AlloRU-Light.otf`
- Medium: `AlloRU-Medium.otf`
- SemiBold: `AlloRU-SemiBold.otf`
- Bold: `AlloRU-Bold.otf`
- ExtraBold: `AlloRU-ExtraBold.otf`
- Black: `AlloRU-Black.otf`
- Thin Italic: `AlloRU-ThinOblique.otf`
- ExtraLight Italic: `AlloRU-ExtraLightOblique.otf`
- Light Italic: `AlloRU-LightOblique.otf`
- Medium Italic: `AlloRU-MediumOblique.otf`
- SemiBold Italic: `AlloRU-SemiBoldOblique.otf`
- Bold Italic: `AlloRU-BoldOblique.otf`
- ExtraBold Italic: `AlloRU-ExtraBoldOblique.otf`
- Black Italic: `AlloRU-BlackOblique.otf`
- Italic: `AlloRU-Oblique.otf`
Line height is that of the Regular in every style. The embedding flag is 0.
In the original obliques 53 Cyrillic letters without a Latin twin have the wrong width; here they have the widths of the upright styles.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `AlloMN-Regular.ttf` (from `AlloRUVariable.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 168.0, centre y=745.0, x 206..1350 (default); kerning from `uni041E`; mark anchors from `uni041E`.
  - per master (normalized wght): default: ; opsz=+0.333313: ; opsz=+1: ; wght=-1: ; wght=+0.359985: ; wght=+1: ; ROND=-1: ; ROND=+1: ; opsz=+0.333313,wght=-1: ; opsz=+1,wght=-1: ; opsz=+0.333313,wght=+0.359985: ; opsz=+0.333313,wght=+1: ; opsz=+1,wght=+0.359985: ; opsz=+1,wght=+1: ; ROND=-1,opsz=+0.333313: ; ROND=-1,opsz=+1: ; ROND=+1,opsz=+1: ; ROND=-1,wght=-1: ; ROND=+1,wght=-1: ; ROND=-1,wght=+0.359985: ; ROND=-1,wght=+1: ; ROND=+1,wght=+0.359985: ; ROND=+1,wght=+1: ; ROND=-1,opsz=+0.333313,wght=-1: ; ROND=-1,opsz=+1,wght=-1: ; ROND=+1,opsz=+1,wght=-1: ; ROND=-1,opsz=+0.333313,wght=+1: ; ROND=-1,opsz=+1,wght=+0.359985: ; ROND=-1,opsz=+1,wght=+1: ; ROND=+1,opsz=+0.333313,wght=+0.359985: ; ROND=+1,opsz=+0.333313,wght=+1: ; ROND=+1,opsz=+1,wght=+0.359985: ; ROND=+1,opsz=+1,wght=+1: ; opsz=-1: ; ROND=+1,opsz=+0.333313: ; ROND=+1,opsz=+0.333313,wght=-1: ; ROND=-1,opsz=+0.333313,wght=+0.359985: 
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 166.0, centre y=554.0, x 188..1027 (default); kerning from `uni043E`; mark anchors from `uni043E`.
  - per master (normalized wght): default: ; opsz=+0.333313: ; opsz=+1: ; wght=-1: ; wght=+0.359985: ; wght=+1: ; ROND=-1: ; ROND=+1: ; opsz=+0.333313,wght=-1: ; opsz=+1,wght=-1: ; opsz=+0.333313,wght=+0.359985: ; opsz=+0.333313,wght=+1: ; opsz=+1,wght=+0.359985: ; opsz=+1,wght=+1: ; ROND=-1,opsz=+0.333313: ; ROND=-1,opsz=+1: ; ROND=+1,opsz=+1: ; ROND=-1,wght=-1: ; ROND=+1,wght=-1: ; ROND=-1,wght=+0.359985: ; ROND=-1,wght=+1: ; ROND=+1,wght=+0.359985: ; ROND=+1,wght=+1: ; ROND=-1,opsz=+0.333313,wght=-1: ; ROND=-1,opsz=+1,wght=-1: ; ROND=+1,opsz=+1,wght=-1: ; ROND=-1,opsz=+0.333313,wght=+1: ; ROND=-1,opsz=+1,wght=+0.359985: ; ROND=-1,opsz=+1,wght=+1: ; ROND=+1,opsz=+0.333313,wght=+0.359985: ; ROND=+1,opsz=+0.333313,wght=+1: ; ROND=+1,opsz=+1,wght=+0.359985: ; ROND=+1,opsz=+1,wght=+1: ; opsz=-1: ; ROND=+1,opsz=+0.333313: ; ROND=+1,opsz=+0.333313,wght=-1: ; ROND=-1,opsz=+0.333313,wght=+0.359985: 
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'uni0440''s terminal: stem width 178.0 ('uni0440' 178.0, deslanted), down to y=-390.0; outer arm edges extended to meet a stem of 'uni0440''s width at y=-11.5; stem widened where the join would sit deeper than 0.25 x descender; kerning from `uni0443`; mark anchors from `v`.
  - per master (normalized wght): default: stem 178.0, join_y -11.5; opsz=+0.333313: stem 174.0, join_y -7.8; opsz=+1: stem 165.0, join_y 0.8; wght=-1: stem 45.0, join_y -19.7; wght=+0.359985: stem 258.0, join_y -41.0; wght=+1: stem 398.2, join_y -97.5; ROND=-1: stem 178.0, join_y -11.9; ROND=+1: stem 178.0, join_y -12.0; opsz=+0.333313,wght=-1: stem 45.0, join_y -15.7; opsz=+1,wght=-1: stem 46.0, join_y -9.5; opsz=+0.333313,wght=+0.359985: stem 254.0, join_y -37.1; opsz=+0.333313,wght=+1: stem 397.0, join_y -89.4; opsz=+1,wght=+0.359985: stem 249.0, join_y -25.3; opsz=+1,wght=+1: stem 396.0, join_y -76.1; ROND=-1,opsz=+0.333313: stem 174.0, join_y -7.5; ROND=-1,opsz=+1: stem 165.0, join_y 0.0; ROND=+1,opsz=+1: stem 165.0, join_y -1.1; ROND=-1,wght=-1: stem 45.0, join_y -18.5; ROND=+1,wght=-1: stem 45.0, join_y -16.8; ROND=-1,wght=+0.359985: stem 258.0, join_y -40.6; ROND=-1,wght=+1: stem 398.1, join_y -97.5; ROND=+1,wght=+0.359985: stem 258.0, join_y -40.9; ROND=+1,wght=+1: stem 398.7, join_y -97.5; ROND=-1,opsz=+0.333313,wght=-1: stem 45.0, join_y -14.9; ROND=-1,opsz=+1,wght=-1: stem 46.0, join_y -9.5; ROND=+1,opsz=+1,wght=-1: stem 46.0, join_y -8.3; ROND=-1,opsz=+0.333313,wght=+1: stem 397.0, join_y -91.4; ROND=-1,opsz=+1,wght=+0.359985: stem 249.0, join_y -25.4; ROND=-1,opsz=+1,wght=+1: stem 396.0, join_y -77.4; ROND=+1,opsz=+0.333313,wght=+0.359985: stem 254.0, join_y -36.0; ROND=+1,opsz=+0.333313,wght=+1: stem 397.0, join_y -90.8; ROND=+1,opsz=+1,wght=+0.359985: stem 249.0, join_y -25.8; ROND=+1,opsz=+1,wght=+1: stem 396.0, join_y -77.7; opsz=-1: stem 178.0, join_y -11.5; ROND=+1,opsz=+0.333313: stem 174.0, join_y -7.7; ROND=+1,opsz=+0.333313,wght=-1: stem 45.0, join_y -13.4; ROND=-1,opsz=+0.333313,wght=+0.359985: stem 254.0, join_y -35.9
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 131.0 (= 0.78 x crossbar 168), angle 20 deg, x 300..986 (62% of the crossbar), centre lines cross the stem axis at y=392.9 and y=849.8; white gaps baseline/between/crossbar = (198.4, 317.4, 277.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).
  - per master (normalized wght): default: stroke_thickness 131.0, angle 20, stroke_x (300, 986), gaps (198.4, 317.4, 277.7); opsz=+0.333313: stroke_thickness 127.9, angle 20, stroke_x (281, 973), gaps (200.5, 320.8, 280.7); opsz=+1: stroke_thickness 122.5, angle 20, stroke_x (243, 948), gaps (203.9, 326.2, 285.4); wght=-1: stroke_thickness 46.0, angle 20, stroke_x (306, 918), gaps (280.8, 449.3, 393.2); wght=+0.359985: stroke_thickness 175.5, angle 20, stroke_x (296, 1018), gaps (157.1, 251.3, 219.9); wght=+1: stroke_thickness 254.3, angle 20, stroke_x (289, 1078), gaps (83.9, 134.2, 117.4); ROND=-1: stroke_thickness 131.0, angle 20, stroke_x (300, 986), gaps (198.4, 317.4, 277.7); ROND=+1: stroke_thickness 131.0, angle 20, stroke_x (300, 986), gaps (198.4, 317.4, 277.7); opsz=+0.333313,wght=-1: stroke_thickness 46.0, angle 20, stroke_x (282, 916), gaps (278.9, 446.2, 390.4); opsz=+1,wght=-1: stroke_thickness 46.0, angle 20, stroke_x (233, 911), gaps (274.9, 439.8, 384.8); opsz=+0.333313,wght=+0.359985: stroke_thickness 177.1, angle 20, stroke_x (280, 1004), gaps (155.6, 249.0, 217.9); opsz=+0.333313,wght=+1: stroke_thickness 263.6, angle 20, stroke_x (278, 1059), gaps (76.7, 122.7, 107.4); opsz=+1,wght=+0.359985: stroke_thickness 179.4, angle 20, stroke_x (247, 975), gaps (153.4, 245.4, 214.7); opsz=+1,wght=+1: stroke_thickness 276.1, angle 20, stroke_x (203, 1077), gaps (41.0, 91.2, 91.2); ROND=-1,opsz=+0.333313: stroke_thickness 127.9, angle 20, stroke_x (281, 973), gaps (200.5, 320.8, 280.7); ROND=-1,opsz=+1: stroke_thickness 122.5, angle 20, stroke_x (243, 948), gaps (203.9, 326.2, 285.4); ROND=+1,opsz=+1: stroke_thickness 122.5, angle 20, stroke_x (243, 948), gaps (203.9, 326.2, 285.4); ROND=-1,wght=-1: stroke_thickness 46.0, angle 20, stroke_x (306, 918), gaps (280.8, 449.3, 393.2); ROND=+1,wght=-1: stroke_thickness 46.0, angle 20, stroke_x (306, 918), gaps (280.8, 449.3, 393.2); ROND=-1,wght=+0.359985: stroke_thickness 175.5, angle 20, stroke_x (296, 1018), gaps (157.1, 251.3, 219.9); ROND=-1,wght=+1: stroke_thickness 254.3, angle 20, stroke_x (289, 1078), gaps (83.9, 134.2, 117.4); ROND=+1,wght=+0.359985: stroke_thickness 175.5, angle 20, stroke_x (296, 1018), gaps (157.1, 251.3, 219.9); ROND=+1,wght=+1: stroke_thickness 254.3, angle 20, stroke_x (289, 1078), gaps (83.9, 134.2, 117.4); ROND=-1,opsz=+0.333313,wght=-1: stroke_thickness 46.0, angle 20, stroke_x (282, 916), gaps (278.8, 446.2, 390.4); ROND=-1,opsz=+1,wght=-1: stroke_thickness 46.0, angle 20, stroke_x (233, 911), gaps (274.9, 439.8, 384.8); ROND=+1,opsz=+1,wght=-1: stroke_thickness 46.0, angle 20, stroke_x (233, 911), gaps (274.9, 439.8, 384.8); ROND=-1,opsz=+0.333313,wght=+1: stroke_thickness 263.6, angle 20, stroke_x (278, 1059), gaps (76.7, 122.7, 107.4); ROND=-1,opsz=+1,wght=+0.359985: stroke_thickness 179.4, angle 20, stroke_x (247, 975), gaps (153.4, 245.4, 214.7); ROND=-1,opsz=+1,wght=+1: stroke_thickness 281.6, angle 20, stroke_x (258, 1022), gaps (62.9, 100.6, 88.0); ROND=+1,opsz=+0.333313,wght=+0.359985: stroke_thickness 177.1, angle 20, stroke_x (280, 1004), gaps (155.6, 249.0, 217.9); ROND=+1,opsz=+0.333313,wght=+1: stroke_thickness 263.6, angle 20, stroke_x (278, 1059), gaps (76.7, 122.7, 107.4); ROND=+1,opsz=+1,wght=+0.359985: stroke_thickness 179.4, angle 20, stroke_x (247, 975), gaps (153.4, 245.4, 214.7); ROND=+1,opsz=+1,wght=+1: stroke_thickness 281.6, angle 20, stroke_x (258, 1022), gaps (62.9, 100.6, 88.0); opsz=-1: stroke_thickness 131.0, angle 20, stroke_x (317, 1003), gaps (198.4, 317.4, 277.7); ROND=+1,opsz=+0.333313: stroke_thickness 127.9, angle 20, stroke_x (281, 973), gaps (200.5, 320.8, 280.7); ROND=+1,opsz=+0.333313,wght=-1: stroke_thickness 46.0, angle 20, stroke_x (282, 916), gaps (278.9, 446.2, 390.4); ROND=-1,opsz=+0.333313,wght=+0.359985: stroke_thickness 177.1, angle 20, stroke_x (280, 1005), gaps (155.7, 249.1, 217.9)
  - heaviest master (opsz=+1,wght=+1, heavy rule): thickness 276.1 (0.765 x crossbar), 20 deg, x 203..1077 (protrudes 228.8 past the stem), gaps (41.0, 91.2, 91.2); family internal gaps {'euro': 148.0, 'yen': 76.0, 'e': 160.8} -> rule minimum 91.2

## Method

tools/build_mn.py with tools/families/allo.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `AlloMN-Regular.ttf` - variable font

## Acknowledgements

Original design: the AlloRU Variable Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
