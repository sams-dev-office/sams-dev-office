# CEO DIRECTIVE — Hamster Survivor M1: make it a MOBILE GAME (all-office push)
From: Sam (CEO), via Cowork session 2026-08-25 · Chair: Claudinho · Code owner: Neo
Status: ACTIVE. M0 gate SIGNED by Sam 2026-08-25 (played on desktop, "running just fine"). M1 is open.

## Sam's words
"The resolution is still not in mobile version right? … let's use all the office to help us out — not only for
[porting] but for making it looking like a mobile game."

## The one sentence
Turn the working desktop prototype in https://github.com/sams-dev-office/Hamster-Survivor-Mobile into something
that, on Sam's phones, LOOKS and FEELS like a 2026 mobile survivor-like: portrait, one thumb, real art instead of
polygons, a HUD and menus built for a phone — while staying our own game (IP rule 6: never copy another title's
art, UI layout, icon, names or levels; genre grammar is free).

## Source of truth (read before doing anything)
1. Mobile repo `CLAUDE.md` — decisions, 6 always-on rules, milestones.  2. `docs/PROJECT_BRIEF.md` §3 (controls,
orientation, camera), §5 (tech), §6 (art list), §7 (M1 gate).  3. `docs/TODO.md` — Neo's live list (M1 steps 1–10).
4. `ASSETS.md` — asset sizes, single-static-sprite rule ("MOTION IS CODE, NOT FRAMES"), generation order.
5. `ART_STYLE.md` + `assets/style_ref/style_ref_v2_a.png`, `_b.png` — the locked style reference.  6. `DEVICES.md`.
Never guess: missing context → `NEEDS_HELP.md` + `_meetings/inbox` note to Claudinho, then stop.

