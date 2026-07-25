# PROMPT — CANYON COIL 2: ORGANIZED DECORATION TEST (5 steps, run straight through)

**Created 2026-07-24 for Sam (rev 2 — added per-item purpose brief + front-facing/visibility).**
Prototype ORGANIZED, kart-game-style background decoration on a duplicate of `canyon_coil` called
**`canyon_coil_2`**, added to the map selection so Sam can pick it, drive it, and judge the look. If it
reads off, DELETE it (see §CLEAN REMOVAL).

**Style is LOCKED by Sam (2026-07-24):**
- **Full Western frontier** — man-made kit (gas station, western row, mine train, trestle, windpump) as
  *landmark set-dressing* over the natural rock + cacti base.
- **Medium / MK8-style intensity** — clear racing lane, corners framed with taller props, rich but
  readable backdrop. NOT a wall of props at the road edge.
- canyon_coil's rust-red desert palette (ground `0xB5651D`, orange/purple sky).

**TWO NON-NEGOTIABLES Sam called out (2026-07-24):**
1. **Every decoration item has a defined PURPOSE, decided BEFORE placement** — see the PURPOSE & FACING
   BRIEF below. Don't place a prop until you know what it's for and how it should read.
2. **The FRONT of every building/directional prop must FACE THE PLAYER and be FULLY VISIBLE** — no backs
   or sides to the track, nothing half-buried or hidden behind another prop. The existing placer uses
   RANDOM yaw; that is explicitly overridden here (Step 3 finds each prop's front, Step 4 aims it).

**Why this matters beyond the test:** `canyon_coil` currently bakes ZERO scenery (build report
`veg.plants = 0`); official tracks get NO named props (the `TrackDeco` placer only runs on the *builder*
path). So this is the **prototype for how every official track gets organized decoration.** If it reads
well, the pass rolls out to the other 8 maps.

**⚠ RUN ALL 5 STEPS WITHOUT STOPPING.** Each step is self-contained. Do not pause for Sam between steps.
Reuse canyon_coil's existing GLB — do NOT re-bake the 225 MB track (see Step 2). After Step 5, hand to Sam.

---

## CONTEXT HEADER (obey all of it)

> Read FIRST: office `ANIMAL_KART_VISION.md` (canon) · `FORTNITE_KART/AUDIT_current_state.md` (file:line,
> verify current) · repo `docs/ARCHITECTURE.md` + `RESUME_HERE.md` · `scripts/track/track_deco.gd`
> (the prop-placement math you mirror) + `scripts/track/blender_track.gd` (official GLB assembler) ·
> `SAM_GATE_TRACKER.md` (log the outcome).
>
> HARD RULES:
> - Repo: `C:\Users\user\Desktop\SAMs_Development_Office\animal-kart` (Godot 4.4, GDScript 2, tabs, FULL
>   static typing, WEB-space math — `web_x = -godot_x`, forward = +Z).
> - **Edit tool BANNED on this mount.** New files: Write. Existing files: atomic scripted read-modify-write
>   with anchored replacements asserting EXACTLY-ONE match. After EVERY change: gdparse + assert file TAIL
>   intact + re-read from a FRESH path (re-staging the same path serves a STALE copy).
> - **Everything behind flag `canyon_deco_test`** in `assets/config/features_test.json`. **Flag OFF ⇒
>   byte-identical to today:** canyon_coil_2 absent from the menu, no prop code runs.
> - **Strict typing:** never `:=` off a Variant / `.get()` / `duplicate()` — annotate the type.
> - **Zero design generation. Never touch Higgsfield.** Every prop exists in
>   `assets/meshy_drop/canyon_coil/` — use those GLBs only.
> - Bump `Manifest.VERSION` (`manifest.gd:344`). Per-file `git add` Windows-side only; do NOT commit unless
>   Sam asks (this test may be deleted).
> - **Verify, don't trust.** Assert contracts (corridor clearance, ground height, FACING, visibility) in
>   code. End by telling Sam in plain words what to test.

---

## DECORATION DOCTRINE (what "very organized, like most kart games" means)
From how MK8 / Mario Kart World / CTR dress courses (Nintendo's course-placement notes stress **landmark
navigation**, **restraint / thematic zoning — concentrate props at hubs, don't scatter everywhere**, and
**framing turns**). Apply ALL of it:

1. **Readability first.** Racing corridor ALWAYS clear — nothing within `keep_clear_m` (road half-width
   ~15 m + 8 m ⇒ props only beyond ~23 m from centre). Near-track band stays sparse; density lives outward.
2. **Bands, density rising outward:** verge (~20–30 m) very sparse low props; mid (~30–55 m) the readable
   framing layer in CLUMPS of 2–4 with gaps; backdrop (~55–120 m) tall silhouettes = the skyline.
3. **Frame corners.** Taller cluster on the OUTSIDE of each hard turn to telegraph it; keep the apex clearer.
4. **Landmarks at decision points** (the Western-frontier headline) — one distinctive man-made piece per key
   spot so the track is learnable (see the BRIEF for which prop goes where).
5. **Cluster + vary, don't tile.** Scale-jitter + group in clumps; leave gaps so distant mesas read as scale.
6. **Theme cohesion.** Rust-red rock, warm; the dark-red road stays the highest-contrast thing in frame.
7. **FRONT-FACING & FULLY VISIBLE (Sam, hard rule).** Every building/directional prop is rotated so its
   FRONT faces the player as they pass/approach — never a back or blank side to the track. Every prop sits
   fully on the ground (not floating, not sunk) and has clear line-of-sight from the road (not occluded by
   terrain or another prop, nothing blocking its front). Only truly frontless props (rocks, cacti,
   tumbleweed) may use random yaw.

---

## DECORATION ITEM PURPOSE & FACING BRIEF (decide this BEFORE placing — Sam's rule #1)
Nine props in `assets/meshy_drop/canyon_coil/`. For each: its PURPOSE, its ROLE/band, target height, and
whether it has a FRONT that must face the player.

| Prop (GLB) | Purpose — what it's for / how it reads | Role / band | Target h | Front faces player? |
|---|---|---|---|---|
| `bldg_gas_retro` | Start/finish "home" waypoint — a Route-66 gas stop that marks the lap line | Landmark @ start | 8 m | **YES** — forecourt/pumps/sign toward the line |
| `bldg_west_row` | Frontier-town cluster that establishes the Western setting at a major turn | Landmark + backdrop | 9 m | **YES** — storefront facades to the track |
| `prop_windpump_desert` | Tall thin wayfinding beacon, readable from far — marks a mid turn + start | Landmark | 12 m | **YES** — broadside so the vane/pump silhouette reads |
| `prop_mine_train` | Bridge-crossing story beat — a mine railway threading the canyon | Landmark @ bridge | 5 m | **YES** — train broadside to the player |
| `prop_trestle_rail` | Wooden rail trestle spanning the wash at the 2nd bridge (pairs with mine train) | Landmark @ bridge | 8 m | **YES** — spans across the view |
| `prop_mesa_tower` | Dominant red-rock skyline silhouette — sells scale + "canyon"; frames corners | Backdrop + corner | 25 m | No (pick best silhouette side) |
| `prop_vulture_rock` | Red-rock accents — break up flats, add texture, support corner framing | Mid / verge + corner | 6 m | No |
| `prop_saguaro_set` | Readable mid-band desert flora — says "desert" up close; clustered | Mid filler | 5 m | No |
| `prop_tumbleweed` | Sparse low verge texture — the classic empty-desert signifier | Verge filler | 1.2 m | No |

---

## canyon_coil FACTS (verify on disk)
- `track_data.gd` (~L58): `width 28`, `shoulder 12`, `scale 2.0`, `samples 768`, `laps 3`, `bank_k 1.3`
  (hard banks); baked road half-extent ≈ **15.12 m**. Bridges `t_under 0.6172/t_over 0.8203` &
  `0.6621/0.7812`; flyover `elev` peaks ≈ **+6.3 m** near t≈0.80. Boost pads t 0.58/0.678.
- Palette `manifest.gd:572` (ground `0xB5651D`…); sky env `:599`.

---

## STEP 1 — Duplicate & register canyon_coil_2 (flag-gated)
1. `track_data.gd`: new `TRACKS` entry `canyon_coil_2` = canyon_coil's dict VERBATIM (pts/bridges/elev/
   width/shoulder/scale/samples/bank_k/item_rows/boost_pads/start), change only `"id"` → `"canyon_coil_2"`,
   add `"base_glb":"canyon_coil"` and `"palette":"canyon_coil"`.
