# FONTLOG for Fedorovsk MN

Fedorovsk MN is a modified version of **Fedorovsk** v3.021 (https://github.com/slavonic/Fedorovsk), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Fedorovsk MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `FedorovskMN-Regular.ttf` (from `Fedorovsk-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 38, centre y=246, x 6..482; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 47, centre y=197, x 6..359; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `uni0059`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `uni0059`.
- U+04AF ү `uni04AF`: put together from 2 parts on 'uni0475'; kerning from `uni0443`; mark anchors from `uni0076`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'uni0422'; kerning: `uni0054`'s values against digits and punctuation only (capped: uni0034).

## Method

tools/build_mn.py with tools/families/fedorovsk.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `FedorovskMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Fedorovsk Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
