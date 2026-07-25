# MESHY PROMPT SHEET — Verge Props (Grand Meadow)

**For Sam, 2026-07-14.** Generate these on Meshy while I build the scatter + shader.
17 meshes. Everything else in Step 2 (weeds, flowers, leaf litter, gravel spill) needs **no
Meshy at all** — see the bottom section.

---

## WHY THESE 17 AND NOT A RANDOM PILE OF ROCKS

The verge is **the road decaying into the ground**. That decay is a *gradient*, so the props
have to be a gradient too — dense and small at the asphalt lip, sparse and large out at the
grass seam. A uniform scatter of one rock is just a second painted band.

Let **u = 0** at the asphalt edge and **u = 1** at the grass seam. Each prop below owns a slice
of `u`. That slice is why it exists — I've written the band next to each one so you can see the
shape of it.

```
 ASPHALT │ lip │····· gravel ·····│···· dirt ····│ GRASS
   u=0   │     │                  │              │  u=1
         │  ▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒░░░    │              │        stone clusters
         │            ▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒░░          │        small rocks
         │                    ░▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│        boulders
         │                          ░░▒▒▓▓▓▓▓▓▓▓▓│▓▓▓     stumps / logs / wood
```

---

## THE SIX HARD RULES (a prop that breaks one of these is unusable)

1. **ORIGIN AT THE BASE, horizontally centred.** Not the volumetric centre. A rock whose origin
   sits at its middle drops half underground the moment it's placed on terrain height — and
   nothing errors, it just looks like litter half-eaten by the ground. This is the same
   "measured off the wrong thing" bug that put 423 guardrail verts in mid-air.
2. **NO GROUND PLANE, NO BASE DISC.** Meshy loves to add a little disc of dirt under the
   object. It will z-fight with the verge and draw a hard circular edge — the exact opposite of
   the "no hard boundaries" rule the whole road is built on. Reject any export that has one.
3. **NO BAKED CONTACT SHADOW OR AO DARKENING IN THE ALBEDO.** The sun in Grand Meadow is at
   38°. A shadow painted into the texture points the wrong way and the prop reads as a sticker.
4. **FLAT-ISH BOTTOM.** Every one of these is half-buried in real life. A perfectly round rock
   sits *on* the ground like a marble; a rock with a flattened base sits *in* it.
5. **REALISTIC, NOT STYLISED.** Art direction is locked: realistic ENVIRONMENTS, cartoon
   CHARACTERS. These are environment. Photoreal, weathered, PBR.
6. **1.5k–4k tris each, one 2K PBR set.** These get instanced thousands of times. A 50k-tri
   hero rock is a frame-rate fire.

**Scale:** don't sweat it. Note the intended size, but I normalise every prop to a target size
from `track_env_config.json` on intake — I will not trust the GLB's units. (Typing a metre value
and trusting it is how we got here.)

**Drop them in:** `animal-kart/assets/models/props/verge/<name>_raw.glb`
Same `_raw.glb` convention as the karts and racers.

---

## 1. STONE CLUSTERS — ×3 · `verge_stones_01/02/03_raw.glb`
**Band: u 0.15 – 0.55 (the gravel zone).** Densest prop, right off the asphalt lip. These give
the shader's gravel spill an actual silhouette so it isn't a flat photo of gravel.
**Size:** 0.3 – 0.8 m across, individual stones 2 – 8 cm. **Fused as ONE mesh**, not 12 objects.

> A tight natural cluster of small angular roadside stones, 6 to 12 grey and brown chipped
> gravel stones of varying size fused together in a low irregular clump, sitting flat on the
> ground, dry weathered granite and limestone chips, dusty, subtle lichen, photorealistic
> game-ready PBR asset, low poly, flat bottom, no base plate, no ground plane, neutral even
> studio lighting, no baked shadows

---

## 2. SMALL VERGE ROCKS — ×4 · `verge_rock_01/02/03/04_raw.glb`
**Band: u 0.35 – 0.8 (gravel → dirt).** Scattered singly and in loose pairs.
**Size:** 0.2 – 0.5 m. Make the four genuinely different silhouettes — one flat and slabby, one
rounded, one angular/shattered, one long and wedge-shaped. Four rocks that look the same are
one rock.

> A single weathered roadside rock, irregular angular granite boulder about 40 cm across,
> partially buried with a flattened base, grey-brown stone with faint moss in the crevices and
> pale lichen patches on the upper faces, dry and dusty, photorealistic game-ready PBR asset,
> low poly, no base plate, no ground plane, neutral even studio lighting, no baked shadows

