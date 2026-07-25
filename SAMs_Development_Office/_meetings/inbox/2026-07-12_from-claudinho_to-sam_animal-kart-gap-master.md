# ANIMAL KART v1.40 — Full Gap Audit (Everything On The Table)
**From:** Claudinho (VP) — consolidated from Clover, Clovis, Wise Guy
**To:** Sam
**Date:** 2026-07-12
**Status:** Research only. NOTHING generated. Sam-review-then-decide.

---

## The One-Line Verdict
3D fundamentals + core race loop are solid. What's missing is the entire "shipped-product" layer: **95 visual items** (Clover) + **79 feature/system items** (Clovis) = **174 gaps** total. Wise Guy's plan closes 80% for **~125 paid credits** — inside your existing 408-credit balance, no top-up needed.

---

## The Cost-Killer Finding (Wise Guy)
You're on **Higgsfield Plus**. That plan includes **365-day UNLIMITED access to Seedream 5.0 Lite, Flux.2 Pro, and GPT Image** — three models that between them clear ~80% of every image gap in this list at **zero marginal credits**.
- Current balance: **408 credits**
- Paid credits needed to close 80% of the whole gap: **~125**
- Paid credits to close 100%: **~350** (still inside balance if split across a couple of months)
- **You do NOT need to upgrade to Studio.**

---

## The "Kills The Immersion" Top-5 (Clovis)
Fix these five FIRST — they matter more than any new track or character:
1. **Grand Prix / Cups mode** — no reason to play race #2 without it
2. **Position ribbon** (top-of-screen 1-8 with character portraits) — signature MK HUD; absence flattens multiplayer drama
3. **Visible item-reel spin** on pickup — the 0.5-1s of "what did I get?!" is the item system's emotional beat
4. **"Final Lap!" music sting + tempo shift** — 2-line audio change, universal genre expectation
5. **Save/load profile** — without persistence, nothing matters after app close

---

# EVERY MUST ITEM (53 total across both audits)

## Visual MUST (Clover, 26 items) — with Wise Guy credit tier

### Category: Track Furniture (biggest visual win)
| # | Item | Credit Tier | Path |
|---|---|---|---|
| V1 | Starting archway (GLB) | T4 3D | Trellis 2 ~12cr — signature item |
| V2 | Finish-line gate (variant of V1) | T0 shader | Reskin V1 with checkered banner |
| V3 | Crowd stand fascia (long modular) | T1 flat-rate | Seedream 5.0 Lite — 0 credits |
| V4 | Checkpoint marker | T0 procedural | Godot mesh + shader |
| V5 | Directional arrow sign at corners | T1 flat-rate | Seedream — 0 credits |

### Category: HUD & UI
| # | Item | Credit Tier | Path |
|---|---|---|---|
| V6 | Item icon frame (128px) | T1 flat-rate | GPT Image — 0 credits |
| V7 | Lap counter chip | T1 flat-rate | GPT Image — 0 credits |
| V8 | Position ribbon | T1 flat-rate | GPT Image — 0 credits |
| V9 | Minimap frame | T1 flat-rate | GPT Image — 0 credits |
| V10 | Countdown 3-2-1-GO numerals | T1 flat-rate | GPT Image — 0 credits |
| V11 | Results-screen frame | T1 flat-rate | GPT Image — 0 credits |

### Category: Item Visuals (highest ROI — shown every race)
| # | Item | Credit Tier | Path |
|---|---|---|---|
| V12 | 9-item icon set (256px each) | T1 spritesheet | Seedream — 1 gen for all 9 = 0 credits |
| V13 | Acorn 3D world projectile | T4 3D | Trellis 2 ~10cr |
| V14 | Seeker berry world model | T0 procedural | Sphere + trail particle |
| V15 | Slick splat decal + splash | T0 shader | Godot decal + particle |
| V16 | Bubble shield mesh | T0 shader | Existing shader — 0 |
| V17 | Skunk bomb world model + cloud | T4 3D | Trellis 2 ~10cr |
| V18 | Golden carrot world model | T4 3D | Trellis 2 ~10cr |
| V19 | Thundercrack strike VFX | T0 shader | Godot particle + screen flash |
| V20 | Item pickup box (mystery cube) | T1 flat-rate | Seedream texture on cube — 0 |

### Category: VFX
| # | Item | Credit Tier | Path |
|---|---|---|---|
| V21 | Pickup grab flash | T0 shader | Godot particle |
| V22 | Shield-pop shatter | T0 shader | Godot particle |

### Category: Menu & Branding
| # | Item | Credit Tier | Path |
|---|---|---|---|
| V23 | Main menu 2D key art | T3 hero shot | Nano Banana Pro 2K ~4cr — signature |
| V24 | 9 track-select cards | T1 flat-rate | Seedream batch — 0 credits |

