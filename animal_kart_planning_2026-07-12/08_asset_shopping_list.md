# Animal Kart — Asset Shopping List
**Sam-browsable. Name + short description per item.** Grouped into 11 small steps so we approve and generate one batch at a time. **Nothing has been generated.**

Estimated total cost for everything below (via Higgsfield MCP, preflight-verified): **~34 credits** out of your 408 balance.

---

## Step 1 — Race HUD frames (the quick win)
*Every one of these is a small transparent PNG the game overlays on top of the race. This step alone kills the "prototype look."*

- **Item icon frame** — the rounded rectangle that holds whatever item you're carrying, with a soft glow around the slot.
- **Lap counter chip** — the chunky pill graphic behind "LAP 2/3" in the top-left corner.
- **Position ribbon backdrop** — angled ribbon graphic behind "POS 5/8" with gold/silver/bronze rank tint.
- **Minimap frame** — the rounded circular frame that wraps the mini track map top-right.
- **Timer chip** — small monospace-friendly plate behind the race clock.
- **Boost reserve bar frame** — painted frame around the boost meter with paw-print end caps.
- **Countdown 3-2-1-GO numerals** — the big painted 3, 2, 1, GO! glyphs that flash at race start.
- **Wrong-way sign graphic** — chevron + text painted sign for when you drive backwards.
- **Results-screen frame** — the panel behind the final standings list, with medal glyphs per row.

**Batch total:** ~1 credit (single Seedream spritesheet gen covers all 9 frames)

---

## Step 2 — Item icons (all 9 in one gen)
*These replace the emoji glyphs (🌰 🍓 🟢 etc.) in the game code. Painted 256px icons on transparent backgrounds.*

- **Acorn Shot** — brown acorn with green cap, motion streak behind it. The basic short-range projectile.
- **Seeker Berry** — glowing red berry with heat-seeker sparkle. Homes in on the racer ahead of you.
- **Slick Splat** — green oil puddle icon. Drop it behind you; opponents spin out on contact.
- **Turbo Seed** — small seed pod with speed lines. Instant boost when used.
- **Triple Seeds** — three seed pods orbiting a center point. Three-boost variant.
- **Bubble Shield** — iridescent translucent sphere. Blocks one incoming hit.
- **Skunk Bomb** — cartoon skunk silhouette with green stink cloud. *(Sam decision pending: rename?)*
- **Golden Carrot** — chunky gold carrot with radial sparkle. Rare high-value item. *(Sam decision pending: rename?)*
- **Thundercrack** — vertical yellow lightning bolt. Rare screen-wide effect.

**Batch total:** ~1 credit (single spritesheet gen)

---

## Step 3 — Menu screen art (the first-impression layer)
*What players see before they even hit PLAY.*

- **Main menu key art** — hero painting of all 4 racers (Nibbles/Vex/Waddles/Nugget) grouped together on a stylized track scene. This one image feeds the Steam page too.
- **Track select cards (9)** — small painted illustrations of each track's identity: Grand Meadow (green rolling hills), Canyon Coil (red rock spires), Shores (palm coast), Starlight (moonlit grass), Speedrome (stadium), Bramble (mud + trees), Frostfang (snow peaks), Pinwheel (pier jump), Ember (lava girders).
- **Character portrait art (4)** — larger painted headshots of each racer for the RACER shelf hover state.
- **Pause menu backdrop** — painted vignette + kart silhouette watermark that sits behind the Continue/Settings/Main Menu buttons.
- **Settings screen banner** — a small "SETTINGS" header panel (gear + racing stripes).

**Batch total:** ~10 credits (menu key art is the biggest single Nano Banana Pro spend)

---

## Step 4 — Track furniture (kills the "empty track" feel)
*3D-generated props that dress every track. Placed by code but need one master mesh each.*

- **Starting archway** — big modular start-line arch you drive under. Same design reused all tracks with palette swap.
- **Finish-line gate** — checkered banner variant of the archway.
- **Crowd stand fascia (long)** — modular 4-tier stand section with painted crowd texture. Repeated along corner exits.
- **Crowd stand fascia (short)** — 2-tier version for straights.
- **Checkpoint marker** — simple lit gate placed every ~250m. Also serves the Time Trial ghost/respawn system.
- **Directional arrow sign** — chunky yellow arrow panel on a post, marks corner apexes.
- **Distance-to-corner chevrons** — "3 / 2 / 1" panels leading into hairpins.
- **Flag banner strip** — wire strung with per-track flags, over starts and finishes.
- **Torch / lamp variants (2)** — meadow torch and night lamp variants.

