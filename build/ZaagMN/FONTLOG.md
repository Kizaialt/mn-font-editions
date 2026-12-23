# FONTLOG for Zaag MN

Zaag MN is a modified version of **Via-A-Vis** v2.000 (https://www.peter-wiegel.de/Fonts/Vis-A-Vis.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Vis-A-Vis': released as 'Zaag MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Ы had a broken width in the original; it now uses the identical ы; _ had one too. No other letter was altered.


#### `ZaagMN-Regular.ttf` (from `Vis-A-Vis.ttf`)

Removed the optional per-glyph device tables `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: composite of 'Theta' (offset 0,0); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: composite of 'Theta' (offset 0,0); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Upsilon' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'Upsilon' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 18.7 (= 0.78 x crossbar 24), angle 20 deg, x 217..880 (62% of the crossbar), centre lines cross the stem axis at y=427.6 and y=922.6; white gaps baseline/between/crossbar = (296.9, 475.0, 415.6) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/viaavis.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZaagMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Via-A-Vis Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
