# PROMPT — Make the DRIFT sparks more SPARKLY + SHINY (star/crystal glint)

> Self-contained brief. Paste into a session with file access to the `animal-kart` repo. This is an **enhancement** of the existing juiced FX — do NOT rewrite from scratch. Goal (Sam): the drift sparks should read as **bright, star/crystal-shaped, twinkling, near-white glints that bloom** — like Mario Kart's drift sparkles — not soft round blobs. **You can't run Godot from the tool side; make the change, syntax-verify, then Sam runs it and screenshots a drift close-up and you iterate.**

## Working base (enhance these, already in place)
- `scripts/kart/kart_fx.gd` — the **g67** juice pass. Drift sparks are already: additive **billboard QuadMesh** particles, white-core→tier color ramp (`_tier_ramp`), pop-then-shrink scale curve, a **sub-emitter "crackle" pop**, per-tier escalation (`TIER_AMOUNT`/`TIER_ENERGY`), emitted from **both rear wheels** (`REAR_L`/`REAR_R`). Public API `set_flames/set_spark_tier/rumble` must stay unchanged (kart.gd calls them).
- `scripts/track/blender_track.gd` — WorldEnvironment **glow is ON** (env at ~line 374, glow at ~415). Bloom already works; you're feeding it brighter, star-shaped sparks.
- Reference/knowledge: `animal-kart/docs/GODOT_VFX_KNOWLEDGE.md` — read the **`RtJJVjjM-Q` (drift sparkles)** entry + the Mario-Kart art-direction notes. Canonical direction there: *"sparks are star/crystal shaped (sharp radial spikes), near-white at the core, additive, and bloom to white; small stars, not round blobs; emitted low from the rear wheels; scale + color ride curves; nothing is a flat color."*

## The upgrades (do in order; each is a small, isolated change)

### 1. STAR-shaped spark sprite (the #1 sparkle change) — replaces `_radial_sprite()`
Swap the soft round dot for a **4- or 6-point crystalline star** with a hot near-white center and sharp radial spikes. Keep it code-only (no art asset) by generating an `ImageTexture` procedurally:
- Make a 64×64 `Image` (`FORMAT_RGBA8`). For each pixel compute polar coords from center: `d` = distance (0..1), `a` = angle. Brightness = `spike(a) * falloff(d)` where `spike(a)` peaks along N evenly-spaced axes (e.g. `pow(max(0, cos(N*a)), k)` for an N-point star, k≈6 for sharpness) and `falloff(d) = clamp(1 - d, 0, 1)` (or `exp(-d*4)`). Add a small bright round core (`smoothstep`) so the center is white-hot. Write RGBA = white with alpha = that brightness. `var tex := ImageTexture.create_from_image(img)`.
- Use **4 points** for the classic MK spark; try **6** for a "sparkle/glint" feel. Expose N + sharpness as consts so Sam can tune.
- Feed this into the spark draw-pass material's `albedo_texture` (it's already additive/unshaded/billboard, so the star will bloom).

### 2. Emission CURVE = the twinkle (flash then die)
Per the `RtJJVjjM-Q` "Emission Curve" note: modulate brightness over each particle's life so it **flashes bright then fades** (not constant). Do it via the color ramp's alpha shape AND/OR the material — simplest: make the spark `_tier_ramp` spike to full-bright white at ~0.1 life then ramp down, so combined with the scale curve each spark "pops" and "twinkles" out. Optionally add tiny per-particle `hue_variation` (already on) + slight `angle`/rotation (already ±180) so stars catch light at different angles = shimmer.

### 3. Shinier core (push the bloom)
- Raise the spark core brightness: near-white core + higher `emission_energy_multiplier` on the top tiers (current `TIER_ENERGY = [4,5,6.5]` — try up to `[5,6.5,8]`) so the center clips to white and blooms hard = "shiny." The env uses a Filmic tonemapper, so energy must stay high to clip.
- If it's not glinting enough, nudge `blender_track.gd` `glow_intensity` up slightly and/or `glow_hdr_threshold` down (but watch the track doesn't wash — verify visually).

### 4. A GLINT / sparkle micro-layer (extra shine)
Add a small, separate high-frequency **glint** emitter per rear wheel: very few particles (~4), tiny, VERY bright (energy ~8), short life (~0.15s), the star sprite, random spawn — reads as intermittent camera-catching **twinkles** on top of the main sparks. Gate it to tier ≥ 1 so it escalates. On **top tier (2)**, optionally tint these glints toward **prismatic/rainbow** (cycle hue) for the MK "max charge" sparkle the reference shows.

### 5. (Optional) short spark trails = streaks
On the main spark `GPUParticles3D`, try `trail_enabled = true`, `trail_lifetime = 0.08` with a ribbon-capable draw pass — gives the Mario-Kart spark-streak. Skip if it costs too much at high kart counts.

## Constraints
- **Real-time GPUParticles3D only** (no Blender/baking).
- **Preserve the public API** (`set_flames`, `set_spark_tier`, `rumble`) and the tier/both-wheel structure.
- **Perf:** watch alpha overdraw at 100 karts (per the multiplayer-perf memory) — cap `amount`, prefer the star quad over extra layers, and consider LOD-ing the glint/trail layer for distant karts.
- **Full-file rewrite via Write** (not surgical Edit — this mount has corrupted single chars before). After writing, syntax-check: no stray top-level code (`awk '/^[A-Za-z_]/ && !/^func|const|var|.../'`), balanced brackets, tabs only.

## Verify (Sam runs it — you can't)
Sam runs a drift and sends a **close-up screenshot of the sparks** (and a top-tier one). Judge: star/crystal shape visible, near-white blooming core, twinkling (not constant blobs), escalating blue→orange→purple, coming off both tires. Tune the star point-count, sharpness, energy, and glint density from the screenshot. Repeat until it reads "Mario-Kart sparkly."

## Definition of done
Drift sparks read as bright, star-shaped, twinkling glints that bloom to white and escalate per tier — confirmed from Sam's drift screenshots — with no perf regression and the public API untouched.
