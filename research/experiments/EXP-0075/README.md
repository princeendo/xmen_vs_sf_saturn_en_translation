# EXP-0075 (Options): The White Flashes, and a Row That Turns Them Off

Task: OPT-001
Status: DONE (built, checked offline and seen in the game 2026-12-22)
Confidence: CONFIRMED for the Shun Goku Satsu and Rogue's copy keeping their
white with OFF, the win quote's and Cammy's ending's flashes, the saved
setting and what type 2 is (seen in the game);
SUPPORTED for the rest of the engine's map

## Observation

A player's feedback, passed on by the user (verbatim, shortened): their own
high work RAM patches remove the full-screen white flashes, and "they mostly
work but the only issue is that they also remove the white flash in certain
special moves where it should be retained (e.g. Akuma's "Shun Goku Satsu"…)".
They ask for "an extra option that allows the user to enable/disable the white
flash", keeping it "for certain special moves, even when the flash is disabled
in the options menu". Their XvSF patches:

| Address | Patch | Their description |
| --- | --- | --- |
| `0x0604409C` | `E000` (`mov #0,r0`) | flashes in fights |
| `0x06044066` | `E100` (`mov #0,r1`) | main menu and win quote flash |

## What the Code Says

From the disassembly of the untouched `MMPACK.PCA`, `MCED.SHP` and fighter
files. R11 is `0x060F8000` in this code.

- **State:** type `0x060F5412`, timer `0x060F540C`, enable `0x060F53FC`,
  colour `0x060F5408`. The frame step `0x06044006` runs the type's handler
  (table `0x06044044`) while the timer is not 0, and clears the enable
  otherwise, or when the byte at `0x0600201D` is not 0. The enable
  decides whether the colour reaches the VDP2 shadow (`0x06061394`).
- **Type 0**, handler `0x0604405C`, starter `0x06043EA0`: solid white. The
  second patch above is inside this handler, so it removes every type 0.
- **Types 2-14 and 20**, handler `0x06044086`: a word pair (enable, colour)
  per frame from the table at `0x06044364`; `0x0604409C` reads the enable.
  Starters: `0x06043EBC` (2, 16 frames), `0x06043ECA`, `0x06043EE2`,
  `0x06043EFA`, `0x06043F12` (4-10, one frame, only when no flash runs:
  the hit flashes, chosen from byte 23 of the attack record by the jump table
  at `0x0604AA3A`), `0x06043FA6` (20, 24 frames, the K.O. flash). No starter
  for 12 or 14 was found.
- **Who starts them:** types 4-10 only that jump table. Type 20: `0x06049A5C`,
  `0x0604A658`, `0x0604D1DE`, each behind a flag (+`0x15B` of the fighter,
  whose vitality is at +`0x210`; vitality words from `0x060F4210`, D-040)
  that it sets to `FF`, and only at vitality 0. Three states
  (`f00007684`, `f00009769`, `f00050471`) hold the colour `00CC`, which only
  type 20's first frame writes, with a super's background (type 16) after it;
  in each, the opponent has vitality 0 and the flag at `FF`. So type 20 is the
  K.O. flash, and a super that finishes the opponent starts it while the super
  runs (SUPPORTED). Type 2: `0x0606D91C`, in an object's handler
  that also plays a sound and copies a palette; a later state of it
  (`0x0606DA0C`) waits for the timer to reach 0. In the game it is the strobe
  behind a fight's "FIGHT!" (below).
- **Types 16, 18 and 22** (`0x06043F2C`, `0x06043F5C`, `0x06043FB4`): the
  super moves' backgrounds (SUPPORTED for 16, running in `f00009769`, whose
  preview shows one; 18 and 22 from their code only). Not changed.