2. `manifest.gd`: add `canyon_coil_2` ground + sky palette entries = copies of canyon_coil's.
3. Add `"canyon_deco_test": true` to `features_test.json`.
4. **Flag-gated menu registration:** don't hand-edit the four const `TRACKS`/`TRACK_IDS` arrays in a way
   that changes flag-OFF behavior. Add a helper (e.g. `TrackData.selectable_ids()`) returning the base list
   PLUS `"canyon_coil_2"` only when `FeatureFlags.on("canyon_deco_test")`; use it in `main_menu` (menu) and
   `race_track` (load/cycle).
- **VERIFY:** gdparse; flag OFF ⇒ menu list byte-identical; flag ON ⇒ "Canyon Coil 2" appears once; game opens.

## STEP 2 — Reuse the red canyon GLB (no re-bake)
1. `blender_track.gd` `_load_geometry()` (~L234): read optional `base_glb` from the track dict — load
   `track_<base_glb>.glb` when present, else `track_<track_id>.glb`. Everything else identical.
- **VERIFY:** canyon_coil_2 resolves to `track_canyon_coil.glb`; no second 225 MB asset; collider/kill-volume/
  bridge-lights still build; red terrain + road + viaducts render.

## STEP 3 — Study each prop's FRONT, then author the spec (Sam's rules #1 & #2)
**3a — Find each front (do this BEFORE writing positions).** For every prop with "Front = YES"
(`bldg_gas_retro`, `bldg_west_row`, `prop_windpump_desert`, `prop_mine_train`, `prop_trestle_rail`):
inspect the GLB to learn which local axis its front points — use the Blender MCP
(`render_thumbnail_to_path` / a top+front render of the imported GLB) OR the shipped Meshy previews
`<prop>_0..3.jpg` in the same folder. Record `front_yaw_offset_deg` = the yaw that turns that native front
to local **+Z** (WEB forward). Note it in the spec. (Frontless props skip this.)