**Batch total:** ~8-12 credits (3D gens are the priciest tier at ~10cr each — we may batch or use simpler procedural where possible)

---

## Step 5 — Item 3D world models (the projectiles you fire)
*When you fire an item, this is the mesh that flies through the world.*

- **Acorn projectile** — flying acorn with a small paw-emblem tail streak.
- **Seeker berry model** — glowing red berry with heat-seeker trail.
- **Slick splat decal + splash** — the ground puddle decal + the splash particle burst.
- **Turbo seed pod** — small pod that shatters into leaves on use.
- **Triple seed orbit rig** — 3 seed-pod meshes that orbit your kart while you hold them.
- **Bubble shield mesh** — translucent iridescent sphere over your kart.
- **Skunk bomb model + cloud** — the puck itself + the green stink cloud particle system.
- **Golden carrot model** — chunky gold carrot with radial sparkle particle.
- **Thundercrack strike** — vertical lightning bolt VFX + brief screen flash. *(shader work, no gen needed)*
- **Item pickup box (mystery cube)** — rotating floating box on the track with paw-mark faces. Every track has these.

**Batch total:** ~5-6 credits (mix of Trellis 2 for 3D + Seedream texture for the cube — several items can be procedural/shader)

---

## Step 6 — Character celebration poses (the emotional beat)
*Reusable poses on top of the existing 4 racer rigs. No new characters, just new expressions.*

- **Victory pose (4)** — one per racer: fists up (hamster), tail-flick (fox), flipper-flap (penguin), thumbs-up (koala).
- **2nd/3rd place clap pose (shared)** — polite clap / small wave, reused for all 4.
- **4th place loser slouch (shared)** — shoulders drop, reused for all 4.
- **Idle menu animation loops (4)** — 3-5s tail wag / ear twitch / breath cycle per racer, plays on the garage turntable.

**Batch total:** ~4 credits (Flux.2 Pro character-consistency runs)

---

## Step 7 — Position ribbon enrichments (Kills-the-Immersion #2)
*The top-of-screen 1-8 ribbon showing everyone's rank.*

- **Racer portrait chips (4)** — small circular painted portraits per character for the ribbon slots.
- **Racer intro splash cards (4)** — painted name callout cards used pre-race ("Nibbles the Hamster!") and menu boot.
- **Post-race podium scene** — 3D podium with 3 racers on tiered pedestals, fireworks in the background.
- **Position up/down arrows** — animated green up arrow + "+1" callout for overtakes, red down arrow + "-1" for being overtaken.

**Batch total:** ~3-4 credits

---

## Step 8 — VFX polish (all shader/particle work, mostly zero-credit)
*These are Godot particle systems, not gens. Listed here so you know what's coming.*

- **Drift spark tier 1 (blue)** — first-tier drift sparks. Existing shader, retint.
- **Drift spark tier 2 (orange)** — second tier, bigger particles.
- **Drift spark tier 3 (purple)** — third tier + brief screen shake.
- **Boost trail ribbon** — trail behind kart during boost.
- **Speed lines** — screen-space white radial lines when boosting.
- **Respawn beam** — vertical light column when returning after a fall.
- **Hit reaction spin** — 360° kart spin sequence + star particles when hit.
- **Landing dust** — puff particles on ramp landings.
- **Pickup grab flash** — bright ring pulse when grabbing an item box.
- **Shield-pop shatter** — bubble burst particle when shield absorbs a hit.
- **Thunder-hit shrink** — kart scale-down animation for thunder-hit racers (Mario Kart style).

**Batch total:** 0 credits (pure Godot shader/particle work — I code these directly)

---

## Step 9 — Marketing / Steam-page requireds
*Steam won't let you publish without these. Bundle them together.*

- **Steam main capsule (920×430)** — group shot of the 4 racers with logo, the big storefront image.
- **Steam vertical capsule (748×896)** — poster-style key art for sales/browsing.
- **Steam small capsule (462×174)** — cropped hero + tight logo for library grid.
- **Steam library icon (600×900)** — single-focus paw-print emblem or hero character.
- **Screenshot set (8 curated)** — in-engine captures: race action, garage, item cast, drift arc, night speedrome, ember bridge, minimap in-race, victory podium. **These are FREE — I take them in-engine with debug UI off.**
- **Animated GIF banner (3-5s)** — drift-to-boost sequence for the top of the Steam description.
- **Key art poster (4K)** — big painted poster of all racers + a track vignette. Reused as source for capsules.

**Batch total:** ~6-8 credits (mostly reframes of the same key art, one Nano Banana Pro spend at 4K)

---

