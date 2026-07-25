# CLOVER — Animal Kart v1.40 Visual Audit
*Ad-hoc pass, 2026-07-12. Item-by-item MISSING list vs. real-kart-game bar.*
*Sources: Mario Kart 8 Deluxe, CTR Nitro-Fueled, Sonic Transformed, Team Sonic Racing,
Nick Kart Racers 3, Chocobo GP, Meow Motors. Cross-referenced with the repo inventory,
`race_hud.gd`, `main_menu.gd`, `track_features.gd`, and `TRACK_INSPIRATION.md`.*

---

## Executive Summary
- **State today:** 3D fundamentals are in — 4 racers, 4 karts, 4 wheels, 9 procedural tracks, working HUD, garage flow, item system. What's missing is nearly all of the "*it feels like a real product*" layer: track furniture (crowd stands, arch, checkered gate, signage), race-side polish (position ribbons, portraits, victory podium), item **icons** (still emoji), a menu/branding art layer, and marketing capsules.
- **Biggest gap:** the race screen itself. Emoji item glyphs + label-only lap/pos/timer read as programmer-art; every reference game leads with an item-icon frame, a portrait ring, and a laid-out ribbon HUD. Fix the race HUD frame + a starting archway + crowd stands and the game jumps a full tier of perceived polish.
- **One recommendation:** batch a **single "HUD + Trackside Kit v1"** Higgsfield pass — 9 item icons, 4 HUD frames (lap/pos/item/minimap), 1 archway, 1 crowd-stand fascia, 1 finish gate, 5 sign panels. That one pass moves the game from "prototype look" to "screenshot-shareable" in one commit.

---

## 1. Character Roster

**State today:** 4 racer .glb (hamster_v2, fox_v2, penguin, koala) + face PNG cards. No alt costumes, no rig for menu poses, no victory pose. Old v1 koala kept as backup.

**Gap vs. real kart:** MK8DX has 40+ racers; CTR has ~30; Meow Motors ships 10. But the interesting gap isn't count — it's **presentation**. Every reference game uses at least: a menu idle animation, a select-screen callout pose, and a victory/loss pose. We show a static turntable.

| # | Item | Description | Priority |
|---|---|---|---|
| 1.1 | Idle menu animation loop (per racer) | 3-5s tail wag / ear twitch / breath cycle on the garage turntable | SHOULD |
| 1.2 | Victory pose (per racer, 4 total) | 1-frame pose: fists up (hamster), tail-flick (fox), flipper-flap (penguin), thumbs-up (koala) | MUST |
| 1.3 | 2nd/3rd place pose | 1 shared "polite clap / small wave" pose reused for all four | NICE |
| 1.4 | Loser slouch pose | 1 shared shoulders-drop pose for last place | NICE |
| 1.5 | Character intro card (menu boot) | 4 x 2D headshot cards used on first-time boot with name callout | SHOULD |
| 1.6 | Alt costume — hamster "grease-monkey" | Overalls skin, marketing variant | NICE |
| 1.7 | Alt costume — fox "aviator" | Goggles/scarf, marketing variant | NICE |
| 1.8 | Alt costume — penguin "hi-vis vest" | Construction vest, marketing variant | NICE |
| 1.9 | Alt costume — koala "leather jacket" | Rocker skin, marketing variant | NICE |

*Note: roster stays at 4 — the alt costumes are pure marketing/screenshot fuel, not new racers.*

---

## 2. Kart Bodies / Customization

**State today:** 4 kart .glb (roadster, speedster, drifter, bruiser_v2) with PBR + normals. One paint scheme each. No decals, no owner emblem.

**Gap vs. real kart:** MK8DX puts the driver's emblem on the kart's "8" panels; CTR has multiple paint jobs per kart body. Ours ship one look each.

| # | Item | Description | Priority |
|---|---|---|---|
| 2.1 | Paw-print emblem decal | Reusable transparent PNG, applied to hood + sides of all 4 karts | MUST |
| 2.2 | Racer-color paint palette per kart | 4 alt tints per body (16 total) driven by shader color-swap — no new GLB | SHOULD |
| 2.3 | Kart card art refresh | Current cards are 3/4 kart renders; consider "hero angle" front-3/4 art for capsule use | SHOULD |
| 2.4 | Bumper/spoiler decal set | 4 small hood decals (paw, gum-leaf, stars, bolts) as swappable stickers | NICE |
| 2.5 | Number plate on tail | Auto-generated "01/02/03/04" plate texture, per grid position | NICE |
| 2.6 | Kart underlight glow | Per-kart neon underglow color (matches racer palette) — shader work, no new asset | NICE |

