# ANIMAL KART — Meshy 3D Asset Generation Queue

**Sam's manual gen queue.** Every filename is copy-paste ready. Every prompt is ≤80 words. Assembled 2026-07-13 by Clover + Wise Guy.

> **Zero generations run yet.** Sam does these manually via Meshy web UI (cheaper than Higgsfield Trellis 2). Save the .glb files to the folder tree in §3. Neo picks up from `assets/meshy_drop/` for Blender import.

---

## WISE GUY — Meshy Switch Approval & Workflow

### 1. APPROVAL

**APPROVED.** The Meshy switch is the correct call on both cost and quality. Meshy's Text-to-3D and Image-to-3D outputs are on par with (often cleaner topology than) Higgsfield's Trellis 2 for stylized, low-poly kart-track props — Trellis 2 tends to over-detail and produce lumpy meshes needing heavy Blender cleanup anyway. Meshy Pro at $16/mo gets 1000cr; three months = **$48 for ~3000 credits**, covering the full 120-hero-prop rebuild with headroom for re-rolls. Comparable Higgsfield spend at ~15cr per Trellis 2 hero prop × 120 props + reruns was the 236–567cr envelope — at ~$0.10/cr equivalent, real money that ties up credits meant for video/audio. **Revised Higgsfield rebuild budget: ~50cr expected** (Steam capsule reframes at Q3 end, occasional emergency tile). Down 79% from prior 236cr estimate.

### 2. MANUAL MESHY WORKFLOW (per asset)

1. Open **meshy.ai** in browser, log in.
2. Pick mode:
   - **Text-to-3D** — default for hard-surface / small / symmetrical.
   - **Image-to-3D** — hero organics (trees, big rocks, hero landmarks) OR when Text-to-3D misses 3 times.
   - **Text-to-Texture** — re-texture an existing GLB Sam wants recolored.
3. Paste Clover's prompt verbatim. Do NOT paraphrase.
4. Generate 4 candidates. Preview all 4 in turntable at squint distance.
5. Pick best silhouette → click **Refine** (+5cr, worth it on hero props, skip for background).
6. Download: **Format GLB**, **PBR ON**, **poly count** hero 15-20k / mid 8-12k / bg 3-5k, **texture 2048 max** (1024 for bg), **Retopo ON** for hero only.
7. Rename to Clover's convention. DO NOT keep Meshy's `meshy_a7b3f2c1_...glb` filename.
8. Drop in correct subfolder (§3).

### 3. FOLDER STRUCTURE (create today)

```
C:\Users\user\Desktop\SAMs_Development_Office\animal-kart\assets\meshy_drop\
├── shared_kit\        (13 props reused across all 9 tracks)
├── grand_meadow\      (Phase 1 pipeline proof — top priority)
├── canyon_coil\
├── shores\
├── starlight\
├── speedrome\
├── bramble\
├── frostfang\
├── pinwheel\
├── ember\
├── menu_3d\           (podium + trophies)
└── _needs_review\     (Meshy misses awaiting re-gen — junk drawer)
```

### 4. BLENDER IMPORT PROTOCOL (Neo's checklist per file)

1. Open correct `track_XX.blend`, `File > Import > glTF 2.0`, select the .glb.
2. Position via scene contract (world origin = track centroid, +Z up, 1 unit = 1m).
3. **Post-import 5-point check:**
   - **Scale** — 1 unit = 1m (Meshy sometimes 0.01× or 100×; apply with `Ctrl+A`).
   - **Origin** — recenter (`Object > Set Origin > Center of Mass`).
   - **Materials** — Meshy's Principled BSDF variant may need shader swap for Godot compat.
   - **Face count** — if over tier budget, Decimate modifier at 0.5, re-check silhouette.
   - **UV atlas** — if reusable, bake to shared atlas to save VRAM.

### 5. QUALITY REJECTION CRITERIA

Reject and re-prompt if:
1. Visible seams across mesh.
2. Bad topology on a hero prop (spaghetti tris).
3. Over 30k tris on a background prop.
4. Broken PBR (normal inverted, roughness solid, emissive bleeding).
5. Wrong scale beyond ±20%.
6. Silhouette doesn't read at 30m squint distance.

Rejected → `_needs_review\` with a `.txt` sidecar noting reason.

### 6. REVISED CREDIT BUDGET

| Line | Credits | Cost |
|---|---:|---:|
| Meshy Pro × 3 months | 3000 total | **$48** |
| ~120 hero props × 5cr Text-to-3D | 600 | — |
| Refine on 80 hero × 5cr | 400 | — |
| ~15% re-roll rate | 150 | — |
| **Meshy total** | **~1150 / 3000** | **$48 (38% util)** |
| Higgsfield: Steam capsules + emergency | 50 | ~$5 |
| **GRAND TOTAL asset gen** | — | **~$53** |

Strict Pareto improvement vs prior 567cr worst case: same money, better meshes, Higgsfield credits freed for video/audio.

---

## CLOVER — MESHY PROMPT LIST (Sam's Manual Gen Queue)

### Pre-flight rules for Sam

1. **Prepend this style token to EVERY prompt** (paste into Meshy's Style/Art Style field if present):
   `Chunky low-poly stylized game asset, faceted geometry, painterly matte texture, navy #0F1E3A + amber #FFB020 + green #2FB068 palette, cartoon proportions, unified clean silhouette, no logos, no text, transparent background.`
