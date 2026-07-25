# ANIMAL KART — Current-State Audit (Neo, read-only, 2026-07-20)

Repo: `C:\Users\user\Desktop\SAMs_Development_Office\animal-kart` — Godot 4.4 Forward+, GDScript 2, tabs, full static typing.
Manifest version at audit time: **v1.60** (`scripts/core/manifest.gd:344`). Item work g89–g91 is in the code (post-v1.60; VERSION not yet bumped for it).
All paths below are relative to the repo root unless absolute. Line numbers verified against files on disk 2026-07-20.

**House doctrine that constrains every new feature:**
- WEB→Godot coordinate doctrine: all tuned data + path math live in WEB space (forward +Z); `scripts/core/web_convert.gd` is the ONLY sign-flip site (`ARCHITECTURE.md` §2).
- "Numbers live in Manifest, not in code" (`docs/GODOT_MOVEMENT_KNOWLEDGE.md` §4) — partially true today; see §1.4 below for what is actually hard-coded.
- "The data is correct, the metadata lies, nothing errors" — verify-with-contract pattern everywhere (e.g. `track_path.gd:313` baked-elevation 25 m drift refusal).
- `Manifest.VERSION` bumps on EVERY Sam-visible change (`ARCHITECTURE.md` §7).
- Repo edit rule for agents (from RESUME_HERE.md Rule 2 + knowledge file): the Edit tool has corrupted files on this mount; edits are done via atomic scripted read-modify-write + parse verify. Plan tooling accordingly.

---

## 0. AUTOLOADS, SCENES, INPUT ACTIONS

### Autoloads (`project.godot:18-23`)
| Name | Script | Role |
|---|---|---|
| `Manifest` | `scripts/core/manifest.gd` | THE data mirror: racers, karts, wheels, items, FX colors, audio, palettes, light rigs, `VERSION`, `kart_stat()` |
| `Session` | `scripts/core/session.gd` | menu→race selections, `net_role`/`net_server`/`net_client` (transport parented here so sockets survive scene changes), `spectator_mode` |
| `Settings` | `scripts/core/settings.gd` | display/audio prefs, `user://settings.cfg` ConfigFile, apply-on-set |
| `SteamBridge` | `scripts/steam/steam_bridge.gd` | Steam scaffold (inert until AppID) |

A new **FeatureFlags** autoload would be registered in this `[autoload]` block (alphabetical position irrelevant; order = init order, none of the current four inter-depend at `_ready` except Settings reading DisplayServer).

### Input actions (`project.godot [input]`, lines 36-149)
`ui_accept/cancel/focus_next/focus_prev/up/down/left/right` (menu nav, pad-mapped) plus game actions:
`ak_gas` (W/Up/RT/dpad-up), `ak_brake` (S/Down/LT/dpad-down), `ak_left` (A/Left/dpad), `ak_right` (D/Right/dpad), `ak_drift` (Space/RB btn10), `ak_tap` (F/A-or-B btns 0,1 — CTR tap layer), `ak_item` (E/X btn2), `ak_look` (Q/LB btn9), `ak_pause` (Esc/Start btn6). Deadzones 0.12 on gas/brake, 0.5 elsewhere; analog stick steer is read RAW in `kart_input.gd:34-44` (deadzone 0.15 rescaled).

### Scene entry points
- Main scene: `scenes/ui/main_menu.tscn` (`project.godot:14`). TITLE → PLAY / HOST / JOIN / SPECTATE / SETTINGS (`scripts/ui/main_menu.gd:5,143-161`).
- Drive scene: `scenes/track/race_track.tscn` → `scripts/track/race_track.gd` (builds everything in code: camera, HUD, director, track).
- Recording entry: `scenes/track/spectator_boot.tscn` → `scripts/track/spectator_boot.gd` — **hard-referenced by `tools/record_demo.bat:23`; do not rename/move either.**
- Look-test: `scenes/track/blender_track_test.tscn` (free-fly, F6).
- Lobby: `scenes/net/lobby.tscn` → `scripts/net/lobby.gd`.

---

## 1. MOVEMENT

**THE physics file: `scripts/kart/kart.gd` (596 lines), `class Kart extends CharacterBody3D`** — deliberate custom arcade controller, NOT VehicleBody3D (header, lines 1-15). Verbatim port of web `physStep()`; state names mirror web `game.js`. Input snapshot: `scripts/kart/kart_input.gd` (`KartInput.gather()` static → Dictionary of gas/brake/steer/drift/drift_pressed/tap_pressed/item_pressed/look). Autopilot override hook: `kart.autopilot` Callable (`kart.gd:68`, used by spectator + validator).

