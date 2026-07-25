# Animal Kart — Blender Pipeline Session Log
**Date:** 2026-07-13 (afternoon, Sam present)
**Outcome:** Phase 1 atmosphere pipeline PROVEN LIVE. Art direction changed. 5 blocking bugs found and fixed.

---

## 0. HEADLINE — READ THIS FIRST

**Last night's PHASE1_HANDOFF.md plan could not have worked.** Not one of its 6 steps
would have run. Five separate blockers, none of which throw an obvious error — they
fail silently or crash deep in the script. All five are now fixed and verified live.

**Art direction CHANGED today** (Sam's call, 2026-07-13):
> **REALISTIC ENVIRONMENTS + CARTOON CHARACTERS.**

This supersedes the blanket "not photorealistic" rule in `05_prompts_clover_visual.txt`
**for environments only**. Racers, karts, wheels and items stay chunky low-poly cartoon.
The 88-prompt Meshy queue for *characters/props* is still valid. Environment prompts
(mountains, terrain, sky, weather) are NOT.

---

## 1. THE FIVE BLOCKERS (all fixed)

### B1 — Sam-Dev cannot read `C:\Users\user\Desktop` (PERMISSIONS)
Blender runs as `Sam-Dev`. That account gets **Access Denied** at the `user` profile root.
Every path in PHASE1_HANDOFF pointed into `...\Desktop\SAMs_Development_Office\animal_kart_planning_2026-07-13\`,
so all 6 steps would have died on `PermissionError` before running a line of Python.

**Why it wasn't caught:** Sam-Dev is an Administrator, but Blender runs **unelevated**, so
the Administrators SID is deny-only in its token. Admin group != admin access.

**Fix:** the `animal-kart\` repo folder **is** readable/writable by Sam-Dev (old explicit ACL
grant + directory traversal). Blender scripts now live at:
```
animal-kart\tools\blender\
```
This is also where they belong — they're project tooling and get version-controlled with the game.

> **RULE: any file Blender must read or write goes under `animal-kart\`. Nowhere else.**

### B2 — `BLENDER_EEVEE_NEXT` is not a valid engine in Blender 5.1
The engine ID reverted to **`BLENDER_EEVEE`** in 5.x. Assigning the 4.x name raises immediately.
`set_eevee_next_quality()` is called by the Grand Meadow scaffold — **Step 4 would have crashed at line 243.**

**Fix:** detect the engine ID at runtime from the enum; works on both 4.x and 5.x.

### B3 — `scene.eevee.use_bloom` no longer exists in 5.x
Bloom is a compositor Glare node now. The original line was
`use_bloom = True if hasattr(...) else None` — which still crashes, because you cannot
assign to an RNA property that doesn't exist, even `None`.

**Fix:** removed. For glow (embers, neon, Starlight) use a compositor Glare node or emissive materials.

### B4 — `render_type = 'HALO'` renders NOTHING in EEVEE  ⚠️ SILENT
HALO is a legacy Blender-Internal mode. It is a **valid enum value**, so it does not raise —
EEVEE and Cycles simply draw nothing. **All 8 weather types produced zero pixels.**

**Fix:** `render_type = 'OBJECT'` + a real instance mesh per weather kind
(see `_PARTICLE_LOOK` / `_build_particle_instance()`).

### B5 — `emitter.hide_render = True` kills the whole particle system  ⚠️ SILENT
Hiding an **emitter** from render removes its entire particle system from the render
depsgraph. Not just the plane — every particle. Diagnosed empirically: **9,588 live
particles, zero rendered pixels.**

**Fix:**
```python
emitter.hide_render = False              # MUST stay False
emitter.show_instancer_for_render = False  # hides only the emitter's own mesh
```

> **B4 + B5 are the dangerous ones.** Neither errors. You just get an empty sky and no
> idea why. If weather ever disappears again, check these two first.

---

## 2. FILE DAMAGE — NEEDS SAM'S EYE

The **Edit tool truncated `BLENDER_ATMOSPHERE_KIT.py` twice** on this mount (silently dropped
the file tail on write). The folder was untracked in git, so there was no version to restore.

**Lost and RE-AUTHORED from the documented spec (NOT the originals):**
- `preset_volcanic_ember()`
- `preset_foggy_bramble_alt()`
- the tail of `preset_sunset_pinwheel()`

They run and are faithful to the spec in the file's own docstring + PHASE1_HANDOFF's weather
table — but **they are reconstructions.** Give them a look when you reach Ember and Bramble.

> **RULE: edit these Blender scripts with atomic writes (Python read-modify-write), not the
> Edit tool.** Verified: `python3 -c "import ast; ast.parse(...)"` after every change.

---

## 3. WHAT NOW EXISTS AND WORKS

### `animal-kart\tools\blender\BLENDER_ATMOSPHERE_KIT.py`  (fixed)
10 weather presets, all 8 particle types now actually render.
```python
atm.apply_preset("frostfang")   # or grand_meadow / canyon_coil / shores / starlight /
                                # speedrome / bramble / pinwheel / ember / bramble_alt
```

### `animal-kart\tools\blender\BLENDER_ENV_REALISM.py`  (NEW — built today)
The realistic-environment kit for the new art direction.

| Builder | Replaces | What it does |
|---|---|---|
| `build_sky_physical()` | `build_sky_gradient` | Real atmospheric scattering (Rayleigh/Mie). Correct horizon glow + sun colour for elevation. |
| `build_mountains_realistic()` | `build_procedural_mountains` | Displaced craggy ridgelines, two rings for depth. |
| `build_terrain_displaced()` | flat plane | Noise-displaced rolling ground. `flat_radius` param reserved for keeping the track level. |
| `build_fog_layered()` | `build_volumetric_fog` | Noise-patchy, altitude-falloff volume. |
| `mat_rock_snow()` | — | Altitude + slope blended rock/snow. **The realism workhorse.** |
| `preset_frostfang_realistic()` | — | Composes all of the above. |

**`desaturate` parameter on every environment builder is deliberate.** Detailed worlds
swallow toon characters. Environments sit darker + desaturated so the saturated, rim-lit
cast pops. **Keep detail in the surrounds, never on the racing line.**

### Blender 5.1 API gotchas (verified live — do NOT "fix" these back)
| Wrong (4.x / older) | Right (5.1) |
|---|---|
| `'BLENDER_EEVEE_NEXT'` | `'BLENDER_EEVEE'` |
| `sky_type='NISHITA'` | `'MULTIPLE_SCATTERING'` (Nishita is gone) |
| `sky.dust_density` | `sky.aerosol_density` |
| `scene.eevee.use_bloom` | removed — compositor Glare node |
| `render_type='HALO'` | `'OBJECT'` + `instance_object` |

### Iteration lessons baked into the code as comments
- **DISTORTED_NOISE displacement shatters cones into glass shards.** Use `CLOUDS`.
- **CATMULL_CLARK subsurf rounds a cone's apex off** → snow-capped boulders, not peaks. Use `SIMPLE` (preserves silhouette, adds density for the displacement to carve).
- **Displacement must be well under ~0.25× the base radius** or the mesh inverts through itself.
- **A flat plane emitter makes a visible horizontal BAND of flakes** at spawn altitude. Emit from a `VOLUME` cube instead.
- **Uniform fog reads as a grey wall.** Needs noise + altitude falloff.
- **Mountains belong on the horizon** (~1700m). At 560m with 330m peaks they loom over the track like walls; haze should do the depth work.

---

## 4. VERIFICATION RENDERS
In `animal-kart\tools\blender\`:
- `_env_frostfang_V4.png` — **current best.** Craggy peaks, dawn scattering, continuous snowfall, rolling snowfield.
- `_env_frostfang_REALISTIC.png` — the shattered-glass mountain failure (kept as a warning).
- `_verify_frostfang_FINAL.png` — proof the snow particle fix works.

---

## 5. STILL OPEN

1. **`BLENDER_TRACK_REBUILD_PLAN.md` DOES NOT EXIST.** PHASE1_HANDOFF references it as "the master
   plan from all 7 agents" and says Sam's **10 scope questions** live at the bottom of it. It was
   never written or it was lost. Those questions gate Phase 4+. **Needs reconstruction.**
2. **Shared kit build** (13 procedural props) — script ready at `tools\blender\BLENDER_SHARED_KIT_BUILD.py`, not yet run. Saves ~65 Meshy credits.
3. **Grand Meadow scaffold** — script ready, not yet run. Will now survive B2 (the EEVEE fix).
4. **Environment art re-brief.** The Meshy queue's environment prompts still carry the
   "not photorealistic / chunky low-poly" anchor. Under the new direction those are **wrong for
   environments**. Character/kart/item prompts are unaffected. Clover needs to re-cut the env prompts.
5. **Mountain massing** still reads a bit uniform — evenly spaced, similar silhouettes. A real
   range varies. Worth a pass.
6. **Meshy Pro account** — unconfirmed. Still blocks the first hero organic.

---

## 6. COST
- Meshy credits: **0**
- Higgsfield credits: **0**
- Blender MCP write calls: ~14 (all Sam-approved)

— logged by Claudinho

---

# ADDENDUM — Config-Driven Refactor + The Tonemapper Trap

## NO HARD-CODED VALUES (Sam's directive)
All environment values now live in **`animal-kart\tools\blender\track_env_config.json`**.

**To change how a track looks, EDIT THE JSON. Never the Python.**
The module knows only *how* to build; the JSON says *what* to build.

```python
env.build_track_env("frostfang")   # the entire API. All 9 tracks configured.
env.list_tracks()
env.get_config("frostfang")        # resolved = _defaults deep-merged with track overrides
```

Structure: `_defaults` applies to every track; `tracks.<id>` overrides only what it names.
Blocks: `render`, `sky`, `sun`, `terrain`, `mountains`, `fog`, `weather`.

Proven live: retuned Grand Meadow's entire look (snow line, palette, relief, exposure) by
editing **only JSON**, zero code touched.

## ⚠️ THE TONEMAPPER TRAP — the highest-value find of the session

**Blender's default view transform is AgX. Your game uses `TONE_MAPPER_FILMIC`.**
(Godot 4.4, Forward+ — `scripts/track/test_track.gd:153`.)

If those disagree, **every Blender preview lies about the shipped look.** AgX desaturates
and rolls highlights toward white — Grand Meadow's green hills rendered as pale mint, and
no amount of colour tweaking fixed it, because the transform was eating the colour.

Worse: **AgX's highlight rolloff was HIDING a grossly over-lit scene.** Switching to a
non-rolloff transform blew the render to pure white and exposed the real bug — sun energy
and sky strength were far too high. AgX had been acting as an anaesthetic.

**Now enforced from config:** `render.view_transform = "Filmic"`, with
`render.godot_tonemap_equivalent = "TONE_MAPPER_FILMIC"` recorded alongside it.

> **RULE: the Blender view transform must match Godot's `tonemap_mode`. If the game
> switches tonemapper, switch the JSON in the same commit — or look-dev starts lying again.**

## Mountain massing (fixed)
- Evenly-spaced identical cones read as a **fence**, not a range.
- Purely random cluster centres **pile up** and leave half the horizon empty (all 42 peaks
  landed in one massif).
- **Fix: STRATIFIED cluster centres** — evenly spaced around the ring, then jittered.
  Continuous coverage, varied massing. Plus `spire_ratio` so some peaks are narrow spires
  among broad massifs.

## Current state of the two rendered tracks
- **Frostfang — good.** `_env_frostfang_FILMIC.png`. Dusk sky, snow-capped crags, falling snow.
- **Grand Meadow — needs its own art pass.** `_env_grand_meadow_FILMIC.png`. Exposure and
  palette are fixed, but it still uses the ALPINE mountain archetype — spiky cones. A meadow
  wants **rounded, wooded hills**. The terrain also reads flat (displacement frequency too low
  across a 5000m grid). Both are config problems, but it likely also wants a second mountain
  *profile* ("hills" vs "alpine") in the builder.

## Still open (unchanged from above, plus)
7. **Grand Meadow art pass** — needs a rounded-hill mountain profile, not alpine spires.
8. **Materials still don't survive glTF** — the rock/snow blend is procedural. Must be
   BAKED to textures before export or Godot gets blank white meshes. Not yet done.
9. **Godot side untouched** — sky/fog/weather must be rebuilt with `WorldEnvironment` +
   `GPUParticles3D`. The JSON is designed to be readable by Godot so both ends agree.

---

# ADDENDUM 3 — THE ROAD (2026-07-13, late session)

## Shipped to the GAME
**v1.51 (g51)** — `scripts/track/track_surfaces.gd`
- **Anisotropic filtering ENABLED** on the road material. The project had NO texture filter
  set anywhere, so roads were filtered isotropically and blurred to grey soup at grazing
  angles. This was the direct answer to Sam's "as sharp as possible". A 2K texture with 16x
  AF beats an 8K texture without it, on a road, every time.
- Road roughness 1.0 (fully matte) -> 0.82.
- ⚠️ **NOT compile-tested** (no Godot in session). Sam must open the project and confirm.
- ⚠️ Sam must still set: Project Settings > Rendering > Textures > Anisotropic Filtering = 16x
  (I would not guess the enum integer into project.godot).

## New Blender tooling (`animal-kart/tools/blender/`)
| File | Purpose |
|---|---|
| `BLENDER_ROAD.py` | Road ribbon + verge + graded centreline + collider. Config-driven. |
| `gen_asphalt.py` | Fully procedural seamless PBR asphalt (fallback; no generation needed). |
| `process_asphalt.py` | Turns Sam's generated asphalt IMAGE into a usable PBR MATERIAL SET. |

## The asphalt pipeline (what actually worked)
Sam generated a top-down asphalt albedo in Meshy (Nano Banana) + his FH5 refs as image
references. **The prompt worked; the image was good.** But a picture is not a texture:

1. **NOT SEAMLESS** — measured 1.5x the adjacent-pixel baseline. Fixed with a periodic-window
   half-offset blend (seamless BY CONSTRUCTION, not seam-patched). Now 1.2x.
2. **WRONG VALUE** — raw #857C6F / lum 125 (dusty concrete). Sam's own FH5 ref measures
   #4D4642 / lum 72. Graded to the reference, preserving local contrast.
3. **CRACKS IN THE BASE TILE** — gorgeous, and POISON in a tiling base: at a 2 m tile they
   strobe past every 2 m. Split into their own map, applied at 14 m. **RULE: the base tile
   must be BORING.**
4. **NO MAPS** — normal/roughness/AO derived from the albedo (height-from-luminance; an
   approximation, but the standard one when colour is all you have).

**FRESH variant cost ZERO extra generation.** The crack-splitting step already heals a clean
uncracked base out from under the network — that healed base IS fresh asphalt. Recoloured to
the measured #454043. Speedrome + Starlight use it (a new circuit should look newly laid).

## Bugs found and fixed in the road build
- **Paint from vertex colour could NEVER have worked.** The cross-section has ~13 verts across
  a 10 m road = ~0.8 m vertex spacing. A 13 cm paint line cannot be represented at 0.8 m
  spacing — it simply vanishes. Paint is now derived from the UV lateral coordinate in the
  shader: resolution-independent, crisp at any speed.
- **All paint stripes shared one colour node** — the white edge lines rendered YELLOW.
- **The road floated over the terrain.** Roads are GRADED, not flat and not draped: sample the
  terrain height along the centreline, SMOOTH it into a gentle grade, sit the road on that,
  then CUT AND FILL the terrain to meet it. `grade_road_to_terrain()` + `conform_terrain()`.
- **Collider is built from the CENTRELINE**, flat and low-poly (161 polys vs 3,864 visual).
  Never collide against the displaced visual mesh or the kart judders over every noise bump.

## KNOWN WEAK — next pass
- **Terrain resolution is too coarse for the cut/fill.** Terrain verts sit ~19.5 m apart
  (5000 m grid, subdiv 7) but the road corridor is only ~10 m wide — only ~81 verts conform.
  The embankment is therefore very crude. Terrain needs local refinement near the road.
- The verge still fades to flat colour — needs a gravel/dirt texture, not a solid.
- No racing-line wear yet (Layer C). No wet variant yet.
- Grand Meadow still uses the ALPINE mountain profile; needs a "hills" profile.

---

# ADDENDUM 4 — SURFACES, TREES, VEGETATION

## The texture pipeline that worked
Sam generates 1024x1024 albedos in **Meshy's `Image` workspace** (Nano Banana Pro), 4 variants
at a time, with reference crops as Image References. Then:

| Script | Does |
|---|---|
| `process_surface.py` | 13 tiling ground surfaces -> seamless PBR sets (basecolor/normalGL/roughness/AO/height) |
| `process_vegetation.py` | white-background foliage atlases -> RGBA alpha cards |
| `BLENDER_VEGETATION.py` | trees (trunk + cards) + road-relative scatter |

**ALWAYS 1:1 (1024x1024).** 16:9 wastes ~43% of the pixels — a square texture gets cropped out
of it anyway. `Stylization: None`. `Number of images: 4` — the picker scores variants and
takes the winner, so a bad roll costs nothing.

## 13 surfaces, all colour-graded to targets MEASURED from Sam's reference photos
asphalt_aged, asphalt_fresh, gravel, grass, dirt, snow, sand, rock, cliff_rock, concrete,
forest_floor, ice, volcanic.

## Bugs found and fixed (this batch)
- **The variant matcher globbed MY OWN OUTPUT MAPS as source candidates.** It picked
  `gravel_normalgl.png` — a normal map — and fed it back in as the gravel photo. It did NOT
  crash; it would have silently produced garbage textures. Output suffixes now excluded.
- **A truncated download (`snow.png`, 0 bytes) killed the whole run.** Corrupt files are now
  skipped with a warning, and the variant picker falls back to `snow 2.png`.
- **The terrain was pinned to the road's CENTRELINE height** — but the cross-section cambers
  up and then DROPS across the verge. The flat conformed grass sat ON TOP of the verge and
  buried the gravel and dirt completely. They were rendering the whole time; they were
  underground. (Tell: torn floating fragments along the road edge — z-fighting.)
- **WHITE HALO on every foliage card.** My first alpha key used a fixed ramp, which
  over-estimated alpha and clamped every soft edge pixel to opaque — so the un-premultiply
  never fired. Measured fringe RGB 0.77 (bright white rim). Fixed by deriving the key from
  the image's actual leaf darkness: fringe dropped to 0.16-0.31. **This is THE thing that
  makes billboard foliage look fake.** Never ship a card without checking the fringe.
- **Vegetation scattered radially around the WORLD ORIGIN.** 120 trees over a 620 m radius =
  one tree per 10,000 m2. The forest existed and was invisible. Now placed ROAD-RELATIVE:
  pick a centreline point, push out sideways, density biased toward the verge.
- **Trees read as PALMS** — bare trunk, tuft on top. Needed crown_start 0.30 -> 0.12,
  rings 6 -> 10, cards 5 -> 9, scale 1.5 -> 2.4 so the cards overlap and hide the trunk.

## Rules learned
- **NEVER generate 3D trees.** AI 3D gen makes foliage a solid blob — broccoli. Every real
  game tree is a trunk mesh + alpha cards. The TRANSPARENCY is the tree.
- **The base tile must be BORING.** Cracks in a 2 m asphalt tile strobe past every 2 m.
  Split them to a 14 m macro layer.
- **A ground texture cannot fix a flat carpet.** Grass needs GEOMETRY (scattered cards).
- Meshy `Image` workspace is far cheaper than Higgsfield and gives better textures.

## STILL WEAK (honest)
1. **Sky is empty — no clouds.** Biggest remaining ambient gap. Procedural, my job.
2. **Mountains too bright/white for a green meadow.** Still one archetype for both rings;
   Grand Meadow needs rounded green HILLS near + snow peaks far (the FH6 vista shows exactly this).
3. **No water** — Shores has none. `water_normal.png` is generated but unused.
4. No wind/sway (Godot). No ambient audio at all.
5. Terrain resolution too coarse for a convincing cut/fill embankment (~19.5 m vert spacing).
6. Nothing is in the GAME yet except v1.51 (anisotropic filtering). No bake, no GLB, no import.
