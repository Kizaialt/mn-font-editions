# FONTLOG for Zuragt Nom MN

Zuragt Nom MN is a modified version of **Gobo Caps** v1.004 (https://github.com/ttmakin/gobo-caps), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Gobo Caps': released as 'Zuragt Nom MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `GoboCaps-Italic.otf`
Signs added where the original has none: № (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-26 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ZuragtNomMN-Regular.ttf` (from `GoboCaps-Regular.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'cy.O'; kerning from `cy.O`; mark anchors from `cy.O`.
- U+04E9 ө `uni04E9`: put together from 2 parts on 'cy.o'; kerning from `cy.o`; mark anchors from `cy.o`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `cy.Y`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'mn.u' (offset 0,0); kerning from `cy.y`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/gobocaps.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZuragtNomMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Gobo Caps Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
