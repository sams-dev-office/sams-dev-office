# SAM GATE TRACKER — pending drive-test sign-offs

Created 2026-07-21. The office had no gate tracker; this is it. **Source of truth for gate
status** — when a gate PASSES, mark it here, mark the stage DONE in
`PROMPT_FORTNITE_KART_MASTER.md`, and update the matching memory entry. On FAIL, log what
broke, fix, re-test. Status key: ⬜ untested · ✅ pass · ❌ fail (see note) · ⏳ in progress · 🔧 fix landed, re-test owed.

Most of section A/B is from the 2026-07-20 stage burst (g92–g110), all flag-gated. Sam may
already know some pass — confirm, don't re-drive needlessly.

---

## A — Flag-gated stage sign-offs (gate flags → ON for the beta)

### ⬜ St.1 — Movement tuning (g96, flag `movement_tuning`)
- **Test:** drive grand_meadow + one night track (F4 starlight / F5 speedrome).
- **Pass =** feel is UNCHANGED with the flag OFF, AND with it ON + the stock JSON. (Press KEY_T to see the `[MovementTuning g96]` checksum print in both paths.)
- **Also:** your open "slowdown-in-turns" verdict (does cornering speed feel right?).

### ⬜ St.2 — Camera & comfort settings (g97, flag `comfort_settings`)
- **Test:** open Settings → work cam distance / height / FOV% sliders + the 4 comfort toggles + RESET, while driving.
- **Pass =** each changes the feel live; everything OFF = exactly today.

### ⬜ St.3 — Items expansion (g99, flags `item_hold_shield` / `double_item_boxes` / `counterplay_items`)
- **Test:** MANDATORY 2-instance (item events cross the wire) + a local drive. Try: hold the item button to trail a shield; grab a double box; Magpie Drone (steals leader speed); Air Horn (pops it).
- **Pass =** all four work locally AND both instances see the same outcome.
- NOTE (2026-07-23 static audit): hold-shield is LOCAL-only by design (`net_mode == LOCAL` guard) — expected not to fire in the 2-instance test.

### ⬜ St.4 — Modes: Knockout + Time Trial (g100, flag `race_modes`)
- **Test:** GAME MODE screen → Knockout vs AI; then Time Trial (sets a ghost, then race it).
- **Pass =** knockout eliminations feel dramatic; TT ghost beats/loses you correctly; plain Race is unchanged.

### ⬜ St.5 — Track-builder core (g102, flag `user_tracks`)
- **Test:** KEY_U in a race to cycle user tracks (first press seeds the 1.2 km example).
- **Pass =** the JSON track drives, AI races it, minimap draws, respawns land on-road.

### ⬜ St.6 — Creator UI (g103, flag `user_tracks`)
- **Test:** GAME MODE → Track Builder; paint a loop, SAVE, TEST DRIVE.
- **Pass =** you can build a closed loop in under 10 minutes and race it with AI immediately.

### ⬜ St.7 — Share / Track of the Week (g110, flag `featured_week`)
- **Test:** validate + export a track, drop it into `featured_track.json`, restart.
- **Pass =** trackside gamertag plaque + main-menu "TRACK OF THE WEEK" tile + author "BEAT <TAG>" ghost all appear; flag off = clean removal.

### ⬜ St.0 — Foundation (g92)
- **Test:** drive with the g92 flags on — slipstream draft behind a rival; boost pads fire on the GLB maps.
- **Pass =** draft boost triggers holding a close line; pads boost; flag off = pre-g92 behavior.

**2026-07-23 static prep (all gates):** 48/48 scripts gdparse clean; 6/6 config JSONs valid;
FeatureFlags autoload registered; all 15 flags ON; every flag-OFF guard verified = pre-stage
path; KEY_T/U/Y/L wired; G89 auto-grant confirmed deleted. Build = v1.95.

---

## B — Bug-fix re-drives (confirm the fix on the road)