2. **Text-to-3D vs Image-to-3D:** default Text-to-3D for hard-surface/symmetrical. Switch to Image-to-3D when Text misses 3 rolls in a row — generate a Higgsfield Seedream 3/4-view sheet first, feed strongest view.
3. **Best-of-4 rule:** always inspect all 4 before Refining. Pick chunkiest silhouette / fewest micro-bumps. Refining a bad silhouette wastes credits.
4. **Silhouette + palette check before download:** rotate 360°, squint. Can't ID from silhouette at 60m → reject. Colour outside palette → reject or plan override in Blender.
5. **Retopo/PBR settings:** enable Quad Remesh if offered. PBR ON for hero props only. Environment (trees, rocks, buildings) request vertex-color / unlit-baked. Cap ~5k tris after Refine for props, ~15k for hero landmarks.

---

### Shared Kit (top priority — 13 props used across all 9 tracks)

Master copies at `shared_kit/<file>.glb`. Palette-swap per track via Blender material overrides — do NOT re-gen per track.

| Filename | Mode | Prompt | Reject if |
|---|---|---|---|
| `shared_kit/arch_start_master.glb` | Text-to-3D | Stylized kart-racing start archway with two chunky wooden posts, curved banner across the top, small gum-leaf emblem centered on banner, string of triangular flag bunting hanging from the arch. Solid painted wood, thick beveled edges, symmetrical, freestanding structure only. | Posts asymmetric, arch collapsed to flat plane, banner has readable text, bunting missing. |
| `shared_kit/arch_finish_master.glb` | Text-to-3D | Same silhouette as start archway but with a checker-flag banner draped across the top instead of a plain banner, and a small trophy silhouette centered above. Chunky wooden posts, thick beveled construction, symmetrical, freestanding. | Checker pattern noisy or non-tileable, arch skewed, trophy floating. |
| `shared_kit/gate_checkpoint.glb` | Text-to-3D | Two amber-glowing chunky pylons connected by a thin arched crossbar, small green arrow lit on top of the crossbar pointing forward, cylindrical base at each pylon foot. Symmetrical, freestanding, roughly 5m wide. | Pylons uneven height, no arrow, glow rendered as decal instead of a modelled highlight ring. |
| `shared_kit/prop_item_mystery_box.glb` | Text-to-3D | Chunky floating cube with heavy rounded bevels, each of the 6 faces carrying a large centered amber paw-print emblem on a deep navy field, thick painterly outline. Perfectly cubic, symmetrical, thick edges, hovering pose. | Not cubic, bevels sharp, paw-print smeared, faces textured differently. |
| `shared_kit/ramp_wedge_25deg.glb` | Text-to-3D | Right-triangular prism ramp wedge, 25-degree slope, flat top plate, red-and-white chevrons pointing up the slope painted on the angled face, solid red side walls with a white pinstripe along the top edge, thick dark border trim. Full track width, sits flat on the ground. | Slope over 30 or under 20 degrees, chevrons on ground instead of slope face, side wall wrong color. |
| `shared_kit/prop_curb_strip.glb` | Text-to-3D | Modular racing kerb strip, 4m long, 0.5m wide, 5cm tall, alternating red and white perpendicular bands 0.75m wide each, thin dark base trim. Flat rectangular block, symmetrical, tileable end-to-end. | Height above 10cm (would launch karts), bands parallel to length, curved instead of straight. |
| `shared_kit/sign_arrow_directional.glb` | Text-to-3D | Chunky wooden signpost 2m tall, single square panel mounted at the top, large amber directional arrow painted on the panel pointing right, thick dark border on panel, cylindrical wooden post with visible grain. Freestanding, symmetrical. | Arrow smeared, panel warped, more than one panel, post skinny. |
| `shared_kit/sign_chevron_distance.glb` | Text-to-3D | Short vertical signpost 1.2m tall with a rectangular red-and-white chevron panel mounted at the top, chevrons pointing left, chunky wooden post, thick dark panel border. Solid, freestanding, side-of-road prop. | Multiple chevron rows, post twisted, chevron pattern noisy. |
| `shared_kit/prop_flag_banner_rig.glb` | Text-to-3D | Two chunky wooden poles 3m tall connected at the top by a taut wire, from which hang eight small triangular pennant flags in alternating amber and green colors. Symmetrical, freestanding rig. | Flags rectangular, wire sags, only one pole, flag count wrong. |
| `shared_kit/prop_torch.glb` | Text-to-3D | Stylized fantasy torch, chunky wooden shaft 1.5m tall with a small metal cup bowl at the top holding a modelled solid amber flame shape, thick beveled base plate. Flame is a separate distinct chunk of geometry, no smoke. | Flame missing, shaft skinny, torch tapered instead of chunky. |
| `shared_kit/prop_lamp_daynight.glb` | Text-to-3D | Chunky black metal lamppost 3m tall with a small amber glowing lantern head at the top, single arm bracket, wide square base plate. Symmetrical, freestanding, gaslamp-style silhouette. | Lantern head too small, post curved, base missing. |
| `shared_kit/crowd_stand_long.glb` | Image-to-3D | Modular 4-tier bleacher crowd stand, 20m long, painted small blocky animal spectators packed in team-color rows waving paws, chunky wooden step frame underneath, thick supporting posts along the front. Rectangular, back is a flat solid wall. | Individual spectators recognizable as specific characters, tiers uneven, stand collapses to flat card. |
| `shared_kit/crowd_stand_short.glb` | Image-to-3D | Modular 2-tier bleacher crowd stand, 10m long, painted small blocky animal spectators in two rows waving paws, chunky wooden frame underneath, thick supporting posts. Rectangular, back flat, tileable end-to-end. | More than 2 tiers, spectators over-detailed, frame invisible. |