- **Who starts type 0:** six places in `MMPACK.PCA` and one in `MCED.SHP`,
  each setting the timer to 4 straight after; and two fighter files:
  `MC0F.SHP` (Gouki, decoded `0x8EE6`), which then sets the timer to 2 every
  frame for 64 frames while it draws hit sparks; and
  `MC03.SHP` (Rogue, decoded `0xBDB6`), nearly the same code: the same
  start, 64-frame count and timer writes. It differs in the value after the
  start (`E014` for `E006`), the value stored at +0x80 (`E123` for `E122`), a
  call that only Gouki's makes at the end (`0x8F86`), and its spark call,
  which holds `9999 9999` on the disc. In two states (`f00009769`,
  `f00009975`), with Gouki's file loaded at `0x060B0000`, that long holds the address of
  the Gouki file's spark routine (`0x060BC3A0`), so this is most likely her copy of his super (SUPPORTED); its white was seen
  in the game (below).
- **Gouki's is the Shun Goku Satsu** (CONFIRMED, "In the game" below): it is the only
  type 0 start in his file, it is held far longer than any other, and the
  player reports that the two patches together remove that move's white; only
  the second one acts on type 0.
- **The search** (`scan.py`): the starters' addresses as longs, and direct
  branches, in `MMPACK.PCA`; as longs in every other file, as it is and, for
  the 69 files a decoder accepts, decoded. The other 166 (mostly sound, pictures,
  `CPK` and `EMM` programs, `.PRS` art) were searched only as they are, so a
  caller inside compressed data there would be missed. Code can also reach the
  state words by 16-bit offsets from R11, which `scan.py` does not look for;
  reviewers searched for those in the decoded files. Besides the engine and
  the starts above, they found one writer, a block at `0x06055DC0` that writes
  one value to many state words, and two more readers of the timer:
  `0x0605D8BA`, which waits for the flash started at `0x0605D8AA` to end, and
  `0x06076D3A`, in an object's handler. The option leaves every timer as it
  was, so neither sees a change.

So the patches lose the Shun Goku Satsu's white because it is a type 0, the
same as the menu's; the caller is what tells them apart.

## Hypothesis

Redirecting the seven 4-frame type 0 starts to type 2's starter, and reading
the table's enable word as 0, hides every flash except the two the fighter
files start, and leaves every timer as it was.

## Controlled Change

One build option, `--flash-switch`, on top of `name_toggle_v4`
(`tools/disc/flash_option.py`, `tools/disc/name_toggle.py`): a WHITE FLASH
row in Options (ON, the default, or OFF; `0x0601E371`, 0 or 1) and a routine,
called each V-blank before the names routine, that keeps these eight words at
one value or the other:

| Address | ON (the game's own) | OFF | Purpose |
| --- | --- | --- | --- |
| `0x0604409C` | `6065` | `E000` | table types' enable word reads 0 (the player's first patch) |
| `0x060530AA`, `0x0605386C`, `0x060539D2`, `0x06053AE6`, `0x0605D8AE`, `0x0605D8E4` | `3EA0` | `3EBC` | low word of the starter's address: type 2 for type 0 |
| `0x060D4302` (`MCED.SHP` at `0x060D2000`) | `3EA0` | `3EBC` | the same, in the endings |

Each is written only while the word before and the word after are the site's
own and the word itself is the other value. On the disc all eight keep the
game's bytes.

Changed on the disc, all in `MMPACK.PCA` (`tools/disc/name_toggle.py` lists
the changes; `tools/disc/build_english.py` checks each original before
writing):