---

## 3. Wheels + Kart Parts

**State today:** 4 wheel .glb (paw, whitewall, neon, monster) with PBR. No glider, no undercarriage part, no accessory slot.

**Gap vs. real kart:** MK8DX has 15 gliders and 22 tires — the glider is the third customization pillar. Sonic Transformed adds transformation modes (boat / plane). We have none of that.

| # | Item | Description | Priority |
|---|---|---|---|
| 3.1 | Glider set (4) | Paper-plane, leaf-glider, umbrella, jet-wing — deploys off ramps, reuses ramp code | SHOULD |
| 3.2 | Underglow tray part | Small chassis-underside GLB with neon strip — parts-picker slot #4 | NICE |
| 3.3 | Extra wheel style — rally-knobby | 5th wheel option for cross-country tracks (bramble, canyon) | NICE |
| 3.4 | Extra wheel style — chrome-spoke | 5th style for showroom/night tracks | NICE |
| 3.5 | Boost-vent tailpipe part | Small tailpipe accessory that fits any kart's rear | NICE |

*Gliders would need Higgsfield generation. Wheels are 3D so they'd need a proper GLB pass.*

---

## 4. Track Visuals

**State today:** road/kerbs/rails procedural (FastNoiseLite), banded trees/rocks/palms/stars, procedural sky rigs, ramp wedges + boost pads. `track_features.gd` builds guardrails/ramps/pads/zones/start line. NO GLB props for any track theme, NO crowd, NO arch, NO signage, NO parallax background.

**Gap vs. real kart:** This is the biggest visual gap in the game. Every reference title *celebrates the corner and start line* with dense trackside detail: CTR's Viking village, Polar Pass; Team Sonic's crowds; MK8DX's giant banner archways. Ours has quiet procedural props.

| # | Item | Description | Priority |
|---|---|---|---|
| 4.1 | Starting archway | Modular start-line arch GLB with mounting posts, reads at 200m | MUST |
| 4.2 | Finish-line gate | Same archway but with checkered banner + "FINISH" plate variant | MUST |
| 4.3 | Crowd stand fascia (long) | Modular 4-tier stand section with painted crowd texture; tile along corner exits | MUST |
| 4.4 | Crowd stand fascia (short) | 2-tier version for straights, low fill | SHOULD |
| 4.5 | Checkpoint marker | Simple lit gate / arrow-column, placed every ~250m | MUST |
| 4.6 | Directional arrow sign | Chunky yellow arrow panel on a post, mounted at corner apexes | MUST |
| 4.7 | Distance-to-corner sign | "3 / 2 / 1" chevron panels leading into hairpins | SHOULD |
| 4.8 | Flag banner strip | Wire strung with per-track palette flags — runs along starts/finishes | SHOULD |
| 4.9 | Torch / lamp variants (2) | Meadow torch, night lamp — already called out in TRACK_INSPIRATION | SHOULD |
| 4.10 | Biome tree pair — meadow | Oak + eucalyptus GLB pair, chunky low-poly | SHOULD |
| 4.11 | Biome tree pair — canyon | Ocotillo + saguaro pair | SHOULD |
| 4.12 | Biome tree pair — frostfang | Pine + snow-clumped fir | SHOULD |
| 4.13 | Biome tree pair — bramble | Twisted-thorn + hedge blob | SHOULD |
| 4.14 | Ambient prop — meadow | Windmill / haystack / farm fence — 3 GLB set | NICE |
| 4.15 | Ambient prop — shores | Lighthouse / buoy / dock post — 3 GLB set | NICE |
| 4.16 | Ambient prop — starlight | Floating rock / crystal cluster — 2 GLB set | NICE |
| 4.17 | Ambient prop — ember | Girder rig / gas flame / smoke stack — 3 GLB set | NICE |
| 4.18 | Ambient prop — pinwheel | Big pinwheel wind spinner (animated), balloon rig | NICE |
| 4.19 | Parallax mountain skydome — 9 | Painted far-mountain silhouette per track, uses trackPalettes | SHOULD |
| 4.20 | Animated bird flock | Skinned mesh flapping loop, spawned bandwise (rare) | NICE |
| 4.21 | Animated waterfall (shores, frostfang) | Shader-scroll on a plane; no new mesh | NICE |
| 4.22 | Animated crowd wave | 2-frame flipbook on stand fascia — cheap "wave" gesture | NICE |
| 4.23 | Trackside billboard (fake sponsors) | 4 fictional in-world sponsor boards (Gum-Leaf Co., Paw Fuel, etc.) | NICE |