---

### Per-Track Props (organic / hero / sculpt only — Blender handles kerbs, rails, fences, decals)

#### grand_meadow — sunlit farm-country intro
| Filename | Mode | Prompt | Reject if |
|---|---|---|---|
| `grand_meadow/tree_oak_01.glb` | Image-to-3D | Chunky low-poly oak tree, thick trunk with two main branches, large rounded green canopy made of a few big faceted blobs, painterly matte foliage, subtle amber leaf highlights, roots visible at base. Symmetrical, freestanding. | Canopy fluffy or wispy, trunk skinny, leaves individually modelled. |
| `grand_meadow/tree_oak_02.glb` | Image-to-3D | Wider chunky low-poly oak tree, shorter thicker trunk that splits into three low branches, wide flat-topped green canopy of large faceted blobs, painterly matte finish, small amber accents. Freestanding, symmetrical from above. | Same silhouette as oak_01, canopy too tall, trunk single stem. |
| `grand_meadow/tree_eucalyptus.glb` | Image-to-3D | Tall slender Australian gum tree, pale peeling bark trunk, small drooping silver-green canopy tufts at the top, sparse hanging leaf clusters. Chunky low-poly faceted foliage, painterly matte, distinct pointed silhouette. | Trunk gnarled, canopy round like oak, foliage too dense. |
| `grand_meadow/prop_haystack_cluster.glb` | Text-to-3D | Cluster of three round hay bales stacked together, chunky cylindrical shapes, warm amber-yellow straw with visible faceted planes, thick dark base line where they meet the ground. Freestanding, solid painted matte. | Bales rectangular, straw strands individually modelled, cluster count wrong. |
| `grand_meadow/prop_barn_red.glb` | Image-to-3D | Small stylized red farm barn silhouette, chunky rectangular body with steeply pitched navy roof, single large white door on the front, small square window under the roof gable. Solid painted matte, faceted forms, symmetrical, freestanding. | Roof shallow, barn multi-story, door photo-detailed, windows numerous. |
| `grand_meadow/prop_windmill_base.glb` | Text-to-3D | Stone-and-timber windmill tower base, cylindrical tapered chunky form 6m tall with a small square roof cap, single arched wooden door at the ground, one round window mid-tower. No blades, no rotor axle sticking out yet, just the tower. | Tower rectangular, door on side instead of front, blades attached. |
| `grand_meadow/prop_windmill_blade.glb` | Text-to-3D | Four-armed windmill blade cross, chunky wooden lattice arms in a symmetrical plus-sign shape, 8m tip-to-tip, central round hub for animation, thick painted matte finish. Freestanding, ready to attach to a tower. | Arms uneven length, more or fewer than 4, lattice missing, hub off-center. |
| `grand_meadow/hero_gumleaf_tree.glb` | Image-to-3D | Hero-scale lone eucalyptus with distinctive gum-leaf silhouette, tall pale trunk with one dominant left-leaning branch, small cluster of pointed silver-green leaves at the top, painterly matte finish. Freestanding, iconic silhouette readable at 100m. | Symmetrical (should lean), canopy oak-like, leaves too rounded. |

