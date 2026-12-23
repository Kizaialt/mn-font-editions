# FONTLOG for Bichgiin Mashin MN

Bichgiin Mashin MN is a modified version of **DSE Typewriter** v2022.040 (https://github.com/dse/dse-typewriter-font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'DSE Typewriter': released as 'Bichgiin Mashin MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Ё ё were put together with М and л by mistake in the original; they now use Ë ë. No other letter was altered.


#### `BichgiinMashinMN-Regular.ttf` (from `dse-typewriter-font.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 96.0, centre y=624.0, x 144..880 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 96.0, centre y=432.0, x 145..879 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 96, x=512, down to y=-384; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 74.9 (= 0.78 x crossbar 96), angle 20 deg, x 254..770 (62% of the crossbar), centre lines cross the stem axis at y=334.9 and y=736.6; white gaps baseline/between/crossbar = (201.2, 322.0, 281.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/dsetypewriter.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BichgiinMashinMN-Regular.ttf` - static font

## Acknowledgements

Original design: the DSE Typewriter Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
