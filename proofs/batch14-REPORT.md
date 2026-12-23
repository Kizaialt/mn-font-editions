# Batch 14: 20 more styles (2026-12-23)

One style each. Settings: `tools/make_batch14.py` (safe to re-run). Sheet: `proofs/batch14-contact.png`. Every font passes all checks of `tools/verify_mn.py`, and Mongolian words and the whole alphabet were looked at in each.

| Edition | From | Designer | Added | Passed checks |
|---|---|---|---|---|
| Shil MN | okolaks | gluk | Ү ү ₮ | 32 |
| Gan MN | okolaksMetalik | gluk | Ү ү ₮ | 32 |
| Shuvuu MN | FoglihtenNo06 | gluk | Ү ү ₮ | 28 |
| Khar Shuvuu MN | FoglihtenBlackPcs | gluk | Ү ү ₮ | 28 |
| Khulan MN | Gputeks | gluk | Ү ү ₮ | 30 |
| Namar MN | Resagokr | gluk | Ү ү ₮ | 30 |
| Ugalz MN | ZnikomitNo24 | gluk | Ү ү ₮ | 30 |
| Khoyor Utas MN | ZnikomitNo25 | gluk | Ү ү ₮ | 30 |
| Bukh MN | Yokawerad | gluk | Ү ү ₮ | 30 |
| Chuluu MN | Mikodacs | gluk | Ү ү ₮ | 30 |
| Eurofurence MN | eurofurence | Tobias B. Köhler | Ө ө Ү ү ₮ | 45 |
| Eurofurence Classic MN | eurofurence classic | Tobias B. Köhler | Ө ө Ү ү ₮ | 45 |
| Unifur MN | unifur | Tobias B. Köhler | Ө ө Ү ү ₮ | 43 |
| Monofur MN | monofur | Tobias B. Köhler | Ө ө Ү ү ₮ | 42 |
| Ferrite Core MN | Ferrite Core DX | Froyo Tam | Ө ө Ү ү ₮ | 44 |
| Cupola MN | Cupola | George Williams | Ө ө Ү ү ₮ | 44 |
| Kiloji MN | kiloji | kironono | Ө ө Ү ү ₮ | 47 |
| Spleen MN | Spleen 16x32 | Frederic Cambus | Ө ө Ү ү ₮ | 44 |
| Motoya Maru MN | MotoyaLMaru | Motoya | Ө ө Ү ү ₮ | 47 |
| Glass TTY VT220 MN | Glass TTY VT220 | Viacheslav Slavinsky | Ө ө Ү ү ₮ | 39 |

Renamed because of Reserved Font Names: okolaks → Shil MN, okolaksMetalik → Gan MN, FoglihtenNo06 → Shuvuu MN, FoglihtenBlackPcs → Khar Shuvuu MN, Gputeks → Khulan MN, Resagokr → Namar MN, ZnikomitNo24 → Ugalz MN, ZnikomitNo25 → Khoyor Utas MN, Yokawerad → Bukh MN, Mikodacs → Chuluu MN.

## Notes

- The ten fonts of gluk (www.glukfonts.pl) already had Ө ө; only Ү ү ₮ are new there. All ten declare a Reserved Font Name, so they are renamed.
- **Ugalz MN** (ZnikomitNo24) swaps letters by their neighbours; ү is kerned like the form у takes after Д Ц Щ.
- **Ferrite Core MN**: the original has п but no П. It is drawn here from the legs of Н and the top of Г.
- **Kiloji MN**: every Cyrillic letter after я was an empty glyph in the original, Ө ө Ү ү among them. The empty ones are no longer encoded and Ө ө Ү ү are drawn. Its broken gasp table is left out.
- **Kiloji MN** and **Motoya Maru MN** had every Cyrillic letter one em wide; they are now spaced like normal text. The outlines are unchanged.
- **Spleen MN**: the original's Y looks exactly like У, so Ү is built from the top of У on a straight stem.
- Licences other than OFL: Kiloji (BSD 3-Clause), Spleen (BSD 2-Clause), Motoya Maru (Apache 2.0), Glass TTY VT220 (Unlicense, public domain). The Debian copyright file is the source for the fonts taken from Debian.
- Left out: Dejima (its letters are drawn at twice the normal size).