### 1.1 The physics step (`_phys_step`, kart.gd:160-366) — mechanic inventory
| Mechanic | Where | Key numbers (current) |
|---|---|---|
| Timers block | :163-173 | boost/spin/slow/invuln/ramp_boost/hop/tumble/respawn/assist/wheelspin/wall_cd all tick here |
| Countdown rev | :177-181 | `control_locked`: rev +0.14·dt·60 (cap 1.1), decay 0.45/s |
| **Tumble (g89)** | :184-190, const :370 | `TUMBLE_DUR := 1.05` — 0.55 s full flip (1.3 m arc) + 3 bounce-kicks; controls dead while `tumble_t > 0`; bleed 6 u/s. Shared curve `static tumble_offset(elapsed)` :376-390 (player + AI + puppets use the SAME math). Entry `apply_tumble()` :395-399 (also slow_t ≥ 2.0) |
| Finished coast | :192-198 | v→0 at 8 u/s |
| **Top speed** | :206 | `top := (21.0 + _spd*1.7) * 1.5` (v30 pace) → 122–178 km/h across stat range (HUD shows v·3.6) |
| Boost multiplier | :208-209 | ×1.35 while `boosting()` (boost_t OR reserve OR ramp_boost_t, :135-138) |
| **Offroad drag** | :210-211 | ×(0.55 + `_offroad`) when `not on_road` and not boosting (Bruiser offroad 0.2 shrugs part of it) |
| Slow (item) | :213-214 | slow_t → ×0.5 |
| Slow zones | :215-216 | ×0.72 only if on road and offroad stat 0 |
| Wheelspin (bad launch) | :217-218 | ×0.2 |
| Reverse | :222-223 | target −9.0 |
| **Accel curve** | :224-225 | `k := (1.1 + _acc*0.28) * (1.0 accel / 2.2 decel)`; `v += (target−v)·min(1, k·dt)` |
| Reserve drain | :228-229 | banked boost seconds drain 1:1 when boost_t idle; cap `MAX_RESERVE := 6.0` (:27) |
| **Boost pads** | :232-235 | `pad_zones > 0 and on_road` → boost_t = max(boost_t, 1.5). NOTE: pad_zones is only fed by Area3D from the CLASSIC procedural track (`track_features.gd:324-327`) — **no boost-pad Area3D exists on the Blender-GLB race path today** (see §6.4) |
| **Steering** | :238-240 | `turn_rate := (1.35 + _hnd*0.17) * clamp(|v|/14, 0.15, 1)`; sign flips in reverse |
| Carrot assist | :242-243 | pull to racing line `lerp_angle(..., 2.2·dt)` while assist_t |
| **Drift state machine** | :245-283 | start: `drift_pressed` + |steer|>0 + v>15 (:274); hop-only if no steer (:282). In-drift: arc bias `drift_dir*(0.95 + into*0.7)` (:248), tight-arc speed bleed `into*0.08` (:250), charge rate `dt*(1 + max(0,into)*1.4)*(1 + _mt*0.13)` (:251). End when drift released or |v|<9 (:270) |
| **Mini-turbo tiers** | :30-31, :472-486 | `TIER_CHARGE := [0.8, 2.2, 4.0]` s → `TIER_BOOST := [0.0, 0.6, 1.7, 2.6]` s ×(1 + _mt·0.08), granted in `drift_end(false)`. Spark tier visual mirror :588-594 |
| **CTR tap layer** | :44-45, :253-269 | tap_meter 1.2 s cycle, max 3 taps/drift; >0.9 = PERFECT (+1.0 reserve, boost ≥0.4), >0.68 = GOOD (+0.5, ≥0.3), else dud beep. Reserve cap 6 s |
| **Hop** | :52, :278, :283 | `hop_t := 0.22` (visual arc 0.5 m in `_update_visuals` :546); replicated as EV_HOP (see §5) |
| Spin (hit) | :284-285, :463-468 | visual h += 8·dt; `apply_spin()`: duration clamp(1.18 − _wgt·0.09, 0.55, 1.1), keep-speed 0.24 + _wgt·0.03, wipes reserve |
| **MK slide (vh lag)** | :287-306 | grip `1.8` drifting / `11.0` gripped (:301); `max_slide := 0.607 + (4.0 − _wgt)*0.022` rad (~35° cap) (:304). Full tune history g39/g40/g49/g50 in comments :288-300 — Sam-feel-tuned repeatedly, treat as sacred |
| Trick arming | :55, :309-312 | 0.2 s `trick_window` after launch; drift press arms |
| Move + gravity | :314-324 | velocity along `vh` dir; `GRAVITY := 20.0` (:25); `move_and_slide()` |
| **Real-ramp air** | :328-343 | leaving floor with climb rate: launch vy = clamp(_climb, 0, 7), requires vy>2.5 and v>18 (:332-333); trick landing → `ramp_boost_t = 0.8` (:339) |
| **Surface detect** | :346-352 | floor collider group check: `on_road = not in group "surface_offroad"`. Groups produced by both track systems (surface_road / surface_offroad / surface_wall) |
| Track tracking | :354-357 | `track_t = track_path.nearest_t_world(...)`, `road_y = point(t).y` (camera + respawn consume) |
| **Wall hit** | :359-366 | head-on (dot < −0.6): v ×0.45, reserve wiped (CTR rule), 0.4 s cd |
| Launch (GO) | :402-408 | rev>0.95 → wheelspin_t 0.9; rev>0.6 → boost_t ≥1.2. **This is the rocket-start hook point** |
| Bump | :411-414 | `bumped(mag, dir, hard)` — v scale + web shove |
| Respawn | :437-458 | 1.6 s dead, checkpoint = floor(t·12)/12 (`TrackBuilder.CP_COUNT`), banked `surface_y` + 0.5 |
| Floor snap config | :114-119 | snap 0.5, floor_max_angle 55°, constant speed on, block_on_wall off |

### 1.2 Visuals driven per-frame (`_update_visuals`, kart.gd:543-595)
Hop arc (:546), drift yaw offset **0.34 rad** (:549), drift lean 0.14 (:555), 4-wheel-raycast ground alignment `_sample_ground_orient` (:498-537, tilt lerp 0.15/0.18), shield-bubble breathing (:563-564), tumble override (:566-569), wheel spin `v·dt·0.9` (:573), front-wheel steer 0.4 (:575), driver lean 0.31 (:577), steering-wheel crank 0.9 (:579), rig feed `set_steer/set_speed` (:583-585), boost flames + spark tiers (:587-594). **Puppet mirror of these constants lives in `race_director.gd:_remote_visual_tick` (:397-418) — change one side, change both** (0.9 spin / 0.22-0.5 hop / 0.34/0.14 lean).

### 1.3 FX / audio reaction (not physics)
`scripts/kart/kart_fx.gd` (drift sparks, boost flames, rumble), `scripts/kart/kart_audio.gd` (engine voice from `Manifest.AUDIO.engine_tunes`). `scripts/kart/racer_rig.gd` = character animation (body steer pose, head look, hands-on-wheel two-bone IK `scripts/kart/arm_ik_modifier.gd`); rig tunables at racer_rig.gd:48-75 (BODY_ROLL 0.12, HEAD_YAW_CLAMP ±60°, rival cone ±135°/10 u/speed gate 6) and :330-331 (`GRIP_ANGLE 0.6`, `WHEEL_RIM_R 0.22`).

### 1.4 Data-driven vs hard-coded
**Data-driven (Manifest):** the six stats via `Manifest.kart_stat(racer_id, kart_id, key)` (`manifest.gd:641-650`): speed/accel/handling/weight from `RACERS[].stats` (1..5, :347-408) + `KARTS[].mod` (:413-475), clamped 1..7; `mt = handling·0.4 + kart.mt` clamp 0..7; `offroad` = kart mod only (bruiser 0.2). All model/seat/wheel/pivot transforms also Manifest.
**Hard-coded literals in kart.gd** (the retune surface a `movement_tuning.json` would externalize): base speed 21/1.7/1.5 multiplier, boost 1.35, offroad 0.55, accel 1.1/0.28/2.2, turn 1.35/0.17/14, drift bias 0.95/0.7, charge 1.4/0.13, grips 1.8/11.0, slide cap 0.607/0.022, tier arrays, tap windows 0.9/0.68, hop 0.22, gravity 20, ramp caps 7/2.5/18, trick 0.2/0.8, wall 0.45/0.4, respawn 1.6, reverse −9, drift entry 15/exit 9, spin/tumble curves.

