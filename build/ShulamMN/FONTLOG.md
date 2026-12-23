# FONTLOG for Shulam MN

Shulam MN is a modified version of **Jolly Lodger** v1.000 (https://mutno.me/fonts), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Jolly Lodger': released as 'Shulam MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Built from Denis Ignatov's Cyrillic version of the font (https://mutno.me/fonts).


#### `ShulamMN-Regular.ttf` (from `jolly-lodger-cyrillic.ttf`)

- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 77.8 (= 0.78 x crossbar 100), angle 20 deg, x 21..286 (62% of the crossbar), centre lines cross the stem axis at y=174.1 and y=413.1; white gaps baseline/between/crossbar = (97.6, 156.2, 136.6) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/jollylodger.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ShulamMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Jolly Lodger Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