**3b — Write `assets/config/deco_canyon_coil_2.json`** (deterministic; missing/invalid must never crash):
```json
{
  "track":"canyon_coil_2","seed":20260724,"keep_clear_m":8,"avoid_bridge_span":true,
  "props":{
    "gas_station":{"glb":"bldg_gas_retro","target_h":8,"has_front":true,"front_yaw_offset_deg":0,"face":"oncoming","purpose":"start/finish home landmark"},
    "western_row":{"glb":"bldg_west_row","target_h":9,"has_front":true,"front_yaw_offset_deg":0,"face":"road","purpose":"frontier-town cluster at a major turn"},
    "windpump":{"glb":"prop_windpump_desert","target_h":12,"has_front":true,"front_yaw_offset_deg":0,"face":"road","purpose":"tall wayfinding beacon"},
    "mine_train":{"glb":"prop_mine_train","target_h":5,"has_front":true,"front_yaw_offset_deg":0,"face":"road","purpose":"bridge-crossing story beat"},
    "trestle":{"glb":"prop_trestle_rail","target_h":8,"has_front":true,"front_yaw_offset_deg":0,"face":"road","purpose":"rail trestle at 2nd bridge"},
    "mesa":{"glb":"prop_mesa_tower","target_h":25,"has_front":false,"purpose":"skyline + corner framing"},
    "vulture_rock":{"glb":"prop_vulture_rock","target_h":6,"has_front":false,"purpose":"red-rock accents"},
    "saguaro":{"glb":"prop_saguaro_set","target_h":5,"has_front":false,"purpose":"mid-band desert flora"},
    "tumbleweed":{"glb":"prop_tumbleweed","target_h":1.2,"has_front":false,"purpose":"sparse verge texture"}
  },
  "bands":{
    "verge":{"lo_m":20,"hi_m":30,"props":["tumbleweed","vulture_rock"],"per_100m":2,"clump":1},
    "mid":{"lo_m":30,"hi_m":55,"props":["saguaro","vulture_rock"],"per_100m":4,"clump":3},
    "backdrop":{"lo_m":55,"hi_m":120,"props":["mesa","western_row"],"per_100m":2,"clump":1}
  },
  "corner_framing":{"min_turn_deg":35,"outside_props":["mesa","vulture_rock"],"count":2},
  "landmarks":[
    {"t":0.985,"side":"right","off_m":26,"prop":"gas_station"},
    {"t":0.985,"side":"left","off_m":30,"prop":"windpump"},
    {"t":0.25,"side":"outside","off_m":34,"prop":"western_row"},
    {"t":0.50,"side":"outside","off_m":40,"prop":"windpump"},
    {"t":0.62,"side":"under_bridge","off_m":22,"prop":"mine_train"},
    {"t":0.80,"side":"under_bridge","off_m":24,"prop":"trestle"}
  ]
}
```
`face`: `"road"` = front points at the nearest racing-line point (visible as you pass); `"oncoming"` = front
points against travel (visible head-on as you approach). Medium intensity ≈ 60–100 instances total.