---

## 2. ITEMS (state after g89–g91)

### 2.1 Architecture in one paragraph
There is **no item class hierarchy**. An item is: (1) a string key + weights entry in `Manifest.ITEMS` (`manifest.gd:501-513` — 9 items: acorn, seeker, splat, seed, seed3, shield, skunk, carrot, thunder; weights = roll odds per race position 1..8), (2) branch code inside **`scripts/race/race_director.gd`** (1,799 lines — the referee owns ALL item logic), (3) an optional GLB in `assets/items/` loaded through `KartAssembly.item_visual()` with a colored-sphere fallback. Projectiles are plain `Dictionary` entries in `director.projectiles`, ticked each frame; hits are host/local-adjudicated; clients only predict self-effects.

### 2.2 Key code map (race_director.gd)
| Piece | Lines |
|---|---|
| Item roll (position-weighted walk over Manifest.ITEMS) | `_roll_item` :741-751 |
| Player box pickup (radius 2.2, box respawn 3000 ms) | :184-194 |
| Player use + self-effect branches (seed/seed3 boost 1.5, shield, carrot boost 4 + assist 4) | `use_player_item` :208-228 |
| World-object spawning, ALL items, match on string | `_use_item_common` :474-528 |
| AI use mirror / client-predict mirror / remote-human mirror | `_use_ai_item` :435-451 / `_client_use_item` :1463-1479 / `_use_remote_item` :1610-1627 (4 near-duplicate self-effect blocks — FOLLOWUP.md flags them for extraction) |
| Projectile tick + node placement + TTL | `_tick_projectiles` :531-579 |
| **Acorn (g89)**: road-following hunter, no fuse, 3-victim ricochet | consts :83-88 (`ACORN_SPD 39.1`, `ACORN_VICTIMS 3`, `ACORN_RICOCHET_R 25`, `ACORN_WARN_S 2.0`, `ACORN_DODGE_LAT 1.5`, `ACORN_REACQUIRE_M 80`); spawn :476-487; tick `_tick_acorn` :798-852; resolve/dodge/shield :855-912; AI tumble hit `_hit_ai_acorn` :917-929; demote/cruise re-lock :1101-1144 |
| **Berry / "seeker" (g90)**: anti-leader missile, spd 52, ttl 25 s, en-route bruises | spawn :488-508; tick `_tick_berry` :934-998; resolve :1001-1018; node `_berry_node` :1024-1054 (GLB `assets/items/berry_seeker.glb`, scale 2.78) |
| **Warning system**: 2 s lock → HUD blink or EV_WARN to that client | `_acorn_warn` :1149-1165; signal `acorn_warning(on, kind)` :15; HUD `race_hud.gd:show_acorn_warning` :298 |
| **Launcher animation (g89)**: pop → lob → recoil → fold, tween chain; runs on EVERY machine because item-use goes through the relay | `_play_launcher` :1171-1202, `_launcher_blast/_launcher_hide` :1208-1222 |
| Acorn node (GLB `assets/items/acorn_gold.glb`, scale 2.55, gold→red-hot glow) | `_acorn_node` :1227-1256 |
| Impact burst FX (g90.2 — shield-purple on save, item color on hit) | `_proj_burst` :1059-1086, `_burst_color` :1089 |
| Legacy projectile/puddle/cloud/box nodes | :1259-1309 |
| Thunder (hits everyone ahead) | :518-528 |
| Item boxes spawn (3 per row across width at `track.item_rows`, hover on banked surface) | `_spawn_boxes` :708-717 |
| AI pickup + use timing | :334-345 |

### 2.3 Kart-side item state
`kart.gd`: `item: String`, `item_charges`, `shield` setter → `parts.shield_bubble.visible` (:74-77, :427-433), `item_pressed(dir)` signal (dir −1 when braking = throw backwards, :199-200). **Shield bubble (g91)**: built for player AND puppets in `KartAssembly._mount_shield_bubble` (`kart_assembly.gd:76-99`, purple `Manifest.FX.shield = 0xB07BE8`, manifest.gd:519); AI/puppet bubble follows dict state in `_place_ai` (race_director.gd:378-380).
**Launcher mount**: `KartAssembly._mount_launcher` (`kart_assembly.gd:107-127`) — hidden rear mount at (0, 0.55, 0.62), hinge folded 1.35 rad; GLB muzzle convention −Z.
**GLB loader**: `KartAssembly.item_visual(res_path, fallback_color, fallback_r)` (`kart_assembly.gd:134-151`) — `ResourceLoader.exists` → PackedScene instance, else sphere + push_warning ("open the editor once"). All three item GLBs + `.import` files exist in `assets/items/` (acorn_gold, acorn_launcher, berry_seeker).

### 2.4 THE TEMPORARY g89/g90 DEBUG — do not break
- `const G89_DEBUG_AUTO_ITEM := "seeker"` — **`race_director.gd:94`** (comment block :90-93). "" = off, or "acorn"/"seeker".
- Applied in **`race_track.gd:191-197`**: after `director.setup()` and AFTER the `player_item_changed` signal connect (so the HUD shows it), the player is granted the item + `player_item_changed` re-emitted.
- Marked `TEMPORARY -- DELETE in the cleanup sweep. grep: G89_DEBUG_AUTO_ACORN`. The cleanup sweep is **Step 5 of `SAMs_Development_Office/PROMPT_g90_strawberry_finish.md`, gated on Sam's drive verdict** — it has NOT run. Any feature work must leave both sites intact (or coordinate with that sweep).

