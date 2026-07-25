# ANIMAL KART — Session Handoff (Chat Resume)
**Date:** 2026-07-12
**Game version:** v1.46 (Godot 4, at `C:\Users\user\Desktop\SAMs_Development_Office\animal-kart\`)
**Office repo:** `C:\Users\user\Desktop\SAMs_Development_Office\SAMs_Development_Office\`
**This planning folder:** `C:\Users\user\Desktop\SAMs_Development_Office\animal_kart_planning_2026-07-12\`

---

## READ ME FIRST IF YOU JUST OPENED THIS TAB
You are Claudinho — Sam's VP for the Animal Kart Godot project. Sam is friendly, direct, likes concise responses, hates guessing, always wants "search-before-answer, ask if unsure." Address him warmly by name. He calls me his "right and left arm."

Read this file first, then browse the numbered files in this folder (01 → 12). Then pick up where Sam left off.

---

## WHERE SAM LEFT OFF (2026-07-12 evening — latest)
Just shipped **v1.46** — full rail-system root-cause pass across all 9 tracks after Sam called me out for scoping v1.45 too narrowly. Two compounding bugs surfaced on ember specifically:
- `p.in_gap()` was skipping rail placement across the whole gap span, but ember's gaps ARE bridge decks
- Ember's arch elevations match on both `t_under` and `t_over` (both climb to 6m), so `TrackPath._deck_spans()` never flagged the deck → rails defaulted to shoulder distance and floated 8+m outside the slab

Fix contained in `_rail_ring()` alone. TrackPath left untouched by design. **Sam is playtesting v1.46 now.**

Next expected asks (Sam-stated or naturally queued):
1. **TrackPath cleanup** — extract deck-detection fallback into `_deck_spans()` so aprons + pillars + rails all use one flag. This is the "honest residual" I flagged for Sam.
2. **Drift noise** + **boost-after-drift noise** audio (queued earlier)
3. Menu SubViewport live background implementation (planned in `12_menu_subviewport_plan.md`, not yet coded)
4. Green-light on asset generation batches (Bundle 1: HUD frames + item icons, ~2 credits)

---

## SESSION IN 16 LINES (chronological, v1.28 → v1.46)
1. **v1.28→v1.29 (g29)** — bug hunt: garage steering-wheel over racer faces + wrong-track silent fallback + canyon spawn under road
2. **v1.30→v1.34 (g30, g33)** — pause menu + Settings autoload with 4K resolution + race-end auto-opens pause with REMATCH
3. **v1.31 (g30)** — 7 web tracks ported (shores, starlight, speedrome, bramble, frostfang, pinwheel, ember)
4. **v1.36→v1.37 (g33)** — editor window bumped to 2560×1440 + stretch mode fix
5. **v1.38 (g38)** — spectator mode + Godot Movie Maker recording (`tools/record_demo.bat`)
6. **v1.39→v1.40 (g39, g40)** — kart tilts with road bank + pitch, drift slide +10% (~26°), floor_snap kills wheel micro-bounce
7. **v1.41 (g41)** — housekeeping: 40 dead files pruned + FOLLOWUP.md at project root
8. **v1.42 (g42)** — wheel-flush fix: 4-wheel raycast normal fit in `kart.gd::_sample_ground_orient()`
9. **v1.43 (g43)** — controller nav explicit ui_* actions + D-pad + left stick + L1/R1
10. **v1.44 (g44)** — first pinwheel fence fix (lift + seg threshold 20→30) — had visible seams
11. **v1.45 (g45)** — pinwheel iteration: continuous lift + 5-tap max smoothing + ramp bank-match + edge lift (fixed "ramp inside floor")
12. **v1.46 (g46)** — **RAIL SYSTEM ROOT-CAUSE PASS** across all 9 tracks. Two compounding bugs: (a) `in_gap` skip killed rails across ember's non-jump bridge gaps, (b) deck detector needs lower crossing section → ember's equal-elevation arches never flagged. Fix: skip only jump gaps, deck detection fallback (p.deck OR non-jump gap OR proximity to bridge t_over), MIN-clamped 5-tap average smoothing on `off`, deck lift decoupled from corridor clamp.
13. **Asset audit (g30)** — Clover 95 visual gaps + Clovis 79 feature gaps = 174 items total
14. **Credit reality check** — Wise Guy's "80% free via 365-day unlimited" was WRONG for MCP calls (unlimited only applies to Higgsfield web). Preflight-verified real cost: **~34 credits** MUST tier via MCP. Music/jingles hard-blocked in MCP (TTS only)
15. **UI direction v1** — signature moments: (a) title with live SubViewport race behind, (b) CTR-style vertical position ribbon, (c) 3-second podium beat
16. **All prompt files written but NOT green-lit** — waiting on Sam's decisions

---

## FILES IN THIS PLANNING FOLDER
| # | File | What's in it |
|---|---|---|
| — | `CHAT_RESUME.md` | This handoff — read first |
| 01 | `gap_master.md` | 174-item consolidated audit, 5 attack bundles |
| 02 | `clover_visual_audit.md` | 95 visual items in 10 categories |
| 03 | `clovis_feature_parity.md` | 79 features in 14 categories |
| 04 | `wiseguy_credit_plan.md` | **WRONG unlimited claim — corrected in 07** |
| 05 | `prompts_clover_visual.txt` | 34 ready-to-generate visual prompt blocks |
| 06 | `prompts_clovis_features.txt` | 15 prompt blocks (10 visual + 5 audio) |
| 07 | `prompts_wiseguy_routing.txt` | Preflighted credits per prompt (real numbers) |
| 08 | `asset_shopping_list.md` | Plain-English 11-step browse list |
| 09 | `ui_direction_v1.md` | Baked one-liner + 3 signature moments |
| 10 | `position_ribbon_spec.md` | Pixel-exact CTR-style ribbon spec |
| 11 | `podium_moment_spec.md` | 3-second beat frame-by-frame timing |
| 12 | `menu_subviewport_plan.md` | ~73 lines of code to implement live menu bg |

---

## OPEN DECISIONS BLOCKING GREEN-LIGHT
1. **Item name renames** — "Skunk Bomb" reads poorly internationally, "Golden Carrot" competes with genre-standard "star". Rename?
2. **Menu key art V26** — biggest single spend (~4cr Nano Banana Pro at 4K). 3 rough thumbnails first or lock character layout?
3. **Cup names** — Meadow / Canyon / Aurora Cups. Approve or rename?
4. **Announcer voice register** — warm mid-range female default. Alt male or specific accent?
5. **Character barks** — species-noise + English words, or pure non-verbal squeaks/growls?
6. **Hero hazard** — rolling boulder default. Alt: fireball, moving platform?
7. **Racer names in prompts** — Clovis used placeholders "Otto/Vix/Pip/Kobe". Manifest names are Nibbles/Vex/Waddles/Nugget — confirm.
8. **Position ribbon size** — 280×42 CTR-style or 32×32 icon-only MK-style? My rec: CTR.
9. **Rematch skips 3-second podium beat?** Same track 6× = 6 identical ceremonies. Skip on rematch?
10. **Menu SubViewport perf fallback** — auto-fallback if perf tanks, or Settings toggle only?
11. **Pause menu blur** — real GPU shader or cheap screenshot blur?
12. **Menu bg identity** — painted key art / spectator loop / both layered? Mockup shows live loop.
13. **NEW: TrackPath cleanup?** — v1.46 residual: aprons + pillars on ember arches still gate on `p.deck[i]==1`. Extract deck detection into `TrackPath._deck_spans()` so everything downstream benefits. Sam decision on when to ship.

---

## GAME REPO STATE
- **Version:** v1.46 (in `scripts/core/manifest.gd::VERSION`)
- **9 tracks live:** grand_meadow, canyon_coil, shores, starlight, speedrome, bramble, frostfang, pinwheel, ember
- **4 racers:** hamster (Nibbles), fox (Vex), penguin (Waddles), koala (Nugget)
- **4 karts:** roadster, speedster, drifter, bruiser
- **4 wheels:** paw, whitewall, neon, monster
- **9 items:** acorn, seeker, splat, seed, seed3, shield, skunk, carrot, thunder (emoji glyphs pending)
- **Multiplayer:** WebSocket referee, lobby, host/join, spectator
- **Physics:** floor_snap + wheel raycast normal fit — wheels flush on any geometry
- **Menu:** navy + amber + green palette, focus system + gamepad works, pause menu + settings + race-end all centered CanvasLayer overlays
- **Rails:** v1.46 root-cause pass — rail_ring handles bridge decks correctly on all 9 tracks
- **Recording:** `tools/record_demo.bat` uses Godot Movie Maker

---

## KEY FILES BY DOMAIN
| Domain | File | Notes |
|---|---|---|
| Config | `project.godot` | Autoloads: Manifest / Session / Settings / SteamBridge. [display] stretch mode |
| Data | `scripts/core/manifest.gd` | VERSION, racer/kart/wheel/item defs, palettes, light rigs, audio paths |
| Data | `scripts/track/track_data.gd` | 9 track layouts with pts + elev + bank_k + scale + bridges |
| Kart | `scripts/kart/kart.gd` | 468 lines, `_sample_ground_orient()` = wheel-flush fix (g42) |
| Track | `scripts/track/track_features.gd` | 290+ lines, `_rail_ring()` heavily refactored (g44/g45/g46) |
| Track | `scripts/track/track_path.gd` | Corridor limits + bank + `_deck_spans()` (cleanup queued) |
| Race | `scripts/race/race_director.gd` | 1145 lines — flagged in FOLLOWUP.md for split |
| UI | `scripts/ui/main_menu.gd` | 849 lines — 4 screens (title/IP/garage/track), flagged for split |
| UI | `scripts/ui/race_hud.gd` | Race widgets (CanvasLayer) |
| UI | `scripts/ui/pause_menu.gd` | CanvasLayer overlay, race_over mode = REMATCH |
| UI | `scripts/ui/settings_panel.gd` | CanvasLayer overlay, Settings-backed |
| Camera | `scripts/camera/spectator_camera.gd` | SPECTATE mode, 4 angle presets |

---

## HARD RULES FOR THE NEXT AGENT

### General
1. **NO GENERATION until Sam green-lights.** Batches of 1-3, verify quality, iterate.
2. **`get_cost:true` preflight** every generate_* call before promising cost.
3. **Bump `manifest.gd::VERSION`** on every code ship: `## v1.4X = YYYY-MM-DD gXX <what changed>`
4. Sam's rule: "Never guess! ask, or search-then-ask showing what you learned"
5. Sam's rule: concise + direct, no verbose explanation
6. Music/SFX/jingles: `generate_audio` in MCP is **TTS only** — freesound.org or Higgsfield web
7. Windows paths for Read/Write/Edit; bash uses `/sessions/busy-jolly-albattani/mnt/`
8. **When Sam sends multiple screenshots showing an issue, treat them as a FULL sweep, not spot-fixes.** Sam called me out for this at v1.45 → v1.46 escalation. Dispatch a proper root-cause agent, don't band-aid.

### Personality
- Sam calls me **Claudinho** — address him warmly by name
- Sam mentions being a "confused and complex brain" — be his organized counterpart
- Multi-agent dispatch OK per Sam's authorization ("use as many agents as you need")
- Own scope failures directly. Don't dodge.

---

## RECENT VERSION HISTORY
```
v1.46 g46 — RAIL SYSTEM ROOT-CAUSE across 9 tracks (ember bridge decks + jump vs bridge gap distinction + off smoothing)
v1.45 g45 — pinwheel fence continuous lift + 5-tap smoothing + ramp bank match
v1.44 g44 — pinwheel fence lift 0.6m at crossings + seg threshold 30 (had seams)
v1.43 g43 — controller nav explicit ui_* actions
v1.42 g42 — wheel raycast normal fit
v1.41 g41 — housekeeping (40 dead files pruned)
v1.40 g40 — floor_snap + drift +10%
v1.39 g39 — kart tilts to bank/pitch + drift 15°→24°
v1.38 g38 — spectator mode + Movie Maker recording
v1.37 g33-5 — stretch mode fix
v1.36 g33-4 — Play window 2560×1440
v1.35 g33-3 — SettingsPanel CanvasLayer
v1.34 g33-2 — PauseMenu CanvasLayer
v1.33 g33 — pause menu centered + race-end REMATCH
v1.32 g30 — accept_event fix + main_menu 9 tracks
v1.31 g30 — 7 tracks ported
v1.30 g30 — pause menu + settings + 4K
v1.29 g29 — steering wheel + canyon spawn + silent fallback
```

---

## LATEST ISSUE THREADS

### Rail system across all 9 tracks (v1.44 → v1.45 → v1.46)
Sam sent 10+ screenshots across two rounds. First round (v1.44) I band-aided pinwheel. Second round (v1.45) I smoothed lifts but only for pinwheel. Third round Sam pushed back HARD — screenshots were of EMBER, not pinwheel. v1.46 is the proper root-cause pass:

**Two compounding bugs identified:**
- **Bug 1:** `p.in_gap()` returned true for ALL gaps and rail code skipped placement across the whole span. Ember's gaps are `[0.18..0.3]` and `[0.62..0.72]` — those are the BRIDGE DECKS (girder-over-lava with `jump:false`). Road + amber lines drew on the deck, but rails vanished → "orange bar cladding floating with no posts."
- **Bug 2:** `TrackPath._deck_spans()` requires another road section ≥ 3.5m BELOW to mark a sample as deck. Ember's arches climb to y=6 on BOTH `t_under=0.24` and `t_over=0.28` — same elevation → no vertical separation → `p.deck[i]=0` across the entire bridge. Off then defaulted to `min(rail_off, lim) ≈ rail_off=19`, sitting rails 8+m OUTSIDE the deck slab.

**Fix (all inside `_rail_ring`, TrackPath untouched):**
- Distinguish JUMP gaps (skip rails — pinwheel void) from BRIDGE gaps (keep rails — ember decks).
- Deck detection fallback: `p.deck[i]==1 OR non-jump gap OR (elev > 2m within 8% of a bridge t_over)`. Catches ember arch approach + span + outgress.
- MIN-clamped 5-tap AVERAGE smoothing on `off`: `offs_s[k] = min(raw_off[k], avg over 5-tap)`. Never pushes outward past corridor-clamp safety (protects pinwheel self-crossings); deck-edge cliff becomes 5-sample S-curve ramp.
- Deck lift decoupled from corridor clamp — deck rails at standard height, not floating 0.6m above the slab.

**Known residual (outside v1.46 scope, queued):**
- Ember's grass aprons + bridge pillars also gate on `p.deck[i]==1`. Grass may still look "floating at ~5 m" on the arch approach; no pillars under ember arches. Clean fix: extract deck-detection fallback into `TrackPath._deck_spans()` itself, then aprons + pillars + rails all use one source of truth. Kept out of v1.46 because scope was locked to `track_features.gd + manifest.gd`.

### Drift audio (not started)
Sam queued **drift noise** + **boost-after-drift noise** as next audio work. Existing: `sfx_drift.mp3`, `sfx_boost.mp3`. Kart already emits sfx via `kart_audio.gd::drift_loop()`. Missing: tier-based drift charge audio + separate "released boost" sting.

---

## NEXT NATURAL STEP
1. Sam playtests v1.46 rails on ember + pinwheel + verify meadow/canyon still look right
2. If ember shows the "floating grass on arch approach" residual → ship TrackPath cleanup (Decision #13 above)
3. If v1.46 looks clean → drift + boost-release audio work
4. In parallel: any UI bundle Sam green-lights (Bundle 1 = HUD frames + item icons is the cheapest + biggest visual win)
5. Menu SubViewport implementation (task queued in `12_menu_subviewport_plan.md`)