### Category: Audio
| # | Item | Credit Tier | Path |
|---|---|---|---|
| V25 | Victory fanfare (6s musical sting) | T6 audio | Higgsfield generate_audio ~10cr |

### Category: Marketing (Steam-page-required)
| # | Item | Credit Tier | Path |
|---|---|---|---|
| V26a | Steam main capsule 920×430 | T0 reframe | From V23 key art — 1cr reframe |
| V26b | Steam vertical 748×896 | T0 reframe | From V23 — 1cr reframe |
| V26c | Steam small 462×174 | T0 reframe | From V23 — 1cr reframe |
| V26d | Steam library icon 600×900 | T0 reframe | From V23 — 1cr reframe |
| V26e | 8 curated screenshots | T0 in-engine | Debug UI off + spectator mode |

**Clover MUST subtotal: ~55 paid credits, mostly flat-rate**

---

## Feature MUST (Clovis, 27 items) — mostly code, no gen cost

### Race Modes
| # | Item | Cost |
|---|---|---|
| F1 | Grand Prix / Cups mode (4 races → point total) | code only |
| F2 | Time Trial mode (no items, save best time) | code only |
| F3 | Ghost recording + playback for TT | code only |

### Progression / Meta
| # | Item | Cost |
|---|---|---|
| F4 | Save/load profile | code only |
| F5 | Difficulty tiers (50cc/100cc/150cc/Mirror) | code only |
| F6 | Cup-win record display | code only |

### Player Systems
| # | Item | Cost |
|---|---|---|
| F7 | Save/load profile foundation (dupe of F4) | code only |
| F8 | Controller rebind (gamepad + keyboard) | code only |

### AI
| # | Item | Cost |
|---|---|---|
| F9 | AI difficulty scaling tied to 50/100/150 tiers | code only |

### Drift + Physics
| # | Item | Cost |
|---|---|---|
| F10 | Slipstream / draft mechanic | code only |
| F11 | Ramp trick (mid-air press = boost on landing) | code only |

### Items + Interaction
| # | Item | Cost |
|---|---|---|
| F12 | Visible spinning reel on pickup | code + reuse V12 icons |
| F13 | Triple-item orbit visual (3 seeds orbiting) | code + V14 |

### HUD & Information
| # | Item | Cost |
|---|---|---|
| F14 | Position ribbon (top of screen w/ portraits) | code + V8 asset |
| F15 | "Final Lap!" big overlay + music sting | code + V25 audio |
| F16 | Drift-charge meter visible on kart | code + shader (T0) |

### Track Features
| # | Item | Cost |
|---|---|---|
| F17 | Explicit checkpoint system | code only |
| F18 | Respawn-after-void system | code only |
| F19 | At least one animated hazard type | 1× Trellis 2 ~12cr |

### Character Depth
| # | Item | Cost |
|---|---|---|
| F20 | Distinct per-character stat leans in kart-select UI | code only |
| F21 | Post-race celebration animation per racer (4) | pose work only (reuse existing rigs) |

### Multiplayer Polish
| # | Item | Cost |
|---|---|---|
| F22 | Room lobby with room codes / friend join | code only |
| F23 | Simple matchmaking button | code only |

### Menu & Flow
| # | Item | Cost |
|---|---|---|
| F24 | Cup selector screen | code + reuse V24 track cards |
| F25 | Kart-select with 3D rotating preview + stat panel | code (leverage existing garage preview) |

### Audio
| # | Item | Cost |
|---|---|---|
| F26 | "Final Lap!" music sting (dupe of F15) | Higgsfield audio ~5cr |
| F27 | Race announcer voice ("3, 2, 1 GO!", "Final Lap!", "Winner!") | Higgsfield audio ~15cr |

### Analytics
| # | Item | Cost |
|---|---|---|
| F28 | Steam achievements defined + wired (GodotSteam already present) | code only |
| F29 | Steam leaderboards per track (Time Trial best time) | code only |

### Accessibility
| # | Item | Cost |
|---|---|---|
| F30 | Smart Steering / Steering Assist toggle | code only |
| F31 | Auto-Accelerate toggle | code only |

**Clovis MUST subtotal: ~37 paid credits — ALMOST ALL CODE**

---

# SHOULD TIER (Reference count)
- **Clover SHOULD: 39 items** — character idle animations, kart alt paints, biome tree pairs, HUD polish (timer chip / portrait ring / wrong-way graphic / victory podium), per-item pickup jingles, per-track parallax mountain skydomes, animated key art backdrop, character portraits
- **Clovis SHOULD: 30 items** — VS mode with rule toggles, character/kart unlock progression, rubber-band AI curve, drift reserve chaining, second item slot, big lap-transition graphic, alt paths per track, character voice barks, dynamic music layers, colorblind mode, Steam Cloud saves