*Per TRACK_INSPIRATION rules: all biome trees / lamps / banners must obey the chunky-low-poly + palette-per-trackPalette rule. Nothing here duplicates existing procedural output — that layer keeps the ground and mid-field; this list is what furnishes the track.*

---

## 5. UI & HUD

**State today** (from `race_hud.gd`): text-only widgets — `LAP 1/3`, `POS 1/8`, race clock, item glyph+name, wrong-way, speedo km/h, reserve bar, procedural minimap, results VBoxContainer. Everything is a `Label` on a `CanvasLayer` — no frames, no portraits, no ribbon graphics, no victory podium.

**Gap vs. real kart:** Every reference game frames position/lap/items with graphic plates and driver portraits. Our HUD reads as debug UI.

| # | Item | Description | Priority |
|---|---|---|---|
| 5.1 | Item icon frame | 128px transparent frame with rounded corners + slot glow, wraps `item_label` | MUST |
| 5.2 | Lap counter chip | Chunky pill graphic behind `LAP x/3` (top-left) | MUST |
| 5.3 | Position ribbon | Angled ribbon behind `POS x/8` with rank-color tint (gold/silver/bronze) | MUST |
| 5.4 | Minimap frame | Rounded circular frame + track color palette dots for the 8 racers | MUST |
| 5.5 | Timer chip | Right-aligned digital clock chip with monospace font backing | SHOULD |
| 5.6 | Speedo dial (optional replace) | Semi-circle km/h gauge to replace the plain text | NICE |
| 5.7 | Reserve/boost bar frame | Painted bar frame with paw-print end caps | SHOULD |
| 5.8 | Racer portrait ring (bottom-left) | Circular portrait of YOUR racer + 3 dots showing lives/shield state | SHOULD |
| 5.9 | Wrong-way sign graphic | Chevron+text painted sign, replaces plain "WRONG WAY" label | SHOULD |
| 5.10 | Countdown 3-2-1-GO numerals | Big painted glyphs (currently uses `_flash` label text) | MUST |
| 5.11 | Position-up arrow | Animated green arrow + "+1" callout when you overtake | SHOULD |
| 5.12 | Position-down arrow | Red down arrow + "-1" callout when overtaken | SHOULD |
| 5.13 | Victory podium 3D scene | Post-race podium 3-pose scene, 3 racers on tiered pedestals + fireworks | SHOULD |
| 5.14 | Results-screen frame | Painted panel behind `results_panel` VBox with medal glyphs per row | MUST |
| 5.15 | Rematch/Menu button icons | Small paw + arrow glyphs on the two buttons | NICE |
| 5.16 | Split-screen safe layout | Already using anchors — need a `viewport_2p.tscn` variant with mirrored HUD | NICE |
| 5.17 | Pause menu backdrop art | Painted vignette + kart-silhouette watermark behind pause options | SHOULD |
| 5.18 | Settings screen graphics | Header banner + section dividers | NICE |

*Everything here is 2D / minor 3D — a single Higgsfield capsule pass can cover most of it as transparent PNGs.*

---

## 6. Item Visuals

**State today** (from `Manifest.gd`): 9 items with EMOJI glyphs: 🌰 acorn, 🍓 seeker, 🟢 splat, 🌱 seed, 🌿 seed3, 🫧 shield, 🦨 skunk, 🥕 carrot, ⚡ thunder. HUD shows the emoji directly. No confirmed world-space projectile art either — most items look like colored spheres or basic particles.

**Gap vs. real kart:** Every reference has a distinctive item icon *and* a distinctive projectile silhouette that reads at 60m. Emoji fails both bars — it reads as placeholder.

