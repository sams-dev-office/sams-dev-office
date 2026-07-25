# Clover — Road / Asphalt Art Direction Spec
**For:** Animal Kart, Blender road rebuild
**Brief from Sam:** "Translate the Forza Horizon 5 / 6 asphalt look. PC game, as sharp as possible."
**Date:** 2026-07-13
**Art direction:** REALISTIC ENVIRONMENTS + CARTOON CHARACTERS (locked 2026-07-13)

---

## 0. FIRST — THREE DIFFERENT "SMOOTH". DON'T CONFLATE THEM.

Sam said *"we talked about making the roads smooth but I believe it's an automatic thing from Blender."*
Partly right, but there are **three** separate smoothnesses and only one is automatic:

| Which smooth | Automatic from Blender? | What actually controls it |
|---|---|---|
| **1. Geometric** — no faceted kinks in the ribbon | **Mostly YES** | Bézier curve → mesh. Curve resolution + `shade_smooth()`. This is the one Sam is thinking of. |
| **2. Surface / material** — how the asphalt *looks* | **NO** | Normal + roughness maps. Nothing automatic. This is the whole spec below. |
| **3. Driving feel** — no bumps under the kart | **NO** | The *collision* mesh, which is separate from the visual mesh. A silky visual road can still drive like cobblestones if the collider is low-poly or picks up terrain displacement. |

> **Action:** road collider must be generated from the road centreline, NOT from the
> displaced terrain, or the kart will judder. Flag to Neo.

---

## 1. WHAT THE CURRENT ROAD ACTUALLY IS (the honest baseline)

From `scripts/track/track_surfaces.gd::_surface_material()` / `_asphalt_texture()`:

- `StandardMaterial3D`, `roughness = 1.0` (flat, fully matte)
- `albedo_texture` = a **512×512 `NoiseTexture2D`** — greyscale simplex mottle
- `vertex_color_use_as_albedo` → per-track palette tint
- UV: 1 unit per 8 m, `uv1_scale 0.25` → pattern repeats ~32 m
- **No normal map. No roughness map. No AO. No detail map. No anisotropic filtering anywhere in the project.**

That is not asphalt — it's grey paper with a soft stain on it. It's the correct *macro* idea
(large-scale variation that survives 180 km/h), but there is zero *micro* surface.

---

## 2. WHAT MAKES FORZA ASPHALT READ AS ASPHALT

Playground has never published a road-shader breakdown, so this is reverse-engineered from
observation + standard AAA racing practice (Polycount / Assetto track-shader threads). Four things:

1. **Aggregate micro-relief.** The stones. A strong **normal map** at high frequency. Without
   it, sun at a grazing angle produces no micro-shadowing and the road reads as flat card.
   **This is the single biggest miss in our current road.**
2. **Roughness variation, not flat roughness.** The racing line is *polished* by tyres →
   lower roughness, slight sheen. The shoulder is coarse → high roughness. That contrast is
   most of the "expensive" look, and it's what makes wet roads work later.
3. **Macro wear layered over micro tile.** Two darker tyre-polish bands along the racing line,
   a lighter centre crown, tar seams, patches, cracks. Low-frequency, decoupled from the tile.
4. **No visible repeat.** At speed, any distinctive feature in the base tile strobes. Base tile
   must be *boring*; detail comes from a second, higher-frequency detail layer + a macro mask.

---

## 3. THE SPEC — MATERIAL LAYER STACK

Three layers. This is the standard racing-track shader structure.

### Layer A — BASE TILE (low-frequency, deliberately boring)
| Map | Res | Notes |
|---|---|---|
| BaseColor | 2K | Near-neutral dark grey. **No distinctive blobs** — they strobe at speed. |
| Normal | 2K | Aggregate relief. The workhorse. |
| Roughness | 2K | ~0.55–0.75 varied. **Never flat 1.0.** |
| AO | 2K | Bakes contact shadow between stones. |

Tile scale: repeat every **~4 m** across the road width. Small enough that individual stones
have real size; the boringness is what stops the repeat being visible.

