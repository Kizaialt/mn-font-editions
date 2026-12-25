# FONTLOG for Khurts MN

Khurts MN is a modified version of **Sacco** v1.005 (https://fontlibrary.org/en/font/sacco), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Sacco': released as 'Khurts MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № « », drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KhurtsMN-Regular.ttf` (from `Sacco-SemiBoldCondensed.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 87.0, centre y=450.5, x 54..197 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 87.0, centre y=450.5, x 54..197 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 99, x=153; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 99, x=153; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 70.2 (= 0.78 x crossbar 90), angle 20 deg, x 51..199 (62% of the crossbar), centre lines cross the stem axis at y=216.0 and y=533.4; white gaps baseline/between/crossbar = (151.7, 242.7, 212.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/sacco.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhurtsMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Sacco Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
