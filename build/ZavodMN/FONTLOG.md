# FONTLOG for Zavod MN

Zavod MN is a modified version of **Sowjetschablone** v0.001 (https://www.peter-wiegel.de/Fonts/Sowjetschablone.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Sowjetschablone': released as 'Zavod MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ZavodMN-Regular.ttf` (from `Sowjetschablone.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'Ocyril' + bar from En crossbar: thickness 129.0, centre y=357.5, x 127..382 (default); kerning from `Ocyril`; mark anchors from `Ocyril`.
- U+04E9 ө `uni04E9`: 'ocyril' + bar from en crossbar: thickness 129.0, centre y=357.5, x 127..382 (default); kerning from `ocyril`; mark anchors from `ocyril`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucyril`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `ucyril`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 99.8 (= 0.78 x crossbar 128), angle 20 deg, x 138..376 (62% of the crossbar), centre lines cross the stem axis at y=168.4 and y=389.8; white gaps baseline/between/crossbar = (72.0, 115.1, 100.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/sowjetschablone.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZavodMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Sowjetschablone Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