## STEP 4 — Placement pass WITH front-facing + full visibility
In `blender_track.gd` add `_build_deco_props()` (call from `_ready()` after `_build_vegetation()`, guarded
by `FeatureFlags.on("canyon_deco_test")` AND the spec existing). Mirror `TrackDeco._place_building`
(AABB-normalize to `target_h`, box `StaticBody3D` collider, corridor-safe via `TrackPath.min_dist`), PLUS:
- **Positioning:** bands walk the lap in `per_100m` steps, push out into `[lo_m,hi_m]` on a `seed`-deterministic
  side, place `clump` props with gaps; corner-framing detects turns ≥ `min_turn_deg` and drops `count` tall
  props OUTSIDE; landmarks placed exactly at each `t` (`under_bridge` = LOWER ground beside the span). Skip
  anything with `min_dist < road_half + keep_clear_m` (0 on-road) and, if `avoid_bridge_span`, anything on a
  raised deck (`t_under..t_over`).
- **ORIENTATION (Sam rule #2):** for `has_front` props, compute the target-look vector — `face:"road"` →
  (nearest track point − prop pos); `face:"oncoming"` → −(track tangent at nearest t) — and set the instance
  yaw so `native_front + front_yaw_offset_deg` points along it. Frontless props: `seed`-random yaw.
- **FULLY VISIBLE (Sam rule #2):** sample terrain Y so the base sits ON the ground (assert |offset| < 0.3 m —
  no floating/burying); ensure a clear line-of-sight from the nearest track point (skip/relocate if terrain
  or an already-placed prop blocks it); keep prop-to-prop spacing so fronts aren't occluded.
- **VERIFY (code):** gdparse; TAIL intact; FRESH re-read. Assert: 0 props on-road, 0 on a bridge deck, all
  `has_front` instances oriented within ±20° of their target-look, 0 buried/floating, total count in range,
  and the pass is a no-op when the flag is OFF.

## STEP 5 — Self-verify & hand to Sam
1. Contract scan: log per-band + per-landmark counts; confirm 0 on-road, 0 floating/buried, 0 on bridge decks,
   and that EVERY building/landmark front faces its target (list any that don't, and fix).
2. gdparse all touched `.gd`; bump `Manifest.VERSION` (e.g. `g11X: canyon_coil_2 deco test`).
3. Log `⏳ canyon_coil_2 decoration test` in `SAM_GATE_TRACKER.md §C`.
4. Tell Sam plainly: **RERUN (F5), pick "Canyon Coil 2", drive a lap.** Judge: does it read ORGANIZED
   (bands, framed corners, landmarks)? Is the racing lane clear? **Do the gas station / western row / windpump /
   mine train / trestle FRONTS face you and read fully (nothing backwards, buried, or hidden)?** Anything
   clipping? Flag OFF removes it entirely.

---

## CLEAN REMOVAL (if it looks off)
- **Instant hide:** `"canyon_deco_test": false` → canyon_coil_2 gone from the menu, no prop code runs (byte-identical).
- **Full delete:** remove the `canyon_coil_2` `track_data.gd` entry, its `manifest.gd` palette lines,
  `assets/config/deco_canyon_coil_2.json`, the `selectable_ids()` append, and `_build_deco_props()` + its call.
  Leave the `base_glb` override (harmless, reusable). No baked GLB to delete.

## NOTES
- If it passes, roll `_build_deco_props()` + per-track deco JSON (with each map's own purpose+facing brief) to
  the other 8 maps — this test IS that mechanism's prototype.
- Doctrine sources: Nintendo Mario Kart World course-placement (landmark navigation + decoration restraint),
  standard MK8/CTR trackside framing.
