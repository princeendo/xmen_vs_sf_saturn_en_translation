# Regression Report

Every confirmed English build is rebuilt from the untouched source by
`tools.disc.regression`, and its hashes are compared with
`data/regression/references.json` (`RE-011`). This file is written by
the script with `--report`; the last run is below.

## References

| Name | Experiment | Task | Specs | Patch version | Files | Track 01 |
| --- | --- | --- | --- | --- | --- | --- |
| `ryu_v2` | `EXP-0024` | `RE-003` | 1 | 2 | 2 | `1034b8d7…` |
| `ryu_ken_v3` | `EXP-0028` | `RE-007` | 2 | 3 | 3 | `b5dd07c2…` |
| `roster_v3` | `EXP-0032` | `RE-010` | 18 | 3 | 19 | `36672c5d…` |
| `nash_ending_v4` | `EXP-0041` | `END-008` | 19 | 4 | 20 | `2abe9771…` |
| `roster_endings_v4` | `EXP-0046` | `END-014` | 35 | 4 | 20 | `7bb8ab82…` |
| `names_us_v4` | `EXP-0051` | `LOC-005` | 35 | 4 | 20 | `441c9cfc…` |
| `names_saturn_v4` | `EXP-0052` | `LOC-006` | 35 | 4 | 20 | `b11c8cd9…` |
| `boot_warnings_us_v4` | `EXP-0056` | `BOOT-004` | 35 | 4 | 25 | `e8c9cc4f…` |
| `boot_warnings_saturn_v4` | `EXP-0056` | `BOOT-004` | 35 | 4 | 25 | `f53d2378…` |
| `special_us_v4` | `EXP-0061` | `SPEC-004` | 35 | 4 | 25 | `5d1f76e4…` |
| `special_saturn_v4` | `EXP-0061` | `SPEC-004` | 35 | 4 | 25 | `a4e3e98e…` |
| `no_challengers_us_v4` | `EXP-0063` | `NOCH-001` | 35 | 4 | 25 | `6820f12d…` |
| `no_challengers_saturn_v4` | `EXP-0063` | `NOCH-001` | 35 | 4 | 25 | `57c397ea…` |
| `attract_captions_us_v4` | `EXP-0065` | `CAP-002` | 35 | 4 | 34 | `bedfefa6…` |
| `attract_captions_saturn_v4` | `EXP-0065` | `CAP-002` | 35 | 4 | 34 | `ce3f1fca…` |
| `continue_hints_us_v4` | `EXP-0067` | `HINT-002` | 35 | 4 | 34 | `84b1dd22…` |
| `continue_hints_saturn_v4` | `EXP-0067` | `HINT-002` | 35 | 4 | 34 | `94dcd067…` |
| `name_toggle_v4` | `EXP-0070` | `LOC-010` | 35 | 4 | 34 | `68813e93…` |
| `flash_switch_v4` | `EXP-0075` | `OPT-001` | 35 | 4 | 34 | `fa638baa…` |

## Last Run

- Date: 2026-12-22T18:54:43+00:00
- Commit: `a1c82ba`
- Python: 3.13.13
- Source Track 01: `c904a386…` (matches)
- Program image: `1b1a5a26…` (matches)

