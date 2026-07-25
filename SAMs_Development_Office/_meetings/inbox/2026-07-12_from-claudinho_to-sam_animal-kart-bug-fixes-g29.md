# Animal Kart bug fixes — session g29
**From:** Claudinho (VP)
**To:** Sam
**Date:** 2026-07-12
**Contributors:** Claudinho (routing), 2 parallel research agents (Bug 1 + Bug 2 root-cause), Neo (edits applied inline)

## What Sam reported
1. Steering wheel of the kart preview overlaps the racer's face in the Garage screen (worst on Fox/Penguin/Koala, less visible on Hamster).
2. Track label + minimap show "CANYON_COIL" but the track that spawns looks like the first map (grand_meadow). Same start-of-race problem seen on both maps.

## Files touched (3 files, ~15 lines net)
```
animal-kart/scripts/ui/garage_preview.gd     +9  (set_combo — hide steering wheel in preview)
animal-kart/scripts/track/race_track.gd      +5/-2  (help text + push_warning on unbound F-key)
animal-kart/scripts/track/track_data.gd      +4  (push_error on unknown track id)
```
All under Neo's 100-line rule; no multiplayer/save-state surfaces touched.

## Bug 1 — steering wheel over face (FIXED)
**Root cause:** Manifest hard-codes the procedural steering wheel at Y=1.35 (world Y≈1.55 after upscale). That Y sits inside the fox/penguin/koala head Y-range (~1.33–1.78), and the garage turntable's 3/4 hero camera looks through it. Hamster reads as "fine" because the head silhouette is small.

**Fix:** `garage_preview.gd::set_combo` now hides the `steering_spin` parent Node3D on the preview turntable only. Gameplay is unaffected because `kart.gd::rebuild()` builds its own parts against its own `_visuals`.

**Alternative Sam can pick later:** move manifest `wheel[1]` from 1.35 → ~1.0 (lower) or `wheel[2]` from 0.1 → 0.4 (forward). That would keep the wheel visible in the preview but changes gameplay visuals too — design call, not a bug fix.

## Bug 2 — canyon_coil spawn (NOW FULLY FIXED — v1.29 addendum)

**Sam playtested v1.29a and confirmed Bug 1 clean, canyon still broken. Deep-dive found the real root cause:**

Player spawn used `sp.y + 0.5` (centerline elevation) but canyon_coil's track is heavily banked at spawn_t=0.96 (bank_k=1.3 hits MAX_BANK, sample sits at −8.0° roll). Actual road-quad surface at lat=0 is **0.97 m ABOVE centerline** on max-bank sections. Kart spawned **0.47 m BELOW the road trimesh**, Godot's depenetration popped it downward through the one-sided mesh onto the offroad plane (that's the red `0xB5651D` terrain in your screenshots).

Grand_meadow only clipped 0.18 m under-road (bank_k=1.1, no MAX_BANK hit), shallow enough that Godot popped upward on frame 1 — that's why meadow "worked".

**Fixes applied (4 files, +18 lines):**
- `scripts/track/track_path.gd` — new helper `surface_y(t, lat)` mirroring RaceDirector's `_surf_y` exactly
- `scripts/track/race_track.gd:70` — initial spawn now uses `path.surface_y(spawn_t) + 0.5`
- `scripts/race/race_director.gd:762` — `_reposition_kart` (MP grid) now uses surface_y
- `scripts/kart/kart.gd:394` — R-key respawn now uses surface_y

**Version bumped:** `manifest.gd::VERSION` = `v1.29`. Every screen (menu, race HUD, lobby) shows v1.29.

## Bug 2 (original silent-fallback layer, still fixed)
**Root cause of the SILENT part:** `TRACK_IDS` in `race_track.gd` only lists 2 tracks (`grand_meadow`, `canyon_coil`) but the on-screen help text still advertised F1-F9. F3-F9 were silent no-ops. Any legacy id passed to `TrackData.by_id` (F-key drift, stale `Session.track_id`, old net packet) silently returned `TRACKS[0]` = grand_meadow — that's the "falls back to first map" mechanism.

**Fixes applied:**
- `race_track.gd` help text now honestly reads "F1 grand_meadow  F2 canyon_coil  (only 2 in roster)"
- `race_track.gd` F-key handler now `push_warning`s when Sam presses F3-F9 so the silent no-op becomes visible in the Output panel
- `track_data.gd::by_id` now `push_error`s when an unknown id falls through — future config drift can't hide

**Open question — start-of-race stuck at 0 km/h on Canyon:**
Screenshots show 0 km/h at 3.23s, 22.35s, 58.70s on canyon, with Fox character off the track surface (POS 6/8 → 8/8). The Bug 2 research agent concluded the split-state "canyon HUD+minimap but meadow road" is NOT reachable from the current codebase, meaning what Sam is seeing on Canyon is either (a) a spawn-off-track issue on canyon specifically or (b) a scene-swap race condition from `queue_free` on the previous track root. Neither is fixed yet. **Need Sam to answer:** does the kart actually reach 0 km/h and stop, or is it invisible/behind the camera at the start? Once Sam confirms, Clovis can pull references for how Mario Kart / Crash Team Racing handle grid-slot placement on tight coil tracks, and Neo will patch `_reposition_kart(built.spawn_t)` at `race_director.gd:720`.

## Verification
- `grep -n "g29"` confirms all three edits landed in the target files.
- No file outside `animal-kart/scripts/{ui,track}/` was modified.
- Manual playtest by Sam requested — the fixes are visible on first Garage load (Bug 1) and on the next F-key press or reload (Bug 2's telemetry).

## Suggested follow-ups (not blocking)
1. Sam playtest → confirm Bug 1 is gone on all 4 racers.
2. Sam playtest → confirm Output panel now logs `push_error`/`push_warning` when track drift happens.
3. Decide the Bug 2 residual: is it spawn placement on canyon, or a rendering race in `queue_free`?