### Layer B — DETAIL / MICRO (second UV set, high tiling)
- Detail **normal** only, ~512², tiled ~8–10× the base rate.
- Purpose: keeps stones crisp *right in front of the kart* where Layer A's texels run out.
- Godot: `StandardMaterial3D` has `detail_normal` + `detail_uv_layer` natively — no shader needed.

### Layer C — MACRO WEAR (unique, stretched along the track, NOT tiled)
A single mask stretched down the whole road length (UV.x already runs along the curve — good).
Drives:
- **Racing-line polish**: two bands ≈ kart track width → roughness **down** ~0.35, albedo darkened.
- **Centre crown**: slightly lighter, less worn.
- **Tar seams / patches / cracks**: sparse, low-frequency.
- **Edge grime**: dirt creeping in from the shoulder.

> Layer C is what separates "a road" from "a road that has been *driven on*." Forza's roads all
> have a visible racing line. Ours have none.

---

## 4. SHARPNESS — THE PART SAM ACTUALLY ASKED ABOUT

"As sharp as possible" on a road is **not** a resolution problem. A road is viewed at an extreme
**grazing angle**, and that is precisely where standard mipmapping turns to mush. The fix:

### ⚠️ ANISOTROPIC FILTERING — currently OFF / unset in this project.
Nothing in `project.godot` or any script touches texture filtering. That means the road is
being filtered isotropically and blurring into grey soup toward the horizon. **This is the
highest-value single change in the entire spec, and it is nearly free.**

