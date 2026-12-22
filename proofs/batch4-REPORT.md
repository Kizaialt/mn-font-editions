# Batch 4: 30 avant-garde MN editions (2026-12-22)

Ө ө Ү ү ₮ added to 30 unusual open-licence display fonts (list and sources: `D:\Claude\font-packs\sweep2\TOP30.md`). All are static fonts. Built with `tools/build_mn.py`, checked with `tools/verify_mn.py`, proofs `proofs/batch4-contact-1.png` and `-2.png`. Nothing is published, pushed or released.

## Result: 30 built, all pass verify except three known, explained flags

| Edition | From | Licence | Notes |
|---|---|---|---|
| Khuree One MN | Stalinist One | OFL, RFN "Stalinist" | Ө is a boxed О with a bar, as the style demands; check it reads as Ө and not 8 or В |
| Train One MN | Train One | OFL | |
| Reggae One MN | Reggae One | OFL | |
| Bogd Display MN | Ruslan Display | OFL, RFN "Ruslan" | Ү from V (its Y has a У-like tail); ү in Ү form (caps style); legacy kern table copied |
| Rubik Mono One MN | Rubik Mono One | OFL | caps-only: ү = Ү |
| Seymour One MN | Seymour One | OFL | |
| Udur One MN | Days One | OFL, RFN "Days One" | legacy kern table copied |
| Pixelify Sans MN | Pixelify Sans | OFL | the original maps no Cyrillic О, П: the edition maps them to its own O and Π, so verify's "shaping unchanged" check flags it on purpose |
| DotGothic16 MN | DotGothic16 | OFL | |
| Poiret One MN | Poiret One | OFL | |
| Stick MN | Stick | OFL | |
| Hachi Maru Pop MN | Hachi Maru Pop | OFL | ү stem lengthened to −300 so it reads apart from this font's dipping v |
| Yuji Boku MN | Yuji Boku | OFL | |
| Comforter Brush MN | Comforter Brush | OFL | Ү from V (its Y reads as У) |
| Bichig Script MN | Marck Script | OFL, RFN "Marck Script" | Ү from V; Ө ө merged bar |
| Pattaya MN | Pattaya | OFL (RFN "Lobster" only) | flag: Pattaya's joining alternates for о are not copied to ө (spacing identical) |
| Dogshin MN | Underdog | OFL, RFN "Underdog" | |
| Amatic SC MN | Amatic SC | OFL | small caps: ү in Ү form; ₮ was already there |
| Kherlen Slab MN | Kelly Slab | OFL, RFN "Kelly" | legacy kern table copied |
| Bellota MN | Bellota | OFL | |
| Kaisei Decol MN | Kaisei Decol | OFL | |
| Ulaan One MN | Semyon Soviet | OFL (uploader-stated; OFL file in the designer's zip), RFN | Ү from V; ү in Ү form; flag: ₮'s copy of T deviates 59 units from T in the tracking check, it looks right in the proof |
| Khojim MN | Some Time Later | OFL (uploader-stated; LICENSE in the zip), RFN | had Ө ө already; Ү from V |
| Kharankhui MN | Through The Black | OFL (uploader-stated; OFL file in the zip), RFN | had Ө ө already |
| Mogoi MN | Ouroboros (Velvetyne) | OFL, RFN | |
| Shivnee MN | Le Murmure (Velvetyne) | OFL, RFN "Murmure" | |
| Sinistre MN | Sinistre (Collletttivo) | OFL | |
| AVA MN | AVA (GGBotNet) | CC0 | Ү from V; ү in Ү form |
| Shugam MN | Grotesk (Velvetyne) | OFL, RFN "Grotesk" | alternate |
| Yomogi MN | Yomogi | OFL | alternate |

Dropped: **Rampart One** and **Alumni Sans Collegiate One**. Both draw letters as hollow outlines; the ₮ strokes and the Ө bar come out solid or as thin lines across the hollow letter. They need hand-drawn outline strokes. Replaced by Grotesk and Yomogi.

Edition names marked RFN are suggestions (the OFL forbids keeping a reserved name); the owner may rename.

## Pipeline changes (generic code)

- `construct.py`: three static-font builders that merge outlines with skia-pathops (`op(..., UNION, fix_winding=True)`): `barred_o_union` (Ө ө), `v_stem_union` (ү from v + a straight stem; `descender` override), `y_from_v_stem` (Ү or small-caps ү from V/v with arms raised + stem).
- `build_mn.py`: fonts without GPOS skip GPOS kerning/anchors and copy legacy `kern` (format 0) pairs instead; optional `extra_cmap` maps existing glyphs to missing code points.
- `verify_mn.py`: union-built glyphs pass the overlap check when they carry no overlap flag and measure no overlap area; the no-GDEF check compares with the source instead of assuming none.
- `make_batch4.py`: sets up sources (OTF → TTF via cu2qu, post format 2 so glyph names survive) and family JSONs; guarded by `main()`.
- All 25 released editions' outputs checked byte-identical after the changes (Jura, Orangerie, Alumni Sans Pinstripe, Bona Nova rebuilt and compared with md5s in `logs4/baseline-md5.txt`).

Logs: `logs4/build-<id>.txt`, `logs4/verify-<id>.txt`.
