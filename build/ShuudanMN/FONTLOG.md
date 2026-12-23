# FONTLOG for Shuudan MN

Shuudan MN is a modified version of **PostBus** v1.001 (https://www.peter-wiegel.de/Fonts/PostBusPro.zip), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Post Bus Pro': released as 'Shuudan MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ShuudanMN-Regular.ttf` (from `PostBusPro.ttf`)

Removed the optional per-glyph device tables `hdmx`, `LTSH` (they have no entries for the new glyphs; renderers compute these values themselves).

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 131.0, centre y=361.0, x 130..410 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 131.0, centre y=361.0, x 130..410 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 102.2 (= 0.78 x crossbar 131), angle 20 deg, x 97..310 (62% of the crossbar), centre lines cross the stem axis at y=167.2 and y=394.2; white gaps baseline/between/crossbar = (73.9, 118.3, 103.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/postbus.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ShuudanMN-Regular.ttf` - static font

## Acknowledgements

Original design: the PostBus Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