#### canyon_coil — coiled red-rock desert
| Filename | Mode | Prompt | Reject if |
|---|---|---|---|
| `canyon_coil/hero_mesa.glb` | Image-to-3D | Massive flat-topped red sandstone mesa, chunky stepped horizontal strata rings, wide flat plateau on top, sheer cliff sides with dark base talus slope. Freestanding, iconic silhouette, painterly matte terracotta and amber layers. | Top pointed like mountain, strata smooth. |
| `canyon_coil/prop_cactus_saguaro.glb` | Text-to-3D | Chunky low-poly saguaro cactus, thick vertical central trunk with two upward-curving arms, ridged vertical grooves along the surface, muted green with small amber flower dots at the tips. Freestanding, symmetrical. | More than 2 arms, arms drooping, cactus round. |
| `canyon_coil/prop_bush_ocotillo.glb` | Text-to-3D | Small desert ocotillo bush, cluster of 6 thin whip-like vertical stems radiating from a central base, tipped with small red-orange flower nubs, sparse chunky faceted foliage. Freestanding. | Stems curled, foliage dense, base fat. |
| `canyon_coil/rock_spire_01.glb` | Image-to-3D | Tall red-rock hoodoo spire, chunky vertical stack of unevenly balanced sandstone chunks, wider at the top than the middle, horizontal weathering bands, painterly terracotta matte. Freestanding, dramatic silhouette. | Smooth cylinder, stack even, top narrower than middle. |
| `canyon_coil/rock_spire_02.glb` | Image-to-3D | Medium red-rock hoodoo, mushroom-shaped cap on a thinner pedestal, chunky sandstone strata, painterly terracotta. Freestanding, distinct from spire_01. | Same silhouette as spire_01, cap missing. |
| `canyon_coil/rock_hoodoo_cluster.glb` | Image-to-3D | Cluster of three short jagged red-rock boulders sitting together, chunky faceted forms, horizontal weathering bands, terracotta with amber highlights. Freestanding, roughly triangular grouping. | Boulders smooth, more or fewer than 3, cluster spread too wide. |
| `canyon_coil/prop_trestle_deck.glb` | Text-to-3D | Wooden trestle bridge deck section, 8m long, chunky plank surface with visible dark grain, thick side rails, cross-braced X-pattern support structure hanging below the deck. Rectangular, symmetrical, tileable end-to-end. | Deck curved, no X-braces, planks tiny. |
| `canyon_coil/prop_tumbleweed.glb` | Text-to-3D | Spherical dry desert tumbleweed, tangle of chunky faceted brown twig branches forming a rough ball, painterly matte, hollow interior visible through gaps. Roughly 1.5m diameter, freestanding. | Solid ball, twigs individually detailed, non-spherical. |

#### shores — palm coast + ramp jump over surf
| Filename | Mode | Prompt | Reject if |
|---|---|---|---|
| `shores/tree_palm_tall.glb` | Image-to-3D | Tall coconut palm tree 8m, curved slender trunk with visible ring segments, crown of six large drooping green fronds fanning out, three small brown coconuts clustered under the fronds. Chunky low-poly, painterly matte, freestanding. | Trunk straight, fronds fewer than 6, coconuts missing. |
| `shores/tree_palm_short.glb` | Image-to-3D | Short stubby palm 4m, thick short trunk, crown of five wide flat green fronds, no coconuts. Chunky low-poly, painterly matte, freestanding, distinct silhouette from tall palm. | Same silhouette as tall palm, trunk skinny. |
| `shores/hero_lighthouse.glb` | Image-to-3D | Classic red-and-white striped lighthouse, tall cylindrical tower with alternating horizontal red and white bands, black metal lantern room at the top with a small navy dome cap, small square door at the base. Chunky low-poly, freestanding, iconic silhouette. | Stripes uneven, lantern room disproportionate, tower square. |
| `shores/prop_buoy.glb` | Text-to-3D | Amber-and-navy striped floating harbor buoy, chunky teardrop shape with a small pointed navigation top, thin waterline ring at the base, painterly matte. Freestanding, symmetrical. | Sphere shape, no top point, too smooth. |
| `shores/prop_dock_post.glb` | Text-to-3D | Weathered wooden dock post, single chunky vertical timber 2m tall, dark bracing at the top, thick rope loops tied around the mid-shaft, small barnacle bumps near the base. Freestanding. | No rope, post smooth, more than one post. |
| `shores/prop_sailboat_bg.glb` | Image-to-3D | Small silhouette-scale white sailboat, chunky hull shape with a single tall triangular white sail and short mast, thin navy waterline. Simplified background prop, freestanding, painterly matte. | Multiple sails, hull detailed with rigging, over 3m long. |
| `shores/prop_sandcastle.glb` | Text-to-3D | Small sandcastle sculpt, central round tower with a conical amber flag on top, two shorter side towers, connecting battlement wall between them, chunky faceted sand blocks. Freestanding, symmetrical. | Realistic sand grains, tower count wrong, flag missing. |

