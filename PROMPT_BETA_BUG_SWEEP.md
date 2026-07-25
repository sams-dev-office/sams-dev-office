# PROMPT — BETA BUG-SWEEP MASTER (Animal Kart)

**Created 2026-07-23.** The single consolidated hit-list of every known, parked, and
unverified bug heading into the free beta — plus a repeatable procedure to surface new ones.
The **feel-good / "alive"** beta additions are a SEPARATE companion doc (next pass); this one
is **bugs + stability only**.

**How to use:** each numbered section is runnable as one session/fire. Keep the CONTEXT HEADER
at the top of every fire. When an item is verified or fixed, log it in `SAM_GATE_TRACKER.md`
(the source of truth for gate status), update the matching memory, and — for fixes — obey the
reversibility + verify rules below.

---

## CONTEXT HEADER (paste at the top of EVERY fire)

> Read FIRST, in order:
> 1. Office root `ANIMAL_KART_VISION.md` — canon. Nothing may contradict it.
> 2. `FORTNITE_KART/AUDIT_current_state.md` — file:line hook points (verify still current before trusting).
> 3. Repo `docs/GODOT_MOVEMENT_KNOWLEDGE.md` + `ARCHITECTURE.md` §2/§6/§7 + `RESUME_HERE.md` rules.
> 4. `SAM_GATE_TRACKER.md` — current gate status; do NOT re-drive what already passed.
>
> HARD RULES (all fires):
> - Repo: `C:\Users\user\Desktop\SAMs_Development_Office\animal-kart` (Godot 4.4, GDScript 2, tabs, full static typing, WEB-space math doctrine).
> - **Edit tool is BANNED on this mount** (it corrupts/truncates silently). New files: Write. Existing files: atomic scripted read-modify-write with anchored replacements, each asserting exactly-one match. After EVERY change: gdparse (gdtoolkit) + assert the file TAIL is intact + re-read from the mount via a FRESH path (re-staging the same path serves a STALE cached copy — verify via a `cp` to a new name or base64).
> - **A bug fix is still a change.** Gate risky fixes behind a flag in `assets/config/features_test.json` where feasible; keep the flag-OFF path byte-identical; one revert per fix; per-file `git add` (NEVER broad). git WRITES must run Windows-side (the Linux mount can't unlink `.git/index`).
> - **Puppet doctrine:** remote karts are Node3D puppets — continuous visuals via `race_director._remote_visual_tick`, transients via `EV_` events. Mirrored constants change BOTH sides or neither. ANY net/state/event touch REQUIRES the 2-instance gate (§4).
> - **Do NOT "fix" the Sam-feel numbers** — the drift trio (grip / slide-cap / tap) and the `movement_tuning` values are sacred. A feel complaint is a Sam gate, not a code bug, unless Sam says otherwise.
> - **Verify, don't trust:** the recurring bug class here is "data correct, metadata lies, nothing errors." Assert contracts in code; a note is not proof. Run `VERIFY_SEAM.py` after any rebuild; raycast path-vs-collider after any track change (`_verify_path_vs_collider` pattern).
> - Bump `Manifest.VERSION` (manifest.gd:344) on every Sam-visible change; keep the build print.
> - **Zero design generation. Never touch Higgsfield.** Asset gaps → note them, continue with placeholders.
> - End every fire: log the outcome to `SAM_GATE_TRACKER.md` + the relevant memory entry, and tell Sam in plain words exactly what to test.

---

## 0. STATUS KEY & WHERE TO LOG
`⬜ untested` · `✅ pass` · `❌ fail (note what broke)` · `⏳ in progress` · `🔧 fix landed, re-test owed`.

Log every result in `SAM_GATE_TRACKER.md`. New bugs found in the systematic hunt (§5) get
appended there under a new **"E — Hunt findings"** block with: symptom · repro steps ·
suspected subsystem · severity (beta-blocker / polish / cosmetic).

---

## 1. VERIFY THE UNTESTED GATES — latent bugs until proven
Everything shipped in the g92–g110 stage burst is flag-gated and **drive-unverified**
(SAM_GATE_TRACKER §A). Each is a potential silent regression, and **beta cannot ship on
unverified flags.** For each: flag-OFF must equal pre-stage behavior; flag-ON + stock JSON must
feel identical. (Full test/pass criteria live in SAM_GATE_TRACKER — this is the checklist.)

- **St.0 Foundation** (`slipstream`, boost pads) — draft boost behind a rival; pads fire on the GLB maps.
- **St.1 Movement tuning** (`movement_tuning`) — grand_meadow + a night track; KEY_T checksum reads MATCH in both paths; **+ resolve the open "slowdown-in-turns" verdict** (see §3).
- **St.2 Camera / comfort** (`comfort_settings`) — sliders + 4 toggles change feel live; all-off = today.
- **St.3 Items** (`item_hold_shield` / `double_item_boxes` / `counterplay_items`) — **MANDATORY 2-instance** + local: shield-trail, double box, Magpie Drone, Air Horn all match across instances.
- **St.4 Modes** (`race_modes`) — Knockout vs AI feels dramatic; TT ghost beats/loses correctly; plain Race unchanged.
- **St.5 Track loader** (`user_tracks`) — KEY_U cycles user tracks; JSON track drives, AI races, minimap draws, respawns land on-road.
- **St.6 Creator UI** (`user_tracks`) — build a closed loop in <10 min, race with AI immediately.
- **St.7 Share / Featured** (`featured_week`) — plaque + main-menu "TRACK OF THE WEEK" tile + author "BEAT <TAG>" ghost appear; flag off = clean removal.

---

## 2. KNOWN BUG-FIX RE-DRIVES — confirm the fix on the road
- **Frostfang median curb** (g101) — re-drive F7 one-way half-lap; pass = no invisible one-way curb at the median, smooth both ways.
- **Dirt/grass + asphalt/verge seam** (g93 / g95) — cross the boundaries; no seam catch, no one-way invisible wall. Run `VERIFY_SEAM.py` after any rebuild.
- **Start grid + markings** (g87) — reimport in Godot, drive the start; grid slots + markings render and line up; 2-instance grid agreement.
- **Bridge handling on the official-map editor** (g111.1–.3, ⏳) — press O (fresh dev copy) → pause → SMOOTH OUT near a bridge → drive both crossings; no invisible wall on/under a bridge, deck stays at height, no grey columns standing on the road; O exits to the pristine GLB.
- **Boost-pad neon arrows** (g111, ⏳) — arrows follow the lane, half-road wide, flat straights only, scroll forward, no errors (incl. after SMOOTH-OUT) → then commit g111.

---

## 3. PARKED / LIVE BUGS
- **🔴 Whole-PC FREEZE ON GAME CLOSE (HIGH).** Closing the game freezes the entire PC. Likely a GPU-driver TDR on teardown (frees 100 karts + veg + the ~130 MB track at once); NOT thermal — the dead radiator fan was a red herring, idle temps are fine. **Sam updated GPU drivers 2026-07-23 → RE-TEST is step one.** If it still freezes: check Reliability Monitor at freeze time (`nvlddmkm` = driver TDR → DDU clean reinstall; Kernel-Power 41 = hard freeze); compare editor(F5) close vs an **exported .exe** close (editor debugger teardown can hang on its own); if app-side, audit the exit path for an unjoined `Thread`/`WorkerThreadPool` or a heavy `_exit_tree`/veg teardown, and stagger the frees.
- **Floating bots** (Sam: "later"). AI/puppet karts sit at `surface_y(t,lat)+0.06` from path math — they never raycast the real GLB mesh and are never bank-tilted (only the player's 4-wheel raycast is Kart-only). Fix = flag-gated ground-raycast + tilt in `_place_ai`, mirroring `_sample_ground_orient`; MUST also apply to remote puppets (`a.remote` branch) or MP looks different → 2-instance gate.
- **"Other player looks cropped"** (net replication, open). Remote kart visual clipping/crop. Repro on 2-instance; compare the puppet visual assembly against the local Kart build.
- **Slowdown in turns** ("some turns, random places"). The KEY_Y speed-limiter readout shipped (g96.2) and names the active brake (offroad / item slow / wall / wheelspin / drift-bleed…). **Needs Sam's readout verdict before any fix** — do not "correct" feel numbers.
- **⚙ GitHub push BLOCKED** (dev blocker, not a game bug). `.gitignore` has `assets/tracks/*.glb` but not the `veg/` subfolder → 179 veg GLBs (1.2 GB, 2 files >100 MB) got tracked → push rejected. Fix = add `assets/tracks/veg/*.glb` (or `assets/tracks/**/*.glb`) to `.gitignore`, then `git filter-repo`/BFG to purge the veg GLBs from ALL history (they're regenerable), then force-push. Windows-side git only. Worth clearing before any backup/collaborator depends on the remote.

---

## 4. MULTIPLAYER 2-INSTANCE GATE — the beta gatekeeper
PRE_EA item 8: **nothing downstream proceeds until this passes** (achievements wiring, any further `net/` or `race_director.gd` work — ARCHITECTURE.md §6). One disciplined pass covers a lot:
- Host + Join on two local instances (lobby / demo path).
- **Item events across the wire** (St.3): shield-trail, double box, Magpie, Air Horn — both instances agree on every outcome (victims via `EV_` events).
- **Grid + markings** agreement (g87).
- **Anim-LOD on remote puppets** (St.8): the `racer_rigs`-group LOD applies to puppets too — confirm no desync/pop as far karts freeze.
- **Hold-behind trailer adjudication** (St.3 follow-up): currently LOCAL v1 — remote trailers need host-authoritative adjudication.
- Watch for: the "cropped" puppet, `EV_HOP` hop + wheel-spin replication, interp smoothness.

---

## 5. SYSTEMATIC HUNT — a repeatable pass to surface NEW bugs
Run per subsystem; log findings to SAM_GATE_TRACKER §E with repro. Two layers.

**Static (no game running):**
- gdparse every touched `.gd`; grep each feature's flag-OFF path to prove old behavior is preserved.
- Contract asserts (verify-don't-trust): after any track rebuild, raycast path-vs-collider under 64 points (`_verify_path_vs_collider`) and run `VERIFY_SEAM.py`.
- Grep for the known TRAP CLASSES and eyeball each hit:
  - **Strict-typing Variant inference** — `:=` off a Variant / `.get()` / `duplicate()` = a parser error the game won't open past (gdparse can't catch it). Annotate the target type.
  - **Banked-paint burial** — decals/markings must ride the RENDERED chord, not the analytic height (the road quad bows ~0.46 m over smoothed bends).
  - **One-way invisible wall** — a flat collider ribbon at asphalt/verge acting as a ceiling; needs the 15° skirt.
  - **Baked-elevation drift** — TrackPath matches the elev JSON by POSITION; big drift = the build source diverged.
  - **glTF export losses** — procedural materials, sky, volumetric fog and particles do NOT survive glTF; they must be rebuilt Godot-side (`WorldEnvironment` / `GPUParticles3D`) or meshes render blank white.

**Runtime (drive all 9 tracks):**
- F10 stress ladder (8/25/50/100) on 2+ tracks — FPS / min / avg via the F10 overlay; anim-LOD (KEY_L) on.
- KEY_Y speed-debug on each track — catch stray slowdowns.
- Respawns land on-road on every track (especially hard-banked canyon_coil and the pinwheel jump gap).
- Minimap + lap/rank/timer HUD correct on each track AND each mode.
- Night tracks (starlight / speedrome): light layers intact, no over-road depth artifacts.
- Item boxes: no double-grant, correct odds by position, self-effect dedup holds.

**Per-subsystem quick-hit targets:**
`kart.gd` (physics/feel) · `chase_camera` (under-bridge, snap) · `race_director` (89 KB — laps/CP/rank/AI/item adjudication) · `net/` (puppets, replication) · track build (collider / verge / bridge / seam) · track builder + `user_track` (validation, corridor rule, save/load) · UI/HUD (results, item label, wrong-way) · modes (knockout eliminations, TT ghost).

---

## 6. BETA BLOCKERS FROM PRE_EA (code-side, bug-adjacent)
- **Achievements wiring** (item 11): `Achievements.DEFS` (~10 ids) is ready; wire `SteamBridge.unlock_achievement()` into gameplay — DEFERRED until the 2-instance gate (§4) passes.
- **SteamBridge autoload NOT registered** in `project.godot` (README_STEAM step 3) — Sam's Project Settings step; confirm before any Steam call path is exercised.
- **Engine-audio license** (item 6): current engine audio is placeholder — needs a Sam-supplied original recording before commercial release. Beta can run on placeholder; flag for EA.
- **Roster quality pass** (item 5): GLB bakes are "placeholder-plus" — fine for the beta bar (existing assets), flag for the pre-EA quality pass.
- (Items 1-3, 9, 12 are Sam's Valve / store-page / capsule / SteamPipe account steps — tracked in `PRE_EA_CHECKLIST.md`, not code bugs.)

---

## 7. OUTPUT / LOGGING
- Verified/failed gates → `SAM_GATE_TRACKER.md` (flip `⬜ → ✅/❌`).
- New bugs → append to SAM_GATE_TRACKER **§E** with symptom · repro · subsystem · severity.
- Fixes → per-file commit Windows-side + memory entry + `Manifest.VERSION` bump.

---

## CARRY-FORWARD RULE
Start every fire with the CONTEXT HEADER. When a gate passes or a bug is fixed, update
`SAM_GATE_TRACKER.md` + the matching memory. If a finding contradicts the audit, fix the audit
file — files are the office's truth. The feel-good / "alive" beta additions live in the
companion doc, not here.