| Address | Untouched | `name_toggle_v4` | `flash_switch_v4` | Purpose |
| --- | --- | --- | --- | --- |
| `0x06014958` | `060148C0` | `002FF900` | `002FFC64` | the V-blank hook calls the flash routine first |
| `0x060289EA`, `0x06028A56`, `0x06028A9A` | `E70A` | `E70B` | `E70C` | the cursor's last row |
| `0x06028A02`, `0x06028A6E`, `0x06028AB2` | `E70B` | `E70C` | `E70D` | the same with COMBO GAUGE shown |
| `0x06028560`, `0x06028568`, `0x06028524`, `0x06028528` | `0602A234`, `0602A248`, `0602A25E`, `0602A272` | `002FF9D0`, `002FF9E6`, `002FF9FE`, `002FFA14` | `002FF9D0`, `002FF9E8`, `002FFA02`, `002FFA1A` | row lists with WHITE FLASH |
| `0x06027F78` | `06028128` | `002FFB20` | `002FFB48` | the rows' handlers, 14 entries |
| `0x06028C68` | `0602A500` | `002FFB82` | `002FFBDC` | the routine that draws the added rows' values |
| `0x002FF900`, the third segment | none | `0x2EC` bytes, SHA-256 `8ec89d5f4b2f9e78772f016e5c27efa7c965decff3734232fa77740c5c00742f` | `0x410` bytes, SHA-256 `643ecd28661463d3ad743180a74d4d005c17cb0e9f1a0448e7ff8c91708fe424` | names routine, menu, flash routine |
| file offset `0x18`, the header's length of that segment in longs | no third entry | `000000BB` | `00000104` | loads all of it |

Expected: the row and its values draw and step, everything else as in
`name_toggle_v4`. Observed: the bytes, from the build's `changes.json`; the
screen, "In the game" below.

The Options rows: WHITE FLASH is state 12 on line 25, after NAMES; the hidden
COMBO GAUGE row, when unlocked, becomes state 13 on line 27. "PRESS START
BUTTON TO EXIT" follows on line 27, the last visible one, or line 29, below
the screen, when COMBO GAUGE shows (START still exits).

**The setting's byte.** `0x0601E371` is in the block BACK UP: SAVE writes
(`0x0601E350`-`0x0601E417`, `EXP-0069`), next to NAMES. `scan.py` found no
literal for it (with the limit on undecoded files above), its neighbours in
use (`0x0601E36E`, `0x0601E3BA`) are single-byte counters, and it was 0 in
all ten extracted states (hashes below). Write log: below.

## Prediction

- Only `MMPACK.PCA` differs from `name_toggle_v4`.
- ON: each flash shows on the same frames as in the untouched files.
- OFF: none shows, except Gouki's and Rogue's own, on the same frames as
  before; every timer runs as before.

## Inputs and Provenance

- Source track 01: SHA-256
  `c904a38644964e91e6dc0ee93ea41e921ca673efe708a8e2658207c736bfda70`.
- Program image and caption art: as `name_toggle_v4`
  (`data/regression/references.json`).
- The two patches: the player's message, quoted above.
- Prior work read, not copied: MSHvSF `OPT-001` to `OPT-006` (its EXTRA
  OPTIONS menu), Night Warriors `EDITION-002` (a row with a spare save byte,
  0 as the default) and Cyberbots `OPT-001`. XvSF's own NAMES row
  (`LOC-009`, `LOC-010`) is the base used.

## Tools and Environment

Python through `./invenv.sh`; `tools/sh2/run.py`, a small SH-2 interpreter
written for this task. No emulator.

## Procedure

1. Build with `--flash-switch` (the reference `flash_switch_v4`).
2. `engine.py` on the built files. It places the decoded files where the game
   loads them, then for each start runs the game's own code: the start, and
   each frame the V-blank routine and the frame step. For the two fighter
   files it then runs, for 64 frames, only the move's write of 2 to the timer.
   The 64 is the count the move loads (`mov #64`, `MC0F` `0x8EDA`), read from
   the code; the move itself (sparks, its countdown) is not run.
3. `scan.py` on the untouched disc and on ten save states.

## Actual Result

- **Build:** exit 0. Of the 34 changed files only `MMPACK.PCA` differs from
  `name_toggle_v4` (SHA-256 `353c8638…6ede`); track 01
  `fa638baaf42c4cfb031e857031ff6439d57e968be5a287660af062e8a3942f01`.
  The flash routine is at `0x002FFC64`; the third segment ends below
  `0x00300000`.
