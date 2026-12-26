# FONTLOG for Sudo MN

Sudo MN is a modified version of **Sudo Var** v3.006 (https://github.com/jenskutilek/sudo-font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Sudo MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added static files of the named weights of the variable font, for programs that do not read variable fonts: ExtraLight, Light, Regular, SemiBold, Bold, ExtraLight Italic, Light Italic, Italic, SemiBold Italic, Bold Italic (tools/styles_real.py).
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `SudoMN-Regular.ttf` (from `SudoVariable.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 64.0, centre y=320.0, x 75..373 (default); kerning from `uni041E`; mark anchors from `uni041E`.
  - per master (normalized wght): default: ; wght=+1: ; wght=-1: ; ital=+1: ; ital=+1,wght=+1: ; ital=+1,wght=-1: ; YTDE=+1: ; YTDE=+1,ital=+1: ; YTDE=+1,wght=+1: ; YTDE=+1,wght=-1: ; YTDE=+1,ital=+1,wght=+1: ; YTDE=+1,ital=+1,wght=-1: 
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 64.0, centre y=224.0, x 85..363 (default); kerning from `uni043E`; mark anchors from `uni043E`.
  - per master (normalized wght): default: ; wght=+1: ; wght=-1: ; ital=+1: ; ital=+1,wght=+1: ; ital=+1,wght=-1: ; YTDE=+1: ; YTDE=+1,ital=+1: ; YTDE=+1,wght=+1: ; YTDE=+1,wght=-1: ; YTDE=+1,ital=+1,wght=+1: ; YTDE=+1,ital=+1,wght=-1: 
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'gamma' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.

## Method

tools/build_mn.py with tools/families/sudo.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SudoMN-Regular.ttf` - variable font

## Acknowledgements

Original design: the Sudo Var Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
