# RESUME HERE — Animal Kart / Grand Meadow

**Updated 2026-07-14 (session 3 — the "clean flat baseline" polish pass). Start the new tab with this file, then `GRAND_MEADOW_10_STEPS.md`.**

---

## TL;DR — where grand_meadow stands

A clean flat baseline is done. grand_meadow now has: **dead-flat ground · no roadside fences · the "$" bridge bug fixed at the source · no concrete bridge parapets · a smoothed verge edge.** The track GLB (`animal-kart/assets/tracks/track_grand_meadow.glb`) is rebuilt + exported and ready to **reimport in Godot**.

Blender (5.1.2, MCP add-on) and Godot were both **open** during this session. Everything is saved to disk — the build is fully reproducible from the config, so it's fine if the .blend/Godot state is lost.

---

## What shipped this session — all on grand_meadow, all REVERSIBLE

Every change is under `tracks.grand_meadow` in `animal-kart/tools/blender/track_env_config.json` (per-track; `_defaults` and the other 8 tracks are untouched).

| change | knob | was → now |
|---|---|---|
| Flatten the ground (killed the "$" waves) | `terrain.height` | 22 → **0** |
| Remove corner guardrails | `road.fence.enabled` | true → **false** |
| Remove straight post-and-rail | `road.wall.enabled` | true → **false** |
| Remove concrete bridge parapets | `road.bridge.parapet_enabled` | (true) → **false** |
| Smooth the wavy verge sides | `road.verge_noise_amp` | 0.35 → **0.12** |
| Fix the real "$" (bridge deck stitch) | code — see below | — |

---

## The one CODE change (the real "$" root cause)

The "$" was never the terrain — it was the **bridge deck + parapets built as a SINGLE ribbon across TWO disjoint bridge spans**, which stitched span A's end to span B's start with a ~400 m quad lying across the open field. Flattening and fence-removal never touched it because it's bridge geometry.

Fixed in `BLENDER_TRACKSIDE.build_bridge` (whole function rewritten, AST-validated, backup kept):
- builds **one ribbon per contiguous bridge run** → objects `Bridge_deck`, `Bridge_deck_1`;
- parapets are now optional via `road.bridge.parapet_enabled`;
- **CONTRACT ASSERTION**: the build now FAILS if any bridge mesh has an edge > 100 m (a legit deck cross-edge maxes ~56 m; a stitch is ~400 m). So this can never ship silently again.

Memory written: `animal-kart-bridges-and-safe-export`, `animal-kart-verify-dont-trust`, `animal-kart-barrier-config`, `animal-kart-terrain-flatten`, `animal-kart-road-spec` (verge note).

---

## HOW TO REBUILD (safe path — never crashes)

In Blender's Python console:
```python
import sys; sys.path.insert(0, r"C:\Users\user\Desktop\SAMs_Development_Office\animal-kart\tools\blender")
import importlib, BLENDER_TRACKSIDE, BUILD_TRACK
importlib.reload(BLENDER_TRACKSIDE); bt = importlib.reload(BUILD_TRACK)
bt.build("grand_meadow", with_veg=False)   # ~10 s, road+trackside+terrain+bridge, NO crash
bt.export_track_glb("grand_meadow")         # writes track_grand_meadow.glb
```
**Never run the full `build_and_export`** — its 300k-instance vegetation pass has crashed Blender 5×. `with_veg=False` is the iteration path.

---

## OPEN ITEMS / NEXT

1. **"Do the entire map like the after picture" (Sam's latest).** grand_meadow's WHOLE map already has this treatment — the config is track-wide, not one corner. **If Sam meant the other 8 tracks** (frostfang, canyon_coil, shores, starlight, speedrome, bramble, pinwheel, ember), they are NOT built yet; each would take the same per-track values when built. **Confirm which he means before doing work.**
2. **Re-add roadside fences on the flat ground** — the before/after Sam asked about (old fences looked weird riding the waves; should read clean on flat now). Flip `road.fence.enabled` / `road.wall.enabled` back to true, rebuild, compare.
3. **Bridge has NO barrier now** (parapets off) — a kart can drive off the 18 m deck. Revisit with a lighter/lower barrier if gameplay needs one.
4. **Vegetation floats on the flat ground** — the veg MultiMesh JSON was placed on the OLD wavy heights, so cards will float/sink until the veg pass is re-run on flat terrain. That's the crash-prone 300k pass; needs the budget fix first (cut `preview_instances` / bake trackside — Step 8).
5. **Meshy verge props (17 rocks/stumps/logs)** — still pending from session 2. Prompts in `03_Track_Construction/MESHY_VERGE_PROPS.md`; drop GLBs into `animal-kart/assets/models/props/verge/`.
6. **Multiplayer perf stress-test** (15–100 players) once a 2nd track exists — deferred.
7. Steps 3–8, 10 in `GRAND_MEADOW_10_STEPS.md` — untouched.

---

## Verify shots this session — `animal-kart/_shots/`

`flat_terrain_after` · `fences_off_aerial` / `fences_off_closeup` · `bridgefix_aerial` / `bridgefix_bridge` · **`verge_before` / `verge_after`** (the smooth-edge result Sam approved: "that's the way to go").

## Backups (restore any single change)

- config: `track_env_config.json.bak_flatten`, `.bak_fences`, `.bak_parapet`, `.bak_verge`
- code: `BLENDER_TRACKSIDE.py.bak_bridgefix`

## Rules that still bind

1. `BUILD_TRACK.py` is the only supported build path. New silent bug → **add an assertion** (like the new 100 m bridge-edge check), never just a note.
2. **NEVER use the Edit tool on the Blender `.py` files on this mount** — it truncates silently. Atomic write + `ast.parse` + re-read.
3. Every lateral offset is **DERIVED** from the road cross-section (verge / corridor / keep_clear all follow `verge_noise_amp`), never typed.
4. `flat_radius` in the terrain block is an **unimplemented stub** — `terrain.height` is the only flatten knob.
5. `with_veg=False` for iteration; the full veg pass crashes Blender.