#### starlight — moonlit grass, aurora sky
| Filename | Mode | Prompt | Reject if |
|---|---|---|---|
| `starlight/rock_floating_small.glb` | Image-to-3D | Small floating rock island chunk, chunky faceted dark stone with a flat grass-topped surface and jagged crystals underneath, roughly 2m across, painterly matte navy and green. Freestanding, hovering pose. | Round ball, no grass top, crystals missing. |
| `starlight/rock_floating_medium.glb` | Image-to-3D | Medium floating rock island 4m across, chunky dark stone chunk with grass on top and inverted crystal points hanging below, painterly matte. Distinct silhouette from small floater. | Same silhouette as small, top rounded. |
| `starlight/rock_floating_large.glb` | Image-to-3D | Large hero floating island 8m across, dramatic chunky dark stone with grass and one small stunted tree on top, big amber-glowing crystal cluster underneath, painterly matte navy palette. Freestanding, iconic silhouette. | No tree, no crystals, silhouette flat. |
| `starlight/hero_crystal_cluster.glb` | Text-to-3D | Cluster of five tall amber-glowing crystal spires, chunky faceted hexagonal prisms of varying heights growing from a shared dark stone base, tallest spire 3m. Freestanding, symmetrical grouping, painterly matte with clear emissive amber core. | Crystals smooth, count wrong, base missing. |
| `starlight/tree_silver_birch.glb` | Image-to-3D | Slender silver birch tree, pale white-bark trunk with dark horizontal band markings, small drooping teal-green canopy at the top with faceted leaf clusters, thin branches. Chunky low-poly, painterly matte, freestanding. | Trunk plain brown, canopy round like oak. |
| `starlight/prop_moonstone_menhir.glb` | Text-to-3D | Standing moonstone menhir, chunky tall irregular stone slab 3m tall with an amber-glowing crescent moon carved into the front face, thick faceted base half-buried in ground. Freestanding, painterly matte. | Slab rectangular block, no carving, symmetrical top. |
| `starlight/hero_ring_gate.glb` | Text-to-3D | Circular arcane stone ring gate 4m tall standing upright on a small stone platform, chunky faceted stone construction with amber-glowing runes carved around the inner rim, thick torus proportions. Symmetrical, freestanding, iconic silhouette. | Ring thin, runes text-like, platform missing. |

#### speedrome — flat stadium, hardest banking, confetti
| Filename | Mode | Prompt | Reject if |
|---|---|---|---|
| `speedrome/prop_spotlight_tower.glb` | Text-to-3D | Tall stadium spotlight rig 10m, chunky steel lattice pylon narrowing at the top into a rectangular array of six round white spotlight heads angled downward, sturdy square base plate. Freestanding, symmetrical. | Lattice smooth cylinder, spotlight count wrong. |
| `speedrome/prop_jumbotron_frame.glb` | Text-to-3D | Large stadium jumbotron screen housing, chunky rectangular navy frame 6m wide by 4m tall with a blank black screen inset, thick beveled edge trim, two vertical support pylons at the bottom, hanging bracket at the top. Freestanding. | Frame skinny, screen curved, pylons missing. |
| `speedrome/prop_scoreboard_truss.glb` | Text-to-3D | Overhead scoreboard truss, horizontal steel lattice beam 12m long with an amber illuminated rectangular display panel hanging from the center underneath, thick support ropes at each end. Freestanding, symmetrical. | Truss solid beam, display off-center, ropes rigid poles. |
| `speedrome/prop_champion_arch.glb` | Text-to-3D | Ceremonial championship banner arch, two chunky navy pylons connected by a wide arched crossbar with a large amber trophy silhouette centered on the front, thick beveled construction. Symmetrical, freestanding, distinct from start arch. | Arch matches start arch silhouette, trophy off-center. |
| `speedrome/prop_firework_mortar.glb` | Text-to-3D | Stadium firework mortar rack, chunky rectangular wooden base holding a cluster of six upward-pointing tube launchers, thick support struts. Freestanding, symmetrical, roughly 1.5m tall. | Tubes horizontal, count wrong, rack floating. |
| `speedrome/prop_sponsor_sign.glb` | Text-to-3D | Trackside sponsor billboard, rectangular navy panel 3m wide with a large centered amber paw-print emblem on the front face, chunky wooden support frame with two angled back-legs. Freestanding, symmetrical. | Text visible on panel, panel curved, legs single. |
| `speedrome/hero_mascot_statue.glb` | Image-to-3D | Hero-scale mascot statue on a plinth, chunky stylized hamster racer figure holding a small trophy overhead, mounted on a tall rectangular navy plinth with amber trim, painterly matte finish. Freestanding, iconic silhouette. | Hamster too realistic, plinth off-scale, trophy missing. |