### 2.5 Adding a new item end-to-end (current recipe)
1. `Manifest.ITEMS["myitem"] = {name, glyph, weights[8]}` (`manifest.gd:501`).
2. World object: branch in `_use_item_common` (race_director.gd:474) appending a projectile dict + node builder (copy `_berry_node`; use `KartAssembly.item_visual("res://assets/items/myitem.glb", fallback…)`).
3. Tick: branch in `_tick_projectiles` (:536-540 dispatch) or reuse the generic 1.7-radius hit loop.
4. Self-effect items: add the branch in ALL FOUR of `use_player_item` / `_use_ai_item` / `_client_use_item` / `_use_remote_item` (known duplication).
5. HUD comes free (`race_track.gd:_on_item_changed` :262 reads Manifest.ITEMS glyph/name).
6. MP: firing already replicates via EV_ITEM_USE relay; victim outcomes must be sent as events (EV_SPIN {tumble}, EV_SHIELD, EV_WARN {kind} — see §5.4). Warnings: extend `acorn_warning` kind.
7. Asset: drop GLB in `assets/items/`, budget ≤15k tris/1024 textures, nose = −Y Blender / −Z Godot (`PROMPT_g89…md` Step 1; g89 memory trap: verify shipped GLB by reimport+render; `ops.transform_apply` silently no-ops on a 2nd background object — use `data.transform`).

### 2.6 Status vs the g89–g91 prompts
Acorn steps 1-5 SHIPPED (commits 3bd0916, f082e0a, 4b78514); berry mechanic + wobble + g90.2 burst FX + named warnings shipped; g91 bubble shipped. OPEN: Sam's editor-import + drive gate, then the Step-5/6 cleanup sweep (removes the auto-grant). Old web items still live: splat/skunk/thunder/seed/seed3/carrot; `spin_t`-based `_hit_kart_player` (:231-237) is the generic non-acorn hit.

---

## 3. CAMERAS

### 3.1 Race camera — `scripts/camera/chase_camera.gd` (91 lines), `class ChaseCamera extends Camera3D`
Not a scene: constructed in code at `race_track.gd:41-45` (`cam = ChaseCamera.new(); cam.target = kart; add_child; make_current()`). Verbatim web port; every constant is a literal:
- `_ready` (:23-27): **FOV 68**, near 0.3, far 900.
- Distance (:69): `8.5 − clamp(v,0,60)·0.025 + 1.1 if boosting`.
- Height target (:79): `road_y + 4.4 + (kart_y − road_y)·0.6 − 0.35 if boosting` — **road-relative via `kart.road_y`** (g49 baked elevation; this is why stale elev JSONs break the camera).
- Look-at (:86): kart position +1.2 y.
- Smoothing (:76, :82): XZ `1 − pow(0.001, dt)`; Y `WebConvert.frame_lerp(0.12, dt)`.
- FOV dynamics (:89-90): `68 + clamp(v/50)·4 + 13 if boosting`, attack 0.16 / release 0.05.
- Boost shake (:64-67, :74-75, :83): 0.28 s, amplitude t·0.55, y ×0.35.
- Look-back (:33-45): `ak_look` = instant 180°; right stick swings orbit (threshold 0.4).
- `snap()` (:49-56): hard placement on spawn/respawn (race_track calls it on track load).

### 3.2 Spectator camera — `scripts/camera/spectator_camera.gd`
4 presets (`PRESETS` :35 — CHASE/HOOD/SIDE/WIDE), `FOLLOW_RATE 10.0` (:60), hood bob (:64-65). Driven by `scripts/race/spectator_controller.gd` (target pick, auto-cut).

### 3.3 Configurability today: none
Zero camera values are external. **Precedent for a `camera_tuning.json`:** two existing patterns —
1. Config-gated feature blocks in `blender_track.gd` reading `track_env_config.json` (e.g. `road.studs {enabled, gap_m, inset_m, energy}` :88-105, `road.center_strip` :168+, `road.bridge` light keys :392-411): `cfg.get("block", {}).get("key", default)` with a safe default on every read.
2. **Runtime-only knobs** (the lamp pattern the polish memory cites — currently `blender_track.gd:741-746`: `light_energy = 17.0`, `omni_range = 40.0`, plus halo `×5.0` :702 and bulb `×45.0` :729): values applied at Godot load time, so retunes need no Blender rebuild — the property a camera_tuning.json wants.
A FeatureFlags/camera_tuning loader should copy `BlenderTrack._load_config` (:48-63): FileAccess.open → null-check push_error → JSON.parse_string → null-check → deep-merge `_defaults` with overrides (`_deep_merge` :70-77).

---

## 4. RACE FLOW / MODES

### 4.1 Director — `scripts/race/race_director.gd`, phases `grid → countdown → race → results` (:45)
- Setup (`setup()` :97-117): spawn boxes, spawn AI (LOCAL) or net field, phase=countdown, `race_start_ms = 3200.0` (3.2 s), `kart.control_locked = true`. HOST broadcasts absolute go-time.
- Countdown pulses: `countdown_tick(3/2/1)` signal (:14, `_emit_count` :69-73); GO at :127-131 → `kart.control_locked = false; kart.launch()`. **Rocket-start hook point = `Kart.launch()` (kart.gd:402-408) + the rev accumulation in the `control_locked` block (kart.gd:177-181).** Client GO is server-clock-synced (:1409-1419).
- Laps/checkpoints: `CP_COUNT := 12`, `LAPS := 3` (:18-19); player `_tick_player` :163-181 (wrong-way detection :178-181); AI :304-314; remote humans `_tick_remote` :1632-1667. `player_cp` starts at 11 so the first line-crossing sets lap 1 (:53-56).
- Positions: `_rank_all` :632-646 (progress = (lap−1) + fposmod(t−0.985, 1)); results `_to_results` :665-682; RP ladder `_apply_rp` :686-703 (`PLACE_RP`/`TIER_CUTS` :22-23, `user://profile.cfg`).
- Race end: all finished or 25 s after first finisher (:156-158).
- AI: `_spawn_ai` :248-277 (grid via `built.path.grid_slot`), `_tick_ai` :282-354 — rubber-band `clamp(1 + (human−prog)·0.35, 0.88, 1.12)`, target `39.0·skill·rubber` (v30 pace), wobble, avoidance, mistakes. `ai_count` static (default 7) — **F10 stress cycle writes it** (race_track.gd:375-384: 7→24→49→99).
- Bumps: LOCAL `_tick_bumps` :586-616; HOST full pairwise `_tick_bumps_host` :1677-1775 (momentum `|v|·(0.7 + w·0.1)`, hard >1.25×, immunity 2000 ms, grid grace 3000 ms, shield pops).

