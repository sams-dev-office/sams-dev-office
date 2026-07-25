# DEEP PROMPT — ALL-MAPS POLISH ROADMAP (15 steps, agent fan-out, pristine end state)

**From Sam, 2026-07-18:** "create a good and well structured road map with 15 steps for all
maps polishing, check any error, with fences or anything missing texture, complete them one
by one, use as many agents as possible to make the end result pristine. Lights: reduce
brightness to ~200%, increase reach +100%, cover the gaps on dark roads. Add light poles on
the red track (ember). Use Blender if it makes it better."

Work in `animal-kart` (Godot repo) + Blender pipeline (`tools/blender/`). The 9 tracks:
`frostfang, grand_meadow, canyon_coil, shores, starlight, speedrome, bramble, pinwheel, ember`.
Night tracks with lamps today: starlight, speedrome. Red track: **ember**.

## STANDING RULES (from project memory — violating these has burned us before)
1. **Verify, don't trust.** Data can be correct while metadata lies and nothing errors.
   Assert contracts in BUILD_TRACK.py; a note is not enough.
2. **The Edit tool corrupts files on this mount** — edit repo files via bash python
   (read → transform → write) or full-file Write. Never blind string-patch.
3. **Never `git add` broadly.** Narrow, per-change commits with g-numbered messages.
4. **Sandbox-mount reads can be stale** — for build-state truth, read via Blender MCP.
5. **Texture library is TILING TEXTURES only** (241 packs) — only Leaves/Plants have
   `_Opacity.png` and can scatter as cards. Check for `_Opacity.png` before believing
   a pack is a prop.
6. **Red road (ember) needs BOTH naming conventions** for its textures (flat-track-pass
   finding). Audit must check both.
7. **Verge props pass FOUR gates**: drop-name `props-key_`, processor BUDGETS registry
   entry, `_processed` cache, SAFE-export fix. A prop missing any gate silently vanishes.
8. **Ship road/bridge changes via `build(with_veg=False)` + `export_track_glb`** (SAFE
   runner) to skip the veg crash; headless per-track background processes, logs in
   `tools/blender/_bake_logs/`.
9. **`verge_dressing` has its OWN enabled flag** — a layer can be on while the parent is off.
10. Elevation is baked per track (`track_<id>_elev.json`, position-matched) — if drift
    >25 m the build SOURCE diverged (check `road.layout`), not the bake.

## THE 15 STEPS

### Phase 0 — AUDIT (parallel agents, read-only)
**Step 1 — Per-track config + asset audit (agents × 9 tracks).** For each track:
every texture path referenced by its env config layers exists on disk (both naming
conventions on ember); wall/fence flags coherent (`road.wall` post-and-rail straights,
`road.fence` guardrail corners, `wall.full_lap` concrete barrier state); parklight /
`road.studs` / `road.center_strip` config sanity vs night-track set; `track_<id>_elev.json`
present + schema-valid; verge layers' prop keys all in the BUDGETS registry + `_processed`
cache. Output: one findings table per track (file, issue, severity, fix).
**Step 2 — Godot error sweep (1 agent).** All `.tscn`/`.tres` scanned for broken
`res://` paths; `.gd` cross-reference (class members, autoloads in project.godot,
SteamBridge not-yet-registered is KNOWN/deliberate); leftover `.uid` orphans; debug
prints/log spam.
**Step 3 — Visual baseline.** Blender headless thumbnail/viewport render per track +
in-game screenshots (Sam or spectator_boot) → `_shots/polish_baseline/`. Before/after
evidence for every later fix.

### Phase 1 — GLOBAL FIXES
**Step 4 — Light retune (DONE this session if verified):** `blender_track.gd` runtime
lamps: energy 240 → **120**, `omni_range` 20 → **40**, bulb glow 80 → **40**. Sam
verifies gap coverage on starlight/speedrome at night; expectation: fewer hot pools,
longer even throw.
**Step 5 — Ember lampposts:** enable parklight layer for ember (same interval mode as
starlight/speedrome, 15 m alternating, clamped clearance), SAFE rebuild ember, runtime
OmniLights pick up automatically. Do NOT touch ember's red asphalt tone unless Sam
sends the headache screenshot → then a separate comfort pass (slight desaturate/darken).
**Step 6 — Texture fixes:** repair every missing/mismatched texture from Step 1
(both-naming red road, COLOR_0 exporter drop check on any re-export, opacity gates).

### Phase 2 — TRACK-BY-TRACK POLISH (one by one, agent per pair)
Order: flagships → rebuilt → rest. Each track gets: fence/wall gap walk (full lap, no
bald stretches on straights/corners per barrier config), floating/clipping prop check,
verge decay gradient present (road must DECAY into nature, no hard edge), bridge
parapets where viaducts exist, kerb/edge corridor clamps, item-box + respawn sanity on
decks (baked elev heights).
**Step 7 —** grand_meadow + starlight. **Step 8 —** speedrome (extra: post-g73
path/collider/stud agreement). **Step 9 —** canyon_coil + frostfang. **Step 10 —**
shores + bramble. **Step 11 —** pinwheel + ember (with new lamps live).
**Step 12 — Cross-track systemic fixes** for anything ≥2 tracks share (fix in the
builder/config, not per-track hand-edits — JSON-driven, no hard-code).
**Step 13 — Drive-test protocol:** per-track checklist for Sam (one lap, TrackPath
drift self-check line ≤ 25 m, camera under bridges, barrier gaps at speed, night-track
light gaps). Sam is the gate.

