# GRAND MEADOW — 10 STEPS TO DONE

**Sam, 2026-07-14: "get this map test complete once and for all."**
Office-wide. Owner named on every step. Nothing here is a guess — the bug list came from a
geometry audit, not from looking at screenshots.

---

## WHAT THE AUDIT ACTUALLY FOUND

Ran a floating-geometry check over every trackside object (distance from each vertex to the
terrain beneath it):

| object | floating verts | worst | verdict |
|---|---:|---:|---|
| **Rail (guardrail)** | **423** | **14.7 m in the air** | BUG — 360 of them in the bridge fade |
| **PostRail** | **43** | 6.9 m | BUG |
| Kerb | 58 | 21.9 m | correct — those are *on the bridge deck* |
| Bridge | 258 | 23 m | correct — it *is* a bridge |

**Two root causes, one disease.**

1. **The fence offset was a CONSTANT** — `half_width + FULL verge + margin` = 32.1 m. But
   across the bridge the verge tapers to **zero**. The barrier didn't know, so it stayed at
   32.1 m and hung ~18 m past the dirt, over nothing. That is Sam's "extra fences on the air
   by the bridge."
2. **Trackside furniture used the ROAD's Z as its base.** Beside an embankment the ground is
   metres *below* the road. A fence stands on the **ground**, not at road level.

**Both fixed (Neo). Verified: Rail 423 → 0, PostRail 43 → 0.**

The pattern is the same one that has bitten us all week: **a number measured off something
that isn't constant.** keep_clear, the verge, the grade window, the deck edge, and now the
fence offset. Anything derived from the verge must taper *with* the verge.

---

## THE 10 STEPS

### 1. Kill the remaining disconnections — **Neo** ✅ DONE
Guardrail + post-and-rail ground-anchored and verge-tapered. No barrier where there is no
verge (the deck's parapet is the barrier there). Audit re-run: zero floating.

### 2. Dress the dirt verge — **Clover direction, Neo build** ⬅ THE BIG ONE
The verge is currently a flat colour ramp: asphalt → gravel → dirt → grass, and nothing
else. That is why it reads as a painted band instead of ground. **The road has no edge, it
has a decay gradient** — and a gradient needs *things* in it, not just a colour.

Add, scattered along the verge (all from the library):
- **Gravel spill** onto the asphalt lip — `Gravel03/04`, `GravelBig01/02`, `Pebbles01`
- **Verge rocks**, small and clustered — `BrownRock01–05`, `GreyRock01–05`
- **Weeds and tussocks** at the dirt/grass seam — existing grass cards + `MargueriteFlower01`
- **Leaf litter** where trees overhang — `leaf_green_03/09`, `AutumnLeaf01–15`
- **Tree stumps / stacked wood** on the outer verge — `TreeStump01–11`, `StackedWood01`
- **Verge grunge on the asphalt edge** — `DirtDust01`, `LiquidStains01–03` as decals

### 3. Road macro-variation — **Neo**
The road is ONE 2 m asphalt tile + a 14 m crack layer. At 4K that reads as wallpaper.
- **Patch repairs** — `singlelane_patches_01` (already in `src_`); `asphalt_fresh #454043` is
  in the palette *as the patch tone* and the shader **still never uses it**.
- **Manhole decals** — `manhole_08`, `manhole_10` (in `assets/textures/decal/`, unused).
- **Wet variant** — `twolane_wet_01/02` to validate `asphalt_wet #5F6168`.

### 4. Mountains: finish the `downs` — **Neo**
Grand Meadow's peaks are still a **bare-rock ridge**. `cap_surface: grass` is set, the
material rebuilds, and the rock stays. **Read the altitude/slope mask in `mat_rock_snow()` —
do not tune numbers at it.** Strong suspicion: it keys on *normalised* height, not world z,
which makes `snow_line: 30` mean something completely different from what it looks like.

### 5. Kerbs: make them read — **Clover + Neo**
20 kerbs exist and are placed by curvature (correct), but they're plain concrete. Real kerbs
are **red/white or yellow/blue striped** — that stripe is the single loudest "racing game"
signal after the paint. Needs a striped texture (generate procedurally; it's just maths).

### 6. Sky — **Neo**
It is **completely empty**. No clouds. A flat gradient reads as a cyclorama, not a sky.
Procedural clouds; not a Meshy job.

### 7. Landmarks at the corners — **Clover prompts, Sam generates**
"Brake at the windmill" is how people learn a circuit. Straights need to be readable; corners
need to be **memorable**. Grand Meadow: stone barn, windmill, church spire on the horizon,
hay bales, drystone walls. `BrickWall ×29`, `StoneWall ×4`, `OldWoodenWall ×4`, `Wood ×28`
are all sitting unused — a barn does not need Meshy.

### 8. Bake the trackside materials OUT of the GLB — **Neo**
The GLB went 76 MB → **141 MB** because trackside materials embed their textures. The road
already solves this: export bare meshes, rebuild the material in Godot from
`track_env_config.json`. Puts the GLB back near 76 MB **and** makes wall/fence/kerb materials
live-tunable without a Blender rebuild.

### 9. Close the feedback loop — **DONE**
`F9` in the test scene writes the exact frame to `animal-kart/_shots/` **and prints the
camera's world position**. Until now every screenshot was a picture of *somewhere* on a 3.4 km
lap. Now a shot says *what* is wrong **and where you were standing.**

### 10. Race logic — **the moment it stops being a tech demo**
Start grid, start/finish, checkpoints, laps. And **`bank_k: 1.1` is sitting in
`track_data.gd`, unused** — the road should *roll* into corners. That is a feel item, already
authored, and free.

---

## ASSET BUDGET — Sam wants ≥20% of the library used

Library: **241 packs.** 20% = **~48 packs.** This plan wires up:

| use | packs | count |
|---|---|---:|
| verge rock + gravel | BrownRock ×5, GreyRock ×5, Gravel ×5, GravelBig ×2, Pebbles, GravelDriveway | 15 |
| verge litter | leaf_green ×2, AutumnLeaf ×15, TreeStump ×11, StackedWood | 29 |
| road | fourlane, twolane_wet ×2, singlelane_patches, manhole ×2, DirtDust, LiquidStains ×3, Smudges | 11 |
| walls / landmarks | BrickWall ×6, StoneWall ×4, OldWoodenWall ×4, Wood ×4, WoodenPlanks ×3 | 21 |
| barriers | OldIron, Bronze ×3, ConcreteWall ×2, PolishedConcrete | 7 |
| mountains / ground | MossyRock, RedRock ×4, ForestFloor, Grass, Moss | 8 |

**Total: 91 packs = 38% of the library.** Comfortably past Sam's 20%.

---

## THE RULE THAT GOVERNS ALL OF IT

Every single bug this week has been the same:

> **The data is correct. The metadata lies. Nothing errors.**

`keep_clear` typed instead of derived · the verge in absolute metres · the grade window in
samples · `E` shadowing a GLSL built-in · the kerb condition that could never be true · faces
wound inside-out · the fence offset assuming a verge that isn't there.

**Every one of them was silent.** So: when a new one turns up, **add an assertion to
`BUILD_TRACK.py`** — do not write it down. Notes go stale. `BUILD_TRACK` already refuses to
export unless the collider exists, `COLOR_0` and `TEXCOORD_1` are present, no texture is
0×0, no plant is on the road, the terrain has ≥6 verts across the road, and the shader
shadows nothing.

**Add one more: no trackside vertex may float more than 2.5 m above the terrain unless it
belongs to the bridge.** That check is what found today's bug in seconds.