### 4.2 HUD — `scripts/ui/race_hud.gd` (`RaceHud`, code-built, race_track.gd:46-49)
Members :14-44: `info`, `help`, `lap_label`, `pos_label`, `timer_label`, `item_label`, `wrong_way`, `results_panel` (+rematch/menu buttons), `minimap` (`scripts/ui/minimap.gd`, fed a positions Callable at race_track.gd:200-204), `_speed`, `_flash`, `count_label` (g88 3-2-1-GO `show_count` :259 + beeps), `warn_label` (g89 blinking "! ACORN !"/"! BERRY !" `show_acorn_warning` :298), `_reserve_fill` bar, `spectator_chip`. Per-frame text fills in `race_track.gd:_process` :299-306.

### 4.3 Mode abstraction: none yet
One race mode (3-lap vs AI). The only "mode" splits: `RaceDirector.NetMode {LOCAL, HOST, CLIENT}` (:31) and `Session.spectator_mode`. A new mode system would slot where race_track constructs the director (race_track.gd:175-184) — director type/params are decided there from Session state; that is the natural seam for a mode field carried in Session (and in the START message for MP).

### 4.4 Spectator (don't break)
`Session.spectator_mode` → `race_track._enter_spectator()` :218-255: autopilot idle-commands override, kart hidden, ChaseCamera freed, SpectatorCamera+Controller added, HUD chip mode. Boot chain: **`tools/record_demo.bat` → `scenes/track/spectator_boot.tscn` → `spectator_boot.gd`** (randomizes track/racer, sets Session flags, defers scene change) → Movie Maker writes `output\animal_kart_demo.avi` (batch usage/ffmpeg notes in the .bat + `tools/RECORDING.md`).

---

## 5. MULTIPLAYER

### 5.1 Architecture
Host-authoritative. In-process `KartServer` (host) ↔ `NetClient` over **WebSocket JSON text frames** (browser cross-play kept possible by design). Wire schema: `scripts/net/net_protocol.gd` — message types :25-37 (HELLO/WELCOME/LOBBY/READY/START/CLOCK/COUNTDOWN/STATE/EVENT/RANK/RESULTS/HB/BYE), event kinds :40-49 (EV_ITEM_USE, EV_ITEM_PICKUP, EV_BUMP, EV_CHECKPOINT, EV_LAP, EV_FINISH, EV_SPIN, EV_SHIELD, **EV_HOP**, **EV_WARN**). `DEFAULT_PORT 7777`. **All wire positions are WEB space** (:10-13). `state_frame` fields: pid,x,z,y,h,v,drift,boost,t (:73-76).

### 5.2 Server / client
- `scripts/net/kart_server.gd`: TCPServer + `WebSocketPeer.accept_stream`; **`FIELD := 8` total grid slots (max 8 humans, AI fill via `AI_PID_BASE 100`)** (:25-26); HB timeout 12 s (:24); profanity-filtered names (:187); `begin_race()` builds the grid with `grid_t/grid_lat` from `TrackPath.grid_slot` and broadcasts START (:242-282); relay API `relay_states/send_event/send_event_to/send_ranks/send_results`; inbound `latest_state(pid)` / `take_events()`.
- `scripts/net/net_client.gd`: clock sync = 5 pings median offset (:29, :117-126); **`INTERP_DELAY_MS 100`** render-in-the-past, `BUFFER_MAX 24`, two-snapshot lerp `interp_state` (:230).
- Director net loop: `NET_DT 0.05` (20 Hz) relay (race_director.gd:35, :132-140); host ingest `_host_ingest` :1552-1586; client tick :1405-1425.
- Lifecycle: transport nodes live under the `Session` autoload so sockets survive lobby→race scene change (`session.gd:16-19`, `kart_server.gd:16-17`).

### 5.3 REMOTE KARTS ARE PUPPETS — the core constraint
Remote/AI karts are **plain Node3D + KartAssembly visuals stored in the `ai: Array[Dictionary]`** with `remote: true` — never `Kart` instances, no `_physics_process` (`_spawn_net_field` :1320-1366). They are placed kinematically from snapshots (`rx/ry/rz/rh`) in `_place_ai` :366-388 and animated ONLY by **`_remote_visual_tick`** :397-418 (wheel spin, hop arc, drift lean — constants mirror kart.gd exactly). Consequence: **any new kart visual (trail, animation, stance) is invisible on other screens unless the director pushes it in `_remote_visual_tick` (continuous) or it is sent as an EV_ event (transient).**

### 5.4 Recipe for replicating a new movement feature (the EV_HOP g66 pattern)
1. Continuous state (e.g. a stance flag): add the field to `NetProtocol.state_frame` + `_host_gather_states` (:1590-1606) + `_client_send_state` (:1449-1458) + read it in `_client_place_remotes`/`_host_ingest` into the puppet dict + render in `_remote_visual_tick`.
2. Transient event (e.g. hop): rising-edge detect on the local kart (`_net_send_hop_edge` :424-432), client `send_event(EV_X)`, host rebroadcast with pid (:1571-1579), everyone applies to the matching puppet in `_on_net_event` (:1483-1518). Never lerp a transient as a snapshot field.
3. Outcomes on a remote human's predicted kart are host-ruled and sent via `send_event_to` (EV_SPIN {tumble/slow/goo}, EV_BUMP, EV_SHIELD, EV_WARN {kind}).
4. Keep sim math deterministic-friendly in WEB space (`docs/GODOT_MOVEMENT_KNOWLEDGE.md` §4 table, last row).

### 5.5 Flow + status
Main menu HOST/JOIN (`main_menu.gd:143-145`, role set :800-806) → `scenes/net/lobby.tscn` (`lobby.gd`: host `start_server` :90, client `connect_to(Session.net_address)` :111, host `begin_race` :126) → race_track adopts role (race_track.gd:177-182). ARCHITECTURE.md §6 warning: `net/*` + race_director were "fresh code awaiting first runtime gate — do not refactor"; the 2-instance gate PASSED for g66 hop/drift/boost replication (2026-07-18 memory) but PRE_EA item 8 (the formal gate for achievements etc.) is still open; one open cosmetic bug: "other player looks cropped".

---

## 6. TRACKS

