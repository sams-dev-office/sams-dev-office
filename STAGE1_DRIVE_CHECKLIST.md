# STAGE 1 — GATE VERIFICATION DRIVE CHECKLIST (2026-07-23)

**Static prep result: ALL CLEAR.** Code-side, every gate is healthy — nothing found that
would waste your drive time. Details:

- ✅ All **48 .gd scripts parse clean** (gdparse, gdtoolkit) — no Variant-inference parser traps.
- ✅ All **6 config JSONs valid** (features_test / movement_tuning / camera_tuning / character_stats / item_odds / featured_track).
- ✅ `FeatureFlags` autoload registered in project.godot; **all 15 flags currently ON** in features_test.json.
- ✅ Every flag guard site verified: unknown flag / missing file / flag OFF → hard default `false` → pre-stage code path (slipstream, boost_pads_runtime/visuals, movement_tuning, character_stats_json, item_odds_json, comfort_settings, item_hold_shield, double_item_boxes, counterplay_items, race_modes, user_tracks, featured_week, anim_lod, camera_tuning — all guarded).
- ✅ Debug keys wired: KEY_T (movement-tuning toggle + checksum), KEY_U (user tracks), KEY_Y (speed readout), KEY_L (anim LOD).
- ✅ The old G89 auto-grant debug item is GONE (cleanup sweep already ran).
- Manifest.VERSION = **v1.94** — expect that in the build print. A different number = stale build, stop and re-run.

**Note on St.3:** `item_hold_shield` is LOCAL-races-only by design (`net_mode == LOCAL` guard) —
in the 2-instance test the hold-shield trail will NOT fire; that's expected, not a bug.

---

## HOW TO DRIVE THIS (order chosen so early failures don't block later gates)

Report each as ✅/❌ (+ what broke) back in chat and I'll log it in SAM_GATE_TRACKER.md.

### 1. St.1 — Movement tuning (biggest risk, do first)
- Drive **grand_meadow**, then **F4 starlight** (or F5 speedrome).
- Press **KEY_T** — flips `movement_tuning` live and prints the `[MovementTuning g96]` checksum. Drive a lap in each state.
- **PASS =** feel identical both ways, checksum prints MATCH.
- While here: **KEY_Y** on a few corners — does the named brake explain your "slowdown in turns"? Tell me the readout words (this is your open verdict, not a code fix).

### 2. St.0 — Foundation (same drive session)
- Tuck in close behind a rival ~1 s → draft **slipstream** boost should fire.
- Hit a **boost pad** on the GLB map → pad boost + neon arrows.
- **PASS =** both trigger; KEY-toggling flags off returns old behavior.

### 3. St.2 — Camera & comfort
- Settings → move cam distance / height / FOV% sliders + the 4 comfort toggles + RESET **while driving**.
- **PASS =** each changes feel live; everything OFF = exactly today.

### 4. St.4 — Modes
- GAME MODE → **Knockout vs AI** (eliminations every 8 CPs, should feel dramatic).
- **Time Trial**: set a ghost, then race it — it must beat/lose you correctly.
- Plain **Race** afterwards = unchanged.

### 5. St.5 + St.6 — Track builder
- **KEY_U** in a race → seeds + cycles user tracks; JSON track drives, AI races, minimap draws, respawns land on-road.
- GAME MODE → Track Builder → paint a closed loop, SAVE, TEST DRIVE. **PASS =** loop built + raced with AI in <10 min.

### 6. St.7 — Share / Track of the Week
- Validate + export a track → drop into `assets/config/featured_track.json` → restart.
- **PASS =** trackside plaque + main-menu gold tile + "BEAT <TAG>" author ghost; flag off = clean removal.

### 7. St.3 — Items (LOCAL half only today)
- Local race: hold item button → shield trails behind; grab a **double box**; use **Magpie Drone** and **Air Horn**.
- The **2-instance half is a separate session** (§4 of the master doc) — we'll run it after these pass.

---

When you're done, tell me the results in plain words and I'll flip the boxes in
SAM_GATE_TRACKER.md and update memory. Anything that fails becomes a §E hunt finding
with repro steps.
