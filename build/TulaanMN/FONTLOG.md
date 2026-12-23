# FONTLOG for Tulaan MN

Tulaan MN is a modified version of **Tactical Pixel** v1.000 (https://github.com/neoru-droid/zombies-arent-real-ru), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Tulaan MN' so it never clashes with the original.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TulaanMN-Regular.ttf` (from `TacticalPixel.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 100.0, centre y=300.0, x 50..450 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 100.0, centre y=250.0, x 50..450 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'uni0059' (offset 0,0); kerning: Latin `uni0059`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `uni0059`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `uni0443`; mark anchors from `uni0076`.
- U+20AE ₮ `uni20AE`: put together from 5 parts on 'uni0422'; kerning: `uni0054`'s values against digits and punctuation only (capped: uni0034).

## Method

tools/build_mn.py with tools/families/tacticalpixel.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TulaanMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Tactical Pixel Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