- Godot 4 `StandardMaterial3D`: `texture_filter = TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC`
- Project setting: `rendering/textures/default_filters/anisotropic_filtering_level` → **16×**
  (desktop default is 8×; we're a PC title, take 16×)
- Custom shaders: `filter_linear_mipmap_anisotropic` on the sampler.

Do this **before** buying any 8K texture. A 2K texture with 16× AF beats an 8K texture without it,
on a road, every single time.

### Texel density
Target **~512 px/m** on the road surface. A 2K base tile repeating every 4 m = 512 px/m. That is
the number to hold; going 4K on the same 4 m tile buys sharpness you cannot see at 180 km/h and
costs VRAM that the environment needs.

---

## 5. WET VARIANT (free once the stack above exists)
Frostfang / Shores need it, and it's the cheapest "wow" in the game:
- Roughness **down** hard (0.1–0.25) → sharp reflections
- BaseColor darkened ~40%
- Puddles: mask from the **height/AO** map cavities → water pools in the low spots automatically
- Godot Forward+ has SSR — turn it on for the wet tracks only

---

## 6. THE EXPORT CONSTRAINT (do not forget this)
**Procedural Blender materials DO NOT survive glTF export.** Proven with an export probe on
2026-07-13: 45 meshes exported, **0 textures, 0 images**.

So whatever we build in Blender **must be baked to image maps** (BaseColor / Normal / Roughness /
AO) before it means anything in Godot. Design accordingly — every layer above must be bakeable
or reproducible natively in a Godot `StandardMaterial3D`.

Good news: Layers A + B + AF are all **native Godot StandardMaterial3D features** — no custom
shader required. Only Layer C's masks need authoring.

---

## 7. WHERE THE TEXTURE COMES FROM — NEEDS SAM'S CALL
I cannot download asset files. Three routes:

| Route | Quality | Licence | Editable | Effort |
|---|---|---|---|---|
| **A. CC0 photoscan** (ambientCG / Poly Haven) — Sam downloads | **Forza-grade.** Real scanned aggregate. | CC0, commercial-safe | Low | Lowest |
| **B. Procedural in Blender, then bake** | Good, not photoreal | None | **Fully parametric — fits the no-hard-code rule** | Medium |
| **C. Hybrid: CC0 scan base + procedural wear (Layer C) + bake** | **Best** | CC0 | Layer C parametric | Medium |

**Clover recommends C.** It's how it's actually done in production: buy/scrape the boring base,
author the wear. Route A alone gives a real road with no racing line; Route B alone will look
"CG" next to Forza.

---

## 8. RECOMMENDED ORDER OF WORK
1. **Turn on 16× anisotropic filtering.** ~10 minutes. Biggest visible win. Do it today.
2. Fix `roughness = 1.0` → roughness map (or at minimum 0.65 constant + racing-line variation).
3. Drop in a CC0 asphalt base (BaseColor/Normal/Roughness/AO), 2K, ~4 m tile.
4. Add `detail_normal` (Layer B) — native Godot, cheap.
5. Author Layer C wear masks (racing line, seams, grime).
6. Wet variant for Frostfang / Shores.
7. Road **collider** from centreline, not terrain. (Neo.)

---

## 9. OPEN QUESTIONS FOR SAM
1. Texture route A / B / C above?
2. Road markings — centre line, kerbs? Or clean rally-style asphalt with no markings?
3. Do we want the racing line *visibly* worn (Forza does), or clean asphalt everywhere?

— Clover

## Sources
- [Road modeling in AAA (bigger) games — Polycount](https://polycount.com/discussion/149269/road-modeling-in-aaa-bigger-games)
- [A nice shader for track materials — OverTake.gg](https://www.overtake.gg/threads/a-nice-shader-for-track-materials.66776/)
- [Photo Quality Road Surface shader — Assetto Corsa Mods](https://assettocorsamods.net/threads/photo-quality-road-surface.834/)
- [Enable anisotropic filtering for 3D materials by default on desktop — godotengine/godot PR #37847](https://github.com/godotengine/godot/pull/37847)
- [Godot anisotropic filtering — Contraptioneer devlog](https://engineer-game.org/devlog/2025/05/09/godot-anisotropic-filtering.html)
- [Seamless PBR Asphalt Textures — Poliigon](https://www.poliigon.com/textures/asphalt)

---

# ADDENDUM — SAM'S REFERENCE IMAGES (FH5 + FH6)
Sam supplied 4 refs: an FH5 asphalt art shot (Nathan Mackenzie), FH6 highway gameplay,
an FH6 landscape vista, and a fresh-asphalt macro. They **correct two things** in the spec above.

## CORRECTION 1 — The dominant macro feature is CRACKING, not tyre-polish bands
I led with racing-line polish. The refs say otherwise. The FH5 asphalt shot is dominated by a
**crack network** — alligator/spider cracking spreading across the whole surface, with tar-sealed
seams. Tyre polish is there, but **cracks are what carry the "this road has a history" read.**

**Revised Layer C priority:**
1. **Crack network** (alligator cracking + long seams) — the primary macro feature.
2. Patch repairs — darker, fresher asphalt in irregular blobs.
3. Racing-line polish — roughness down along the line.
4. Edge grime — dirt creeping from the shoulder.

Cracks live in the **normal + roughness + AO** maps, not just albedo. That's why they read at a
grazing angle in Forza and would vanish if we faked them with albedo alone.

## CORRECTION 2 — Paint sits UNDER the wear, not on top of it
In the FH5 ref, the yellow centre line is **faded, broken, and the cracks propagate straight
through it.** The paint is not a clean decal laid over a dirty road — it is *part of* the
weathered surface.

**Implication for the marked-road build (Sam's choice):**
- Paint layer first, THEN crack/wear/grime on top of it.
- Yellow **centre** line, white **edge** lines (confirmed in both FH6 shots).
- Paint must be worn: broken coverage, faded value, never 100% opaque white/yellow.
- Getting this backwards is the #1 thing that makes a game road look cheap.

## COLOUR — not neutral grey
Both asphalt refs are **warm grey-brown**, not the neutral grey our `NoiseTexture2D` produces.
The centre of the lane is **bleached lighter** (sun + wear); edges are darker and dirtier.
The fresh-asphalt macro is much darker with a faint sheen — that's the *patch repair* tone.

## BONUS — the FH6 landscape ref solves Grand Meadow
The FH6 vista shows exactly what I said Grand Meadow was missing:
**near/mid = soft ROLLING GREEN HILLS, far horizon = SNOW-CAPPED ALPINE PEAKS.** Both, together.

This validates the two-ring mountain system already in `BLENDER_ENV_REALISM.py` — but it means
each ring needs its **own profile**:
- **Near ring** → rounded, wooded, green hills (low `roughness`, high `base`, low `height`)
- **Far ring** → sharp snow-capped alpine (current spire behaviour)

That is a config + builder change: add a `profile` field per ring ("hills" | "alpine").
Currently both rings share one shape archetype, which is why Grand Meadow got alpine spikes.

## WHAT SAM SHOULD DOWNLOAD (CC0, commercial-safe)
I cannot download files. Grab these — all CC0, free, no attribution required:

**ambientCG** (ambientcg.com) — search "Asphalt":
- `Asphalt026` / `Asphalt025` — cracked, aged, closest to the FH5 ref
- `Asphalt012` — cleaner base
- Take **2K**, and grab: **Color, NormalGL, Roughness, AmbientOcclusion, Displacement**
  (NormalGL, *not* NormalDX — Godot/Blender are OpenGL-convention)

**Poly Haven** (polyhaven.com/textures) — filter Terrain/Man-made:
- "asphalt" / "road" sets, 2K, same map list

Drop them in: `animal-kart/assets/textures/road/`

Then I build the crack/paint/wear layers procedurally on top and bake the stack.

---

# ADDENDUM 2 — "THE VERGE" (Sam ref: wet foggy mountain road, 2026-07-13)

Sam: *"good pic for example of the side lines blend with nature.. also a good one to keep in mind"*

This reference is more actionable than the Forza shots, because it exposes a **structural**
problem in our track mesh, not a texture problem.

## THE HEADLINE — A ROAD HAS NO EDGE. IT HAS A DECAY GRADIENT.

In the ref the asphalt does not *stop*. It **degrades**, over roughly 0.5–2.0 m:

```
[ asphalt ] -> [ crazed/crumbling lip ] -> [ gravel ] -> [ dirt + leaf litter ] -> [ moss ] -> [ grass ]
```

**Our current mesh cannot express this.** `track_surfaces.gd` builds road / edge / kerb as
**discrete strips with hard boundaries** — a clean cut from asphalt to ground. That is the
single biggest reason our track reads as a toy loop dropped onto a field instead of a road
that belongs in the landscape. No asphalt texture, however good, fixes a road that ends like
a sticker.

### What this requires
1. **A verge strip** outboard of the road, 0.5–2.0 m, carrying a **blend mask** across UV.v.
2. **Blend, don't cut.** Height/AO-driven blend (gravel wins in the low spots, asphalt on the
   high) — NOT a linear alpha fade, which reads as a smudge.
3. **Width must vary along the track.** A constant-width verge is as fake as a hard edge.
   Drive it with low-frequency noise along UV.x.
4. **Organic matter creeps INWARD.** Moss/algae greening the asphalt lip; leaves blown onto
   the surface. Nature invades the road — the road does not hold a clean border.

> **This changes the road build order.** Verge is not a decoration to add later; it's part of
> the road cross-section. Model it into the ribbon from the start. → Neo.

## SECONDARY READS FROM THIS REF

### Cracking is WORST inside the paint
The yellow edge line is a dense craze network right through the pigment. Confirms Addendum 1's
"paint sits UNDER the wear" — harder than the FH5 shot showed. **Paint should be one of the
MOST cracked regions of the surface, not the cleanest.**

### Wet changes COLOUR, not just roughness
The wet asphalt is **cool grey-blue** — it's mirroring the grey overcast sky, not showing its
own warm grey-brown. So:
- Dry asphalt: warm grey-brown (per FH5 ref)
- Wet asphalt: **cool, sky-coupled** — the base colour is not a fixed value, it takes the sky
- Roughness collapses (near-mirror in the ref), puddles pool at the shoulder low spots

Practical: the wet variant is **not** just "roughness down". It's roughness down **+ albedo
darkened + sky reflection doing the colour work**. Godot Forward+ SSR + a reflection probe.

### Fog is carrying half the shot
The road dissolves into fog with distance — that's most of the mood and most of the depth.
Our `build_fog_layered()` (noise-patchy + altitude falloff) is already the right tool.
**This image is a direct reference for SHORES (wet) and BRAMBLE (fog/woodland).**

### Road furniture
Guardrail, fence, roadside pole/light, reflector posts. The shared-kit prop list should include
a **guardrail** and **reflector posts** — currently it has neither. Cheap, procedural, and they
do a lot of work selling "real road".

## FILED AS
- Primary ref for: **road verge / edge blend** (ALL tracks)
- Secondary ref for: **Shores** (wet road), **Bramble** (fog, woodland, moss)
