# TRACK CONSTRUCTION — HUB

**The single entry point for anyone (Claudinho, Neo, Clover, Sam) working on Animal Kart tracks.**
Last updated 2026-07-13, v1.56. Read this before touching a track.

---

## 1. THE GOLDEN REFERENCE — read first

`animal-kart/reference/road_golden/HOW_ROADS_SHOULD_BE.png` + `.md`

Sam signed this off on 2026-07-13: **"awesome — always build roads like this."**
All 9 tracks get built this way. The `.md` next to it is the recipe, not a description.

## 2. HOW TO BUILD / REBUILD A TRACK

```python
# in Blender (MCP add-on server running, N-panel -> BlenderMCP -> Start Server)
exec(open(r"C:\Users\user\Desktop\SAMs_Development_Office\animal-kart\tools\blender\BUILD_TRACK.py").read())
build_and_export("grand_meadow")
```

That is the ONLY supported path. It re-opens its own output and **refuses to pass** unless:

| contract | why it exists |
|---|---|
| 36 meshes | a missing one = the collider was dropped = a track you cannot collide with |
| 9 embedded images | fewer = terrain/mountain PBR sets were never applied |
| `COLOR_0` present | the road's asphalt/gravel/dirt verge blend |
| `TEXCOORD_1` present | lateral position — the paint stripes |
| 0 plants inside the road half-extent | nothing grows on the racing line |
| 0 dead (0×0) image datablocks | something non-image got globbed as a texture |
| ≥ 6 terrain verts across the road | else cut-and-fill has nothing to shape and the ground eats the road |

**When you find a new bug of this class, ADD AN ASSERTION. Do not just write it down.**
Notes go stale — one in `RESUME_HERE.md` did within a day and sent us chasing a bug that
did not exist.

## 3. EVERYTHING IS CONFIG

`animal-kart/tools/blender/track_env_config.json` is read by **Blender AND Godot**. That is
the whole point: the two ends cannot drift. `_defaults` deep-merged with per-track overrides.
**No hard-coded visual values anywhere.**

Two numbers that must always be DERIVED, never typed — both have already bitten us:

- `keep_clear` = `half_width + lip + gravel + dirt + verge_noise + margin`. A typed `8.0`
  drifted the moment the verge was widened, and grass grew on the asphalt of **all 9 tracks**.
- terrain corridor spacing = a **target in metres** (`grade.corridor_spacing`), never a
  subdivision count. A count silently means something different when the terrain size or
  road width changes.

## 4. VEGETATION (v1.56)

Density is **per m², not a raw count** — a count is meaningless the moment the band or lap
length changes. 9,000 clumps on a 585 m lap was **0.27/m²: one clump every 3.7 m²**, which is
why the meadow read as a bald green carpet. Grass reads as grass at **2–5/m²**.

Now: **145,288 instances** — grass 2.0/m² to 60 m + 0.2/m² tufts to 120 m, flowers, bushes,
700 trees. Held up by three things:

- **Clustering.** Low-frequency noise gates the scatter into patches with bare earth between.
  Uniform scatter reads as **astroturf at any density** — evenness is what looks synthetic.
- **Chunked MultiMeshes** (48 m cells). One MultiMesh spanning the track has an AABB covering
  the track: always in frustum, every instance submitted every frame. That is the wall that
  stops you simply raising the count.
- **Visibility ranges.** grass 70 m · flowers 55 m · bushes 130 m · trees 420 m. Grass at
  200 m is sub-pixel; you are paying for nothing.

Scatter instances are **transforms, never Blender objects** — one object per plant took ~60 s
at 12,800 and is unusable at 145,000. Only prototypes are objects.

## 5. OPEN IDEAS — pick these up

- `MOUNTAINS_AND_LANDMARKS.md` — mountain archetypes per track, buildings & thematics.
- **Fences / trackside barriers** — not started. Sam asked for them.
- **Road macro variation** — the road has ONE 2 m asphalt tile + a 14 m crack layer and
  nothing else. At 4K that reads as wallpaper. `asphalt_fresh #454043` is already in the
  measured palette *as the patch-repair tone* and the shader **never uses it**. Sharpness at
  4K is fine (texture supplies 512 px/m, 4K demands ~350); the problem is repetition.
- **The real Grand Meadow layout.** The current road is a procedurally wobbled circle
  (585 m). The real track is in `scripts/track/track_data.gd`: **80 control points, ~3.4 km
  lap, width 28.0** (half_width 14.0, not 5.5), shoulder 18.0, a 15-point elevation profile
  and a bridge. When it lands, `keep_clear` auto-becomes 19.9 m — but the 4.55 m verge decay
  was tuned for an 11 m road and will read as thin trim on a 28 m one.
