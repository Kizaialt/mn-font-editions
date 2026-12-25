# FONTLOG for Khugarkhai MN

Khugarkhai MN is a modified version of **Skel Sans Zigzag** v1.001 (https://github.com/pacpapapa/skel-sans), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Skel': released as 'Khugarkhai MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original is a variable font of 115 to 165 MB; this is its weight 700. The Chinese, Japanese and Korean characters are left out: with them the file is that big. No letter was altered.


#### `KhugarkhaiMN-Regular.ttf` (from `skelzigzag-700.ttf`)

Italic: new outlines constructed upright and re-slanted by 2.3 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'uni043E'; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/skelzigzag.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhugarkhaiMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Skel Sans Zigzag Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