#### bramble — whoops track, log launch, mud pools
| Filename | Mode | Prompt | Reject if |
|---|---|---|---|
| `bramble/tree_thorn_twisted.glb` | Image-to-3D | Twisted dark thorn tree, gnarled bare trunk with three main branches curling upward like grasping fingers, sharp thorn spikes along the branches, no leaves, painterly matte dark bark. Chunky low-poly, freestanding, spooky silhouette. | Leaves present, branches straight, thorns missing. |
| `bramble/prop_hedge_blob_01.glb` | Text-to-3D | Rounded hedge blob 2m across, chunky faceted dark green foliage sphere with small purple berry dots scattered on the surface, thick beveled matte finish, thin brown base showing at the ground. Freestanding. | Perfect sphere, berries clustered, base missing. |
| `bramble/prop_hedge_blob_02.glb` | Text-to-3D | Elongated hedge blob 3m long by 1.5m tall, chunky faceted dark green oval shape with a slight double-hump silhouette, no berries. Freestanding, distinct from blob_01. | Same silhouette as blob_01, hump missing. |
| `bramble/prop_hedge_blob_03.glb` | Text-to-3D | Tall column hedge 3m tall by 1m wide, chunky faceted dark green vertical shape with a rounded top, thick painterly matte foliage. Freestanding, distinct from other blobs. | Same silhouette as other blobs, wider than tall. |
| `bramble/prop_log_fallen.glb` | Text-to-3D | Fallen mossy log obstacle 4m long, chunky cylindrical dark bark trunk lying on its side, patches of bright moss on the top surface, small broken branch stubs, thick beveled ends. Freestanding, painterly matte. | Log standing, moss covers entire log, ends smooth. |
| `bramble/prop_mushroom_cluster.glb` | Text-to-3D | Cluster of three chunky red-cap mushrooms of varying heights, tallest 1m, plump white stalks and bright red domed caps with white polka dots, thick beveled forms. Freestanding, painterly matte. | More or fewer than 3, caps flat, stalks skinny. |
| `bramble/prop_vine_drape.glb` | Text-to-3D | Overhead hanging vine drape, chunky horizontal vine rope 4m long with 8 dangling curly green tendrils hanging down at varying lengths, small purple flower clusters interspersed. Freestanding, ready to attach to overhead beam. | Tendrils rigid, count wrong, flowers absent. |
| `bramble/hero_bramble_arch.glb` | Image-to-3D | Hero-scale organic bramble arch spanning 6m wide, twisted dark thorn branches woven together forming a rough gothic arch, small purple flower clusters and thorns interspersed along the branches, chunky painterly matte finish. Freestanding, iconic silhouette. | Arch geometric, no thorns, branches straight. |

#### frostfang — alpine climb, snowdrift slow zone
| Filename | Mode | Prompt | Reject if |
|---|---|---|---|
| `frostfang/tree_snowpine_tall.glb` | Image-to-3D | Tall conical alpine pine 6m, chunky dark green triangular canopy in layered tiers with heavy white snow caps on each tier, short thick brown trunk visible at the base. Freestanding, painterly matte, symmetrical. | Snow missing, canopy oak-like, tiers merged into one blob. |
| `frostfang/tree_snowpine_short.glb` | Image-to-3D | Short stubby alpine pine 3m, chunky triangular dark green canopy in two tiers with snow caps, wider than tall proportions, thick base. Freestanding, distinct silhouette from tall variant. | Same silhouette as tall pine, no snow. |
| `frostfang/tree_bare_fir.glb` | Image-to-3D | Bare snow-covered fir tree, tall thin trunk with sparse angular branches all coated white in snow, no green foliage visible, chunky faceted forms. Freestanding, dramatic wintry silhouette. | Green foliage present, branches drooping, trunk thick. |
| `frostfang/rock_ice_crag.glb` | Image-to-3D | Ice-crag rock cluster, chunky dark grey boulders piled together with pale blue ice sheets clinging to the upper faces, thick painterly matte finish. Freestanding, roughly 3m across. | Boulders smooth, no ice, cluster spread flat. |
| `frostfang/prop_icicle_overhang.glb` | Text-to-3D | Row of five hanging icicles attached to a chunky horizontal rock lip, translucent pale-blue faceted spike shapes of varying lengths pointing downward, thick beveled forms. Freestanding, ready to attach overhead. | Icicles uniform length, rock lip missing, count wrong. |
| `frostfang/hero_frozen_waterfall.glb` | Image-to-3D | Hero-scale frozen waterfall sculpt 8m tall, chunky vertical wall of pale blue ice cascading in three tiers with jagged icicle fringes at each edge, faceted forms, painterly matte with subtle amber highlights. Freestanding, iconic silhouette. | Waterfall flowing water not frozen, tiers merged, silhouette flat. |
| `frostfang/prop_ski_chalet.glb` | Image-to-3D | Small alpine ski chalet silhouette, chunky rectangular timber body with steep dark navy A-frame roof heavily coated in snow, single arched wooden door on the front, small square window on each side. Freestanding, painterly matte. | Roof shallow, snow missing, chalet multi-story. |
| `frostfang/prop_chairlift_pylon.glb` | Text-to-3D | Ski chairlift support pylon, tall chunky yellow steel lattice tower 8m with a horizontal cross-beam at the top holding two cable pulleys, wide square concrete base plate. Freestanding, symmetrical. | Tower cylindrical smooth, no pulleys, base missing. |

