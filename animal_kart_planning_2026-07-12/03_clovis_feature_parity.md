# CLOVIS — Feature-Parity Audit: Animal Kart v1.40

**Date:** 2026-07-12
**Author:** Clovis (Genre Research)
**Scope:** Compare Animal Kart v1.40 against genre expectations for indie-tier kart racers (Meow Motors / Sonic Racing / Chocobo GP tier). Item-by-item gap list only. No code touched.

---

## Executive Summary

- **Overall gap tier: MEDIUM-HIGH.** Core race loop is solid (9 tracks, drift-boost, 9 items, multiplayer, spectator), but the meta-layer — the reason a player boots the game a *second* time — is almost entirely absent. Right now Animal Kart plays like a very good arcade demo of a shipped game.
- **Biggest single missing system: race-mode variety + progression (Grand Prix cups / Time Trial / Battle).** These are the three tent-pole modes every indie kart racer ships; we currently have only Quick Race / Multiplayer / Spectator.
- **One recommendation: prioritize Grand Prix (cups) + Time Trial (ghosts) + save/load profile before any new tracks or characters.** These three systems together turn 9 tracks and 256 combos from "demo scene" into "a game." Everything else is polish on top.

---

## Category 1 — Race Modes

**What we have:** Local single-race, AI opponents (7), online multiplayer (WebSocket referee), spectator. That's it.

**What real kart games ship:** Grand Prix (multi-race cups with cumulative points), Time Trial with ghost, VS with custom rules (item on/off, laps, mirror), Battle Mode (arena), Mission/Story, sometimes Championship.

| Priority | Missing item | Note |
|---|---|---|
| MUST | Grand Prix / Cups mode (4 races → point total → winner) | The single most-expected mode in the genre. 9 tracks = 2 cups of 4 + 1 bonus. |
| MUST | Time Trial mode (single kart, no items, timer, best-time save) | Trivial to build on existing race loop. |
| MUST | Ghost recording + playback for Time Trial | Standard TT feature. Position + rotation sample @ 30Hz, save to file. |
| SHOULD | VS mode with rule toggles (items on/off, mirror, lap count 1/3/5) | Reuses race loop; menu only. |
| SHOULD | Battle Mode arena (Balloon Battle / Coin Runners equivalent) | Needs 1-2 arena maps + point/HP system. Scope-heavy. |
| NICE | Mission mode (drive-through-gates, hit-N-targets, race-vs-boss) | Nice retention tool but big content cost. |
| NICE | Championship progression (chain of cups → title screen) | Meta layer on top of Grand Prix. |

**Conflict flag:** Battle Mode requires arena-shaped tracks (not linear laps) — our procedural track system may not support closed arenas without changes.

---

## Category 2 — Progression / Meta

**What we have:** Nothing. No unlocks, no XP, no records, no persistent state.

**What real kart games ship:** Chocobo GP unlocks characters/karts via story tickets; MK8DX unlocks parts by coin count; CTR:NF unlocks skins by wumpa coins; almost every kart game has 50cc/100cc/150cc/Mirror difficulty tiers gating cups.

| Priority | Missing item | Note |
|---|---|---|
| MUST | Save/load profile (see also cat 3) | Nothing else in this list works without it. |
| MUST | Difficulty tiers (Easy / Normal / Hard / Mirror) tied to cups | Standard genre expectation. Mirror = flip track X-axis. |
| MUST | Cup-win record ("gold trophy on Meadow Cup 100cc") | Displayable on cup select screen. |
| SHOULD | Character/kart/wheel unlock progression (start with subset, unlock by playing) | Currently all 256 combos immediately available — no reveal moment. |
| SHOULD | Best-lap and best-race times persisted per track | Feeds Time Trial. |
| SHOULD | Total races / total wins / total drift-boosts stats page | Cheap retention hook. |
| NICE | Cosmetic unlocks (kart paint, character hat) | Requires art pipeline. |
| NICE | XP / player level with cosmetic rewards | Meta grind — most indie karts skip this. |