- **Engine** (frames with the enable set; colour given when not white):

  | Start | Untouched | WHITE FLASH ON | OFF | As predicted |
  | --- | --- | --- | --- | --- |
  | shared, `0x060530a6` | 0-3 | 0-3 | none | yes |
  | shared, `0x06053868` | 0-3 | 0-3 | none | yes |
  | shared, `0x060539ce` | 0-3 | 0-3 | none | yes |
  | shared, `0x06053ae2` | 0-3 | 0-3 | none | yes |
  | shared, `0x0605d8aa` | 0-3 | 0-3 | none | yes |
  | shared, `0x0605d8e0` | 0-3 | 0-3 | none | yes |
  | ending, `MCED` | 0-3 | 0-3 | none | yes |
  | type 2, strobe | 0-2, 5-6, 9-10, 13-14 | the same | none | yes |
  | type 4, hit | 0 | 0 | none | yes |
  | type 6, hit | 0 (`FF00`) | 0 (`FF00`) | none | yes |
  | type 8, hit | 0 | 0 | none | yes |
  | type 10, hit | 0 | 0 | none | yes |
  | type 20, K.O. | 0 (`00CC`), 1-2, 5-6, 9-10, 13-14, 17-18, 21-22 | the same | none | yes |
  | Gouki, `MC0F` (Shun Goku Satsu) | 0-65 | 0-65 | 0-65 | yes |
  | Rogue, `MC03` | 0-65 | 0-65 | 0-65 | yes |

  The timers were equal in all three columns, frame by frame.
- **Another flash during a held one** (started at frame 20; no prediction was
  made):

  | At frame 20 of Gouki's | Untouched and ON | OFF |
  | --- | --- | --- |
  | type 0, a shared start | 0-65 | 0-19 |
  | type 2, strobe | 0-64 | 0-19 |
  | types 4-10, hits | 0-65 | 0-65 |
  | type 20, K.O. | 0-19, 20 (`00CC`), 21-64 | 0-19 |

  Hits do not disturb the held white. A K.O. flash, type 2 or a shared start
  during it would end it with OFF, but not with ON.
- **Scan:** the callers listed above; no reference to `0x0601E371`, which was
  0 in each of these states:

  | State | Bytes | SHA-256 | Rogue's spark long (`0x060DDDE4`) |
  | --- | --- | --- | --- |
  | `re004/f00002973.mcs` | 3,830,943 | `c412271eab7b0650cee9f7e607fbe31769e57593523b15f560232eb89b8326d5` | not loaded |
  | `re004/f00007633.mcs` | 5,174,783 | `8d4bf6f29ba14f01d35fcc95d95166dc2b549c53cf5fa328793890f319c5f5ba` | `99001E99` |
  | `re004/f00007684.mcs` | 5,180,846 | `8e4a8b0143270f4c284654b761dd3b7d65a8886b988e582fdad27b97cf9c56d4` | `99001E99` |
  | `re004/f00009503.mcs` | 5,402,661 | `4fdf89447f50a353decdade2c89972413d1a6aba6acb47592930f824b1afaece` | `99001E99` |
  | `dbg003/f00009769.mcs` | 5,136,397 | `911c14d6d1d87b398e324d58ab1f4866775a734364011571bdb1f2995987b09d` | `060BC3A0` |
  | `dbg003/f00009975.mcs` | 5,158,374 | `1679e26f3460d5e5ba4e146378c765de3fb256007a734ce2e599b117f82c499c` | `060BC3A0` |
  | `end003/f00050471.mcs` | 5,121,305 | `a8d427cee44bcd0e32ec7f8a7c5c1dd14c40a88e278f2630ddb4bacdd4102b37` | not loaded |
  | `end015/f00137457.mcs` | 5,835,682 | `7bd584aa09ab3fcf92e6841beea4041a13e80f39be822fad15972f4f0aad748f` | not loaded |
  | `end001/f00220576.mcs` | 5,278,395 | `70c8db20d38e9db28ec3a736e55f75bd4620e7b00324a8c6124515fd36b50519` | not loaded |
  | `end001/f00221258.mcs` | 5,273,423 | `dbad90c0412c80f7ebc7dc7512329ba313a0252d8e3ae91275bffbb962a72384` | not loaded |

