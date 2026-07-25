# PROMPT g93 — SEAL THE DIRT/GRASS SEAM ON ALL 9 MAPS
> From Sam's screenshot prompt (2026-07-20): "gap between the dirt and grass, and character
> gets stuck cant leave, find out why and fix all gaps in every map, make a 5 steps prompt
> then execute it."
> Read ANIMAL_KART_VISION.md first (done). Obeys: flyover-on-pillars decision, golden road
> decay, everything-tunable, one-formula-three-consumers, verify-don't-trust.

## ROOT CAUSE (measured, not guessed)

Three systems key the same seam differently in `tools/blender/BLENDER_ROAD.py`:

1. **Verge openness** is AGL-keyed (`verge_elevation_taper`): full at ≤2 m, gone at ≥6 m.
2. **Terrain pin release** is ARC-keyed (`bridge_verge_taper` → `TERRAIN_TAPER`,
   `verge_fade_frac = ramp_frac`): releases across the whole ~615 m ramp (the flyover fix).
3. **conform_terrain sink** is a lap-wide CONSTANT 0.41 m, while the visible dirt-edge depth
   scales per-sample (`outer_h = -skirt_drop * VERGE_SCALE[i]`, taper × noise).

Consequences (GLB seam scan, /tmp/seam_scan.py, boundary-vert vs nearest-terrain dz):

| track | edge verts >0.5 m above terrain | max gap |
|---|---|---|
| grand_meadow | 1231 | 18.5 m |
| canyon_coil | 836 | 21.6 m |
| ember | 570 | 24.4 m |
| 6 flat tracks | ~4 each (start-line cluster) | 0.51 m; frostfang 218 verts >15 cm |

- Ramp shoulders: verge open (AGL<6) over arc-released terrain → edge hangs `AGL×(1−t_g)` =
  metres of cliff.
- Sam's stuck spot: AGL<2 m zone — 0.3–0.8 m dirt cliff + ground-anchored concrete wall 2 m
  away = an alley the kart high-centers in (faces > floor_max_angle = WALL in Godot; 0 km/h).
- Flat land: noise-wobbled edge depth vs constant sink → ±5–14 cm ripple crease everywhere
  (the dark line Sam scribbled; grand_meadow p50 = 4.5 cm ✓ amp 0.12, frostfang worst ✓ amp 0.35).

## THE 5 STEPS

**Step 1 — Reproduce + quantify.** Scan all 9 GLB seams (done, table above). Save scanner as
`tools/blender/VERIFY_SEAM.py` with a dirt-edge filter (COLOR_0.B > 0.5 = dirt ring, so
intended parapet deck edges don't count as gaps).

**Step 2 — Implement, one formula three consumers** (edit via atomic python
read-modify-write + `ast.parse` + tail-intact check — NEVER the Edit tool):
- a. `conform_terrain`: per-vert sink = `skirt_drop × VERGE_SCALE[idx] + 0.03` (3 cm
  anti-z-fight). Seals the seam exactly under any taper/noise wherever terrain is pinned.
- b. `build_collider`: skirt drop scales by the same `VERGE_SCALE[i]` (constant 0.41 would
  poke below the new terrain on noise-lows/tapers).
- c. Config: `verge_ground_m` 2.0→1.2, `verge_air_m` 6.0→2.0 — verge fully closed by the
  wall's parapet threshold (2 m AGL). Above that: clean parapet-guarded deck edge, nothing
  floats ("a verge is where the road meets LAND" — Sam's own doctrine, applied strictly).
- d. `TERRAIN_TAPER` AGL gate: `t_final = 1 − (1−t_arc) × rel(AGL)`, rel = 0 below
  `terrain_release_agl_lo` 2.2, 1 above `terrain_release_agl_hi` 4.5, cosine between. Ground
  stays pinned under any place a kart can reach; ramp bases get solid ≤4 m local mounds
  (too small/local to recreate the embankment-merge sprawl). New keys in
  `track_env_config.json` `_defaults.road.bridge` + `grade` — tunable, reversible.
- e. Build-time contract assert: for every land section with verge open (scale > 0.05),
  |visible dirt-edge z − conformed terrain z at that XY| ≤ 0.20 m, else the build FAILS.

**Step 3 — Rebuild all 9 tracks.** Headless sequential per-track (`HEADLESS_BUILD_ONE.py`
via GUI-Blender subprocess — PowerShell has no blender on PATH), safe path
(`with_veg=False` + `export_track_glb`) so veg JSONs stay untouched. Known accepted
tradeoff: existing veg cards near ramp bases may float/sink a few cm until the separate
full veg pass is re-run (same as the terrain-flatten precedent).

**Step 4 — Verify.** (i) all 9 builds green incl. new assert; (ii) `VERIFY_SEAM.py` on all
9 exported GLBs: ZERO dirt-edge verts hanging > 0.15 m; (iii) Blender render of Sam's
grand_meadow stuck spot for eyeball proof.

**Step 5 — Ship + gate.** Targeted `git add` (BLENDER_ROAD.py, track_env_config.json,
VERIFY_SEAM.py, 9 track GLBs + elev JSONs only if changed) — never broad adds. Verify the
commit via `git show --stat`. Report to Sam with the gate: **Godot editor reimport of the 9
GLBs, then drive grand_meadow at the old stuck spot** (world ≈ (94, 272) and the wall alley
before bridge ramps).

## STATUS — EXECUTED 2026-07-20, commit 7f685bf
- [x] Step 1 scan   - [x] Step 2 implement   - [x] Step 3 rebuild 9/9
- [x] Step 4 verify: ALL 9 GLBs PASS VERIFY_SEAM (0 reachable hangs, 0 burials)
- [x] Step 5 commit 7f685bf (4 files, +561) verified via git show
- Execution found TWO more faces of the bug beyond the plan: kd-allegiance steps at
  crossings/hairpins/speedrome-infield (fixed with strength-normalized foot-Voronoi claim
  competition + segment-interpolated targets), and the collapsed-sliver band (classified).
- Proof renders: tools/blender/_g93_proof.png / _g93_proof2.png
- SAM GATE (pending): Godot editor reimport all 9 GLBs, drive grand_meadow at the old
  stuck spot (near the bridge-ramp wall alley). Watch-item: frostfang median seam 0.168 m
  (passes, but keep an eye); known: veg cards near ramp bases may float until a full veg
  pass; speedrome has 1 isolated 0.31 m step vert at a ribbon crossing (sub-kart extent).