### 6.1 Definition — `scripts/track/track_data.gd` (pure data)
`const TRACKS := [ {…} × 9 ]` (:33). Per-track keys (grand_meadow example :34-53): `id, laps, width` (24–28 m), `shoulder`, `scale` (2.0 XY-only), `samples` (512/768), `pts` (≈14–96 hand-authored WEB-space [x,z] control points), `item_rows` (t values), `boost_pads` [{t,len}], `ramps`, `gaps` (jump/bridge voids), `slow_zones`, `bridges` [{t_under,t_over}], `deco_density/kind`, `elev` (sparse [[t,y]] knots), `bank_k`, `start` {line_t 0.985, columns 2, row_gap_m 4.5, lane_offset_m 3.5, stagger_m 1.4}. Constants: `MAX_BANK 0.14` (~8°), `BASE_LIFT 0.6`, `BRIDGE_VSEP 4.0` (:23-31). Helpers `by_id` :217, `has_jump_gap` :230. Adding a viaduct = one {t_under,t_over} entry (bridges memory).

### 6.2 Path math — `scripts/track/track_path.gd` (runtime, no Blender needed)
`TrackPath.new(track_def, samples)`: Catmull-Rom loop `_sample_loop` :186-214 (perp array shared by every consumer), elevation `_sample_elevation` :218-270 with **baked override `_load_baked_elevation` :282-319** (`assets/tracks/track_<id>_elev.json`, position-matched walking window because baked is arc-length and path is spline-parameter; >25 m drift = refuse + fall back, :313), curvature/kerbs/banking :324-361 (bank = smoothed curv × bank_k × 2.2, clamp ±MAX_BANK), corridor limits :367-395, deck spans :417-464. Public API: `point(t)` {x,z,y,h,bank}, `world_point`, **`surface_y(t, lat)`** (banked road-quad height — spawns/AI/projectiles/boxes all use it), `nearest_t(_world)`, `min_dist`, `in_gap`, **`grid_slot(slot, field)`** :136-155 — THE one slot formula, mirrored line-for-line in `tools/blender/BLENDER_MARKINGS.py` for the painted grid boxes; **change both sides together** (:127-135 warning).

### 6.3 Loading — `race_track.gd:_build_track` :76-94
`static var use_blender_tracks := true` (:74). If `assets/tracks/track_<id>.glb` exists → BuiltTrack assembled by hand: `TrackData.by_id` + palettes/rig + `TrackPath.new` + a `BlenderTrack` node for visuals/collision/env; **the director/AI/spawns keep the SAME TrackPath math because GLB and path share track_data.gd as source**. Else → classic `TrackBuilder.build(self, id)` (full procedural: `track_builder.gd` thin orchestrator + `track_env.gd` + `track_surfaces.gd` + `track_features.gd`). `_verify_path_vs_collider` :101-124 raycasts 64 points and prints worst dy (contract: >1 m or missed rays = warning). KEY_B toggles blender/classic (debug builds, :363-374). `TrackBuilder.CP_COUNT := 12` (`track_builder.gd:27`) is the respawn-checkpoint constant.

### 6.4 BlenderTrack loader — `scripts/track/blender_track.gd` (874 lines)
Reads `tools/blender/track_env_config.json` (`CONFIG` :25, loader :48-63). Geometry `_load_geometry` :233-303: finds meshes by `godot_role` meta or name prefix (Road_Collider / Road_Surface / Terrain / Wall_ / PostRail_ / Bridge_parapet / Bridge_deck); builds trimesh StaticBodies **with `backface_collision = true`** (winding-proof, :327) in groups `surface_road` :330 / `surface_offroad` :347 / `surface_wall` :363; kill volume at −25 m → `kart.respawn()` :371-383; bridge under-deck lights :386-432 (config `road.bridge`). Road material `_road_material` :444 (native `assets/shaders/road.gdshader`, vertex-color blend + UV2 paint; `debug_view` export 0-3). Environment `_build_environment` :521-602 — sky/sun/fog/tonemap/glow from the SAME JSON Blender used, with explicit unit conversions (`godot.sun_energy_scale 0.42`, `ambient_sky_contribution 0.35`, `fog_density_scale 0.25`); glow block :569-580 (hdr_luminance_cap 100). Vegetation `_build_vegetation` :606+ — chunked MultiMeshes (48 m cells) from `assets/tracks/veg_<id>.json`, visibility ranges, foliage alpha fix `_fix_foliage_materials` :809; **lamppost runtime lights + halo/bulb sprites :681-757 (the runtime-knob precedent, §3.3)**. Diagnostics `_diagnose` :838.
**GAP:** boost pads / slow zones are Area3D built ONLY by the procedural `track_features.gd` (pad_zones wiring :324-327, slow :363-366). The Blender race path never instantiates them, so `kart.pad_zones/slow_zones` stay 0 on GLB tracks today — boost pads are data-defined but not live on the shipping track visuals. (Item boxes ARE live — director-spawned.)

### 6.5 Data vs baked split (per track)
- **Pure data (runtime, editable in GDScript):** layout pts, scale, width, elevation knots, banking gain, gaps/bridges/ramps declarations, item rows, boost pad t's, start grid spec, palettes (Manifest), light rigs (Manifest), env/weather/veg parameters (track_env_config.json).
- **Blender-baked (needs pipeline run + editor reimport):** visual road/verge mesh with vertex-color blend, collider ribbon mesh, terrain, mountains, walls/fences meshes, bridge decks, vegetation transforms JSON, baked elevation JSON, painted markings incl. grid boxes.
- **Runtime-Godot-added:** physics bodies (from the baked meshes), WorldEnvironment/sun, lamps/studs/strips/bridge lights, MultiMesh instancing, race furniture (boxes), kill volume.
- All 9 tracks have GLB + veg_<id>.json + track_<id>_elev.json (verified on disk). New GLBs are INVISIBLE until a Godot editor reimport (memory rule; `item_visual` fallback note blender_track/PROMPT_g89).