## Step 10 — Audio (mostly OUTSIDE this MCP — hard block)
*Higgsfield's MCP `generate_audio` is TTS-only. Music and stingers must come from freesound.org or Higgsfield's web app (your Plus perk covers Sonilo Music unmetered on the web).*

- **Victory fanfare** — 6s musical sting on the podium/results screen.
- **Race announcer VO pack** — "3, 2, 1, GO!" / "Final Lap!" / "Winner!" / voice barks. TTS OK.
- **Character voice barks (16)** — grunt / cheer / hit / celebrate, 4 per racer. Non-verbal squeaks/growls preferred.
- **Item pickup jingles (9)** — 0.5s sting per item type, instantly recognizable.
- **Countdown 3-2-1-GO stings** — 4 layered stings replacing generic beeps.
- **Crowd cheer stinger (overtake)** — short whoop when you take a position.
- **Menu whoosh transitions (3)** — stings for screen changes.
- **Final Lap music sting + tempo shift** — the #4 Kills-the-Immersion fix.
- **Crowd ambient loop — day** — continuous cheer bed for meadow/shores/pinwheel.
- **Crowd ambient loop — night** — sparser, echoey bed for starlight/speedrome/frostfang.

**Batch total:** ~2-5 credits via MCP (VO barks only). Music routes to Higgsfield web (unmetered) or freesound.org.

---

## Step 11 — Feature-visual specifics (unlock late-stage features)
*These are the assets needed to ship Grand Prix, Time Trial, and the "real kart game" feel layer.*

- **Cup icons + selector graphics** — Meadow Cup / Canyon Cup / Aurora Cup badges + the selector screen backdrop.
- **Grand Prix banner** — big "GRAND PRIX" title panel for the mode intro.
- **Rolling boulder hazard mesh** — the one animated hazard for tracks. 3D gen.
- **Kart-select 3D preview stage** — reflective floor tile texture behind the turntable + lighting hint art.
- **Character intro splash card frame** — the painted frame around "NIBBLES!" pre-race.
- **Item roulette animation frames** — 6 painted frames of the item slot cycling before it locks.
- **Big lap-number transition graphic** — "LAP 2/3" sweep flourish between laps.
- **"NEW RECORD!" sparkle banner** — appears post-race when you beat your best time.
- **Trophy icons (gold/silver/bronze)** — for cup-win record display and Steam achievements.

**Batch total:** ~4-6 credits

---

## Quick totals per step

| Step | What | Batch cost | Priority |
|---|---|---|---|
| 1 | HUD frames | ~1cr | **MUST** (attack first) |
| 2 | Item icons (9-in-1) | ~1cr | **MUST** |
| 3 | Menu art (key art + track cards + portraits) | ~10cr | **MUST** |
| 4 | Track furniture | ~8-12cr | MUST |
| 5 | Item 3D projectiles | ~5-6cr | MUST |
| 6 | Celebration poses | ~4cr | MUST (huge feel win) |
| 7 | Position ribbon enrichments | ~3-4cr | MUST |
| 8 | VFX polish | 0cr | SHOULD (I code these) |
| 9 | Marketing capsules | ~6-8cr | MUST for Steam launch |
| 10 | Audio (MCP-only bits) | ~2-5cr | MUST (Final Lap sting, announcer) |
| 11 | Feature-visual for Grand Prix | ~4-6cr | MUST after Cup System code |
| **Total** | | **~48-60cr** | Balance after: ~350cr left |

---

## Recommended attack order (my read, Sam approves)

1. **Steps 1 + 2** — the HUD frames and item icons. Two Seedream gens, ~2 credits, kills the prototype look. Fast, low-risk, we see quality immediately.
2. **Step 3** — menu key art. This is the biggest single spend but also the biggest visual jump. We iterate on the key art thumbnails before committing to Nano Banana Pro 4K.
3. **Step 6** — celebration poses. Character work on existing rigs — massive emotional payoff for small credit spend.
4. **Step 5** — item 3D projectiles. Only after item icons are approved (they need to match).
5. **Step 4** — track furniture. Bigger 3D spend, higher stakes.
6. **Step 8** — VFX polish. I code this while gens are queued for other steps.
7. **Step 7** — position ribbon enrichments. After key art is set (portraits inherit from key art style).
8. **Step 11** — Grand Prix visuals. Only after the Cup System code ships.
9. **Step 10** — audio. Mostly non-MCP work anyway.
10. **Step 9** — marketing capsules. Last, feeds off the polished key art + in-engine screenshots.

---

*Ready when you are. Each step is approvable independently — say "green light Step X" and I generate that batch only, verify quality, iterate before moving on.*
