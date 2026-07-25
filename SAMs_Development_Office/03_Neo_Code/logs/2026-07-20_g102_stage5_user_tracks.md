# 2026-07-20 — g102: Fortnite-of-Karts Stage 5 (runtime track builder core)

**Commit `5f5b76f` (Manifest v1.73).** Also today, out of band: g101 `10c8b75`
(frostfang median one-way curb fixed + honest raycast curb contract — see its
own memory entry).

## What shipped (flag `user_tracks`, ON)
- **UserTrack** (`scripts/track/user_track.gd`, new): loads player-authored
  track JSONs from `user://tracks/` — house loader discipline; user keys
  overlay a deep copy of the first built-in track so no build stage can hit
  a missing key; validation = structural checks + THE CORRIDOR RULE (a loop
  may never pass within width+4 m of itself; 256-sample self-distance test —
  the frostfang-median condition can't be authored in).
- **TrackBuilder.build(parent, id_OR_dict)** — the audit §6.6 seam. Dicts
  choose visuals via optional `palette`/`light_rig` keys naming an existing
  Manifest set (fallback meadow). String argument = byte-identical pre-g102.
- **KEY_U** (debug builds): cycles user tracks → back to built-ins; the first
  press seeds `assets/tracks/user_example_track.json` into user://tracks —
  16 points, ~1.2 km, gentle hills, one boost pad, 3 item rows, corridor
  margin 2× (simulated). One key from fresh install to driving a user track.
- Director, AI, minimap, respawns, grid, item boxes and even TT ghosts run
  user tracks UNCHANGED (ghost file keys off the dict id).

## Verification
gdparse ×4 incl. the new class; completeness/identity audit ALL PASS (13 flags,
dict-bypass fallbacks, KEY_U gating, orphaned-else sweep of edited regions);
example track corridor-simulated PASS (worst 56 m vs 28 m limit); device
sha256 ×6; commit via git show. NOT COMPILE-TESTED — Sam is first to run.

## Sam gate (PENDING)
1. In any race (debug build) press **U** — flash "USER TRACK: user_example.json",
   the race reloads on a grey-box meadow loop that never saw Blender.
2. Drive it: AI race it, minimap draws it, R-respawn works, item boxes and the
   boost pad fire. Knockout/TT work on it too (TT saves its own ghost).
3. Press U again — back to the built-in track.
4. Optional: copy the JSON in user://tracks, move some points, press U — your
   edit drives. A broken file is rejected with a reason and the race stays up.