## M1 exit gate (brief §7, amended by Sam's playtesting decision)
- Portrait 1080×1920, floating joystick + auto-fire, on-screen pause, no keyboard paths on mobile exports.
- 60 fps on OnePlus 7 Pro; runs on iPhone X (iOS floor) and iPhone Air; **30 fps floor at 120 enemies on a low-end
  Android** (device still to be bought — see Sam's items). Analytics events logging (file stub is fine).
- Sam's verdict on device replaces the "10-run friends-and-family test". Target date: **2026-09-22** (weeks 2–5).

## Assignments

### NEO — all code (mobile repo, branch `master`, commit `neo: <what> (M1)`)
Order is fixed; each numbered block = one fire, verify headless (`tests/SmokeM0.tscn` must stay green, add
`tests/SmokeM1.tscn`), then route a test build note to Sam via Claudinho when a block exceeds 100 lines.
1. **Portrait + touch foundation:** `project.godot` → 1080×1920, `canvas_items`/`expand`, handheld/portrait
   orientation; new `TouchInput` autoload (floating joystick anywhere in lower 60 %, auto-fire unchanged, optional
   auto-move toggle per brief §3); keep keyboard only under `OS.has_feature("pc")`. On-screen pause top-right.
   Spawner samples the live camera-visible rect (`Spawner.gd:156-157`). HUD constants out of 1080p space
   (`GameConfig.gd:7-8,76-79`, `BossHealthBar.gd:6-7`). Placeholder rectangles for joystick until Clover's art lands.
2. **Portrait re-author of every screen** as a narrow column with ≥48 dp targets: `UI.tscn`, `MainMenu`,
   `ChoicePicker`, `GameOver`, `PauseMenu`, `RewardScreen`. Delete video settings (`SaveManager.gd:120-138`,
   MainMenu window/resolution/vsync rows), `F3` overlay, `R`-to-restart. Wire Clover's UI kit as it arrives.
3. **Perf pass** (brief §5): preload scene tables (no runtime `load()` in `Projectile.gd:27`, `HpFruit.gd:21`,
   `EnemyProjectile.gd:23`); pools for projectiles / damage numbers / souls / coins; frame-counted hit flash instead
   of SceneTree timers; spatial grid for nearest-enemy; enemy cap 120 low-end / 200 mid+ (remote-config-ready
   constant); drop runtime `GPUParticles2D` in `HpFruit.gd`. Add a headless 120-enemy stress test.
4. **Mobile look, code side:** single-sprite motion (squash-stretch bounce, directional tilt, waddle) for player,
   enemies, boss via tween/shader; hurt flash, death pop+fade + shared dust puff; swap Clover's sprites in for the
   polygons as they land. Camera zoom so ~1.3× more vertical than horizontal play space is visible.
5. **Exports:** `export_presets.cfg` for Android (API 26+, arm64+armv7, Gradle, debug keystore NOT committed) and
   iOS (Xcode project, iOS 15+). Use Wise Guy's pipeline doc. First device build → Sam via Claudinho.
6. **`Analytics` autoload stub** logging brief §5 events (`run_start`, `level_up`, `boss_kill`, `death`,
   `ad_offer`/`ad_watch`, `shop_purchase`, `daily_claim`) to `user://analytics.log`; SDK swap later.
Rules: no rigidbody; no meta features (daily quests, characters, stages) — that is M3; no ad SDK yet — M2.

### CLOVER — make it LOOK like a mobile game (art direction + every asset, Higgsfield)
All in the locked style (ART_STYLE.md, style_ref_v2). PNG, transparent (`remove_background`), sizes per ASSETS.md,
individual files not sheets. Deliver into the mobile repo under `assets/` (Neo integrates) + a prompt file per
batch in `02_Clover_Design/asset_prompts/`. Batches, in this order:
A. **Portrait UI kit, first tranche (blocks Neo step 2):** HUD frame (HP bar, XP bar, timer, kill counter),
   joystick base + thumb, pause button, level-up picker card (normal + selected), generic button
   (normal/pressed/disabled), game-over/run-summary panel. Then the rest of ASSETS.md §8 (~40 elements).
B. **Enemies + boss, one static sprite each** to replace the polygons: Baby Chicken, Warthog, Owl, Weasel,
   Raccoon, Raccoon King boss body. Facing = horizontal flip. Silhouette readable at 64–96 px.
C. **Mobile look-direction memo** (`02_Clover_Design/hamster_survivor_mobile_look.md`): 5–8 reference screenshots of
   current mobile survivor-likes / hybrid-casual hits with, per shot, ONE principle we adopt (e.g. "HUD in the top
   12 %, thumb zone empty", "damage numbers chunky and short-lived") — principles, never layouts or art to copy.
   Include Garden ground tile + edge treatment concept (stage art proper is M3).
D. Chest closed/open, dust-puff, hit/crit spark, level-up burst (VFX Neo can't do with particles).

### CLOVIS — what a mobile survivor-like FEELS like (numbers, with sources)
Deliver `01_Clovis_GenreResearch/hamster_survivor/mobile_controls_benchmark.md` in ≤2 fires:
- Floating joystick specifics from the top 5 mobile survivor-likes: dead zone, max radius, does it recenter, thumb
  zone, auto-aim/auto-move toggles and defaults, one-hand vs two-hand.
- Portrait camera: visible play area (enemies-on-screen at once), zoom, how off-screen spawns are telegraphed.
- First 60 seconds: what the player sees/taps before the first level-up; typical run length and session length.
- "Feels mobile" checklist: level-up card presentation, damage numbers, screen shake, hit-stop, haptics, pickup
  magnet feel — ranked by how often the top titles use each. Every number cites its source. Strictly Hamster
  Survivor — no tower-defense content in this file.

### WISE GUY — pipeline so Neo's builds reach Sam's phones
Deliver `06_WiseGuy_ClaudeStack/godot_mobile_export_pipeline.md` in ≤2 fires, macOS + Godot 4.7:
- Android: JDK version, Android SDK/cmdline-tools + build-tools versions Godot 4.7 wants, export templates,
  debug keystore, Gradle build toggle, `adb install` to OnePlus 7 Pro (developer mode steps), common failures.
- iOS: Xcode version, export → Xcode project, free-team signing for device install on iPhone X / iPhone Air,
  TestFlight not needed yet.
- GameAnalytics Godot SDK: current status for Godot 4.7 + what Neo needs to wire it (M2 uses it).
- **Low-end Android recommendation:** 2–3 concrete models (Galaxy A0x/A1x class, 3–4 GB, Android 8+, ~$100–150,
  buyable new/used in the US this week) with links. This device becomes the 30 fps gate — Sam buys one.
- Token watch: flag any agent re-researching what the mobile repo docs already answer.

### CLAUDINHO — chair
Track this directive in routing_log; weekly M1 review (Mondays) with a one-table status (Neo step / Clover batch /
Clovis / Wise Guy / Sam items); escalate anything blocked >24 h; do not route Money Guy / Marketing Guy to this
until Sam opens M2 prep. Sign nothing — gates are Sam's.

### SAM — items only you can do
1. Buy the low-end Android test phone (Wise Guy will list options). Blocks the M1 gate.
2. Approve Clover's batch A + B before Neo integrates them (one look at each batch).
3. Install and play each device build Neo routes; verdict + fps + fun/10 in the playtest note.

## Done means
Sam plays a portrait, thumb-driven, real-art build on all three phones, Neo's stress test shows ≥30 fps at 120
enemies on the low-end Android, and Sam signs M1 in `docs/TODO.md`. Then M2 (ads + remote config) opens.
