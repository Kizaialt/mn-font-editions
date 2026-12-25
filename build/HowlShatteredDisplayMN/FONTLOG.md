# FONTLOG for Howl Shattered Display MN

Howl Shattered Display MN is a modified version of **Howl Shattered Display** v1.000 (https://github.com/howlingFounts/ShatteredDisplay), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Howl Shattered Display MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The Chinese, Japanese and Korean characters are left out: with them the file is 6 MB. No letter was altered.


#### `HowlShatteredDisplayMN-Regular.ttf` (from `shattered.ttf`)

- U+04E8 Ө `uni04E8`: put together from 3 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: put together from 3 parts on 'uni043E'; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 5 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/shattereddisplay.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `HowlShatteredDisplayMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Howl Shattered Display Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
