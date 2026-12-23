# Batch 13: 16 more styles (2026-12-23)

One style each. Settings: `tools/make_batch13.py` (safe to re-run). Sheet: `proofs/batch13-contact.png`. Every font passes all checks of `tools/verify_mn.py`, and Mongolian words and the whole alphabet were looked at in each.

| Edition | From | Designer | Added | Passed checks |
|---|---|---|---|---|
| Flosser MN | Flosser | Vladimir Nikolic | Ө ө Ү ү ₮ | 37 |
| Uvul MN | Morana | Vesko Radic | Ө ө Ү ү ₮ | 44 |
| Tihana MN | Tihana | Vesko Radic | Ө ө Ү ү ₮ | 46 |
| Virilica MN | Virilica | Vesko Radic | Ө ө Ү ү ₮ | 46 |
| Ring Link MN | Ring Link | Dmitry Ochakov | Ө ө Ү ү ₮ | 44 |
| Zen Kaku Stencil MN | Zen Kaku Stencil | Kagami Aso, Zen Kaku Gothic Project | Ө ө Ү ү ₮ | 44 |
| Chancery Cursive MN | Chancery Cursive | vonglurt | Ө ө Ү ү ₮ | 42 |
| Propensity MN | Propensity | Brian J. Bonislawsky, Propensive | Ө ө Ү ү ₮ | 44 |
| Kharail MN | OT Chekharda | Evgeniy Agasyants | Ө ө Ү ү ₮ | 44 |
| Yesdugeer MN | Septemvri | YasenVN | Ө ө Ү ү ₮ | 42 |
| Sansar MN | SynapseNode Orbit | SynapseNode | Ө ө Ү ү ₮ | 44 |
| Uzegch MN | VTF Viewer | Pustota | Ө ө Ү ү ₮ | 44 |
| Eight Mile Sans MN | Eight Mile Sans | Eight Mile Services, Outfit Project | Ө ө Ү ү ₮ | 44 |
| Patty Console MN | Patty Console | HM100 | Ө ө Ү ү ₮ | 39 |
| Lexis MN | Lexis | Damian Vila | Ө ө Ү ү ₮ | 41 |
| Toli Bichig MN | Erya Mincho | Koolhaas | Ү ү ₮ | 27 |

Renamed because of Reserved Font Names: Morana → Uvul MN, OT Chekharda → Kharail MN, Septemvri → Yesdugeer MN, SynapseNode Orbit → Sansar MN, VTF Viewer → Uzegch MN, Erya Mincho → Toli Bichig MN.

## Notes

- **Flosser MN**: Ө ө are the round letter with the two holes of the font's own 8, so outline and shadow stay the same. The original draws Ё as Й; it now has the shape of the font's own ё.
- **Tihana MN** swaps every letter for a random variant while you type. Only the variants of О о had kerning; О о themselves now have it too, so Ө ө are spaced like them.
- **Uzegch MN**: the version field of the GDEF table was empty in the original, which makes browsers reject the font; it is filled in.
- **Sansar MN**: S s $ of the original stand 2 to 4 units off their own side bearing; the outlines were moved to where programs draw them.
- **Toli Bichig MN** (Erya Mincho) already had Ө ө; only Ү ү ₮ are new.
- Looked at and left out: Plume (Э has no middle bar), Evelution Color Fun (small е is a filled blob), Sainooz EI, Raven Sans (slanted only), Rewindtica (= Unbounded), Sanity (cannot be read).