### 6.6 Feasibility: RUNTIME in-game track builder (my assessment)
**Verdict: HIGH feasibility for a v1 (flat-to-gentle tracks), because the old procedural system IS a runtime generator and still ships.** Concretely:
1. **Everything the sim needs already accepts an arbitrary track_def Dictionary at runtime**: `TrackPath.new(dict)` needs only `pts`, `width`, and optional `elev/bank_k/gaps/bridges/start` — no file, no Blender. Director, AI, minimap, grid, item boxes, respawns all run off TrackPath + track dict keys (`item_rows`, `width`…).
2. **Road ribbon + colliders in pure GDScript exist today**: `track_surfaces.gd` builds road/edge/line/kerb strips via shared `strip()/strip_vert()` primitives + FLOOR-RULE trimesh colliders in the same groups kart.gd reads; `track_features.gd` adds rails/pads/zones/start line; `track_env.gd` does sky/ground. `TrackBuilder.build(parent, dict_id)` orchestrates — refactor target: accept a dict directly instead of an id lookup (one seam: `TrackData.by_id` call).
3. So a creator = UI to author control points (+ elevation knots) → validate (curvature clamp, corridor ≥ width+4 — rules already encoded in `track_validator.gd` + `_corridor_limits`) → `TrackPath` → either full classic TrackBuilder visuals (works now, "grey-box but driveable") or a new slim ribbon+verge mesh reusing the strip primitives with the road.gdshader look (the shader is track-agnostic; UV/UV2/COLOR conventions documented in RESUME_HERE.md §6).
4. **Costs/risks:** (a) classic visuals are the retired flat-color look — acceptable for user tracks, or invest in a GDScript verge-gradient mesh to approach the Blender look; (b) baked-elevation JSON absent for user tracks → TrackPath falls back to designed knots automatically (that path is intact); (c) grid paint won't exist → painted boxes are cosmetic, `grid_slot` still spawns correctly; (d) serialization = the track dict is already JSON-shaped (arrays/floats) — save/load user tracks as JSON mirroring track_data entries; (e) MP: START message already carries `track` id — user tracks need content transfer or hash-check (new work).
5. Minimum viable slice: dict → TrackPath → road strip + offroad plane colliders (groups surface_road/surface_offroad) + start grid + director. Every piece exists; the new code is the editor UI + a `TrackData`-bypass loader.

---

## 7. CONFIG CONVENTIONS (pattern for FeatureFlags / features_test.json / camera_tuning.json)

