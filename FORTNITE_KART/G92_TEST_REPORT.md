# g92 TEST BUILD — what Sam needs to know (commit `38ef0e7`, Manifest v1.61)

**NOT COMPILE-TESTED** (agents can't run Godot). gdparse-verified, tails asserted, WEB-space conventions cross-checked against splat/camera code. You are the first person to run it.

## What shipped (all flag-gated, kart.gd untouched)

1. **FeatureFlags autoload** (`scripts/core/feature_flags.gd`) + `assets/config/features_test.json` — the test-build switchboard. Delete the JSON or set a flag false = pre-g92 behavior exactly.
2. **Camera tuning** — every ChaseCamera constant now reads from `assets/config/camera_tuning.json` (defaults = the old literals verbatim, so nothing feels different until you edit). New opt-in knobs: `drift_yaw` (camera swings with drift, try 0.10-0.20), `shake_enabled` (false = comfort mode), `fov_kick_scale`.
3. **Slipstream** — tuck in behind a rival (≤14 m, ±14°, ≥1 s at speed) → "SLIPSTREAM!" flash + boost. Tunables in features_test.json.
4. **Boost pads FIXED** — they were silently dead on all 9 GLB tracks (data existed, no Area3D ever spawned — audit §6.4). Director now spawns them + emissive orange decals from track_data.

## Test drive (10 min)

1. Open the Godot editor once (picks up the new autoload from project.godot). Console must print: `[FeatureFlags] g92 loaded — flags ON: [camera_tuning, slipstream, boost_pads_runtime, boost_pads_visuals] | camera keys: 25`.
2. Race grand_meadow: camera should feel **identical** to yesterday. Orange glowing strips should now exist on the road (the boost pad spots) — drive over one → boost.
3. Draft an AI down a straight ≥1 s → SLIPSTREAM! flash + boost.
4. Live-tune: edit `assets/config/camera_tuning.json` → `"drift_yaw": 0.15`, `"fov_boost_add": 20.0` → restart the RACE (not the game) → feel it. Set `"shake_enabled": false` → boost shake gone.
5. Optional 2-instance check: your draft boost should show flames on the other screen (rides the existing state boost flag — no new net code).

## Revert paths (in order)
1. Per-feature: flip the flag in `features_test.json`.
2. Everything: delete `assets/config/features_test.json`.
3. Nuclear: `git revert 38ef0e7` (clean — the commit contains ONLY the 8 g92 files).

## Notes / watch-fors
- Pad Area3D is 2.0 m tall at centerline height: if a pad on a heavily banked corner doesn't trigger, tell Neo (next pass parents it to surface_y like item boxes).
- AI karts don't slipstream (by design — their rubber-band already compensates).
- Your uncommitted work-tree changes (PRE_EA_CHECKLIST.md, veg_ember.json, race_track.tscn, Blender .py edits, .bak deletions) were left exactly as they were — nothing of yours was committed.
- Two orphan `tmp_obj_*` files sit in `.git/objects/` (Windows denied deletion) — inert, delete whenever.
- The g89-g91 item work + auto-grant ("seeker") is untouched; your pending item drive-gate stands.

## What's next (after your verdict)
`PROMPT_FORTNITE_KART_MASTER.md` Stage 1 (movement literals → JSON) is ready to fire. Decisions + gap table: `MEETING_2026-07-20_all_office_decisions.md`. Design items awaiting your [GO]: `DESIGN_GENERATION_QUEUE.md` (zero generated, as ordered).
