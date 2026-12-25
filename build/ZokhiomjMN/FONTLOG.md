# FONTLOG for Zokhiomj MN

Zokhiomj MN is a modified version of **Tschichold** v1.000 (https://www.peter-wiegel.de/Fonts/Tschichold.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Tschichold': released as 'Zokhiomj MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. A few rare signs had a broken width of about 64 000 units in the original; they now have a normal one. No letter was altered.


#### `ZokhiomjMN-Regular.ttf` (from `Tschichold Bold.ttf`)

- U+04E8 Ө `uni04E8`: 'Ocyril' + bar from En crossbar: thickness 120.0, centre y=350.0, x 111..356 (default); kerning from `Ocyril`; mark anchors from `Ocyril`.
- U+04E9 ө `uni04E9`: 'ocyril' + bar from en crossbar: thickness 120.0, centre y=250.0, x 111..352 (default); kerning from `ocyril`; mark anchors from `ocyril`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucyril`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from er: width 122, x=210, down to y=-190; kerning from `ucyril`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 93.6 (= 0.78 x crossbar 120), angle 20 deg, x 70..296 (62% of the crossbar), centre lines cross the stem axis at y=165.6 and y=384.5; white gaps baseline/between/crossbar = (74.5, 119.3, 104.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/tschichold.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZokhiomjMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Tschichold Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