| # | Item | Description | Priority |
|---|---|---|---|
| 6.1 | Item icon set (9 x 256px) | Painted flat icons: acorn, berry, slick puddle, seed pod, triple pods, bubble, skunk, gold carrot, lightning bolt | MUST |
| 6.2 | Item roulette flipbook | 6-frame cycling animation for the item slot before it locks | SHOULD |
| 6.3 | Acorn world projectile | 3D low-poly acorn with paw-emblem tail streak | MUST |
| 6.4 | Seeker berry world model | Glowing red berry with heat-seeker sparkle trail | MUST |
| 6.5 | Slick splat decal + splash | Ground puddle decal + impact splat particle | MUST |
| 6.6 | Turbo seed pickup pod | Small seed pod that shatters into leaves on use | SHOULD |
| 6.7 | Triple seed orbit rig | 3 seed-pod meshes that orbit the kart while held | SHOULD |
| 6.8 | Bubble shield mesh | Translucent iridescent sphere shader over the kart | MUST |
| 6.9 | Skunk bomb world model + cloud | Skunk-shaped puck + green stink cloud particle | MUST |
| 6.10 | Golden carrot world model | Chunky gold carrot with radial sparkle particle | MUST |
| 6.11 | Thundercrack strike | Vertical lightning bolt VFX + brief screen flash | MUST |
| 6.12 | Item pickup box (mystery cube) | Rotating floating box on the track with paw-mark faces | MUST |

*This category alone is 12 items. Every one of them is called out by name on the HUD every race — highest ROI category after track furniture.*

---

## 7. VFX

**State today:** shaders + particles exist for boost flames, drift sparks, shield bubbles, slipstream. Working but generic. No tiered drift sparks, no per-item impact effects.

**Gap vs. real kart:** Drift tiers (blue → orange → purple sparks) are a genre standard. Impact FX per item is where kart games sell the "hit."

| # | Item | Description | Priority |
|---|---|---|---|
| 7.1 | Drift spark tier 1 (blue) | Existing sparks tinted blue | SHOULD |
| 7.2 | Drift spark tier 2 (orange) | Orange + slightly larger, existing shader | SHOULD |
| 7.3 | Drift spark tier 3 (purple) | Purple + more particles + brief screen shake | SHOULD |
| 7.4 | Boost trail refresh | Ribbon trail behind the kart during boost (not just flame at exhaust) | SHOULD |
| 7.5 | Speed lines (screen-space) | White-radial vignette lines when boosting, shader | NICE |
| 7.6 | Item cast animation (arm swing) | Skinned arm pose blend when firing an item | NICE |
| 7.7 | Respawn beam | Vertical light column + kart fade-in when respawning | SHOULD |
| 7.8 | Hit reaction spin | Full-body 360 spin sequence + stars particle when struck | SHOULD |
| 7.9 | Landing dust | Puff particle on ramp landings | SHOULD |
| 7.10 | Pickup grab flash | Bright ring pulse when snagging an item box | MUST |
| 7.11 | Shield-pop shatter | Bubble burst particle when shield absorbs a hit | MUST |
| 7.12 | Thunder-hit shrink | Kart scale-down anim for thunder-victims (Mario Kart standard) | SHOULD |

*Most are shader / particle work — no Higgsfield generation needed. Only 7.6 needs animation-frame content.*

---

## 8. Menu & Branding

**State today:** Have `logo.png` (main title logo), MenuTheme dark-navy palette, procedural garage turntable preview using existing 3D. No animated background, no character-select splash, no loading screen art.

**Gap vs. real kart:** Every reference boots into a moody backdrop (racing footage, hero art, or animated skybox). We boot into a flat navy Control.

| # | Item | Description | Priority |
|---|---|---|---|
| 8.1 | Main menu animated backdrop | Looping short clip: a kart drifting through Grand Meadow at sunset | SHOULD |
| 8.2 | Main menu 2D key art | Painted poster of all 4 racers in a hero shot (also serves as capsule) | MUST |
| 8.3 | Boot splash screen | Studio ident + game logo, 3s fade-in | SHOULD |
| 8.4 | Loading screen art | 3 rotating painted scenes with a tip line at the bottom | SHOULD |
| 8.5 | Garage stage lighting rig | Dramatic 3-point lighting on the turntable + soft floor gradient panel | SHOULD |
| 8.6 | Track-select card art (9) | Small painted illustration per track for the 3x3 track picker | MUST |
| 8.7 | Character-select portrait art (4) | Larger painted headshots for the RACER shelf | SHOULD |
| 8.8 | Kart-select turntable stage | Reflective floor tile texture behind turntable | NICE |
| 8.9 | Settings screen banner | Painted panel header (gear + racing stripes) | NICE |
| 8.10 | Credits scroll background | Painted panorama for credits scroll | NICE |
| 8.11 | Version chip refresh | Small paw-mark background for the `Manifest.VERSION` label | NICE |

---

## 9. Audio Gaps

**State today:** 4 engine loops (bruiser/drifter/speedster/generic), menu music, race music, sfx (boost, cheer, drift, hit, pickup).