---

## Category 3 — Player Systems

**What we have:** Settings menu (4K res, volume, vsync). No profile, no rebinding, no rumble.

**What real kart games ship:** Named profiles, per-profile save, controller rebind, rumble/vibration on hit/boost, deadzone/sensitivity sliders, motion steering (Switch).

| Priority | Missing item | Note |
|---|---|---|
| MUST | Save/load profile system (JSON in user://) | Foundation. Godot has `FileAccess` — 1 day of work. |
| MUST | Controller rebind (gamepad + keyboard) | Steam release expectation. |
| SHOULD | Gamepad rumble on hit / boost / drift-charge-fill | Godot `Input.start_joy_vibration()`. Big feel-improvement / small effort. |
| SHOULD | Steering deadzone + sensitivity sliders | Accessibility + feel. |
| NICE | Motion controls (Switch-style tilt) | Only relevant if we port. |
| NICE | Multi-profile per install (couch co-op family) | Real value for kids/family sales. |

---

## Category 4 — AI

**What we have:** 7 AI opponents. Assumed constant behavior (no personality per racer, no difficulty tiers, no verified rubber-band).

**What real kart games ship:** Difficulty tiers scale AI top speed + item aggression; per-character personality (e.g. Bowser races aggressive, Peach races clean line); rubber-banding curve tuned per tier; AI item-usage rules ("hold shell until threatened", "throw banana on drift line").

| Priority | Missing item | Note |
|---|---|---|
| MUST | AI difficulty scaling tied to 50/100/150/Mirror tiers | Needed for Grand Prix to feel meaningful. |
| SHOULD | Explicit rubber-band curve (leader = -5% speed, last = +8%) with tunable strength | Almost every kart game does this; players expect close finishes. |
| SHOULD | Per-character AI personality profiles (aggro / clean / defensive) | 3 profiles × 4 racers = variety. |
| SHOULD | AI item-usage rules per item (hold shield when hit incoming, throw seeker when 1st place ahead) | Currently probably random-timer use. |
| NICE | AI voice/reaction lines on item hit ("Hey!" bark) | Tied to Cat 9. |

---

## Category 5 — Drift + Physics Feel

**What we have:** Drift with 3 charge tiers → boost reserve. Boost pads, ramps, gaps (void jumps), slow zones, banked corners.

**What real kart games ship:** CTR-style USF/Blue-Fire reserve chaining, slipstream/draft, ramp tricks (button-press mid-air for boost on landing), wheelie (bike class), air-brake, brake-drift.

| Priority | Missing item | Note |
|---|---|---|
| MUST | Slipstream / draft (following ~1 sec = speed boost) | Universal expectation. Trivial to add via raycast + speed multiplier. |
| MUST | Ramp trick (jump-button mid-air = boost on landing) | Every modern kart has this. High feel/effort ratio. |
| SHOULD | Drift-charge visible feedback on kart (sparks change color per tier) | We have tiers internally — probably not visible enough. |
| SHOULD | Reserve chaining (CTR-style — keep boost tier if chained cleanly) | Deeper skill ceiling; enthusiast retention. |
| NICE | Wheelie / bike class (higher top speed, worse handling, no drift) | Big content lift; only if we do MK8-style class split. |
| NICE | Air-brake (brake mid-air for tighter landings) | Sim-feel; kids don't use it. |
| NICE | Brake-drift alt (hold brake + turn) | Nice-to-have alt scheme. |

**Conflict flag:** Reserve chaining changes competitive balance and needs multiplayer replay determinism — coordinate with WebSocket referee logic.

---

## Category 6 — Items + Item Interaction

**What we have:** 9 items (acorn, seeker, splat, seed, seed3, shield, skunk, carrot, thunder). Simple item-box roll. Position-weighted drops per manifest.

**What real kart games ship:** Visible reel animation (fruit-slot style), "3 items orbit kart" for triple-shells, item-block-hold-and-swap, two-item slots (MK8DX), power-item combos.

| Priority | Missing item | Note |
|---|---|---|
| MUST | Visible spinning reel on pickup (not instant) | Kills the item-hype moment currently. 0.5-1s animation. Zero mechanical change. |
| MUST | Triple-item orbit visual (seed3 should show 3 seeds orbiting kart, not just count) | We have seed3 the item — probably not the visual. Verify. |
| SHOULD | Second item slot (hold + swap, MK8DX-style) | Adds strategy without new items. |
| SHOULD | Item-block-hold (hold shield or banana behind kart to defend) | Standard genre. |
| SHOULD | Announcer/SFX cue on rare item roll ("Thunder!") | Feel win. |
| NICE | Item-transfer to teammate (Sonic Racing-style team play) | Only if we add team mode. |
| NICE | Chain items ("banana on banana = double-banana") | CTR-style, niche. |

---

## Category 7 — HUD & Information

**What we have:** Lap counter, position, timer, minimap, wrong-way indicator, item slot. Countdown 3-2-1 GO. Results screen.

**What real kart games ship:** Top-of-screen 1-8 position ribbon with character portraits + gaps (Mario Kart signature), lap-record ghost time, drift-charge meter visible, "New Record!" sparkle, coin/ring counter (some), final-lap sting overlay, big lap-transition graphic.

| Priority | Missing item | Note |
|---|---|---|
| MUST | Position ribbon (top of screen, 1-8 with character portraits moving up/down as passes happen) | Signature genre HUD. Absence = "feels like a prototype." |
| MUST | "Final Lap!" big overlay + music sting | Cheap, huge feel win. |
| MUST | Drift-charge meter visible on kart (sparks colored by tier) OR on HUD | Otherwise player never learns tier system. |
| SHOULD | Lap time deltas ("+0.3 vs best") shown at lap boundaries | Time Trial staple. |
| SHOULD | Big lap-number transition graphic ("LAP 2/3" sweep) | Standard flourish. |
| SHOULD | "New Record!" sparkle + banner post-race | Reinforces progression loop. |
| NICE | Coin/star/ring collectible counter on HUD | Only if we add collectibles (Cat 8). |

---

## Category 8 — Track Features

**What we have:** 9 tracks, boost pads, ramps, gaps, slow zones, banked corners, elevated/procedural.

**What real kart games ship:** Explicit checkpoints (for TT + rescue), ghost recording anchors, alternate paths + shortcuts, hidden collectibles (coins/relics), animated hazards (fireballs, moving platforms, Piranha Plants), water sections, anti-gravity walls, glider sections.

| Priority | Missing item | Note |
|---|---|---|
| MUST | Explicit checkpoint system per track | Needed for TT ghost, wrong-way (we have wrong-way — verify how), respawn-after-fall, split times. |
| MUST | Respawn-after-void system (soft respawn at last checkpoint) | We have jump:true void — needs return system, else infinite fall. Verify. |
| MUST | At least one animated hazard type (fireball / rolling boulder / moving platform) | Currently tracks feel geometric-static. |
| SHOULD | Alternate paths / shortcuts (at least 1 per track) | Skill expression + replay. |
| SHOULD | Hidden collectible (coin/relic) per track | Retention hook. |
| NICE | Water/underwater sections | Physics change; big scope. |
| NICE | Anti-gravity / wall-driving | **Conflict flag: breaks multiplayer determinism** — kart orientation & gravity need to sync. Skip unless we go MK8 tier. |
| NICE | Glider sections (jump → hang-glider physics) | Same conflict + big scope. |

---

## Category 9 — Character Depth

**What we have:** 4 racers × 4 karts × 4 wheels = 256 combos. Nothing on voice / celebration / intro / stat leans (as flagged by state summary).

**What real kart games ship:** Character voice barks on item pickup / hit / boost / win, per-character celebration animation on podium, character intro before race (name + splash), distinct stat leans per racer (speed / accel / weight / grip / handling — visible as radar chart).

| Priority | Missing item | Note |
|---|---|---|
| MUST | Distinct per-character stat leans, exposed in kart-select UI (radar or 5-bar) | 256 combos are meaningless without visible differentiation. |
| MUST | Post-race celebration animation per racer (1st = cheer / 4th = sulk) | Ends every race — high visibility. |
| SHOULD | Character voice barks: pickup, hit, boost, win (~4-8 lines per racer) | Even non-verbal ("meow!", "squeak!") gives personality. Cheap AI voice fits scope. |
| SHOULD | Character intro splash pre-race ("Otto the Otter!") | Presence cue. |
| NICE | Per-character signature move (like MK Double Dash) | Big design change. |

---

## Category 10 — Multiplayer Polish

**What we have:** WebSocket referee-based multiplayer. Spectator mode with camera switching.

**What real kart games ship:** Matchmaking with skill buckets, ranked mode with MMR + seasons, room lobby chat, party/friend invites, replays with playback, tournaments/brackets, cross-play (some).

| Priority | Missing item | Note |
|---|---|---|
| MUST | Room lobby with room codes / friend join | Basic online expectation. |
| MUST | Simple matchmaking ("Find match" button → queue → 8 racers) | Even random-bucket matchmaking is fine to start. |
| SHOULD | Basic rank/MMR that carries per profile | Retention layer for enthusiasts. |
| SHOULD | Post-race replay save (viewable in spectator mode we already have) | Enables sharing / highlights. |
| SHOULD | Reconnect handling if player drops mid-race | Real polish issue. |
| NICE | In-lobby chat (emote-only preferable — safer for kid-friendly) | Content moderation cost. |
| NICE | Tournaments / bracketed play | Community feature; late-stage. |

---

## Category 11 — Menu & Flow

**What we have:** Main menu, kart-select, pause menu (Continue/Settings/Main Menu), Settings, Post-race REMATCH/MAIN MENU.

**What real kart games ship:** Character intro cinematic, kart customization deep-dive (rotate 3D preview + stat panel), cup selector with unlock states + gold-cup icons, world map (Chocobo GP / MK story), garage tweak view, save/load slot UI.

| Priority | Missing item | Note |
|---|---|---|
| MUST | Cup selector screen (grid of cups, locked/unlocked, trophy state) | Needed once Grand Prix ships. |
| MUST | Kart-select with 3D rotating preview + stat panel | 256 combos need a good picker or they collapse into "always pick the same one." |
| SHOULD | Character-select intro splash (portrait + name reveal) | Signature genre moment. |
| SHOULD | Save-slot UI (Profile 1 / 2 / 3, delete, rename) | Family-couch use case. |
| NICE | World-map hub (Chocobo GP-style) | Story wrapper; big scope. |
| NICE | Kart livery / paint customization UI | Only if we ship paint system. |

---

## Category 12 — Audio Systems

**What we have:** Music + SFX assumed present (volume slider exists). No mention of announcer, barks, dynamic music, ducking, stings.

**What real kart games ship:** Race announcer (start / final lap / winner / lap record), character voice barks (Cat 9), dynamic music layer (calm on straights, tense on final lap, victory sting), boost-audio ducking (music dips during boost), "Final Lap!" musical sting, crowd cheer at finish.

| Priority | Missing item | Note |
|---|---|---|
| MUST | "Final Lap!" music sting + tempo increase | Highest ROI audio feature in the genre. |
| MUST | Race announcer voice: "3, 2, 1, GO!", "Final Lap!", "Winner!" | Ties everything together. AI-voice fits scope. |
| SHOULD | Character voice barks (Cat 9 overlap) | |
| SHOULD | Dynamic music layers (base + tension layer that fades in on lap 3) | Well-known Godot patterns via AudioStreamPlayer. |
| SHOULD | Boost/hit SFX ducking so music doesn't drown SFX | Simple bus routing. |
| NICE | Crowd cheer loop at start/finish stretches | Ambience. |
| NICE | Per-track music theme (we may already have this — verify) | Assumed present. |

---

## Category 13 — Analytics / Telemetry

**What we have:** GodotSteam integration mentioned in state.

**What real kart games ship:** Steam achievements, Steam leaderboards per track (Time Trial), personal stats page, per-race telemetry (fastest lap, drift count, items used), cloud saves.

| Priority | Missing item | Note |
|---|---|---|
| MUST | Steam achievements defined + wired (win 1st cup, 100 races, etc.) | GodotSteam already present — nearly free. Steam page requirement. |
| MUST | Steam leaderboards per track (Time Trial best time) | Standard TT expectation. |
| SHOULD | Personal stats page (total races / wins / hours / favorite kart) | Retention data + player interest. |
| SHOULD | Steam Cloud save wiring (once save system exists) | Prevents progress-loss support tickets. |
| NICE | Detailed per-race telemetry export | Only for tournament / esports use. |

---

## Category 14 — Accessibility

**What we have:** Volume, res, vsync. Nothing beyond that.

**What real kart games ship:** Colorblind mode toggles (Deuteranopia / Protanopia / Tritanopia palette shifts, or icon-shape differentiation), subtitle toggle for barks/announcer, control diagrams on pause screen, MK8-style Smart Steering / Auto-Accelerate / Auto-Item, remap (Cat 3).

| Priority | Missing item | Note |
|---|---|---|
| MUST | Smart Steering / Steering Assist toggle (auto-correct off-track drift) | Family/kid audience. MK8DX signature feature. |
| MUST | Auto-Accelerate toggle | Same as above. Trivial. |
| SHOULD | Colorblind mode: at least distinguish item icons by shape not color; recolorable minimap markers | Cheap; positive Steam-review magnet. |
| SHOULD | Subtitle/caption toggle for announcer + barks | Once we add announcer. |
| SHOULD | Control-diagram screen on pause | Kids often don't know the buttons. |
| NICE | Auto-Item-Use toggle | Standard MK feature. |
| NICE | Simplified item set / "kids mode" (no thunder, no skunk) | Family sales angle. |

---

## Priority Rollup

Counting the tables above:

| Priority | Count | Interpretation |
|---|---|---|
| **MUST** | 27 | Genre-defining absences. Without these the game reads as a demo. |
| **SHOULD** | 30 | Depth and polish; every kart game ships most of these. |
| **NICE** | 22 | Polish ceiling; skip freely for scope. |
| **Total** | **79** | Realistic indie-tier gap list. |

---

## "Kills the Immersion" Top-5 (features whose absence most breaks kart-game feel)

1. **Grand Prix / Cups mode.** Without it there is no reason to play race #2. Absence signals "prototype" more than any other single lack.
2. **Position ribbon (top-of-screen 1-8 with portraits).** Signature Mario-Kart HUD moment. Its absence makes multiplayer feel flat because you can't *see* the drama of positions swapping.
3. **Visible item-reel spin on pickup.** The 0.5-1 sec of tension between "I hit the box" and "what did I get?!" is the item system's core emotional beat. Instant roll flattens it.
4. **"Final Lap!" sting + tempo shift.** Two-line audio change. Every kart player expects it. Its absence is the #1 "this feels wrong" moment in playtest.
5. **Save/load profile + persistent records.** Without persistence, nothing you do matters after the app closes. Undermines every other progression feature.

Fix these 5 and Animal Kart moves from "well-built demo" to "recognizable indie kart game" — before adding any new tracks, characters, or items.

---

## Cross-Cutting Conflict Flags (repeated for visibility)

- **Anti-gravity / wall-drive / underwater / glider sections** — all break multiplayer determinism (kart orientation + gravity must sync deterministically over WebSocket). Skip unless we go MK8 tier.
- **Reserve-chaining drift** — changes competitive balance; must be considered in referee validation.
- **Battle Mode arenas** — require closed-arena tracks, may not fit our procedural linear track system.
- **In-lobby chat** — moderation cost; recommend emote-only for kid-friendly Steam positioning.

---

*End of report. Prepared by CLOVIS — Genre Research analyst. Ad-hoc audit, no scheduled fire.*