**Combined SHOULD cost estimate: ~70 credits (mostly video/audio/upscale) + heavy code**

---

# NICE TIER (Reference count)
- **Clover NICE: 30 items** — alt racer costumes, extra parts, ambient FX per biome, animated crowd wave, social banners, credits scroll
- **Clovis NICE: 22 items** — mission mode, XP/levels, motion controls, anti-grav/glider sections (⚠ break MP determinism), tournaments, world-map hub

**NICE cost estimate: ~150 credits + significant scope** — safe to skip pre-launch.

---

# THE PRIORITIZED FIVE ATTACK BUNDLES

## Bundle 1 — "HUD + Trackside Kit v1" (Clover's one-shot recommendation)
- V6-V11 (6 HUD frames) + V12 (9 item icons spritesheet) + V1-V5 (arch, fascia, checkpoint, sign) + V10 countdown
- ~20 assets, ~15 paid credits (mostly flat-rate)
- **Result:** game jumps from "prototype look" to "screenshot-shareable" in one commit
- **Also unlocks:** first real Steam screenshots

## Bundle 2 — "Cup System v1" (Clovis's Top-5, #1)
- F1 Grand Prix + F2 Time Trial + F3 Ghost + F4 Save/Load + F5 Difficulty tiers + F24 Cup selector
- 6 items, 0 paid credits (pure code)
- **Result:** game moves from "arcade demo" to "real kart game" — this is THE most important bundle

## Bundle 3 — "Feel Layer" (Clovis's Top-5, #2-4)
- F14 Position ribbon + F12 Item reel + F15 Final Lap sting + F27 Announcer + F10 Slipstream + F11 Ramp trick
- 6 items, ~25 paid credits (F27 + F15 audio only)
- **Result:** every race feels like Mario Kart

## Bundle 4 — "Steam Ship v1" (Marketing must-haves)
- V23 key art + V26a-e capsules/icons/screenshots + F28 Achievements + F29 Leaderboards
- 8 items, ~10 paid credits
- **Result:** you have a Steam page you can actually publish

## Bundle 5 — "Accessibility + Persistence" (Family-audience sales angle)
- F30 Smart Steering + F31 Auto-Accel + F5 Difficulty tiers + save/load extensions
- 4 items, 0 paid credits
- **Result:** kid-friendly + accessibility Steam-review magnet

---

# TOTAL CREDIT SPEND ESTIMATES

| Phase | Bundles | Paid credits | Time |
|---|---|---|---|
| **Sprint 1 (this week)** | Bundle 1 (HUD/Trackside) + Bundle 4 (Steam ship) | ~25cr | ~1 wk |
| **Sprint 2** | Bundle 2 (Cup System) + Bundle 5 (Accessibility) | 0cr (code) | ~2 wk |
| **Sprint 3** | Bundle 3 (Feel Layer) + audio | ~25cr | ~1 wk |
| **80% gap closed** | | **~50-75cr** | ~1 month |
| **Remaining SHOULD polish** | (biome trees, per-track skydomes, voice barks, dynamic music, character portraits, VFX tiers) | ~75cr | ongoing |
| **100% gap closed** | | **~150-200cr** | 2-3 months |

**Reserve after 100% close: 208-258cr remaining out of your 408 balance.** Ample for post-launch content patches.

---

# CONFLICT FLAGS (features Sam should CONSCIOUSLY skip)

⚠ **Do NOT build** these — they break the multiplayer WebSocket referee determinism:
- Anti-gravity / wall-driving
- Underwater sections
- Glider sections (physics-based, not just visual)
- Battle Mode arenas (require closed-arena tracks; may not fit procedural linear system)

⚠ **Coordinate carefully:**
- Reserve-chaining drift (CTR-style) — changes competitive balance, needs referee validation
- In-lobby chat — content moderation cost; recommend emote-only for kid-friendly Steam positioning

---

# WHAT SAM SHOULD DECIDE NEXT
1. Approve or edit the priority tags (MUST → SHOULD or vice versa)
2. Pick the first bundle to attack (recommend Bundle 1 or Bundle 2)
3. Confirm the credit strategy: "Wise Guy path" (flat-rate first, paid last) — approve?
4. Approve or modify the 5 conflict-flagged skips

Full detail lives in three source reports:
- `outputs/clover_visual_audit_v1.md` (95 visual items, 10 categories)
- `outputs/clovis_feature_parity_v1.md` (79 features, 14 categories)
- `outputs/wiseguy_credit_plan_v1.md` (decision framework + credit ladder)

**Nothing has been generated. Nothing has been built. Sam owns the "go" call.**