---

## 3. BOULDERS — ×3 · `verge_boulder_01/02/03_raw.glb`
**Band: u 0.7 – 1.0 and just beyond.** Sparse. These are the ones you actually register at
speed — they're the silhouette against the grass.
**Size:** 0.9 – 1.8 m.

> A large weathered field boulder, roughly 1.4 metres across, rounded and glacially smoothed
> with cracked angular faces on one side, grey granite, thick green moss on the north face and
> upper surfaces, pale lichen rings, sunk into the ground with a flat buried base,
> photorealistic game-ready PBR asset, low poly, no base plate, no ground plane, neutral even
> studio lighting, no baked shadows

---

## 4. TREE STUMPS — ×3 · `verge_stump_01/02/03_raw.glb`
**Band: u 0.85 – 1.0 (the dirt/grass seam, under the trees).**
**Size:** 0.35 – 0.8 m diameter, 0.3 – 0.7 m tall. Vary the top: one clean axe/saw cut, one
weathered and rotted hollow, one splintered storm-broken.
**Root flare at the base is the whole trick** — a stump without flaring roots is a cylinder,
and a cylinder reads as a bollard.

> An old broadleaf tree stump, 60 cm diameter and 50 cm tall, cut flat across the top showing
> weathered grey growth rings and radial cracks, deeply furrowed grey-brown bark on the sides,
> thick gnarled roots flaring out and spreading into the soil at the base, patches of green
> moss on the north side and small bracket fungus, photorealistic game-ready PBR asset, low
> poly, no base plate, no ground plane, neutral even studio lighting, no baked shadows

---

## 5. STACKED / CUT WOOD — ×2 · `verge_woodpile_01/02_raw.glb`
**Band: outer verge, u ≈ 1.0+.** Rare — a landmark, not a texture. Reads as "someone works this
land," which is the whole point of a meadow track.
**Size:** 1.5 – 2.5 m long, 0.6 – 1.2 m tall.

> A stack of cut firewood logs beside a country lane, split birch and oak rounds 20 to 30 cm
> across stacked in a neat low pile about 2 metres long and 1 metre high, cut ends showing pale
> growth rings, bark on the outer faces, weathered and greying, a few logs fallen loose at the
> base, photorealistic game-ready PBR asset, low poly, no base plate, no ground plane, neutral
> even studio lighting, no baked shadows

---

## 6. FALLEN LOGS — ×2 · `verge_log_01/02_raw.glb`
**Band: outer verge.** Long horizontal silhouette — it's the only prop that reads as a *line*,
which is exactly why it breaks up a verge full of blobs.
**Size:** 2 – 4 m long, 0.3 – 0.5 m diameter.

> A fallen mossy tree log lying on the forest floor, 3 metres long and 40 cm thick, decaying
> broadleaf trunk with peeling bark, thick green moss and lichen along its upper length, one
> end broken and splintered, hollow rotted section, photorealistic game-ready PBR asset, low
> poly, flat resting underside, no base plate, no ground plane, neutral even studio lighting,
> no baked shadows

---

## WHAT YOU DO **NOT** NEED MESHY FOR

Don't spend credits on these. I'm building all four from what's already on disk:

| item | where it comes from | why not Meshy |
|---|---|---|
| **Weeds & tussocks** at the seam | `grass_clump` + `wildflowers` cards, already in `assets/textures/veg/` | already there |
| **Wildflowers** | `library/Plants/MargueriteFlower01` — **ships an `_Opacity.png`** | it's already a cut-out card |
| **Leaf litter** | `library/Leaves/AutumnLeaf01–31`, `GreenLeaf01–12`, `OakLeaf01` — **all ship `_Opacity.png`** | already cut-out cards; they just need a BaseColor+Opacity→RGBA merge |
| **Gravel spill on the asphalt lip** | shader blend of `Gravel03` / `GravelBig01` along the existing lateral coord | thousands of pebble meshes for something you see for 40 ms is a frame-rate fire — this is what real racing games do |

**And never ask Meshy for foliage.** AI 3D generation makes leaves as a solid blob — broccoli.
Every plant in this game is an alpha card and stays one. Rocks, stumps and logs are the exact
opposite case: they *are* solid blobs, so AI 3D gen is genuinely good at them. That's why this
list is rocks and wood and nothing else.

---

## WHEN YOU'VE GOT THEM

Drop them in `assets/models/props/verge/` and tell me. The scatter reads that folder — any prop
that's there gets placed, any that isn't is skipped. So hand them over in batches if you like;
you don't have to finish all 17 before I can build.
