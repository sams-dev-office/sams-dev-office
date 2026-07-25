# MOUNTAINS, BUILDINGS & THEMATICS — ideas per track

For Claudinho / Neo / Clover / Sam. Ideas, not decisions. Sam picks.
Written 2026-07-13 alongside v1.56.

---

> ## STATUS 2026-07-13 v1.60 — PARTLY DONE, ONE THING STILL BROKEN
>
> **Done:** every track now has rock that belongs to it (real photoscans, not one shared
> procedural `cliff_rock`) — frostfang grey · canyon_coil red · grand_meadow + bramble mossy ·
> ember brown · speedrome concrete. `mountains.cap_surface` added (it was hard-coded to
> `"snow"`). Grand Meadow retuned from **a single 490 m needle standing alone in farmland**
> (`spire_ratio 0.35` on a 150–260 m base — a 2:1 spike) to **downs**: 70–160 m on a 420–780 m
> base, `spire_ratio 0`, 63 peaks. Fog was also *erasing* them: density 0.0022 over 1900 m is
> ~1.5% transmittance. Halved.
>
> **STILL BROKEN:** the downs now read as a **crumpled, pale, BARE-ROCK ridge**. The grass cap
> is not blending — `cap_surface: grass` and `snow_line: 30` are set and the material rebuilds,
> but the peaks stay rocky. The altitude/slope mask in `mat_rock_snow()` does not behave the
> way the config implies. **Do not tune numbers at it — read the mask.** It is very likely
> normalised height, not world z, in which case `snow_line: 30` means something entirely
> different from what it looks like it means. Classic house bug: the data is fine, the
> metadata lies.
>
> The mountain system is also better than this doc first assumed: it ALREADY has a second
> ring (`second_ring`, `far_ring_radius_mult`), peak clustering, and spires. The "three ridge
> rings" idea below is therefore half-built already.

## THE PROBLEM WE'RE SOLVING

**Every track currently gets the same mountains.** `mountains` in `track_env_config.json` is
one archetype: **snow-capped alpine spires** (`cliff_rock` + `snow`, 33 peaks). In Frostfang
that's correct. In **Grand Meadow it's absurd** — alpine spires with snow on them, ringing a
warm green English meadow. It reads as a skybox someone forgot to change.

Two more things make them wrong today:

- **Silhouette.** They're displaced cones. One shape, 33 times. Real ranges have a *layered*
  silhouette: a near ridge, a mid ridge, a far haze ridge — each flatter and bluer than the
  last (aerial perspective). We have one ring at one distance.
- **Distance.** Mountains belong ~1,700 m out. Closer and they loom like walls.

**Proposal: `mountains.archetype` in the config, per track.** Same mechanism as `road.surface`
("aged"/"fresh") — one word per track, and the config stays the single source of truth.

---

## MOUNTAIN ARCHETYPES

| archetype | silhouette | material | fits |
|---|---|---|---|
| **`downs`** | Low rolling hills, soft round tops, NO peaks. Hedgerow lines and dry-stone walls climbing them. Layered ridges fading to blue-grey. | grass over rock, no snow | **Grand Meadow** — the fix for the spires-in-a-meadow problem |
| **`alpine`** | Sharp spires, snow line, scree fans at the base | cliff_rock + snow | **Frostfang** (already correct) |
| **`mesa`** | Flat-topped buttes, horizontal strata bands, talus skirts | red/ochre sandstone | **Canyon Coil** |
| **`headland`** | Sea cliffs, stacks and arches, cut off at the waterline | wet grey rock + grass cap | **Shores** |
| **`caldera`** | Broad shield cones, one smoking, obsidian flows | dark basalt + ember glow | **Ember** |
| **`bramble_ridge`** | Forested ridges — silhouette is TREES, not rock | dense conifer | **Bramble** |
| **`skyline`** | No mountains: a city skyline / grandstand ring | — | **Speedrome** |
| **`floating`** | Inverted/floating rock islands, no ground contact | rock + emissive rim | **Starlight** |
| **`pinwheel`** | Terraced stepped hills, spiral terracing | pastel rock | **Pinwheel** |

**Cheap, high-value trick regardless of archetype:** three ridge RINGS instead of one — near
(~800 m, full colour), mid (~1,700 m, desaturated), far (~3,500 m, near-silhouette, fog-tinted).
Aerial perspective is what makes a landscape read as *big*. Right now everything is one depth.

---

## BUILDINGS & THEMATICS

Sam: *"we can also add some buildings or thematics."* Buildings do two jobs a mountain can't:
they give **scale** (a barn tells you how big a hill is) and they give the driver
**landmarks** — "brake at the windmill" is how humans actually learn a circuit. Every good
kart track has a memorable object at every hard corner.

**Rule: landmarks go at the CORNERS, not on the straights.** A straight needs to be readable;
a corner needs to be *memorable*. Detail in the surrounds, never on the racing line.

| track | thematic | buildings / props |
|---|---|---|
| **Grand Meadow** | English countryside, late summer | stone barn, windmill, hay bales, drystone walls, wooden 5-bar gates, a church spire on the horizon, hedgerows framing the road |
| **Frostfang** | Alpine pass | timber chalets, ski-lift pylons + cable, avalanche snow fences, a frozen chapel |
| **Canyon Coil** | Desert route | gas station, water tower, railroad crossing, billboard hoardings, mine head-frame |
| **Shores** | Coastal | lighthouse, pier, beach huts, moored boats, seawall |
| **Starlight** | Night / cosmic | neon arches, floating lanterns, observatory dome |
| **Speedrome** | Stadium | grandstands, pit lane, jumbotron, sponsor gantries |
| **Bramble** | Deep forest | logging camp, sawmill, rope bridge, ranger hut |
| **Pinwheel** | Toy / whimsy | oversized pinwheels, candy-stripe tents, a carousel |
| **Ember** | Volcanic | obsidian shrine, lava-tube arches, ruined watchtower |

**Fences deserve their own pass** (Sam asked; not started). They are not decoration — they are
the strongest **track-reading** cue a racing game has: a fence line tells you where the corner
goes *before* you can see the corner. Rough plan: fence as a *road-relative* scatter (like
vegetation but continuous), following the centreline at `keep_clear + n` metres, with gates
and gaps. Same derived-offset rule as `keep_clear` — never a typed number.

---

## HOW TO ACTUALLY BUILD THESE

- **Procedural in Blender** (mountains, fences, walls, hay bales): repeatable, config-driven,
  no asset pipeline. Preferred. `BLENDER_SHARED_KIT_BUILD.py` already has 13 procedural props
  and **has never been run** — start there.
- **Meshy** (barns, windmills, lighthouses, chalets): Claude *cannot* download asset files.
  **Sam generates them on Meshy** (~800-char prompt limit) and drops them in the folder.
  Clover writes the prompts.
- Keep them **cartoon**, not realistic: the art direction is **realistic ENVIRONMENTS +
  cartoon CHARACTERS**, and a building sits on the line between. Chunky, readable silhouettes,
  slightly stylised proportions — think Forza's world with Mario Kart's buildings.