### ✅ Frostfang one-way traps (g101 → g101.1 → g101.2) — **PASSED, Sam drive 2026-07-24 (v1.96)**
- **❌ 2026-07-24 re-drive #1 FAILED:** trapped at a road-edge vertical face (south half-lap).
- **g101.1 (v1.95):** conform ramp span 0.35→3.0 m (ramp was narrower than the 2.44 m terrain grid — math ramped, geometry didn't). Verified: south-band pockets gone. VERIFY_SEAM contract 0.15→0.12.
- **❌ 2026-07-24 re-drive #2 FAILED:** still trapped "on the sides of the road."
- **Root cause #2 (full collision-stack scan, not just the visual mesh):** the ROAD_COLLIDER's own skirt ran at **56–67°** at the E/W hairpins (x≈±216–255) — steeper than the kart's 55° floor_max_angle: slide down, never climb. The skirt drop scales with verge openness but its span shrinks faster at collapsed verges.
- **🔧 g101.2 fix (2026-07-24, v1.96):** skirt slope capped at 30° on collapsed-verge sections only (full verges byte-identical — the build's own "car under the road" contract correctly rejected a blanket widening on the first attempt). Rebuilt, `.001`-suffix trap caught + names stripped, re-exported.
- **Verified on the new GLB:** seam contract clean (worst 0.11 m, 0 watch, 0 runs) AND a full-map heightmap scan of collider+terrain finds **ZERO vertical faces >0.12 m near the road** (the morning scan found 4 wall pockets at the hairpins).
- **✅ Sam re-drive PASSED 2026-07-24 on v1.96** — crossable both ways everywhere ("yes its fixed").
- **Note:** other 8 tracks still carry the old conform + skirt — they pick up g101.1+g101.2 on next rebuild; run tightened VERIFY_SEAM + the vertical-face scan on all 9 then.

### 🔧 Seam seal (g93 / g95 → g101.3) — GRAND_MEADOW REBUILT, RE-TEST OWED
- **❌ 2026-07-24:** grass bleeding over the verge at the fence line on grand_meadow (old-conform build).
- **🔧 g101.3 (v1.97):** grand_meadow rebuilt with the g101.1+.2 conform/skirt; seam contract + corridor vertical-face scan both clean (231 faces found = all guard rails, zero unguarded). VERIFY_SEAM learned the guard exemption (railed flyover edges ≠ curbs, measured 9/9).
- **Re-test:** reimport → F1 → check the fence line + cross grass↔dirt boundaries both ways.

### ⬜ Start grid + markings (g87)
- **Test:** reimport in the Godot editor, drive the start; 2-instance grid check.
- **Pass =** grid slots + road markings render and line up; both instances agree on grid.

---

## C — This session

### ⏳ Track editor on official maps — bridge handling (g111.1–.3)
- **Test:** RERUN the project first (recompiles the .gd edits). In grand_meadow press O (fresh dev copy) → pause → SMOOTH OUT near a rough spot → drive the two bridge crossings.
- **Pass =** no invisible wall on/under a bridge; deck stays at height; no grey columns standing on the road; the rest of the line still smooths. O exits to the pristine GLB.
- Fixes: (1.1) keep bridge elevation on dev smooth; (1.2) pillars test their REAL base + drop any over a lower road (they are decorative, no collision); (1.3) dev smooth PROTECTS bridge spans (no global respace, brush skips crossings) — the actual invisible-wall fix.

### ⏳ Boost-pad neon arrows (g111)
- **Test:** current build — arrows run along the lane, half-road wide, flat straights only, point + scroll forward, no errors (incl. after SMOOTH-OUT).
- **Pass =** Sam's sign-off → then git-commit g111. (Committed in the 2026-07-23 batch; sign-off still owed.)

---

### ⏳ Stage 3 — Multiplayer 2-instance gate (the beta gatekeeper, §4) — PREPPED 2026-07-24
- **Static prep DONE (build v2.01):** net stack reads structurally sound — WebSocket host (`KartServer` :7777) ↔ `NetClient`, 20 Hz state, 100 ms interp, 10 host-authoritative `EV_` kinds, shared g87 grid formula; JOIN pre-filled `127.0.0.1:7777`. Drive checklist → office root `STAGE3_MP_2INSTANCE_CHECKLIST.md`.
- **Awaiting Sam 2-instance drive:** lobby/join, countdown sync, grid agreement, remote interp, item events across the wire (acorn / bump / double-box / Magpie / Air Horn), hop replication, laps/rank/results.
- **By-design (NOT failures):** hold-shield trail + trailed-hit adjudication = LOCAL only; MP modes not wired (classic race v1).
- **Top watch:** the open "cropped puppet" bug — precise repro needed. PASS here unblocks achievements wiring + further net work.

### ⏳ canyon_coil_2 decoration test (g112, flag `canyon_deco_test`) — BUILT 2026-07-24, awaiting Sam drive
- **What:** first ORGANIZED background-decoration pass on an official Blender track. Duplicates canyon_coil → `canyon_coil_2` (menu-selectable ONLY with the flag ON), reusing canyon_coil's 225 MB GLB + palette via a new `base_glb` override in 4 load points — NO re-bake. A flag-gated runtime `_build_deco_props()` in `blender_track.gd` reads `assets/config/deco_canyon_coil_2.json` and places the 9 Western props in bands + corner-framing + landmarks: terrain-Y ray-snapped (on the ground), corridor-safe (`min_dist`), has_front props yaw-aimed at the road/oncoming.
- **Test:** RERUN the project (F5 / recompile). Main Menu → pick **"Canyon Coil 2"** → drive a lap.
- **Pass =** reads ORGANIZED (banded density, framed corners, landmark set-dressing); the racing lane stays clear; the gas station / western row / windpump / mine train / trestle FRONTS face you and read fully (nothing backwards, buried, floating, or clipping the road). Console prints `[deco] canyon_coil_2: placed N/… front-facing props: …`.
- **Flag OFF** (`canyon_deco_test:false`) = canyon_coil_2 gone from the menu, no prop code runs = byte-identical to v2.01. Full delete steps in the prompt's §CLEAN REMOVAL.
- **Calibration note:** all 5 front offsets set to 0, verified via Blender elevation renders (all fronts export on Godot +Z); if any reads backward it's a one-number `front_yaw_offset_deg` fix in the JSON (no rebuild). If it reads well → roll the same pass to the other 8 maps.

## D — Open follow-ups (tracked; not drive-gates)

- MP race modes (St.4 follow-up)
- Host adjudication for remote hold-behind trailers (St.3 follow-up)
- "Other player looks cropped" (net replication)
- Floating bots — ground-raycast + tilt in `_place_ai` (Sam: "later")
- g109 decorate tools — polish round owed
- B1 / B2 / B3 item art (Magpie / Horn / double-box) — await Sam's [GO]
- Other 8 tracks: rebuild with g101.1 conform + tightened VERIFY_SEAM pass

---

## E — Hunt findings (new bugs from the systematic sweep)

- **2026-07-24 · frostfang edge curb pockets + hairpin collider walls** · symptom: one-way invisible wall at road edge · subsystem: track build (terrain conform + collider skirt) · severity: beta-blocker · **status: ✅ FIXED g101.1+g101.2 (v1.96), Sam drive-verified 2026-07-24.**
- **2026-07-24 · floating player at countdown** · symptom: player kart hangs ~0.5 m over the grid until GO (worst on canyon_coil's banked start) · cause: `_phys_step` early-returns during control_locked → gravity never ran, so the +0.5 m spawn safety margin stayed visible; AI re-placed per frame so never floated · subsystem: kart.gd countdown · severity: polish (cosmetic, every map) · **status: 🔧 FIXED g87.1 (v1.99) — gravity settles the kart during countdown; re-test owed.**
- **2026-07-24 · dev-smooth bridge invisible wall (canyon_coil)** · symptom: invisible wall near the last bridge interception after SMOOTH OUT, persisted through g111.4 · **TRUE ROOT CAUSE (g111.5, v2.01): the invisible rail-collision walls are 5 m tall — under a 6–6.9 m deck a smooth pass shifts geometry enough that the under-road's wall POKES UP THROUGH the deck** · also: g111.4's corridor exemption was itself a regression (simulation: 16 rail/apron wall segments extended unclamped ACROSS the under-road) — **REVERTED** · fix: honest corridor clamps restored + rail walls cap below any overhead road (sim-verified: 0 wall-over-road, 0 deck-pierces, 24 low-clearance segments correctly skipped) · **status: 🔧 FIXED g111.5 (v2.01), re-test owed.**
