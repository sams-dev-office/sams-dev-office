# PROMPT — Start Grid + Road Writing/Markings (all tracks)

> **STATUS 2026-07-18 (g87): IMPLEMENTED, same day.** `start` block in all 9 tracks; `TrackPath.grid_slot()` + Python mirror in `tools/blender/BLENDER_MARKINGS.py`; 4 Godot call sites updated; grand_meadow built + render-verified (parity err 1.7 cm), remaining 8 tracks batch-built. **Sam's turn:** Godot editor reimport (all 9 GLBs changed), drive grand_meadow, then a 2-instance MP slot check. Section below kept as the design record.

> **Mission:** Give Animal Kart a real race start: painted road markings (checkered start line, "START" text, direction arrows, per-slot grid boxes) baked into the track GLB in Blender, and a proper 2-column staggered Mario-Kart-style grid in Godot — driven by ONE config block so paint and spawns can never diverge.
>
> **Decision already made by Sam (2026-07-18):** markings are **baked in Blender** (BUILD_TRACK pipeline), NOT Godot runtime Decals.

---

## 1. Ground truth (verified in repo 2026-07-18 — re-verify line numbers before editing)

**Godot side — what exists today:**
- Grid is SINGLE-FILE on the centerline. `scripts/net/kart_server.gd:274` → `e["grid_t"] = fposmod(0.985 - 0.006 * (slot + 1), 1.0)` (8-slot FIELD, host+clients+AI fill).
- Local player placement mirrors it: `scripts/race/race_director.gd:809-815` `_reposition_kart(gt)` → `path.point(gt)` + `surface_y(gt) + 0.5`. No lateral offset.
- AI spawn: `race_director.gd:214-232`. Spacing is DERIVED: `min(0.006, 0.12 / (ai_count + 2))` so a 100-kart field caps at 12% of the lap. AI have a `lat` field (±1.5 alternating) — the only lateral logic that exists.
- Single-player spawn: `scripts/track/race_track.gd:137-148` uses `built.spawn_t`; `spawn_t = 0.96`, start line at **t = 0.985** (`scripts/track/track_builder.gd:36`).
- **A start line visual already exists**: `scripts/track/track_features.gd:370` `start_line()` — a flat WHITE PlaneMesh (road width × 2.4 m) at t=0.985, lifted by `TrackSurfaces.DECAL_Y`, g15-era. Once Blender-baked markings ship, this must be GATED OFF for blender tracks or you get a double line.
- Coordinate wrap: everything placed via `WebConvert.pos(...)`; heading available as `pt.h` from TrackPath.

**Blender side — the pipeline the markings must join:**
- `scripts/track/track_data.gd` is the ONE source of truth. `tools/blender/TRACK_DATA.py` `load()` parses it (control points, elevation, bridges, boost pads). The new `start` block goes HERE, nowhere else.
- Road geometry: `tools/blender/BLENDER_ROAD.py` — `make_loop_points()`, `sample_centreline(pts, spacing)`, `_cross_section(c, verge_scale)`, `apply_elevation_profile()`, `build_road(track_id)`. Markings must be built from the SAME centreline samples + lateral frame so they conform on banks and hills.
- Ship via SAFE export: `tools/blender/HEADLESS_BUILD_SAFE.py` runs `bt.build(track, with_veg=False)` + `bt.export_track_glb(track)` (skips the veg crash). Headless per-track background builds — do NOT batch all 9 in one session.

---

## 2. Config — one source of truth (do this first)

Add a `start` block per track in `track_data.gd` (with a global default so untouched tracks still work):

```gdscript
"start": {
    "line_t": 0.985,       # checkered line position (today's constant, now configurable)
    "slots": 8,            # painted grid boxes (MP FIELD size; AI overflow beyond this stays unpainted)
    "columns": 2,          # 2 now; 4 later for 100-player lobbies
    "row_gap_m": 4.0,      # metres between rows (arc-length, NOT raw t)
    "lane_offset_m": 2.2,  # lateral distance from centerline per column
    "stagger_m": 1.2,      # extra setback for the outer column (F1-style diagonal)
},
```