### In the game (2026-12-22, `flash_switch_v4`, patched Mednafen, 4 MB cart)

**The user's play** (`play_check.py`, two boots; screenshots and a write log):

- **Row:** WHITE FLASH under NAMES, ON, then OFF; the exit line readable below
  it; COMBO GAUGE hidden.
- **Saved:** BACK UP: SAVE with OFF; after closing and booting again, the user
  read OFF in Options.
- **Writes to `0x0601E371`** over both boots (Options, a save, a load, part of
  a fight, attract): the BIOS (`0x00002364`) and `0x06009224`, both during
  start-up, and the menu's stepper (`0x06029CEC`) once. No other.
- **Hits with OFF:** 40 hit flashes (type 4) started; no screenshot of the
  fight (four a second) is white.
- **Main menu:** its flash started as type 0 with ON and as type 2, hidden,
  after OFF.

**The Shun Goku Satsu** (`in_game.py move`): scripted inputs from a state of
the user's fight, level 3 and the opponent's position written to RAM; one
state, replayed four times. The type 0 start is Gouki's own. Run twice, with
the same frames both times:

| Setting | Opponent | White from the start to | Then |
| --- | --- | --- | --- |
| OFF | survives (damage at 59) | 61 | nothing |
| ON | survives (damage at 59) | 61 | nothing |
| OFF | finished (K.O. flash started at 58) | 59 | nothing |
| ON | finished (K.O. flash started at 58) | 59 | `00CC`, then the K.O. strobe |

So OFF keeps the move's white. As the finishing blow it ends 2 frames before
it would otherwise: the damage comes only at the move's end, so the K.O.
flash does not cut it short in a way a player would see.