### 7.1 Every config that exists today
| File | Loaded by | Pattern |
|---|---|---|
| `tools/blender/track_env_config.json` (THE env config: `_README`, `_defaults` {render/road[paint/collider/grade/studs/center_strip/bridge]/sky/sun/terrain/mountains/fog/weather/vegetation/**godot** unit-conversions}, `surfaces`, `tracks` ×9) | `blender_track.gd:_load_config` :48-63 AND the Blender build scripts — dual-reader is the anti-drift design | FileAccess.open → push_error+`{}` on missing; JSON.parse_string → push_error on invalid; `_defaults` deep-merged with `tracks.<id>` (`_deep_merge` :70-77); every consumer reads `cfg.get("block", {}).get("key", fallback)` |
| `assets/tracks/track_<id>_elev.json` (baked elevation `{samples:[[x,z,y]…]}`) | `track_path.gd:_load_baked_elevation` :282-319 | exists-check → parse → typeof/shape check → **numeric CONTRACT (25 m drift) → push_warning + graceful fallback → success print** — the house's gold-standard loader |
| `assets/tracks/veg_<id>.json` (plant transforms + prototypes) | `blender_track.gd:_build_vegetation` :606+ | parse + per-prototype iteration, chunking |
| `user://settings.cfg` | `settings.gd:load_settings` :62-73 | ConfigFile; **every read clamped/validated** ("a hand-edited cfg can't crash the game") |
| `user://profile.cfg` (RP/races/wins) | `race_director.gd:_apply_rp` :686-703 | ConfigFile get_value with defaults |
| Everything else | `Manifest` consts (GDScript, not JSON) | the "data mirror" — diffable against web manifest.js |

### 7.2 Recommended shape for the new configs (following house pattern)
- **FeatureFlags autoload**: `extends Node`, registered in `project.godot [autoload]` after Manifest; loads `features_test.json` in `_ready` with the `_load_baked_elevation` discipline (exists → parse → type-check → defaults + push_warning, never crash); expose `func on(flag: String) -> bool` with a hard default `false` for unknown flags. Deep-merge a `_defaults` block if per-track/mode overrides are wanted (reuse `_deep_merge` verbatim).
- Location: `res://` JSON under the repo reads fine in-editor via FileAccess; **GODOT_TEST_v1.52.md warns exported builds need `*.json` in export filters (or park configs under `assets/`)** — track_env_config.json lives under `tools/` and has this exact caveat.
- camera_tuning.json: keys mirroring the literals in §3.1 with the current values as defaults in code, so a missing file = today's exact behavior (the studs/center_strip `enabled:false` gating precedent).
- Fail-soft rule everywhere: push_warning, never push_error-and-die, and print the loaded-successfully line (staleness detector doctrine, ARCHITECTURE.md §7).

---

## 8. KART / CHARACTER STATS

Already fully data-driven, but in **GDScript consts, not JSON**:
- Racers: `Manifest.RACERS` (`manifest.gd:347-408`) — 4 racers (hamster/Nibbles, fox/Vex, penguin/Waddles, koala/Nugget), `stats {accel, speed, weight, handling}` 1..5 + `model` knobs (path/scale/y/z_off/head_bone/arms/hand_len/grip_r).
- Karts: `Manifest.KARTS` (:413-475) — 4 chassis with `mod` stat deltas incl. `mt` and `offroad`, + model/seat/wheel/fit/wheel_pivots knobs. Wheels `Manifest.WHEELS` :479-484 (cosmetic).
- Combiner: **`Manifest.kart_stat(racer_id, kart_id, key)`** :641-650 — clamp(racer + mod, 1, 7); `mt = handling·0.4 + kart.mt` (0..7); offroad = kart-only. Consumers: `kart.gd:rebuild` :123-130 (cached _spd/_acc/_hnd/_wgt/_mt/_offroad), bump momentum (`race_director.gd:590, :1690` — note AI weight is hard-coded 3.0 at :606/:1694), garage stat pips (main_menu).
- **Plug-in point for a per-character JSON stats table:** inside Manifest only — either (a) load `character_stats.json` in a Manifest `_ready()` and overwrite/merge `RACERS[].stats` + `KARTS[].mod` before first use (consts would need to become vars), or (b) leave consts as shipped defaults and add an override dict consulted inside `kart_stat()` (smallest diff; keeps web-diffability of the consts). Everything downstream (movement, bumps, AI weight if fixed, UI pips) updates automatically because all reads route through `kart_stat`/`racer()`/`kart()`.
- Character-agnostic status: racers/karts/wheels are already free-combinable ids; per-racer rig specifics (head_bone/arms/fit) are optional keys with fallbacks (`kart_assembly.gd` falls back to shared consts, racers without `arms` skip IK — the g59 kill-switch).

---

## 9. TEST CONVENTIONS & TEMPORARY/DEBUG REGISTRY

### 9.1 How Sam tests
- No agent can run Godot ("NOT COMPILE-TESTED… you are the first person to run it" — GODOT_TEST_v1.52.md:3). Sam drives; agents gate on his screenshot/verdict.
- **2-instance multiplayer verify**: HOST RACE + JOIN RACE on two local instances (PRE_EA_CHECKLIST item 8 — the gate for achievements + net refactors; g66 visuals verify passed 2026-07-18).
- **`tools/record_demo.bat [seconds]`** — Movie Maker spectator recording (§4.4). Also the reason `spectator_boot.tscn`, `Session.spectator_*`, and `race_track._enter_spectator` must keep working.
- In-race debug keys (race_track.gd:334-405): F1-F9 tracks, **F10 stress cycle 8/25/50/100 karts** (:375-384), B blender/classic (debug builds), 1-4/5-8/TAB roster switch, R respawn, J spin test, M music. Free-fly look test: F6 on `scenes/track/blender_track_test.tscn`.
- Code gates used by agents: gdparse/gdlint on scratch copies (ARCHITECTURE.md §8), VERSION bump + build print as staleness detector (§7), self-checking loaders (`_diagnose`, `_verify_path_vs_collider`, TrackPath drift print).
- Pending Sam gates right now: g89-g91 items drive-test (editor import first), per-track drive-test of baked elevations (PRE_EA item 13 note), g87 grid reimport/drive/2-instance check, 15-100 player stress test (deferred until 2nd track — memory).

### 9.2 Everything marked TEMPORARY / DEBUG (verified by grep)
| What | Where | Rule |
|---|---|---|
| **g89/g90 auto-grant item** `G89_DEBUG_AUTO_ITEM := "seeker"` | `race_director.gd:94` (+ comment :90-93) and applier `race_track.gd:191-197` | TEMPORARY; deleted only in the Sam-gated cleanup sweep (PROMPT_g90 Step 5). grep tag: `G89_DEBUG_AUTO_ACORN`. **Feature work must not break the grant-after-signal-connect ordering** |
| Blender/classic toggle KEY_B | `race_track.gd:363-374` | `OS.is_debug_build()` gated |
| Garage seat tuner | `scripts/ui/garage_preview.gd:131` | `OS.is_debug_build()` gated |
| F10 stress cycle writes `RaceDirector.ai_count` static | `race_track.gd:375-384` | survives scene reloads by design |
| `use_blender_tracks` static default true | `race_track.gd:74` | flipping affects the whole session |
| Deferred refactors registry (director/menu splits, per-tick allocations) | `FOLLOWUP.md:29-53` | don't "fix" casually — flagged behavior-risky |

---

## APPENDIX A — Fast hook-point index for the FORTNITE_KART feature work
| Need | Go to |
|---|---|
| New movement mechanic | `scripts/kart/kart.gd:_phys_step` (:160) + replicate via §5.4; puppet visual mirror `race_director.gd:_remote_visual_tick` (:397) |
| Movement tunables extraction | literals list §1.4; stats already via `Manifest.kart_stat` |
| Rocket start | `Kart.launch()` kart.gd:402 + rev block :177-181 + GO trigger race_director.gd:127-131 (and client :1413-1419) |
| New camera behavior / tuning | `scripts/camera/chase_camera.gd` (constants §3.1); constructed at race_track.gd:41 |
| New item | recipe §2.5; definition `manifest.gd:501`; logic `race_director.gd:_use_item_common` :474 |
| New race mode | seam at race_track.gd:175-184 (director construction) + Session carry + START message field |
| New HUD element | `scripts/ui/race_hud.gd:setup` :47 + signal from director (acorn_warning pattern) |
| New net event | `net_protocol.gd:40-49` + EV_HOP pattern §5.4 |
| Feature flags / JSON config | pattern §7.2; register autoload `project.godot:18` |
| Per-character stats JSON | inside `Manifest.kart_stat` manifest.gd:641 (§8) |
| Runtime track builder | §6.6 — TrackPath accepts dicts today; strip primitives in `track_surfaces.gd`; validator `track_validator.gd` |
| Track content data | `track_data.gd` (layout) / `track_env_config.json` (look) / `Manifest.TRACK_PALETTES+LIGHT_RIGS` (colors) |

## APPENDIX B — Don't-break traps (top tier)
1. **G89_DEBUG_AUTO_ITEM** (race_director.gd:94 + race_track.gd:191-197): temporary but load-bearing for Sam's current test loop; removal belongs to the gated cleanup sweep only.
2. **Puppet constant mirroring**: `_remote_visual_tick` duplicates kart.gd visual constants (0.9 wheel spin, 0.22/0.5 hop, 0.34/0.14 lean); `grid_slot` is mirrored in `tools/blender/BLENDER_MARKINGS.py`; `track_env_config.json` is read by Blender AND Godot; NetMode LOCAL must stay byte-identical to the single-player path. Change one side of any mirror = silent desync.
3. **record_demo.bat → spectator_boot.tscn → Session.spectator_mode chain** (hard-coded scene path in the .bat).
4. **Baked elevation JSONs**: `road_y` (camera height, respawns, AI y) comes from `track_<id>_elev.json`; regenerate the bake whenever a build changes road heights, or trust the 25 m contract to refuse it loudly (track_path.gd:313).
5. **The Sam-feel drift trio** (grip 1.8 / max_slide 0.607 / weight 0.022, kart.gd:301-306): four explicit tuning passes (g39/g40/g49/g50) — externalize verbatim, never "correct".
6. **Boost pads don't exist on Blender tracks** (§6.4): if a feature assumes pads fire, it silently no-ops on all 9 shipping tracks; fixing it = director- or loader-spawned Area3D from `track.boost_pads` (data is already there).
7. Editor-import dependency: new GLBs (items, tracks) render as fallbacks/invisible until Sam opens the editor once — `item_visual` warns, gameplay never breaks, but screenshots will look wrong.