### Phase 3 — PRISTINE VERIFICATION
**Step 14 — Rebuild + contracts + commits:** SAFE headless rebuild of every touched
track, BUILD_TRACK contract asserts green, per-batch narrow commits (g-numbered),
before/after renders attached to `_shots/polish_after/`.
**Step 15 — Final gates:** 2-instance multiplayer spot check on 2 polished tracks
(replication + remote-kart visual integrity — includes the "cropped other player"
follow-up once Sam clarifies model-clip vs window-clip); 15–100 kart perf stress
(netcode, kart count, alpha overdraw, now 240+ lights × doubled range); Sam sign-off
gallery. DONE = zero missing textures, zero barrier gaps, zero console errors, lights
gap-free, Sam happy.

## OPEN QUESTIONS FOR SAM (answer anytime, work continues around them)
- Brightness read: 240→120 ("200%" of the 60 base) — or did you mean 60?
- Cropped other-player view: model clipping or window cut off? Screenshot → `_shots`.
- Ember red tone: lamps first; still headachy → comfort pass?

## EXECUTION LOG
- 2026-07-18: Roadmap created. Step 4 implemented (pending Sam verify). Step 5 config
  staged + rebuild kicked. Steps 1–2 agent fan-out launched. Findings land below.

## PHASE 0 AUDIT RESULTS (2026-07-18, 4 agents)
**Verdict: project is unusually clean.** Zero broken res:// refs, zero missing textures in
use, all barriers coherent, night kit config<->runtime keys all match, all elev JSONs valid.
- **FIXED g79: `asphalt_red` was never in the surfaces registry** (canyon_coil road.surface
  "red" resolved to hand-dropped, unmanaged maps — one cleanup from silent palette-fallback).
  Now registered self-sourced (target #644A40 measured).
- **CORRECTION: the red-ROAD track is CANYON_COIL, not ember.** Ember is red ATMOSPHERE
  (sun #FF6A30, fog #7A3020, volcanic black terrain, sun elev 8°). Sam to confirm which
  "red track" gets lamps (ember's 67 are built; canyon_coil trivial to add).
- **Ember lamps (67) built 09:14 but INVISIBLE until a Godot editor open** — fresh
  veg_ember_00.glb has no .import metadata; blender_track.gd:629 skips protos that
  ResourceLoader can't see. One editor open = auto reimport = fixed.
- Housekeeping queue (step 6/14): stale pre-g46 orphans track_{grand_meadow,speedrome}_
  {brick_wall_03,iron_old_01}_*, night-track .glb/.json .baks, veg_00-39.glb old-naming
  orphans, 7 orphan .import in assets/models, stale _build_report_*.json (predate parklight
  — veg_<id>.json is truth), 45 tooling prints (hot paths are clean: 0).
- Watch items: dynamic loaders fail silently on roster growth (track_%s.glb etc.);
  physics tick unpinned (60 Hz default) — pin before the 15-100 kart stress test.

## SAM ANSWERS (2026-07-18 ~mid-day)
- Red track = **EMBER confirmed** (volcanic). 67 lamps already built — needs only the
  editor-open reimport + night drive verify. Canyon coil untouched.
- "Cropped other player" DECODED: it is **LOW FPS — remote kart updates look ~15fps**,
  not geometry clipping. NEW OPEN ITEM → net-smoothness investigation (roadmap step 15
  scope, promote to next coding fire): STATE is 20 Hz and `net_client.interp_state()`
  is supposed to lerp between buffered snapshots at render rate — visible ~15-20 Hz
  stepping means the interp is CLAMPING (buffer starvation: render clock drifting ahead,
  or the UNFOCUSED second instance being throttled below 20 Hz sends on one PC).
  Diagnose first: count lerp-vs-clamp per second inside interp_state, log effective
  inbound snapshot rate per pid, compare focused vs unfocused sender. Fix candidates:
  clock-sync guard on render_ms, short extrapolation on starvation, raise send rate,
  and/or OS/engine throttle check for the background instance. Do NOT assume the wire
  rate is the problem until the clamp counter says so.
- g80 (4ab1d75, Sam night-drive feedback): lamp energy 120 -> 40, glow 40 -> 12
  ("reduce by a lot" - the 40 m range overlap means ~5 lamps stack at any point, so
  120 still read hot); OmniLight+glow lowered from lantern ROOF RIM into the glass
  cavity (runtime offset 3.22 -> 3.0, mesh-measured: cage spans 2.83-3.17 local) -
  fixes "light coming out of the top of the pole". Runtime-only: no rebuild, relaunch
  game to see. Next knob if still hot: energy 25-30, or attenuation curve.

## ALIVE MAPS INITIATIVE (2026-07-18 afternoon) — Sam directive
Research done (2 agents: web + repo recon). Deliverables at office root:
`MESHY_PROMPTS_ALIVE_MAPS.md` (106 prompts, 9 tracks + shared kit, current REALISTIC env
direction - the 2026-07-13 painterly list is style-stale) + `ALIVE_MAPS_PACK/` (9 top-down
grid maps from baked centerlines + PLACEMENT_TABLES.md for Sam's cell-based direction).
SAM GENERATES ON MESHY HIMSELF - office generates nothing (deal 2026-07-18).
Key research rules (full cites in agent log): landmarks anchor corner sightlines; ONE hero
mover per zone; density at slow zones + start grid; skyline = silhouette + one rotator;
racing corridor stays CLEAN; cost ladder T0 static -> T1 shader (neon/wind) -> T2 spline/
rotor (best value: bg vehicles + skyline rotator) -> T3 impostor crowds -> T5 systemic.
ENGINE GAPS (Neo queue): NO explicit-coordinate placement exists - need `landmarks` config
+ build_landmarks() + process_landmarks.py cache; runtime `kind` animators (bg_traffic
Path3D, rotor, crowd cards, window-state neon cycling) via the parklight hook
(blender_track.gd:681 pattern). meshy_drop/ folders exist but NO importer reads them yet.