**A win quote and the next fight** (`in_game.py quote`, from the same state,
the opponents' vitality at 0): the win quote screen starts one shared flash,
white with ON and hidden (type 2 in its place) with OFF; the
next fight's "FIGHT!" starts type 2 in both.

**Rogue's copy** (`in_game.py rogue`): Rogue, brought in from the CPU team
against Gouki, put into her super 8 (`MC03.SHP` decoded `0xBD72`, chosen by the
byte at +`0xD4`) by writing her state words. Near the end the opponent gets the
state a held one has in Gouki's own move, so her code deals its damage. White
from her start (type 0, her file's) to 61 with OFF and with ON; as the
finishing blow to 59 with both, when the K.O. flash starts, and the strobe
follows with ON only: the same frames as Gouki's. The screenshots show the
full white with OFF.

**An ending** (`in_game.py ending`): `MCED.SHP`'s one type 0 start is in the
sixth step of the third scene of slot 17, Cammy (scene table `0x060D2C90`, by
the slot at `0x060F511A`; the scene's steps `0x060D4070`). An arcade run with
her as first pick, on this image, reached her ending after 12,690 frames. At
"Finally Cammy has built some good memories." (frame 2347 of it) the game
starts 8 flashes, 6 frames apart: with ON each is white for 4 frames, with OFF
all 8 become type 2 and nothing shows. The replay was run from the state that
run saved, after a first try stepped too slowly. Juggernaut's ending, played
through to the game over screen with both settings, starts no flash.

**The row with COMBO GAUGE** (`opt_walk.py`, the flag `0x0601E36C` written):
twelve rows, WHITE FLASH on line 25 and COMBO GAUGE on line 27, no exit line
(as computed). Right on each changes its own byte only: COMBO GAUGE
`0x0601E359` to 1 (`FULL`), WHITE FLASH `0x0601E371` to 1 (`OFF`), NAMES
`0x0601E370` to 1.

**All six shared starts** (`in_game.py lose`: an execution log on each call,
with ON and with OFF; the PCs are the `trapa #62` before
the address word):

| Call | Screen | Flash |
| --- | --- | --- |
| `0x060530A6` | win quote (won or lost fight) | once, as it opens |
| `0x06053868` | continue screen | once, as it opens |
| `0x060539CE` | continue screen | at every count, 101 frames apart |
| `0x06053AE2` | continue screen, START pressed | once |
| `0x0605D8AA`, `0x0605D8E0` | title logo, as it appears | two, 6 frames apart |

With ON each shows white; with OFF none does. (What was called the main
menu's flash above is the title logo's, just before the menu.) Three arcade
runs, two of them to an ending, started no other. Type 2 starts at each
"FIGHT!".

**Failed tries:** writing another slot to `0x060F511A` as an ending begins
crashes the game (the wrong character's file is loaded), so those runs say
nothing about flashes.

**ON against `name_toggle_v4`** (`in_game.py compare`): one state played on
each build, the older one with its own disc and its own code written over the
471 bytes of `MMPACK.PCA` that differ. For every frame the flash's type,
colour and enable were read. Flashes, as type and frames lit (white unless
given), the same in both builds and in the same order:

| Scene | Flashes in each build | Start, older minus new |
| --- | --- | --- |
| Shun Goku Satsu as the finishing blow | 0: 58; then 20: 1 (`00CC`) and six of 2 (the K.O.) | 0 |
| 500 frames of the user's fight | 4: five of 1 (hits) | 1 |
| Title logo | 0: 4, 4 | 4 |
| Win quote, then "FIGHT!" | 0: 2; 2: 3, 2, 2, 2 | 2 |
| Win quote after a loss, continue screen | 0: 2, then nine of 4 | -2 |
| Cammy's ending | 0: eight of 4 | 1 |

The start moves by up to 4 frames, by one amount for a whole scene. Two runs
of one build also differ, by 0-1 frame at the title, so the pictures cannot be
compared frame by frame. At the title the 4 repeats (3-5 over nine pairs of
runs); its cause is UNKNOWN. There, moved into step, 64 of 85 pictures are
byte for byte the same, the flash's among them. Of the other 21, 19 are in the
scene's opening, before the flash (most are the same pictures shown a frame
earlier or later), and two differ in 0.8% of their pixels.

**Not observed:** types 6, 8 and 10 (hits) in the game, only by running their
code; Rogue's copy on `name_toggle_v4`.

## Conclusion

The option does what was asked: OFF removes every shared flash and
keeps the white screens of the Shun Goku Satsu and of Rogue's copy, because
those are started from the fighters' own files. With ON, each scene
compared has the same flashes as `name_toggle_v4`.

## Uncertainty and Alternatives

- The interpreter shows what the code computes, not what the VDP2 draws.
- `engine.py` does not compare the colour word left after a flash, which
  differs with OFF and which the super backgrounds' palette also takes. A
  reviewer found that the background's tiles in `f00009769` and `f00007684`
  do not use that palette entry, so nothing visible should change; 18 and 22
  were not seen running.
- OFF also hides type 6's one-frame `FF00` flash and the K.O. flash, as the
  player's own patch does.
- With OFF, a K.O. flash or a shared start during a held white turns the rest
  of it off (table above). For the Shun Goku Satsu only the K.O. flash does,
  2 frames before the end, and the same for Rogue's copy.
- Rogue's move was started by writing her state, not by a player's inputs, and
  the held opponent's state was written too. How a player gets the move was
  not seen.
- `MMPACK.PCA`'s packed form copies the word at `0x0604409C` to `0x060440A4`
  as it unpacks. A V-blank with OFF landing exactly between the two writes
  would leave `E000` there until the next load. Not seen; the window is a few
  bytes of unpacking. (Other packed copies go from one site to another, where
  the routine corrects them.)
- The opening sequence is a different program, `XVSOPEN.PCA`, which does not
  use this engine, so neither the option nor the player's patches change it.
  Whether it has full-screen white flashes is UNKNOWN; the one flash recorded
  there is a caption's (`EXP-0065`). The attract
  mode's demo fights should follow the option, since fights use this engine
  (not seen).

## Reproduction

```bash
./invenv.sh python -m tools.disc.regression --keep --only flash_switch_v4
./invenv.sh python research/experiments/EXP-0075/engine.py build/regression/flash_switch_v4/files
# states: local/checkpoints/ + the table's path, each extracted with
# tools.memory.mcs_extract into local/opt001/st/<name>
./invenv.sh python research/experiments/EXP-0075/scan.py local/opt001/st/*
# in the game: play, then the move from a state of that play, then a win quote
./invenv.sh python research/experiments/EXP-0075/play_check.py local/opt001/play2
./invenv.sh python research/experiments/EXP-0075/in_game.py move local/opt001/r_m \
  local/opt001/play2/play/states/f00007184.mcs
./invenv.sh python research/experiments/EXP-0075/in_game.py quote local/opt001/r_q1 \
  local/opt001/r_m/move.mcs 1
./invenv.sh python research/experiments/EXP-0075/in_game.py rogue local/opt001/r_rogue \
  local/opt001/play2/play/states/f00007184.mcs
# Cammy first, Wolverine second, from the main menu; then her ending
CUE="build/regression/flash_switch_v4/image/X-Men vs. Street Fighter (Japan) (3M).cue"
P=local/opt001/play2
./invenv.sh python research/experiments/EXP-0068/opt_walk.py "$CUE" local/opt001/k2 \
  wait:60 load:$P/play/states/f00003599.mcs wait:10 poke:0601E371:01 keys:d wait:30 \
  keys:s wait:240 keys:u keys:r shot:first keys:a wait:40 keys:l shot:second2 keys:a \
  wait:60 keys:aaa wait:600 save:start
./invenv.sh python research/experiments/EXP-0075/in_game.py ending local/opt001/r_end \
  local/opt001/k2/start.mcs
# the menu with COMBO GAUGE shown, from a state inside Options
./invenv.sh python research/experiments/EXP-0068/opt_walk.py "$CUE" local/opt001/m2 \
  wait:60 load:$P/reload/states/f00010669.mcs wait:10 poke:0601E36C:01 poke:0601E371:00 \
  keys:s wait:180 keys:s wait:180 shot:flag keys:dddddddddd wait:30 peek:0601E335:1 \
  keys:d wait:30 keys:r wait:30 shot:gauge peek:0601E359:1 keys:u wait:30 keys:r wait:30 \
  shot:flash peek:0601E370:2 keys:u wait:30 keys:r wait:30 peek:0601E370:2
# the shared starts: a lost fight, START on the continue screen, the title (0 = ON, 1 = OFF)
G=research/experiments/EXP-0075/in_game.py
./invenv.sh python $G lose local/opt001/r_l0 local/opt001/r_m/move.mcs 0
./invenv.sh python $G lose local/opt001/r_c0 local/opt001/r_m/move.mcs 0 900
./invenv.sh python $G lose local/opt001/r_u2 $P/reload/states/f00007141.mcs 0 0
# ON against the older build
./invenv.sh python -m tools.disc.regression --keep --only name_toggle_v4
./invenv.sh python $G compare local/opt001/d_finish local/opt001/r_m/move.mcs finish 0 300
./invenv.sh python $G compare local/opt001/d_play $P/play/states/f00007184.mcs watch 0 500
./invenv.sh python $G compare local/opt001/d_title local/opt001/r_u2/press.mcs watch 50 140
./invenv.sh python $G compare local/opt001/d_end local/opt001/r_end/ending.mcs watch 2320 2430
./invenv.sh python $G compare local/opt001/d_win local/opt001/r_m/move.mcs win 0 1650
./invenv.sh python $G compare local/opt001/d_lose local/opt001/r_m/move.mcs lose 0 1560
```
