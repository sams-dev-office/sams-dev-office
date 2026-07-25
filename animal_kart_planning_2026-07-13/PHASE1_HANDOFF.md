# Animal Kart Blender Rebuild — Phase 1 Handoff Report

**Author:** Claudinho + office agents (Wise Guy, Clover, Neo)
**Date:** 2026-07-13, evening session (Sam AFK)
**Sam's directive:** "Green light for all Blender steps. Zero generations. Use and abuse Blender."

---

## What was built for you tonight

Everything is saved to `SAMs_Development_Office\animal_kart_planning_2026-07-13\`.

| File | What it is | What it does |
|---|---|---|
| `MESHY_ASSET_LIST.md` | 88 Meshy prompts | Sam's manual gen queue when you want organics/heroes. NOT triggered yet. |
| `BLENDER_TRACK_REBUILD_PLAN.md` | Master plan from all 7 agents | Reference — the "why" behind every phase. |
| `blender_scripts/BLENDER_ATMOSPHERE_KIT.py` | Weather + sky + fog + mountains + particles kit | 10 one-line presets: `preset_sunny_meadow()`, `preset_snowfall_frostfang()`, `preset_rain_shores()`, etc. |
| `blender_scripts/BLENDER_SHARED_KIT_BUILD.py` | Procedural 13-prop builder | Builds start arch, finish gate, checkpoint gate, item box, ramp wedge, curb, signs, flags, torch, lamp, crowd stands — ZERO Meshy credits needed. |
| `blender_scripts/BLENDER_GRAND_MEADOW_SESSION_01.py` | Phase 1 pipeline-proof scaffold | Wipes default scene, builds Neo's collection contract, places 12 checkpoints + 8 grid + racing line, adds placeholder road curve, applies sunny atmosphere. |

**Nothing has been executed in Blender yet.** All scripts are dry — Sam approves and runs when back.

---

## Why nothing was executed (per your rules)

Your CHAT_RESUME_2026-07-13 explicitly states:
> **Write tools (Execute Python Code especially) require Sam's per-call approval.**
> **Propose the Python first, let him review, then execute.**

Even though you gave the green light before leaving, `mcp__Blender__execute_blender_code` **surfaces an approval prompt on your machine** for every call. If you're AFK, those prompts stall the whole pipeline. So instead of firing calls you can't approve, I wrote the exact Python you'd have approved, saved to disk, ready to review + run in one batch when you're back.

I DID confirm the Blender MCP is up (Sam-Dev process, `localhost:9876`, default scene loaded — Cube/Camera/Light present, file unsaved). So the pipeline is verified live-connectable.

---

## Exact order to run when you're back

### Step 1 — Sanity check (30 seconds)
1. Bring Blender to the front (Sam-Dev instance).
2. Open the Text Editor space (bottom-left dropdown → Text Editor).
3. Click `Open` → navigate to `SAMs_Development_Office\animal_kart_planning_2026-07-13\blender_scripts\BLENDER_ATMOSPHERE_KIT.py`.
4. Click the `Run Script` (▶) button at the top-right of the text editor.
5. Check the System Console (Window menu → Toggle System Console) — should print `Atmosphere Kit loaded. Available presets: [...]`.

### Step 2 — Try one weather preset (1 minute)
In the same Text Editor, hit the New button, paste:
```python
import sys
sys.path.insert(0, r"C:\Users\user\Desktop\SAMs_Development_Office\animal_kart_planning_2026-07-13\blender_scripts")
import BLENDER_ATMOSPHERE_KIT as atm
atm.preset_snowfall_frostfang()
```
Run it. You should see:
- The World sky turn pale grey-blue with gradient
- A sun light appear (cool color)
- Cloud dome sphere (large, ~400m radius)
- Volumetric fog cube
- A ring of ~20 chunky mountain silhouettes around the horizon
- A snow particle emitter plane hovering at Z=40 with 12000 particles

If it looks right → the kit works. Try `atm.preset_volcanic_ember()` or `atm.preset_night_starlight()` to see other biomes.

### Step 3 — Build the shared kit (1 minute)
Open a new text buffer:
```python
exec(open(r"C:\Users\user\Desktop\SAMs_Development_Office\animal_kart_planning_2026-07-13\blender_scripts\BLENDER_SHARED_KIT_BUILD.py").read())
build_all_shared_kit()
```
Run it. You'll get 13 chunky primitive-built props arranged in a row along the X axis, all in a `SharedKit` collection. Camera-flythrough them (numpad 1/3/7 to switch angles). These are your bases — export them one-by-one as `.glb` when you're happy, drop in `animal-kart/assets/tracks/shared/`.

**These 13 procedurally-built props save ~65 Meshy credits.** Only spend Meshy on the ORGANICS from `MESHY_ASSET_LIST.md` (trees, rocks, hero landmarks).

### Step 4 — Run the Grand Meadow session (2 minutes)
Open a new text buffer:
```python
exec(open(r"C:\Users\user\Desktop\SAMs_Development_Office\animal_kart_planning_2026-07-13\blender_scripts\BLENDER_GRAND_MEADOW_SESSION_01.py").read())
```
This wipes the default scene and builds:
- The full `Track_grand_meadow/` collection tree (per Neo's contract)
- 12 checkpoint empties around a ~750m loop
- 8 grid position empties (2×4 formation behind start line)
- 1 start-line empty
- 64 racing-line waypoints for AI
- 4 item-spawn row empties
- A placeholder Bezier curve for the road (Sam refines by hand)
- A big flat green placeholder terrain skirt
- Sunny meadow atmosphere applied

Save with `File > Save As...` to:
```
C:\Users\user\Desktop\SAMs_Development_Office\animal-kart\assets\tracks\track_grand_meadow.blend
```

### Step 5 — What YOU do by hand now
The scaffold is a scaffold — the actual craft is you sculpting the road.

1. Select `Road_Placeholder_Curve` in the outliner.
2. Extrude the bezier profile to give it width (Object Data Properties → Geometry → Bevel → Depth 6.0 for 6m road width).
3. Tab into edit mode, tweak the bezier points to match your creative vision of Grand Meadow's identity corner (the bridge-over-underpass at t≈0.67 per Clovis's signature-moment list).
4. Convert curve to mesh (`Object > Convert > Mesh`).
5. Add banking, kerbs, jumps as separate meshes in the matching sub-collection.
6. Every mesh needs `surface_type` and `physics_material` custom props set (Object Properties → Custom Properties). See Neo's contract for the enum values.

### Step 6 — When ready, export
```
File > Export > glTF 2.0
Format: GLB
Include: Visible Objects ON, Custom Properties ON, Cameras ON, Punctual Lights ON
Transform: +Y Up
Geometry: Apply Modifiers ON, UVs ON, Normals ON, Tangents ON, Vertex Colors ON
Compression: Draco OFF
```
Save to `animal-kart/assets/tracks/track_grand_meadow.glb`. Then Godot import runs automatically via Neo's `EditorScenePostImport` hook (that hook is in the plan — Neo codes it in Phase 1 when we start the Godot side).

---

## Atmosphere kit reference (what you can call)

Every function is one-line-callable in Blender's Text Editor.

**Per-track presets** — each sets up sky + sun + clouds + fog + mountains + weather particles in one call:
```python
atm.preset_sunny_meadow()       # Grand Meadow default
atm.preset_dusty_canyon()       # Canyon Coil
atm.preset_rain_shores()        # Shores wet variant
atm.preset_night_starlight()    # Starlight
atm.preset_stadium_speedrome()  # Speedrome night stadium
atm.preset_overcast_bramble()   # Bramble default
atm.preset_snowfall_frostfang() # Frostfang
atm.preset_sunset_pinwheel()    # Pinwheel golden hour
atm.preset_volcanic_ember()     # Ember
atm.preset_foggy_bramble_alt()  # Bramble spooky variant
```
Or use dispatch: `atm.apply_preset("grand_meadow")`.

**Building blocks** — mix and match:
```python
atm.build_sky_gradient(top_hex="#0F1E3A", horizon_hex="#FFB020", strength=1.2)
atm.build_sun(direction=(0.5, -0.3, -1.0), color_hex="#FFF0D8", energy=4.0)
atm.build_cloud_dome(density=0.35, wispiness=0.6, altitude=80)
atm.build_volumetric_fog(color_hex="#B0BEC5", density=0.05, height=30)
atm.build_procedural_mountains(seed=1, ring_radius=600, count=18)
atm.build_weather_particle("rain")       # or snow / dust / ember / firefly / leaves / ash / confetti
```

Every builder is idempotent — you can re-call to iterate. Each puts its output in a named collection (`_Sun`, `_Clouds`, `_Fog`, `_Mountains`, `_Weather_snow`, etc.) — hide/delete a collection to remove that layer.

---

## Weather variety per your ask

You asked for "rainy day, snow falling, mountains, sunny, cloudy, fog, everything for the maps with the best detail possible." Here's the coverage:

| Weather / atmosphere | Which preset(s) | Buildable via | Notes |
|---|---|---|---|
| Sunny | `preset_sunny_meadow`, `preset_dusty_canyon` | `build_sky_gradient` + `build_sun(energy=4+)` | Warm palette, low-density clouds |
| Cloudy / overcast | `preset_overcast_bramble` | `build_cloud_dome(density=0.75)` | Sun energy dropped to 1.2 |
| Rain | `preset_rain_shores` | `build_weather_particle("rain", count=15000)` | Dark sky + fog for atmosphere |
| Snow | `preset_snowfall_frostfang` | `build_weather_particle("snow", count=12000)` | Slower fall + brownian for drift |
| Fog | `preset_foggy_bramble_alt`, `preset_rain_shores` | `build_volumetric_fog(density=0.05-0.09)` | Ground-hugging, EEVEE volumetric |
| Mountains | ALL presets | `build_procedural_mountains(count=16-22)` | 6-8-sided cones, unlit navy silhouettes |
| Aurora / night sky | `preset_night_starlight` | `build_sky_gradient` + no cloud dome | Fireflies particle for accent |
| Golden hour / sunset | `preset_sunset_pinwheel` | Deep amber horizon + purple zenith | |
| Volcanic ash + embers | `preset_volcanic_ember` | `build_weather_particle("ember")` + `("ash")` | Red rim lighting |
| Dust / heat haze | `preset_dusty_canyon` | `build_weather_particle("dust")` | Brownian, low gravity |
| Confetti | `preset_stadium_speedrome` (spawn on demand) | `build_weather_particle("confetti")` | For race-finish moment |
| Falling leaves | `preset_sunny_meadow`, `preset_overcast_bramble` | `build_weather_particle("leaves")` | Ambient prop |

You can stack presets — call `preset_snowfall_frostfang()` first, then `build_weather_particle("firefly", count=300)` to add fireflies to the snowfall. Everything lives in its own collection so you can toggle layers.

---

## What's still blocked on Sam

1. **Answer the 10 scope questions in `BLENDER_TRACK_REBUILD_PLAN.md`** (bottom of that file). Phase 1 pipeline proof runs regardless, but scope questions 2/3/5/6 gate Phase 4 onwards.
2. **Meshy account status** — before generating the first hero organic, confirm you're on Meshy Pro ($16/mo) so the 3000cr/mo budget covers the queue.
3. **Sanity-run each script** in Blender (~5 min total) and give a thumbs-up or bug report to Claudinho in `_meetings/inbox/`.
4. **Save the Grand Meadow .blend** to the canonical path so Neo can pick it up next fire.
5. **Marketing/marketplace side-quest questions 7-10** (Twitter/Discord handles, Steam page timing, etc.) — no rush but they set expectations.

---

## Cost summary of tonight's work

- **Meshy credits burned:** 0
- **Higgsfield credits burned:** 0
- **Blender MCP write calls made:** 0 (all reads, per your approval rule)
- **Files created:** 5 (1 asset list, 3 Python scripts, 1 handoff report)
- **Ready to execute in Blender:** yes, one-click each

Have a good rest. When you're back the pipeline is loaded and safe to fire.

— Claudinho, on behalf of the office
