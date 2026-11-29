/* gba_hle_stub.c -- the game-HLE hook with no games in it.
 *
 * Macs75's core (gba-retro-go-sd) can run the hottest routine of a handful of
 * games natively: the interpreter (cpu.cc) calls game_hle_fn when a jump lands
 * in [game_hle_pc, game_hle_pc + game_hle_size), and gba_hle_select() arms it
 * at load by copying that game's routine into a window in ITCM. This port
 * does not carry those overlays yet: the window needs ITCM this firmware does
 * not have spare. So load_gamepak's call lands here and disarms the hook, and
 * with game_hle_size at 0 the interpreter's range test never matches.
 *
 * To bring a game back: add its src/hle/hle_<game>.cc, Macs75's
 * gba_hle_table.c in place of this file, and the OVERLAY window from his
 * ld/gba_core.ld to the GBA section of STM32H7B0VBTx_FLASH.ld.
 */
#include "../../../../external/gpsp/common.h"   /* gpSP's: another common.h is earlier in the path */
#include "gba_hle.h"

GBA_COLD void gba_hle_select(const char *game_code)
{
    (void)game_code;
    game_hle_pc = 0;
    game_hle_size = 0;
    game_hle_fn = 0;
}
