# FONTLOG for Triod Postnaja MN

Triod Postnaja MN is a modified version of **Triod Postnaja** v11257.000 (https://fontlibrary.org/en/font/triod-postnaja), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Triod Postnaja MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TriodPostnajaMN-Regular.ttf` (from `TriodPostnaja.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 50.0, centre y=359.0, x 115..519 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 40.0, centre y=254.0, x 110..437 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 122, x=320; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 106, x=262, down to y=-298; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 46.0 (= 0.78 x crossbar 59), angle 20 deg, x 150..508 (62% of the crossbar), centre lines cross the stem axis at y=197.0 and y=418.0; white gaps baseline/between/crossbar = (107.5, 172.0, 150.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/triodpostnaja.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TriodPostnajaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Triod Postnaja Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