#### pinwheel — pier-to-pier with mandatory void jump
| Filename | Mode | Prompt | Reject if |
|---|---|---|---|
| `pinwheel/prop_pinwheel_base.glb` | Text-to-3D | Chunky vertical pinwheel spinner tower 5m tall, cylindrical navy pole with a wide amber hub cap at the top, small cog detailing around the hub, thick square base plate. No blades attached — just the tower with a central rotor axis. | Blades attached, hub off-center, pole square. |
| `pinwheel/prop_pinwheel_blade.glb` | Text-to-3D | Six-armed pinwheel spinner blade cross, chunky curved amber-and-navy petal-shaped arms radiating from a central hub, symmetrical plus-star silhouette 4m tip-to-tip, thick beveled construction. Ready to attach to a tower rotor. | Arm count wrong, arms straight not curved, hub off-center. |
| `pinwheel/prop_kite_balloon.glb` | Text-to-3D | Amber-and-navy striped hot-air kite balloon 3m tall, teardrop balloon shape with a small chunky wooden basket hanging below, single tether rope trailing down from the basket. Freestanding, painterly matte. | Balloon round sphere, no basket, tether missing. |
| `pinwheel/hero_ferris_wheel.glb` | Image-to-3D | Hero background Ferris wheel silhouette, chunky navy steel wheel structure 12m diameter with eight amber gondola cabins evenly spaced around the rim, central hub and support A-frame, thick beveled construction. Freestanding, iconic silhouette. | Gondola count wrong, wheel oval, support missing. |
| `pinwheel/prop_popcorn_cart.glb` | Text-to-3D | Seaside popcorn vendor cart, chunky red-and-white striped wooden box on four small wheels, small navy awning canopy over the top, tall thin chimney pipe at one corner. Freestanding, painterly matte. | Wheels missing, awning flat, cart huge. |
| `pinwheel/prop_ring_toss_booth.glb` | Text-to-3D | Small carnival ring-toss game booth, chunky wooden front counter with a red-and-white striped fabric back curtain, three vertical wooden pegs sticking up from the counter, small amber sign board on top. Freestanding. | Peg count wrong, curtain solid color, no counter. |
| `pinwheel/prop_deck_lantern.glb` | Text-to-3D | Wooden boardwalk lantern post, chunky short square post 1.5m tall with a small four-sided amber-glowing lantern head on top and a peaked wooden cap, thick square base. Freestanding, symmetrical. | Post tall, lantern round, cap missing. |

#### ember — steel girder bridges over lava
| Filename | Mode | Prompt | Reject if |
|---|---|---|---|
| `ember/hero_volcano_cone.glb` | Image-to-3D | Hero-scale distant volcanic cone silhouette 15m tall, chunky dark basalt mountain with a flat crater rim at the top and glowing amber cracks running down the flanks, thick faceted forms, painterly matte. Freestanding, iconic horizon silhouette. | Crater missing, mountain rounded like a hill, cracks over-noisy. |
| `ember/rock_basalt_cluster.glb` | Image-to-3D | Cluster of five dark hexagonal basalt columns of varying heights standing upright together, chunky faceted forms, warm amber cracks at the base, painterly matte dark navy-black. Freestanding, roughly 4m across. | Columns cylindrical, count wrong, cracks missing. |
| `ember/prop_smokestack_torch.glb` | Text-to-3D | Industrial smokestack torch prop, tall chunky rusted steel chimney 4m tall with an amber flame plume shape modelled at the top, thick square metal base plate with rivets. Freestanding, symmetrical. | Flame missing, stack cylindrical smooth, base missing. |
| `ember/prop_chain_hoist_crane.glb` | Text-to-3D | Industrial gantry crane, chunky rusted steel A-frame 6m tall with a horizontal boom arm across the top and a hanging hook-and-pulley block on a chain hanging down, thick beveled construction. Freestanding, background prop. | Boom off-axis, hook missing, crane spindly. |
| `ember/prop_barrel_rusty.glb` | Text-to-3D | Rusted industrial oil barrel 1m tall, chunky cylindrical form with visible rivet bands, weathered orange-rust paint, thick top and bottom rim caps, small hazard stripe around the middle. Freestanding, symmetrical. | Barrel new/clean, rim caps missing, cylinder tapered. |
| `ember/rock_lava_boulder.glb` | Image-to-3D | Cracked lava boulder 2m across, chunky dark faceted rock chunk with wide glowing amber cracks splitting the surface into plates, painterly matte. Freestanding, distinct emissive read. | Cracks hairline thin, boulder smooth sphere, no glow. |
| `ember/hero_mech_wreck.glb` | Image-to-3D | Hero-scale broken industrial mech statue leaning at an angle, chunky rusted steel humanoid frame 8m tall with a missing arm and a torn open chest cavity showing amber-glowing core, thick beveled painterly matte finish. Freestanding, dramatic silhouette. | Mech intact, standing upright straight, core missing. |