| Reference | File | Expected | Built | Match |
| --- | --- | --- | --- | --- |
| `ryu_v2` | `MC09.SHP;1` | `507b1f46…` | `507b1f46…` | yes |
| `ryu_v2` | `MMPACK.PCA;1` | `9a7ab3e7…` | `9a7ab3e7…` | yes |
| `ryu_v2` | `Track 01` | `1034b8d7…` | `1034b8d7…` | yes |
| `ryu_ken_v3` | `MC09.SHP;1` | `507b1f46…` | `507b1f46…` | yes |
| `ryu_ken_v3` | `MC0A.SHP;1` | `585f9e99…` | `585f9e99…` | yes |
| `ryu_ken_v3` | `MMPACK.PCA;1` | `6d7e50a0…` | `6d7e50a0…` | yes |
| `ryu_ken_v3` | `Track 01` | `b5dd07c2…` | `b5dd07c2…` | yes |
| `roster_v3` | `MC00.SHP;1` | `4310e357…` | `4310e357…` | yes |
| `roster_v3` | `MC01.SHP;1` | `0a9f633b…` | `0a9f633b…` | yes |
| `roster_v3` | `MC02.SHP;1` | `b08caf80…` | `b08caf80…` | yes |
| `roster_v3` | `MC03.SHP;1` | `7142fd5f…` | `7142fd5f…` | yes |
| `roster_v3` | `MC04.SHP;1` | `55c1f8ce…` | `55c1f8ce…` | yes |
| `roster_v3` | `MC05.SHP;1` | `1ca63d0a…` | `1ca63d0a…` | yes |
| `roster_v3` | `MC06.SHP;1` | `df72d759…` | `df72d759…` | yes |
| `roster_v3` | `MC07.SHP;1` | `093bdd6f…` | `093bdd6f…` | yes |
| `roster_v3` | `MC08.SHP;1` | `7bb06fec…` | `7bb06fec…` | yes |
| `roster_v3` | `MC09.SHP;1` | `507b1f46…` | `507b1f46…` | yes |
| `roster_v3` | `MC0A.SHP;1` | `585f9e99…` | `585f9e99…` | yes |
| `roster_v3` | `MC0B.SHP;1` | `82dd72d1…` | `82dd72d1…` | yes |
| `roster_v3` | `MC0C.SHP;1` | `c8ba22eb…` | `c8ba22eb…` | yes |
| `roster_v3` | `MC0D.SHP;1` | `3c2b90a9…` | `3c2b90a9…` | yes |
| `roster_v3` | `MC0E.SHP;1` | `1f0037f9…` | `1f0037f9…` | yes |
| `roster_v3` | `MC0F.SHP;1` | `68ab8736…` | `68ab8736…` | yes |
| `roster_v3` | `MC10.SHP;1` | `26c448cb…` | `26c448cb…` | yes |
| `roster_v3` | `MC11.SHP;1` | `e6d4cc64…` | `e6d4cc64…` | yes |
| `roster_v3` | `MMPACK.PCA;1` | `4e81b64f…` | `4e81b64f…` | yes |
| `roster_v3` | `Track 01` | `36672c5d…` | `36672c5d…` | yes |
| `nash_ending_v4` | `MC00.SHP;1` | `4310e357…` | `4310e357…` | yes |
| `nash_ending_v4` | `MC01.SHP;1` | `0a9f633b…` | `0a9f633b…` | yes |
| `nash_ending_v4` | `MC02.SHP;1` | `b08caf80…` | `b08caf80…` | yes |
| `nash_ending_v4` | `MC03.SHP;1` | `7142fd5f…` | `7142fd5f…` | yes |
| `nash_ending_v4` | `MC04.SHP;1` | `55c1f8ce…` | `55c1f8ce…` | yes |
| `nash_ending_v4` | `MC05.SHP;1` | `1ca63d0a…` | `1ca63d0a…` | yes |
| `nash_ending_v4` | `MC06.SHP;1` | `df72d759…` | `df72d759…` | yes |
| `nash_ending_v4` | `MC07.SHP;1` | `093bdd6f…` | `093bdd6f…` | yes |
| `nash_ending_v4` | `MC08.SHP;1` | `7bb06fec…` | `7bb06fec…` | yes |
| `nash_ending_v4` | `MC09.SHP;1` | `507b1f46…` | `507b1f46…` | yes |
| `nash_ending_v4` | `MC0A.SHP;1` | `585f9e99…` | `585f9e99…` | yes |
| `nash_ending_v4` | `MC0B.SHP;1` | `82dd72d1…` | `82dd72d1…` | yes |
| `nash_ending_v4` | `MC0C.SHP;1` | `c8ba22eb…` | `c8ba22eb…` | yes |
| `nash_ending_v4` | `MC0D.SHP;1` | `3c2b90a9…` | `3c2b90a9…` | yes |
| `nash_ending_v4` | `MC0E.SHP;1` | `1f0037f9…` | `1f0037f9…` | yes |
| `nash_ending_v4` | `MC0F.SHP;1` | `68ab8736…` | `68ab8736…` | yes |
| `nash_ending_v4` | `MC10.SHP;1` | `d97633a6…` | `d97633a6…` | yes |
| `nash_ending_v4` | `MC11.SHP;1` | `e6d4cc64…` | `e6d4cc64…` | yes |
| `nash_ending_v4` | `MMPACK.PCA;1` | `276d534c…` | `276d534c…` | yes |
| `nash_ending_v4` | `MCED.SHP;1` | `cca9332d…` | `cca9332d…` | yes |
| `nash_ending_v4` | `Track 01` | `2abe9771…` | `2abe9771…` | yes |
| `roster_endings_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `roster_endings_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `roster_endings_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `roster_endings_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `roster_endings_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `roster_endings_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `roster_endings_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `roster_endings_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `roster_endings_v4` | `MC08.SHP;1` | `7bb06fec…` | `7bb06fec…` | yes |
| `roster_endings_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `roster_endings_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `roster_endings_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `roster_endings_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `roster_endings_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `roster_endings_v4` | `MC0E.SHP;1` | `35daca66…` | `35daca66…` | yes |
| `roster_endings_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `roster_endings_v4` | `MC10.SHP;1` | `d97633a6…` | `d97633a6…` | yes |
| `roster_endings_v4` | `MC11.SHP;1` | `736aab3d…` | `736aab3d…` | yes |
| `roster_endings_v4` | `MCED.SHP;1` | `b37c3a64…` | `b37c3a64…` | yes |
| `roster_endings_v4` | `MMPACK.PCA;1` | `36179171…` | `36179171…` | yes |
| `roster_endings_v4` | `Track 01` | `7bb8ab82…` | `7bb8ab82…` | yes |
| `names_us_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `names_us_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `names_us_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `names_us_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `names_us_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `names_us_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `names_us_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `names_us_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `names_us_v4` | `MC08.SHP;1` | `7bb06fec…` | `7bb06fec…` | yes |
| `names_us_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `names_us_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `names_us_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `names_us_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `names_us_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `names_us_v4` | `MC0E.SHP;1` | `35daca66…` | `35daca66…` | yes |
| `names_us_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `names_us_v4` | `MC10.SHP;1` | `d97633a6…` | `d97633a6…` | yes |
| `names_us_v4` | `MC11.SHP;1` | `736aab3d…` | `736aab3d…` | yes |
| `names_us_v4` | `MCED.SHP;1` | `b37c3a64…` | `b37c3a64…` | yes |
| `names_us_v4` | `MMPACK.PCA;1` | `b5b7927c…` | `b5b7927c…` | yes |
| `names_us_v4` | `Track 01` | `441c9cfc…` | `441c9cfc…` | yes |
| `names_saturn_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `names_saturn_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `names_saturn_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `names_saturn_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `names_saturn_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `names_saturn_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `names_saturn_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `names_saturn_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `names_saturn_v4` | `MC08.SHP;1` | `7bb06fec…` | `7bb06fec…` | yes |
| `names_saturn_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `names_saturn_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `names_saturn_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `names_saturn_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `names_saturn_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `names_saturn_v4` | `MC0E.SHP;1` | `8ac63fff…` | `8ac63fff…` | yes |
| `names_saturn_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `names_saturn_v4` | `MC10.SHP;1` | `15143957…` | `15143957…` | yes |
| `names_saturn_v4` | `MC11.SHP;1` | `b07c60ba…` | `b07c60ba…` | yes |
| `names_saturn_v4` | `MCED.SHP;1` | `6184f150…` | `6184f150…` | yes |
| `names_saturn_v4` | `MMPACK.PCA;1` | `36179171…` | `36179171…` | yes |
| `names_saturn_v4` | `Track 01` | `b11c8cd9…` | `b11c8cd9…` | yes |
| `boot_warnings_us_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `boot_warnings_us_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `boot_warnings_us_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `boot_warnings_us_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `boot_warnings_us_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `boot_warnings_us_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `boot_warnings_us_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `boot_warnings_us_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `boot_warnings_us_v4` | `MC08.SHP;1` | `7bb06fec…` | `7bb06fec…` | yes |
| `boot_warnings_us_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `boot_warnings_us_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `boot_warnings_us_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `boot_warnings_us_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `boot_warnings_us_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `boot_warnings_us_v4` | `MC0E.SHP;1` | `35daca66…` | `35daca66…` | yes |
| `boot_warnings_us_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `boot_warnings_us_v4` | `MC10.SHP;1` | `d97633a6…` | `d97633a6…` | yes |
| `boot_warnings_us_v4` | `MC11.SHP;1` | `736aab3d…` | `736aab3d…` | yes |
| `boot_warnings_us_v4` | `MCED.SHP;1` | `b37c3a64…` | `b37c3a64…` | yes |
| `boot_warnings_us_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `boot_warnings_us_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `boot_warnings_us_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `boot_warnings_us_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `boot_warnings_us_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `boot_warnings_us_v4` | `MMPACK.PCA;1` | `b5b7927c…` | `b5b7927c…` | yes |
| `boot_warnings_us_v4` | `Track 01` | `e8c9cc4f…` | `e8c9cc4f…` | yes |
| `boot_warnings_saturn_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `boot_warnings_saturn_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `boot_warnings_saturn_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `boot_warnings_saturn_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `boot_warnings_saturn_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `boot_warnings_saturn_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `boot_warnings_saturn_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `boot_warnings_saturn_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `boot_warnings_saturn_v4` | `MC08.SHP;1` | `7bb06fec…` | `7bb06fec…` | yes |
| `boot_warnings_saturn_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `boot_warnings_saturn_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `boot_warnings_saturn_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `boot_warnings_saturn_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `boot_warnings_saturn_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `boot_warnings_saturn_v4` | `MC0E.SHP;1` | `8ac63fff…` | `8ac63fff…` | yes |
| `boot_warnings_saturn_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `boot_warnings_saturn_v4` | `MC10.SHP;1` | `15143957…` | `15143957…` | yes |
| `boot_warnings_saturn_v4` | `MC11.SHP;1` | `b07c60ba…` | `b07c60ba…` | yes |
| `boot_warnings_saturn_v4` | `MCED.SHP;1` | `6184f150…` | `6184f150…` | yes |
| `boot_warnings_saturn_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `boot_warnings_saturn_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `boot_warnings_saturn_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `boot_warnings_saturn_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `boot_warnings_saturn_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `boot_warnings_saturn_v4` | `MMPACK.PCA;1` | `36179171…` | `36179171…` | yes |
| `boot_warnings_saturn_v4` | `Track 01` | `f53d2378…` | `f53d2378…` | yes |
| `special_us_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `special_us_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `special_us_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `special_us_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `special_us_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `special_us_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `special_us_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `special_us_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `special_us_v4` | `MC08.SHP;1` | `c3538551…` | `c3538551…` | yes |
| `special_us_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `special_us_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `special_us_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `special_us_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `special_us_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `special_us_v4` | `MC0E.SHP;1` | `35daca66…` | `35daca66…` | yes |
| `special_us_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `special_us_v4` | `MC10.SHP;1` | `d97633a6…` | `d97633a6…` | yes |
| `special_us_v4` | `MC11.SHP;1` | `736aab3d…` | `736aab3d…` | yes |
| `special_us_v4` | `MCED.SHP;1` | `b37c3a64…` | `b37c3a64…` | yes |
| `special_us_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `special_us_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `special_us_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `special_us_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `special_us_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `special_us_v4` | `MMPACK.PCA;1` | `af4c3704…` | `af4c3704…` | yes |
| `special_us_v4` | `Track 01` | `5d1f76e4…` | `5d1f76e4…` | yes |
| `special_saturn_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `special_saturn_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `special_saturn_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `special_saturn_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `special_saturn_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `special_saturn_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `special_saturn_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `special_saturn_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `special_saturn_v4` | `MC08.SHP;1` | `86fba33a…` | `86fba33a…` | yes |
| `special_saturn_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `special_saturn_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `special_saturn_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `special_saturn_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `special_saturn_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `special_saturn_v4` | `MC0E.SHP;1` | `8ac63fff…` | `8ac63fff…` | yes |
| `special_saturn_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `special_saturn_v4` | `MC10.SHP;1` | `15143957…` | `15143957…` | yes |
| `special_saturn_v4` | `MC11.SHP;1` | `b07c60ba…` | `b07c60ba…` | yes |
| `special_saturn_v4` | `MCED.SHP;1` | `6184f150…` | `6184f150…` | yes |
| `special_saturn_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `special_saturn_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `special_saturn_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `special_saturn_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `special_saturn_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `special_saturn_v4` | `MMPACK.PCA;1` | `1c8476e4…` | `1c8476e4…` | yes |
| `special_saturn_v4` | `Track 01` | `a4e3e98e…` | `a4e3e98e…` | yes |
| `no_challengers_us_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `no_challengers_us_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `no_challengers_us_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `no_challengers_us_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `no_challengers_us_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `no_challengers_us_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `no_challengers_us_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `no_challengers_us_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `no_challengers_us_v4` | `MC08.SHP;1` | `c3538551…` | `c3538551…` | yes |
| `no_challengers_us_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `no_challengers_us_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `no_challengers_us_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `no_challengers_us_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `no_challengers_us_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `no_challengers_us_v4` | `MC0E.SHP;1` | `35daca66…` | `35daca66…` | yes |
| `no_challengers_us_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `no_challengers_us_v4` | `MC10.SHP;1` | `d97633a6…` | `d97633a6…` | yes |
| `no_challengers_us_v4` | `MC11.SHP;1` | `736aab3d…` | `736aab3d…` | yes |
| `no_challengers_us_v4` | `MCED.SHP;1` | `b37c3a64…` | `b37c3a64…` | yes |
| `no_challengers_us_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `no_challengers_us_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `no_challengers_us_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `no_challengers_us_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `no_challengers_us_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `no_challengers_us_v4` | `MMPACK.PCA;1` | `32c1772a…` | `32c1772a…` | yes |
| `no_challengers_us_v4` | `Track 01` | `6820f12d…` | `6820f12d…` | yes |
| `no_challengers_saturn_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `no_challengers_saturn_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `no_challengers_saturn_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `no_challengers_saturn_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `no_challengers_saturn_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `no_challengers_saturn_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `no_challengers_saturn_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `no_challengers_saturn_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `no_challengers_saturn_v4` | `MC08.SHP;1` | `86fba33a…` | `86fba33a…` | yes |
| `no_challengers_saturn_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `no_challengers_saturn_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `no_challengers_saturn_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `no_challengers_saturn_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `no_challengers_saturn_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `no_challengers_saturn_v4` | `MC0E.SHP;1` | `8ac63fff…` | `8ac63fff…` | yes |
| `no_challengers_saturn_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `no_challengers_saturn_v4` | `MC10.SHP;1` | `15143957…` | `15143957…` | yes |
| `no_challengers_saturn_v4` | `MC11.SHP;1` | `b07c60ba…` | `b07c60ba…` | yes |
| `no_challengers_saturn_v4` | `MCED.SHP;1` | `6184f150…` | `6184f150…` | yes |
| `no_challengers_saturn_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `no_challengers_saturn_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `no_challengers_saturn_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `no_challengers_saturn_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `no_challengers_saturn_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `no_challengers_saturn_v4` | `MMPACK.PCA;1` | `42524835…` | `42524835…` | yes |
| `no_challengers_saturn_v4` | `Track 01` | `57c397ea…` | `57c397ea…` | yes |
| `attract_captions_us_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `attract_captions_us_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `attract_captions_us_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `attract_captions_us_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `attract_captions_us_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `attract_captions_us_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `attract_captions_us_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `attract_captions_us_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `attract_captions_us_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `attract_captions_us_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `attract_captions_us_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `attract_captions_us_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `attract_captions_us_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `attract_captions_us_v4` | `MC08.SHP;1` | `c3538551…` | `c3538551…` | yes |
| `attract_captions_us_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `attract_captions_us_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `attract_captions_us_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `attract_captions_us_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `attract_captions_us_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `attract_captions_us_v4` | `MC0E.SHP;1` | `35daca66…` | `35daca66…` | yes |
| `attract_captions_us_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `attract_captions_us_v4` | `MC10.SHP;1` | `d97633a6…` | `d97633a6…` | yes |
| `attract_captions_us_v4` | `MC11.SHP;1` | `736aab3d…` | `736aab3d…` | yes |
| `attract_captions_us_v4` | `MCED.SHP;1` | `b37c3a64…` | `b37c3a64…` | yes |
| `attract_captions_us_v4` | `MMPACK.PCA;1` | `32c1772a…` | `32c1772a…` | yes |
| `attract_captions_us_v4` | `OPENING0.ST2;1` | `a6b0c040…` | `a6b0c040…` | yes |
| `attract_captions_us_v4` | `OPENING1.ST2;1` | `7cc5b143…` | `7cc5b143…` | yes |
| `attract_captions_us_v4` | `OPENING2.ST2;1` | `9e8e87c9…` | `9e8e87c9…` | yes |
| `attract_captions_us_v4` | `OPENING3.ST2;1` | `a6b842e0…` | `a6b842e0…` | yes |
| `attract_captions_us_v4` | `OPENING4.ST2;1` | `71807767…` | `71807767…` | yes |
| `attract_captions_us_v4` | `OPENING5.ST2;1` | `2e697f69…` | `2e697f69…` | yes |
| `attract_captions_us_v4` | `OPENING6.ST2;1` | `f6f391a9…` | `f6f391a9…` | yes |
| `attract_captions_us_v4` | `OPENING7.ST2;1` | `e54d7e65…` | `e54d7e65…` | yes |
| `attract_captions_us_v4` | `XVSOPEN.PCA;1` | `df0055eb…` | `df0055eb…` | yes |
| `attract_captions_us_v4` | `Track 01` | `bedfefa6…` | `bedfefa6…` | yes |
| `attract_captions_saturn_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `attract_captions_saturn_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `attract_captions_saturn_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `attract_captions_saturn_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `attract_captions_saturn_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `attract_captions_saturn_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `attract_captions_saturn_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `attract_captions_saturn_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `attract_captions_saturn_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `attract_captions_saturn_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `attract_captions_saturn_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `attract_captions_saturn_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `attract_captions_saturn_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `attract_captions_saturn_v4` | `MC08.SHP;1` | `86fba33a…` | `86fba33a…` | yes |
| `attract_captions_saturn_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `attract_captions_saturn_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `attract_captions_saturn_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `attract_captions_saturn_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `attract_captions_saturn_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `attract_captions_saturn_v4` | `MC0E.SHP;1` | `8ac63fff…` | `8ac63fff…` | yes |
| `attract_captions_saturn_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `attract_captions_saturn_v4` | `MC10.SHP;1` | `15143957…` | `15143957…` | yes |
| `attract_captions_saturn_v4` | `MC11.SHP;1` | `b07c60ba…` | `b07c60ba…` | yes |
| `attract_captions_saturn_v4` | `MCED.SHP;1` | `6184f150…` | `6184f150…` | yes |
| `attract_captions_saturn_v4` | `MMPACK.PCA;1` | `42524835…` | `42524835…` | yes |
| `attract_captions_saturn_v4` | `OPENING0.ST2;1` | `a6b0c040…` | `a6b0c040…` | yes |
| `attract_captions_saturn_v4` | `OPENING1.ST2;1` | `7cc5b143…` | `7cc5b143…` | yes |
| `attract_captions_saturn_v4` | `OPENING2.ST2;1` | `9e8e87c9…` | `9e8e87c9…` | yes |
| `attract_captions_saturn_v4` | `OPENING3.ST2;1` | `a6b842e0…` | `a6b842e0…` | yes |
| `attract_captions_saturn_v4` | `OPENING4.ST2;1` | `71807767…` | `71807767…` | yes |
| `attract_captions_saturn_v4` | `OPENING5.ST2;1` | `2e697f69…` | `2e697f69…` | yes |
| `attract_captions_saturn_v4` | `OPENING6.ST2;1` | `f6f391a9…` | `f6f391a9…` | yes |
| `attract_captions_saturn_v4` | `OPENING7.ST2;1` | `e54d7e65…` | `e54d7e65…` | yes |
| `attract_captions_saturn_v4` | `XVSOPEN.PCA;1` | `df0055eb…` | `df0055eb…` | yes |
| `attract_captions_saturn_v4` | `Track 01` | `ce3f1fca…` | `ce3f1fca…` | yes |
| `continue_hints_us_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `continue_hints_us_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `continue_hints_us_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `continue_hints_us_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `continue_hints_us_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `continue_hints_us_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `continue_hints_us_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `continue_hints_us_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `continue_hints_us_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `continue_hints_us_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `continue_hints_us_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `continue_hints_us_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `continue_hints_us_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `continue_hints_us_v4` | `MC08.SHP;1` | `c3538551…` | `c3538551…` | yes |
| `continue_hints_us_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `continue_hints_us_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `continue_hints_us_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `continue_hints_us_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `continue_hints_us_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `continue_hints_us_v4` | `MC0E.SHP;1` | `35daca66…` | `35daca66…` | yes |
| `continue_hints_us_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `continue_hints_us_v4` | `MC10.SHP;1` | `d97633a6…` | `d97633a6…` | yes |
| `continue_hints_us_v4` | `MC11.SHP;1` | `736aab3d…` | `736aab3d…` | yes |
| `continue_hints_us_v4` | `MCED.SHP;1` | `b37c3a64…` | `b37c3a64…` | yes |
| `continue_hints_us_v4` | `MMPACK.PCA;1` | `ba1cf968…` | `ba1cf968…` | yes |
| `continue_hints_us_v4` | `OPENING0.ST2;1` | `a6b0c040…` | `a6b0c040…` | yes |
| `continue_hints_us_v4` | `OPENING1.ST2;1` | `7cc5b143…` | `7cc5b143…` | yes |
| `continue_hints_us_v4` | `OPENING2.ST2;1` | `9e8e87c9…` | `9e8e87c9…` | yes |
| `continue_hints_us_v4` | `OPENING3.ST2;1` | `a6b842e0…` | `a6b842e0…` | yes |
| `continue_hints_us_v4` | `OPENING4.ST2;1` | `71807767…` | `71807767…` | yes |
| `continue_hints_us_v4` | `OPENING5.ST2;1` | `2e697f69…` | `2e697f69…` | yes |
| `continue_hints_us_v4` | `OPENING6.ST2;1` | `f6f391a9…` | `f6f391a9…` | yes |
| `continue_hints_us_v4` | `OPENING7.ST2;1` | `e54d7e65…` | `e54d7e65…` | yes |
| `continue_hints_us_v4` | `XVSOPEN.PCA;1` | `df0055eb…` | `df0055eb…` | yes |
| `continue_hints_us_v4` | `Track 01` | `84b1dd22…` | `84b1dd22…` | yes |
| `continue_hints_saturn_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `continue_hints_saturn_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `continue_hints_saturn_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `continue_hints_saturn_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `continue_hints_saturn_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `continue_hints_saturn_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `continue_hints_saturn_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `continue_hints_saturn_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `continue_hints_saturn_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `continue_hints_saturn_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `continue_hints_saturn_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `continue_hints_saturn_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `continue_hints_saturn_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `continue_hints_saturn_v4` | `MC08.SHP;1` | `86fba33a…` | `86fba33a…` | yes |
| `continue_hints_saturn_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `continue_hints_saturn_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `continue_hints_saturn_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `continue_hints_saturn_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `continue_hints_saturn_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `continue_hints_saturn_v4` | `MC0E.SHP;1` | `8ac63fff…` | `8ac63fff…` | yes |
| `continue_hints_saturn_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `continue_hints_saturn_v4` | `MC10.SHP;1` | `15143957…` | `15143957…` | yes |
| `continue_hints_saturn_v4` | `MC11.SHP;1` | `b07c60ba…` | `b07c60ba…` | yes |
| `continue_hints_saturn_v4` | `MCED.SHP;1` | `6184f150…` | `6184f150…` | yes |
| `continue_hints_saturn_v4` | `MMPACK.PCA;1` | `89ba6af9…` | `89ba6af9…` | yes |
| `continue_hints_saturn_v4` | `OPENING0.ST2;1` | `a6b0c040…` | `a6b0c040…` | yes |
| `continue_hints_saturn_v4` | `OPENING1.ST2;1` | `7cc5b143…` | `7cc5b143…` | yes |
| `continue_hints_saturn_v4` | `OPENING2.ST2;1` | `9e8e87c9…` | `9e8e87c9…` | yes |
| `continue_hints_saturn_v4` | `OPENING3.ST2;1` | `a6b842e0…` | `a6b842e0…` | yes |
| `continue_hints_saturn_v4` | `OPENING4.ST2;1` | `71807767…` | `71807767…` | yes |
| `continue_hints_saturn_v4` | `OPENING5.ST2;1` | `2e697f69…` | `2e697f69…` | yes |
| `continue_hints_saturn_v4` | `OPENING6.ST2;1` | `f6f391a9…` | `f6f391a9…` | yes |
| `continue_hints_saturn_v4` | `OPENING7.ST2;1` | `e54d7e65…` | `e54d7e65…` | yes |
| `continue_hints_saturn_v4` | `XVSOPEN.PCA;1` | `df0055eb…` | `df0055eb…` | yes |
| `continue_hints_saturn_v4` | `Track 01` | `94dcd067…` | `94dcd067…` | yes |
| `name_toggle_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `name_toggle_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `name_toggle_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `name_toggle_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `name_toggle_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `name_toggle_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `name_toggle_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `name_toggle_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `name_toggle_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `name_toggle_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `name_toggle_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `name_toggle_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `name_toggle_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `name_toggle_v4` | `MC08.SHP;1` | `c3538551…` | `c3538551…` | yes |
| `name_toggle_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `name_toggle_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `name_toggle_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `name_toggle_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `name_toggle_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `name_toggle_v4` | `MC0E.SHP;1` | `35daca66…` | `35daca66…` | yes |
| `name_toggle_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `name_toggle_v4` | `MC10.SHP;1` | `d97633a6…` | `d97633a6…` | yes |
| `name_toggle_v4` | `MC11.SHP;1` | `736aab3d…` | `736aab3d…` | yes |
| `name_toggle_v4` | `MCED.SHP;1` | `b37c3a64…` | `b37c3a64…` | yes |
| `name_toggle_v4` | `MMPACK.PCA;1` | `5b68c8dd…` | `5b68c8dd…` | yes |
| `name_toggle_v4` | `OPENING0.ST2;1` | `a6b0c040…` | `a6b0c040…` | yes |
| `name_toggle_v4` | `OPENING1.ST2;1` | `7cc5b143…` | `7cc5b143…` | yes |
| `name_toggle_v4` | `OPENING2.ST2;1` | `9e8e87c9…` | `9e8e87c9…` | yes |
| `name_toggle_v4` | `OPENING3.ST2;1` | `a6b842e0…` | `a6b842e0…` | yes |
| `name_toggle_v4` | `OPENING4.ST2;1` | `71807767…` | `71807767…` | yes |
| `name_toggle_v4` | `OPENING5.ST2;1` | `2e697f69…` | `2e697f69…` | yes |
| `name_toggle_v4` | `OPENING6.ST2;1` | `f6f391a9…` | `f6f391a9…` | yes |
| `name_toggle_v4` | `OPENING7.ST2;1` | `e54d7e65…` | `e54d7e65…` | yes |
| `name_toggle_v4` | `XVSOPEN.PCA;1` | `df0055eb…` | `df0055eb…` | yes |
| `name_toggle_v4` | `Track 01` | `68813e93…` | `68813e93…` | yes |
| `flash_switch_v4` | `ERR1.BIN;1` | `72fbff0a…` | `72fbff0a…` | yes |
| `flash_switch_v4` | `ERR2.BIN;1` | `5cee7adb…` | `5cee7adb…` | yes |
| `flash_switch_v4` | `ERR3.BIN;1` | `017b7a5e…` | `017b7a5e…` | yes |
| `flash_switch_v4` | `ERR4.BIN;1` | `970f953a…` | `970f953a…` | yes |
| `flash_switch_v4` | `ERR5.BIN;1` | `7c918f31…` | `7c918f31…` | yes |
| `flash_switch_v4` | `MC00.SHP;1` | `12367af4…` | `12367af4…` | yes |
| `flash_switch_v4` | `MC01.SHP;1` | `3f5e7ab4…` | `3f5e7ab4…` | yes |
| `flash_switch_v4` | `MC02.SHP;1` | `a608e360…` | `a608e360…` | yes |
| `flash_switch_v4` | `MC03.SHP;1` | `fe4b9d82…` | `fe4b9d82…` | yes |
| `flash_switch_v4` | `MC04.SHP;1` | `49233397…` | `49233397…` | yes |
| `flash_switch_v4` | `MC05.SHP;1` | `02179ea7…` | `02179ea7…` | yes |
| `flash_switch_v4` | `MC06.SHP;1` | `89fa13f2…` | `89fa13f2…` | yes |
| `flash_switch_v4` | `MC07.SHP;1` | `b2776f78…` | `b2776f78…` | yes |
| `flash_switch_v4` | `MC08.SHP;1` | `c3538551…` | `c3538551…` | yes |
| `flash_switch_v4` | `MC09.SHP;1` | `f9c524a5…` | `f9c524a5…` | yes |
| `flash_switch_v4` | `MC0A.SHP;1` | `4a8aafea…` | `4a8aafea…` | yes |
| `flash_switch_v4` | `MC0B.SHP;1` | `76c6c033…` | `76c6c033…` | yes |
| `flash_switch_v4` | `MC0C.SHP;1` | `284c9667…` | `284c9667…` | yes |
| `flash_switch_v4` | `MC0D.SHP;1` | `2a3ae96e…` | `2a3ae96e…` | yes |
| `flash_switch_v4` | `MC0E.SHP;1` | `35daca66…` | `35daca66…` | yes |
| `flash_switch_v4` | `MC0F.SHP;1` | `983aca7b…` | `983aca7b…` | yes |
| `flash_switch_v4` | `MC10.SHP;1` | `d97633a6…` | `d97633a6…` | yes |
| `flash_switch_v4` | `MC11.SHP;1` | `736aab3d…` | `736aab3d…` | yes |
| `flash_switch_v4` | `MCED.SHP;1` | `b37c3a64…` | `b37c3a64…` | yes |
| `flash_switch_v4` | `MMPACK.PCA;1` | `353c8638…` | `353c8638…` | yes |
| `flash_switch_v4` | `OPENING0.ST2;1` | `a6b0c040…` | `a6b0c040…` | yes |
| `flash_switch_v4` | `OPENING1.ST2;1` | `7cc5b143…` | `7cc5b143…` | yes |
| `flash_switch_v4` | `OPENING2.ST2;1` | `9e8e87c9…` | `9e8e87c9…` | yes |
| `flash_switch_v4` | `OPENING3.ST2;1` | `a6b842e0…` | `a6b842e0…` | yes |
| `flash_switch_v4` | `OPENING4.ST2;1` | `71807767…` | `71807767…` | yes |
| `flash_switch_v4` | `OPENING5.ST2;1` | `2e697f69…` | `2e697f69…` | yes |
| `flash_switch_v4` | `OPENING6.ST2;1` | `f6f391a9…` | `f6f391a9…` | yes |
| `flash_switch_v4` | `OPENING7.ST2;1` | `e54d7e65…` | `e54d7e65…` | yes |
| `flash_switch_v4` | `XVSOPEN.PCA;1` | `df0055eb…` | `df0055eb…` | yes |
| `flash_switch_v4` | `Track 01` | `fa638baa…` | `fa638baa…` | yes |

Result: all references match.
