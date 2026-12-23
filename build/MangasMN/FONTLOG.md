# FONTLOG for Mangas MN

Mangas MN is a modified version of **Creepster** v1.000 (https://mutno.me/fonts), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Creepster': released as 'Mangas MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Built from Denis Ignatov's Cyrillic version of the font (https://mutno.me/fonts).


#### `MangasMN-Regular.ttf` (from `creepster-cyrillic.ttf`)

- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 134.9 (= 0.43 x crossbar 314), angle 15 deg, x 72..328 (62% of the crossbar), centre lines cross the stem axis at y=110.0 and y=294.3; white gaps baseline/between/crossbar = (27.9, 44.7, 39.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/creepster.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `MangasMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Creepster Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
