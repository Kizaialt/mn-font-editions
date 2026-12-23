# FONTLOG for Surguuli MN

Surguuli MN is a modified version of **CAT Kakographie** v1.000 (https://www.peter-wiegel.de/Fonts/CAT-Kakografie.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'CAT Kakografie': released as 'Surguuli MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original respells Latin text for fun as you type (v becomes f); that feature is switched off here. No letter was altered.


#### `SurguuliMN-Regular.ttf` (from `CAT-Kakografie.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 56.4, centre y=373.3, x 54..559 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 58.0, centre y=204.0, x 56..371 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 68, x=294; kerning from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 60, x=223, down to y=-228; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 49.2 (= 0.78 x crossbar 63), angle 20 deg, x 100..371 (62% of the crossbar), centre lines cross the stem axis at y=197.9 and y=438.0; white gaps baseline/between/crossbar = (117.3, 187.7, 164.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/kakographie.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SurguuliMN-Regular.ttf` - static font

## Acknowledgements

Original design: the CAT Kakographie Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