**Gap vs. real kart:** Per-item pickup jingles, per-character voice cues, victory fanfare, per-biome crowd loops.

| # | Item | Description | Priority |
|---|---|---|---|
| 9.1 | Per-item pickup jingle (9) | Short 0.5s sting per item type — instantly recognizable | SHOULD |
| 9.2 | Character voice cues (4 x 4) | Grunt/cheer/hit/celebrate — 16 short one-shots total | NICE |
| 9.3 | Victory fanfare | 6s musical sting for the podium/results screen | MUST |
| 9.4 | Loser sad trombone (soft) | 3s "aww" cue for 4th+ finish | NICE |
| 9.5 | Crowd ambient loop — day | Continuous cheer bed, low-mix, for meadow/shores/pinwheel | SHOULD |
| 9.6 | Crowd ambient loop — night | Sparser, echoier bed for starlight/speedrome/frostfang | SHOULD |
| 9.7 | Crowd cheer stinger (overtake) | Short whoop when the player takes a position | NICE |
| 9.8 | Countdown 3-2-1-GO stings | 4 layered stings replacing generic beeps | SHOULD |
| 9.9 | Menu whoosh transitions | 3 stings for screen changes | NICE |

---

## 10. Marketing / One-Offs

**State today:** Just `logo.png`. No Steam capsule, no screenshots taken with intent, no GIF banner.

**Gap vs. real kart:** Steam requires MIN capsule + 5 screenshots. Wishlisting hinges on this.

| # | Item | Description | Priority |
|---|---|---|---|
| 10.1 | Steam main capsule (920x430) | Hero: all 4 racers in a group shot with logo | MUST |
| 10.2 | Steam vertical capsule (748x896) | Poster-style key art for sales | MUST |
| 10.3 | Steam small capsule (462x174) | Cropped hero + tight logo for library grid | MUST |
| 10.4 | Steam library icon (600x900) | Single-focus paw-print emblem or hamster hero | MUST |
| 10.5 | Screenshot set — 8 curated | Race action, garage, item cast, drift, night speedrome, ember bridge, minimap in-race, victory podium | MUST |
| 10.6 | 3-5s animated GIF banner | Drift-to-boost sequence for Steam description top | SHOULD |
| 10.7 | Character intro cards (4) | Painted card per racer for press kit + Discord | SHOULD |
| 10.8 | Key art poster (large) | 4k painted poster of all racers + a track vignette — reused as capsule source | MUST |
| 10.9 | Discord banner (960x540) | Community server banner variant | NICE |
| 10.10 | Twitter/X banner (1500x500) | Landscape crop of key art | NICE |
| 10.11 | YouTube thumbnail template | Reusable thumbnail with facecams-cutout of racers | NICE |
| 10.12 | Press kit one-sheet | 1-page PDF with logline, features, 3 screenshots | NICE |

---

## TOTAL COUNT

| Priority | Count | Categories with the most |
|---|---|---|
| **MUST** | 26 | Track furniture (4), UI/HUD (5), Item icons/models (10), Marketing capsules (5) |
| **SHOULD** | 39 | Track ambient, HUD polish, VFX tiers, menu art, audio |
| **NICE** | 30 | Alt costumes, extra parts, ambient FX, banners |
| **TOTAL** | **95 items** | across 10 categories |

### Higgsfield vs. reusable-3D split
- **Needs Higgsfield HD generation (~55 items):** all 2D art (item icons, HUD frames, capsule art, portrait cards, menu backdrops, track-select cards, crowd fascia texture, signage textures)
- **Needs 3D generation (~20 items):** archway, finish gate, biome trees per theme, ambient props per theme, item world-projectiles, glider set, victory podium, checkpoint marker
- **Pure shader/particle work — no generation cost (~15 items):** drift tiers, boost trail, speed lines, screen flash, item impact FX, respawn beam
- **Reuses existing 3D — pose/anim work only (~5 items):** victory poses, idle loops, hit-reaction spin, arm-swing item cast

### If you can only do ONE Higgsfield pass right now
The "**HUD + Trackside Kit v1**" bundle: 9 item icons + 4 HUD frames (lap chip, position ribbon, minimap frame, item slot) + 1 archway + 1 crowd fascia + 1 finish gate + 3 sign panels + 1 countdown numeral set = **~20 assets, ~20 credits**. Kills the "prototype look" in one commit and produces the first screenshot-shareable build.

---
*End of report — Clover.*