- Verify `TRACK_DATA.py load()` parses a nested dict like this (bridges are arrays of dicts, so it likely does — ASSERT it, don't assume).
- **Slot math, defined ONCE, used by BOTH sides** (Blender paints with it, Godot spawns with it):
  - `row = slot / columns`, `col = slot % columns`
  - `side = -1, +1` (columns=2; generalize for 4)
  - `s_back = row_gap_m * (row + 1) + stagger_m * col`
  - `t = fposmod(line_t - s_back / path_total, 1.0)`
  - `lateral = side * lane_offset_m`
  - Pole (slot 0) = front row, inside of turn 1 if easy to determine, else just column 0.

## 3. Blender — road writing & drawings (new `tools/blender/BLENDER_MARKINGS.py`, called from BUILD_TRACK)

Build all markings as thin conforming strips, ~0.015 m above the asphalt along the local road NORMAL (not world +Z — banks!), sampled from the same centreline/cross-section frame as the road mesh:

1. **Checkered start/finish line** at `line_t`: full road width, ~2.5 m deep, 2 rows of checker. Procedural checker via UV + generated black/white image (bake to an actual texture — do NOT rely on vertex color: the glTF exporter SILENTLY DROPS COLOR_0, known gotcha).
2. **"START" road writing**: Blender Text object → convert to mesh → shrinkwrap/project onto road surface just behind the line, readable when driving toward it (mirror check!). Simple white, slight worn roughness. Same for optional per-track words later (track name at pit straight, etc.).
3. **Direction arrows**: config-driven list `"markings": [{"t": 0.42, "kind": "arrow"}, ...]` per track (optional, default empty) — white chevrons before sharp corners. Same strip system.
4. **Grid slot boxes**: corner-bracket box (like real F1 grid slots) per slot, ~2.6 × 1.6 m, at EXACTLY the positions from the section-2 math. Paint `slots` boxes, no more.
5. Material: white/yellow albedo texture, alpha where unpainted, roughness high, NO emission (night tracks get their light from lamps; an emissive road line would fight the g82-86 tuned look).

**Blender traps (from project memory — respect these):**
- Write files Blender-side (`os.remove` for stale git locks); the Edit tool corrupts files on this mount.
- Assert contracts in the build (verify-don't-trust): after build, sample N marking vertices and assert each is within 0.5 m of the road surface at that (t, lateral); assert painted box count == `slots`; assert checker strip exists. A log line is not enough.
- Sandbox-mount reads can be stale — read repo state via Blender MCP for truth.
- New/changed GLBs are INVISIBLE until a Godot editor reimport — tell Sam when it's time.
- Markings must not touch the collider (`build_collider`) — visual mesh only, no new collision (remember the one-way-wall ceiling lesson: colliders are easy to get wrong).
- Elevation bake (`track_<id>_elev.json`) is unaffected by markings — do NOT re-bake; if a bake diff shows up, the build source diverged (check `road.layout`).

## 4. Godot — kart placement before start

Replace centerline-only placement with the section-2 slot math. Touch points:

1. `kart_server.gd _build_grid()` — store `grid_t` AND `grid_lat` per entry (slot math from the track's `start` block; keep today's formula as fallback when the block is absent).
2. `race_director.gd _reposition_kart()` — apply lateral: `pos = point(t) + side_vector(t) * grid_lat` where `side_vector` = horizontal perpendicular of heading `pt.h`. Height: `surface_y(t) + 0.5` is centerline — on banked road a lateral offset changes height. Simplest safe rule: ASSERT bank at the grid span is below a small threshold (start straights are flat); if a track ever violates it, compensate with bank roll then.
3. `race_director.gd _spawn_ai()` — same math (replace the ad-hoc `lat ±1.5`); AI beyond painted `slots` continue the pattern unpainted. Keep the 12%-of-lap cap: derive `row_gap_m` down if `ai_count` is huge, or switch to `columns: 4`.
4. `race_track.gd` single-player spawn — same slot-0 (or mid-grid) placement via the shared function. Extract the slot math into ONE static helper (e.g. `TrackPath.grid_slot(track, slot) -> {t, lat}`) so all four call sites share it — no copies.
5. Face along tangent (`pt.h`), zero velocity, and gate the old `TrackFeatures.start_line()` white strip off for blender tracks.
6. **Multiplayer note:** placement is deterministic from `slot` + track config, so puppets need NO new netcode — but karts are PUPPETS on remote sides (director-pushed visuals), so verify remote karts appear on their slots in a 2-instance test, not just locally.

## 5. Verification gates (in order, before reporting done)

1. Blender asserts (section 3) pass on ONE track first (grand_meadow — flat, dead-simple baseline), then per-track headless SAFE builds for the rest.
2. Godot: load grand_meadow, screenshot the grid from the chase cam + a top-down debug view — checkered line at line_t, 8 boxes, karts INSIDE their boxes, none floating/sunken (banked-track check: canyon_coil t=0 hits MAX_BANK — its grid span must pass the bank assert or be moved via `line_t`).
3. 2-instance MP smoke test: both players on distinct slots, puppets on slots too.
4. Only then roll to all 9 tracks; remind Sam about editor reimport after each GLB change.

## 6. Deliverables

- `start` block + defaults in `track_data.gd`; parser verified in `TRACK_DATA.py`.
- `tools/blender/BLENDER_MARKINGS.py` + BUILD_TRACK wiring + asserts.
- Shared slot-math helper + the 4 Godot call sites updated; old white strip gated.
- All 9 track GLBs rebuilt via HEADLESS_BUILD_SAFE, committed (surgical `git add` — NEVER broad adds in this repo).
- Short knowledge-file entry (gXX) with any new traps found.

> **Change size note:** this exceeds 100 lines of code → per office rules it routes through Claudinho for Sam-test approval before merge.
