# Vendored gpSP

This directory used to be a git submodule (sylverb/gpsp, branch `gnw-port`,
commit 0820dee). It is now a plain copy of the gpSP tree that ships with
Macs75's Game & Watch GBA core, so that its interpreter and renderer work can
live in this repository:

- Source: https://github.com/Macs75/gba-retro-go-sd, `src/gpsp/`
- Commit: 06c45a95f1e46513c87a0b5a287d1ec2e3bf2db7 (v0.1.0, 2026-11-22)

That tree is sylverb's gnw-port gpSP plus Macs75's changes (faster interpreter
with threaded Thumb dispatch, generic idle-loop skip hooks, renderer work, the
64 KB cart save). The full list with measurements is in his
`docs/changes-v0.1.0.md`.

### Picked from v0.1.1 (2026-12-07)

Two changes from upstream's v0.1.1 that need no game HLE, applied on top of
v0.1.0 exactly as upstream wrote them:

- `dcd33f6` + `14afbe5`, `video.cc`: unrotated, wrapping rotate/scale layers
  drawn a tile row at a time at 1:1 (`affine_unscaled_run`). The linker
  placement follows upstream's `ld/gba_core.ld`: the plain-colour renderers
  keep their v0.1.0 offsets from `__gba_data_start` (padded up to, not
  asserted as upstream does: other compilers make them a few bytes longer),
  the two changed dispatchers and the new walks go to the end of the RAM
  code.
- `73820c1` (scan part only), `gba_memory.c`: the save-type scan reads only
  the ROM file's own bytes, not up to 32 KB of whatever follows it in flash.

The rest of v0.1.1 is game HLE (Tony Hawk's Pro Skater 2/3/4, Demons of
Asteborg DX, the Maxmod mixer, the HLE RAM window) and is not carried over.

## Local changes

Only one, so that a future sync is a straight copy plus this edit:

- `gba_memory.c`: `#include "../porting/gba_backup_bank.h"` became
  `#include "gba_backup_bank.h"` (this repository keeps that header in
  `Core/Inc/porting/gba/`).

The other files ported with this tree, and what differs from upstream in each:

| File | Upstream | Local change |
|------|----------|--------------|
| `tools/gba_m4a/m4a_*.c/.h` | `src/m4a/` | `m4a_gpsp.c`: the copy of the game's mixer to the AHB heap is off (`GBA_M4A_MIX_TO_AHB`, see there). `m4a_reverb.c`: include paths. |
| `Core/Src/porting/gba/gba_idle.c` | `src/porting/` | none |
| `Core/Src/porting/gba/gba_scale.c` | `src/porting/` | no `gw_core_bridge.h` |
| `Core/Src/porting/gba/gba_backup_bank.c` | `src/porting/` | stdio mapped onto littlefs (`fs_*`), code kept out of the XIP area; function bodies unchanged |
| `Core/Src/porting/gba/gba_frontend.c`, `gba_bios_hle.c` | `src/porting/` | none |
| `Core/Src/porting/gba/gba_hle_stub.c` | `src/hle/gba_hle_table.c` | no games: the game-HLE overlays are not carried over |

Not carried over from upstream: the game-HLE overlays (`src/hle/`), the audio
ring and 59.73 Hz pacing (`gba_timing.c` and the ring in `main_gba.c`: they need
SD-firmware audio and LCD calls this firmware does not have), record/replay
(`gba_rec.c`) and the profiler (`gba_prof.c`, `gba_pchist.c`).
