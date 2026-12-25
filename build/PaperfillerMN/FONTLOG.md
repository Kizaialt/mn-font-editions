# FONTLOG for Paperfiller MN

Paperfiller MN is a modified version of **Paperfiller** v1.005 (https://mutno.me/fonts), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Paperfiller MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Denis Ignatov's font, made from Bahiana (Omnibus-Type).


#### `PaperfillerMN-Regular.ttf` (from `paperfiller.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 79.2, centre y=355.0, x 82..227 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 72.0, centre y=355.0, x 90..232 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 62.1 (= 0.78 x crossbar 80), angle 20 deg, x 53..192 (62% of the crossbar), centre lines cross the stem axis at y=170.0 and y=414.7; white gaps baseline/between/crossbar = (111.6, 178.6, 156.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/paperfiller.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `PaperfillerMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Paperfiller Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
