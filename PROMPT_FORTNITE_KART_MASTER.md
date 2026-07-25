# PROMPT — FORTNITE-OF-KARTS MASTER PLAN (g92 → g100+)
**Created 2026-07-20 by the all-office initiative. This is the organized master prompt Sam asked for.**
**How to use: each Stage below is one future session/fire. Copy the Stage block as the prompt, keep the CONTEXT HEADER. Stages are ordered but independent-ish; respect entry criteria.**

---

## CONTEXT HEADER (paste at the top of EVERY stage prompt)

> Read FIRST, in order:
> 1. Office root `ANIMAL_KART_VISION.md` — canon. Nothing may contradict it.
> 2. `FORTNITE_KART/MEETING_2026-07-20_all_office_decisions.md` — the gap table + ratified decisions (D1-D5).
> 3. `FORTNITE_KART/AUDIT_current_state.md` — file:line hook points (verify still current before trusting).
> 4. Repo `docs/GODOT_MOVEMENT_KNOWLEDGE.md` + `ARCHITECTURE.md` §2/§7 + `RESUME_HERE.md` rules.
>
> HARD RULES (all stages):
> - Repo: `C:\Users\user\Desktop\SAMs_Development_Office\animal-kart` (Godot 4.4, GDScript 2, tabs, full static typing, WEB-space math doctrine).
> - **Edit tool is BANNED on this mount** (it corrupts/truncates silently). New files: Write tool. Existing files: atomic scripted read-modify-write in bash python with anchored replacements. After EVERY file change: gdparse (gdtoolkit) + assert the file TAIL is intact + re-read hash from the mount.
> - **Nothing hard-coded.** Every new behavior sits behind a flag in `assets/config/features_test.json` (FeatureFlags autoload, g92). Every tunable lives in a JSON config with in-code defaults = pre-change behavior. Missing/invalid JSON must NEVER crash (house loader discipline, audit §7.2).
> - **Reversibility:** flag off ⇒ behavior byte-identical to before the stage. One commit per stage, per-file `git add` (NEVER `git add -A`/broad).
> - **Puppet doctrine:** remote karts are Node3D puppets. Continuous visuals → push in `race_director._remote_visual_tick`; transients → EV_ events (EV_HOP pattern, audit §5.4). Mirrored constants change BOTH sides or neither.
> - **Do not touch:** `G89_DEBUG_AUTO_ITEM` + its applier (until Sam's gated cleanup sweep); `record_demo.bat → spectator_boot.tscn` chain; the Sam-feel drift trio numbers (grip 1.8 / slide cap 0.607 / 0.022 — externalize verbatim, never "correct"); baked-elevation contract.
> - Bump `Manifest.VERSION` (manifest.gd:344) every Sam-visible change; keep the build print.
> - End every stage: verification block below + append a log entry to `03_Neo_Code/logs` (office repo folder) + report what Sam must test, in plain words.
> - VERIFY per stage: gdparse all touched .gd; grep the flag OFF path proves old behavior preserved; 2-instance MP gate required for any stage touching net/state/events; Sam drive-test gate before promoting any flag default to ON in main builds.
> - **Zero design generation. Never touch Higgsfield.** Asset needs → add prompt rows to `FORTNITE_KART/DESIGN_GENERATION_QUEUE.md` and continue with placeholders.

---

## STAGE 0 — Foundation (g92) — **DONE 2026-07-20 this session**
FeatureFlags autoload + `assets/config/features_test.json` + `assets/config/camera_tuning.json` (all chase-camera constants externalized, defaults = old literals) + slipstream (director-side) + boost pads revived on GLB tracks (director-spawned Area3D from track_data). See commit + `FORTNITE_KART/G92_TEST_REPORT.md` for what Sam tests.

## STAGE 1 — Movement tuning extraction — **DONE 2026-07-20 commit `96857f6` (shipped as g96 — the g93-g95 numbers were consumed by the seam-seal sessions; Manifest v1.62)**
**Goal:** every §1.4 hard-coded literal in `kart.gd` → `assets/config/movement_tuning.json` behind flag `movement_tuning`; values copied VERBATIM (audit §1.4 lists them all with current values). Add JSON override hook for stats inside `Manifest.kart_stat()` (audit §8 option b — smallest diff) reading `assets/config/character_stats.json` (absent file = consts, i.e., today). Move `Manifest.ITEMS` weights to `assets/config/item_odds.json` same pattern (flag `item_odds_json`).
**Files:** kart.gd, manifest.gd, + 3 new JSONs. **Risk:** verify flag-off path emits identical numbers (print a checksum of the effective tuning dict in both paths and diff). **Sam test:** drive grand_meadow + one night track; feel must be UNCHANGED with flag off AND with flag on + default JSON.
**As shipped (g96):** flags `movement_tuning` / `character_stats_json` / `item_odds_json` ON in features_test.json (Sam's call); all JSON values verbatim; `[MovementTuning g96]` checksum prints both paths; tumble/spin CURVE statics stay const (puppet-shared math — only scalar entry params externalized); Sam drive-gate PENDING.

## STAGE 2 — Camera & comfort settings UI — **DONE 2026-07-20 commit `243442c` (shipped as g97, Manifest v1.65; Sam approved the SHORT slider list: cam distance / height / FOV %, + the 4 comfort toggles + RESET; flag `comfort_settings` ON; Sam settings-drive gate PENDING)**
**Goal:** Settings menu section exposing camera_tuning.json knobs Sam approves + NEW separated accessibility toggles: camera shake OFF, FOV-kick scale 0-100%, steering smart-assist, auto-accelerate. Research B P3: NO competitor ships shake/FOV as separate clean toggles — our differentiator. Persist via existing `Settings` autoload (user://settings.cfg pattern, every read clamped).
**Hook points:** settings.gd, main_menu settings screen, chase_camera reads FeatureFlags-merged-with-Settings. Assists: smart-steer = gentle heading pull reusing the carrot-assist lerp (kart.gd:242) gated + auto-accel in kart_input.gather. **Sam test:** toggles change feel live; all-off = today.

## STAGE 3 — Items expansion — **DONE 2026-07-20 commit `af210b7` (shipped as g99, Manifest v1.67). (a) self-effect dedup ✓ (b) hold-behind trail ✓ (flag item_hold_shield; v1 = LOCAL races — host adjudication for remote trailers is the St.3 FOLLOW-UP) (c) double boxes ✓ (flag double_item_boxes, B3 visual = 1.4x placeholder) (d) Magpie Drone + Air Horn ✓ (flag counterplay_items, B1/B2 sphere fallbacks, zero protocol changes — EV_SPIN slow + EV_WARN kind reuse). Sam gates PENDING: LOCAL drive + MANDATORY 2-instance.**
**Goal:** (a) extract the 4 duplicate self-effect blocks (FOLLOWUP.md) into one path FIRST; (b) item drag/hold-behind shield (hold `ak_item` = trail current throwable behind kart, blocks one rear hit — MK8D pattern); (c) double item box variant at flagged rows; (d) UFO/EMP-style counterplay pair ("Magpie Drone" steals leader speed / "Air Horn" pops it — design queue B1/B2, ship with sphere fallbacks); (e) odds live-tuning already from St.1. All per audit §2.5 recipe; every victim outcome via EV_ events; warnings via `acorn_warning` kind extension.
**Sam test:** 2-instance gate mandatory (item events cross the wire).

## STAGE 4 — Mode framework + Knockout + Time Trial — **DONE 2026-07-20 commit `774db2c` (shipped as g100, Manifest v1.68; flag `race_modes`; selector on the track screen, single-player v1; knockout = MKW discrete cuts every 8 leader-CPs; TT ghosts in user://ghosts with author_ms for St.7; START carries a mode field — MP modes = follow-up; Sam drive gates PENDING)**
**Goal:** (a) `Session.race_mode` carried into director construction at the seam race_track.gd:175-184 + START message field (default "race" = byte-identical today); (b) **Knockout**: checkpoint-elimination (MKW pattern per Research B — discrete, netcode-friendly): every N checkpoints bottom X karts become spectators (reuse `Session.spectator_mode` machinery per-kart), survivor counter HUD (design queue C1), works LOCAL-vs-AI first, MP after 2-instance gate; (c) **Time Trial**: no items/AI, ghost = record `state_frame`-shaped samples to `user://ghosts/<track>.json`, replay as one extra puppet (the puppet system IS the ghost renderer — audit §5.3); Author-Medal field in the ghost file (creator time — feeds Stage 7).
**Sam test:** knockout vs AI feels dramatic; TT ghost beats/loses correctly; classic race unchanged.

## STAGE 5 — Runtime track builder core — **DONE 2026-07-20 commit `5f5b76f` (shipped as g102, Manifest v1.73; flag `user_tracks`): UserTrack loader (user://tracks JSON, corridor-rule validation, defaults from the first built-in), TrackBuilder id-OR-dict seam, KEY_U cycles user tracks (first press seeds the shipped 1.2 km example). Grey-box classic visuals by design. Sam drive gate PENDING.**
**Goal:** per audit §6.6 (HIGH feasibility): `TrackData`-bypass loader — `UserTrack.load_dict(json)` → TrackPath → classic `TrackBuilder` strips (grey-box driveable) with road.gdshader look where cheap. Save/load user tracks as JSON mirroring track_data entries (already JSON-shaped). Validate with `track_validator.gd` + corridor rules. Flag `user_tracks`. No UI yet — load via debug key from `user://tracks/`.
**Sam test:** hand-written JSON track drives, AI races it, minimap works, respawns work.

## STAGE 6 — Creator UI MVP — **DONE 2026-07-20 commit `fb9e5f0` (shipped as g103, Manifest v1.74). SAM'S DESIGN REPLACED the ModNation drive-to-draw paver: a top-down SimCity-style GRID builder (GAME MODE menu door, flag `user_tracks`) — paint 40 m squares, the engine threads the real TrackPath spline through them (always smooth, never 90°); ROAD/RAISE/ITEMS/BOOST brushes, 9 world looks + 3 widths mix-and-match, live corridor validation, SAVE (St.5 JSON + builder metadata for exact reload), TEST DRIVE one click. Drive-to-draw stays a possible later alternate input. Sam gate PENDING.**
**Goal:** ModNation on-ramp (Research B playbook #1): drive-to-draw — player drives a paver on flat meadow, control points recorded live (right stick = elevation knots), loop-close detection, AUTO-DECORATE button (verge props from existing budgets registry), width/undo/test-drive. Editor is a race_track variant scene; output = Stage-5 JSON. Keep materials/pieces 100% ungated (playbook pitfall #1).
**Sam test:** build a loop in <10 minutes, race it with AI immediately.

## STAGE 7 — Share + validation + FEATURED WEEK pipeline (g100)  -- **DONE (shipped as g110, commit e1e877f, v1.91)**
**Goal:** the moat. (a) Creator validation run = must finish own track (Trackmania Author-Medal pattern) — records author ghost + time into the track JSON with **gamertag**; (b) submission = export bundle (track JSON + author ghost) to `user://tracks/export/` for Sam's curation (server share is a later epic; MP transfer via START-message content-hash listed as follow-up); (c) **featured pipeline**: `assets/config/featured_track.json` (track + gamertag + week) → main menu "TRACK OF THE WEEK" tile + trackside gamertag plaque object (design queue D3, placeholder = simple 3D text) shown FOREVER on promoted tracks + author ghost as the medal target; (d) discovery-weighting changes must ship with same-day revert flag (review-bomb lesson).
**Cadence:** weekly vs monthly = Sam decides at first promotion; pipeline is cadence-agnostic.
**Sam test:** promote a test track; plaque + menu tile + author ghost appear; flag off = clean removal.

## STAGE 8 — Scale & stability (g101) — **fulfils the deferred 15-100 player stress-test reminder**  -- **DONE 2026-07-23 (g113/g113.1, v1.94): animation LOD, flag anim_lod (nearest-N full rigs) = 100 karts ~100 fps (was 24). SEPARATE parked bug: whole-PC freeze ON GAME CLOSE, likely GPU-driver teardown TDR - not a perf issue.**
**Goal:** F10 stress ladder (8/25/50/100) profiled on 2+ tracks; puppet tick + alpha overdraw + net relay budgets measured; fix top hotspots; document max honest player count for Steam page. F-Zero-99 energy/Skyway ideas evaluated ONLY as notes for a future 50+ knockout variant.
**Gate:** 2-instance + Sam FPS report; no gameplay changes without flags.

---

## STANDING BACKLOG (unstaged, revisit at meetings)
- **Floating bots (Sam 2026-07-20, "later"):** AI/puppet karts are placed at `surface_y(t,lat) + 0.06` from path math — never raycast against the real GLB mesh, and never bank-tilted (player's 4-wheel raycast is Kart-only). Fix = flag-gated ground-raycast + tilt in `_place_ai`, mirroring `_sample_ground_orient`; MUST also apply to remote puppets (`a.remote` branch) or MP looks different (2-instance gate).
- Sam slowdown report ("some turns, random places") — KEY_Y readout shipped g96.2 `c65e985`; awaiting Sam's readout verdict before any fix.
- Coins/rings pickup economy experiment (flag) · wall-ride/rail-grind evaluation · team mode (Race Park pattern) · creator economy (glory → payouts path per Fortnite model) · character signature-item variants for IP onboarding (data-only via item_odds per racer) · Steam page copy leaning on "build tracks, get famous forever" (Marketing Guy owns).

## CARRY-FORWARD RULE
Every new Animal Kart prompt (this plan or not) starts with the CONTEXT HEADER above. When a stage ships, mark it DONE here with date + commit, and update memory (`animal-kart-fortnite-vision` + stage-specific entries). If a stage's findings contradict the audit, fix the audit file — files are the office's truth.
