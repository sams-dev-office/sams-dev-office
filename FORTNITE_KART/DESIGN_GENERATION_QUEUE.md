# DESIGN GENERATION QUEUE — Fortnite-of-Karts initiative
**Rule (Sam's standing order):** NOTHING here gets generated until Sam fires it or says go. This file is the list + ready-to-run prompts. Status column is Sam's to edit: `[ ] pending · [GO] generate · [NO] rejected · [DONE artifact-path]`.
**Art direction (canon):** realistic environments, cartoon characters. Item/prop GLB budget: ≤15k tris, 1024 textures, nose = −Y in Blender ⇒ −Z in Godot (g89 convention). House prompt style follows `PROMPTS_acorn_projectile_animal_kart.md`.

---

## A — Supports the g92 test build (nice-to-have; code ships with placeholders)

| # | Status | Asset | Why | Pipeline |
|---|---|---|---|---|
| A1 | [ ] | Boost-pad chevron decal texture | g92 revives boost pads; code ships an emissive strip placeholder | image gen → texture |
| A2 | [ ] | Slipstream wind-streak sprite sheet | draft feedback VFX (code ships without VFX; boost flames still fire) | image gen → additive sprite |

**A1 prompt:** "Seamless road decal texture, top-down orthographic: three bold forward-pointing chevron arrows, hot amber-orange emissive core with subtle cyan edge glow, on transparent background, worn asphalt-contact edges so it sits on realistic tarmac, crisp vector-like shapes, game-ready 1024x1024, PNG with alpha. Style: realistic racetrack signage paint, slightly weathered, NOT cartoon."
**A2 prompt:** "Sprite sheet 4 frames, additive-blend wind speed-streaks: thin horizontal white-to-transparent motion lines with faint cyan tint, varying lengths, black background (for additive), subtle turbulence curl on tails, 1024x256 strip, energetic but readable at small size. RULE: RGB fades fully to black at streak ends (additive-safe, no white squares)."

## B — Stage 3 items (AFTER Sam's g89-g91 drive gate)

| # | Status | Asset | Why | Pipeline |
|---|---|---|---|---|
| B1 | [ ] | "Magpie Drone" GLB (our UFO analog: hovers over 1st place, steals speed) | KRD UFO/EMP counterplay pair — decision D2/St.3 | Meshy/3D → GLB |
| B2 | [ ] | "Air Horn Blast" GLB (counter-item that pops the Magpie) | the EMP half of the pair | Meshy/3D → GLB |
| B3 | [ ] | Double item box variant (visual distinct from single) | MK8D double-box pattern | Blender edit of existing box |

**B1 prompt:** "Cartoon magpie character as a tiny mischievous drone-bird hybrid, glossy black-and-white feathers with iridescent blue wing tips, little propeller beanie hat, grabby claws extended downward, big scheming eyes, stylized cartoon proportions (big head), T-pose-free static hover pose, clean topology game asset, ≤15k tris, single 1024 texture. Front of body faces −Y axis."
**B2 prompt:** "Cartoon brass air horn with three stacked trumpet bells, comically oversized red rubber squeeze bulb, small cartoon soundwave rings sculpted as translucent shells at the mouth, chunky toy-like proportions, game-ready ≤10k tris, 1024 texture, bells face −Y axis."

## C — Stage 4 modes (Knockout + Time Trial)

| # | Status | Asset | Why | Pipeline |
|---|---|---|---|---|
| C1 | [ ] | Knockout elimination UI mock (screen design) | St.4 HUD: survivor count, checkpoint cut warning, elimination feed | image gen → UI reference |
| C2 | [ ] | Ghost kart shader look-dev reference | Time Trial ghosts | image gen → reference |

**C1 prompt:** "Game UI mockup, 16:9 HUD overlay for a cartoon-animal kart racer knockout mode: top-center survivor counter '18/24' with skull-free friendly styling, right-side vertical elimination feed showing small animal character portraits sliding out, bottom-center pulsing warning banner 'CHECKPOINT — BOTTOM 4 ELIMINATED', energetic orange/purple palette matching a night neon racetrack, readable at glance, no photorealism in UI elements, clean vector game HUD."
**C2 prompt:** "Look-dev reference render: translucent holographic ghost version of a cartoon fox character driving a kart, cool cyan-white fresnel edge glow, 40% opacity body, faint motion afterimages, on a realistic asphalt night track backdrop, single key light."

## D — Stages 5-7 track creator + featured pipeline (the moat)

| # | Status | Asset | Why | Pipeline |
|---|---|---|---|---|
| D1 | [ ] | Creator mode UI mock — "drive-to-draw" screen | ModNation on-ramp pattern (decision D2/St.6) | image gen → UI reference |
| D2 | [ ] | Creator piece palette icons (ramp, boost pad, item row, bridge, hazard) | editor toolbar | image gen → icon set |
| D3 | [ ] | Featured-track "gamertag plaque" 3D concept (trackside monument showing creator name) | Sam's gamertag-forever + ModNation statue insight | image gen concept → later Meshy |
| D4 | [ ] | "Track of the Week" ceremony key art template | weekly ritual marketing beat (Marketing Guy) | image gen |

**D1 prompt:** "Game UI mockup 16:9: track-creator mode of a cartoon-animal kart racer — a cute hamster character drives a small steamroller that paves glowing road behind it across a realistic grassy meadow, top-right minimap drawing the loop in real time, bottom toolbar with chunky friendly icons (road width, elevation up/down, undo, test-drive flag), 'AUTO-DECORATE' big friendly button, bright daylight, UI clean and toy-like over realistic environment."
**D3 prompt:** "3D concept art: a trackside stone-and-brass monument beside a realistic racetrack verge, engraved plate reading 'BUILT BY <GAMERTAG>' with a small golden cartoon kart statuette on top, warm lamplight from a nearby realistic lamppost at dusk, grass decaying naturally onto the road edge, celebratory but tasteful scale (2m tall)."
**D4 prompt:** "Key art template, wide banner: 'TRACK OF THE WEEK' headline space at top, a cartoon animal racer bursting through a ribbon on a realistic scenic track (empty name plate area bottom-right for the creator gamertag), confetti, golden-hour lighting, space reserved for logo top-left, layered composition suitable for weekly reuse with track swapped."

## E — Stage 9 signature exploration (world-swap "Clash Portals")

| # | Status | Asset | Why | Pipeline |
|---|---|---|---|---|
| E1 | [ ] | Portal ring VFX concept (race enters another world mid-race) | CrossWorlds precedent — our multi-IP "clash" fantasy | image gen concept |

**E1 prompt:** "VFX concept art: a giant shimmering ring portal spanning the full width of a realistic forest racetrack, through the ring a completely different world is visible (neon night city track), cartoon animal karts mid-jump crossing the threshold, energy ribbons peeling off the ring edges, motion-heavy composition, the two worlds' lighting clashing at the boundary."

## F — Ambient track life (Clover's memorability finding: background LIFE beats geometry)

| # | Status | Asset | Why | Pipeline |
|---|---|---|---|---|
| F1 | [ ] | Spectator critters pack concept (rabbits/birds cheering at verge) | Coconut Mall cars / CTR penguins lesson | image gen → later Meshy pack |
| F2 | [ ] | Hot-air balloon + blimp skyline props concept | cheap horizon life for all 9 tracks | image gen → later Meshy |

**F1 prompt:** "Concept sheet: 6 small cartoon woodland critters (rabbits, squirrels, birds) as racetrack spectators — waving tiny flags, holding foam paws, cheering poses, consistent cute proportions matching a cartoon fox/penguin racer cast, lined up on realistic grass verge behind a low guardrail, midday light."
**F2 prompt:** "Concept sheet: cartoon-liveried hot air balloon and small blimp with friendly animal-racing sponsor motifs, designed to read at 800m distance over realistic mountain horizon, simple bold shapes, day and night lighting variants (night = warm internal glow)."

## G — Future IP onboarding (business dev support, no near-term generation)

| # | Status | Asset | Why | Pipeline |
|---|---|---|---|---|
| G1 | [ ] | "Guest character slot" pitch sheet template (shows how ANY IP character drops onto our standard rig + kart) | vision principle 1 — the deal-closing artifact | image gen template |

**G1 prompt:** "Pitch-deck style sheet: exploded diagram of a cartoon character being fitted onto a standardized kart racer rig — silhouette placeholder character above an animal kart, arrows to swappable pieces (head, hands-on-wheel IK, seat pose, voice, stat card), clean infographic style, brand-neutral gray placeholder character, text zones marked with lorem placeholders."

---
*Compiled by Clover per meeting decision D5. Nothing above has been generated. When Sam marks [GO], run through the normal asset pipeline (image → Sam review → Meshy/Blender where 3D) and log artifacts here.*