---

### Menu / Podium 3D

Master files at `menu_3d/`.

| Filename | Mode | Prompt | Reject if |
|---|---|---|---|
| `menu_3d/podium_stage.glb` | Text-to-3D | Three-tier ceremony podium stage, center pedestal taller than the two flanks, chunky wooden construction with amber trim edges and a large paw-print emblem painted on the front face of the center tier, thick beveled forms. Symmetrical, freestanding. | Tiers same height, center off-center, more than 3 tiers. |
| `menu_3d/trophy_gold.glb` | Text-to-3D | Classic amber-gold championship trophy, chunky two-handled cup with a wide bowl on a tall stem, mounted on a square navy plinth base with a small emblem plate on the front, thick beveled painterly matte finish. Symmetrical, freestanding. | Handles missing, base missing, cup shallow. |
| `menu_3d/trophy_silver.glb` | Text-to-3D | Silver runner-up trophy, chunky two-handled cup with a slightly narrower bowl on a shorter stem than gold trophy, mounted on a square navy plinth base, pale silver-grey painterly matte finish. Symmetrical, freestanding. | Same size as gold, not silver. |
| `menu_3d/trophy_bronze.glb` | Text-to-3D | Bronze third-place trophy, chunky small two-handled cup on a short stem, mounted on a square navy plinth base, warm bronze-copper painterly matte finish. Symmetrical, freestanding, smallest of the three trophies. | Same size as silver, no plinth, bronze looks gold. |
| `menu_3d/confetti_cannon_cone.glb` | Text-to-3D | Small stage confetti cannon prop, chunky angled cylindrical tube 0.8m long pointing upward, mounted on a rectangular navy base with amber trim, thick beveled forms. Freestanding, symmetrical. | Cannon horizontal, base missing, tube skinny. |

---

### Priority order Sam should generate in

Meshy credits are precious — front-load anything that unblocks multiple phases.

1. **Shared kit — ALL 13 rows.** Unlocks every track.
2. **grand_meadow — all 8 rows.** Phase 1 pipeline proof.
3. **menu_3d — podium + 3 trophies.** Unblocks Bundle 2 (Podium screen).
4. **speedrome — 7 rows.** Phase 4A (contrasting stadium geometry).
5. **frostfang — 8 rows.** Phase 4B (alpine palette shift test).
6. **shores — 7 rows.** Phase 6 opener.
7. **starlight — 7 rows.** Phase 6 (emissive stress test).
8. **canyon_coil — 8 rows.** Phase 6 close (Image-to-3D heavy).
9. **bramble — 8 rows.** Phase 7 (toughest prompt round).
10. **pinwheel — 7 rows.** Phase 7.
11. **ember — 7 rows.** Phase 7 close (hero-heavy).

**GRAND TOTAL: 88 unique Meshy prompts across shared kit + 9 tracks + menu.**

---

### Re-roll fix template

If Meshy misses after 4 candidates, append ONE clause in priority order:

1. Silhouette wrong → **" More chunky low-poly, simpler silhouette, unified single form, remove all small surface detail, exaggerate the primary shape."**
2. Palette off → **" Strictly navy #0F1E3A, amber #FFB020, green #2FB068 palette only, no other colors, matte painterly finish, no shine, no metallic highlights."**
3. Over-detailed → **" Very low polygon count, large flat faceted planes, no micro-detail, no fine textures, big readable shapes only."**
4. Wrong proportions → **" Chunky cartoon proportions, thick beveled edges, exaggerated volume, oversized primary feature, small base."**
5. Multiple disconnected pieces → **" Single unified freestanding object, one solid form, no floating parts, all elements connected to a common base."**
6. Meshy adds unwanted background → **" Transparent background, no ground plane, no plinth, no scenery, isolated prop only."**
7. Text-to-3D failing 3 rolls → switch to Image-to-3D with a Higgsfield Seedream 3/4-view reference sheet.

Two stacked fixes still failing → log the miss to `_meetings/inbox/` with a screenshot. Clover rewrites from scratch.
