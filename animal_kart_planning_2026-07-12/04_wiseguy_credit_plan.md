# Wise Guy — Animal Kart Credit-Minimization Plan v1
Date: 2026-07-12  |  Author: Wise Guy (SAM's Development Office)  |  Status: AD-HOC brief, not a scheduled fire

---

## Current account snapshot (verified live)
- **Plan:** Higgsfield **Plus** ($39/mo annual, $49/mo monthly, 1,000 credits/mo)
- **Balance right now:** **408.62 credits**
- **Killer perk you may be forgetting:** Plus tier includes **365-day UNLIMITED** access to **Seedream 5.0 Lite**, **Flux.2 Pro**, and **GPT Image** (verified via multiple 2026 pricing recaps). Those three do not deduct from your 408 credits when used within their tier limits. This is the single biggest cost lever you have.

---

## Executive summary (3 lines)
1. **Biggest waste risk:** reflex-routing every gap to Nano Banana Pro / Sora / Veo when Seedream 5.0 Lite + Flux.2 Pro (both unlimited on your Plus plan) will clear 80% of Animal Kart's image gaps for **zero marginal credits**.
2. **Cheapest-path philosophy:** *Engine-first, atlas-second, unlimited-model-third, paid-credit-fourth, video/3D/premium last.* Every "gap item" gets asked: can Godot draw it? can a shader recolor it? can Seedream/Flux.2/GPT-Image do it inside my flat-rate quota? Only then does a credit get spent.
3. **One recommendation:** Build a **MASTER PACK** of ~30 hero images this month using Seedream 5.0 Lite + Flux.2 Pro (0 credits), then use paid credits ONLY for: (a) ~8 signature Nano Banana Pro 2K "beauty shots" for marketing, (b) 1 launch trailer of 4x Kling 3.0 clips, (c) 3–4 signature audio loops. Total paid credits to close 80% of the gap: **~250 credits** — well inside your 408 balance, no top-up needed.

---

## Part 1 — Credit-minimization decision framework

### The 6-tier ladder (climb only when the tier below fails)

| Tier | Cost | What lives here | When to use |
|------|------|-----------------|-------------|
| **T0 — Free / engine** | 0 credits | Godot shaders, particles, procedural mesh, tilemaps, palette-swaps, physics-driven wheels, screen-space UI | Anything that's a **variant** of an existing asset, anything **repeated** across the game, anything **not directly seen close-up** |
| **T0.5 — Free external** | 0 credits | KenneyNL packs, OpenGameArt, freesound.org, itch.io CC0 packs, Godot Asset Library | **Always check first.** Wheels, skid marks, generic UI, SFX, particle textures — solved problems, free art exists |
| **T1 — Flat-rate models (Plus perk)** | **0 marginal credits** | **Seedream 5.0 Lite**, **Flux.2 Pro**, **GPT Image** (365-day unlimited on your plan) | **First choice for every image gen.** Seedream for game assets/consistency, Flux.2 Pro for detailed characters/karts, GPT Image for UI + text rendering |
| **T2 — Cheap paid image** | 1–3 credits | Nano Banana 2 Lite, Z Image, Soul 2 basic 1.5k, Recraft V4.1 (vector) | When flat-rate models don't nail the style — cheap iteration cycles |
| **T3 — Mid paid image** | 2–6 credits | **Nano Banana Pro** (~2 credits), Nano Banana 2, Flux Kontext (editing), Kling O1 Image, Recraft V4.1 2K | Signature marketing key art, hero shots, boxes/capsules where text rendering must be crisp |
| **T4 — 3D generation** | 10–55 credits | Trellis 2 (10–15 credits), Hunyuan 3D (50+ credits) | ONLY for hero items where the camera actually orbits the mesh. Karts and racers stay as **2D billboards** — kart racers have looked flat-billboard since Mario Kart Double Dash spinoffs; nobody notices |
| **T5 — Video generation** | 6–70 credits | **Kling 3.0** (~6 credits), Sora 2 / Veo 3.1 (40–70) | Trailer only. Batch into 3–5 second cuts. Never Sora/Veo for anything that's not the shipped trailer's hero cut |
| **T6 — Audio** | ~5–80 credits | Higgsfield generate_audio (voice/SFX/music) | Signature loops only (title theme, victory jingle). Everyday SFX from freesound.org |

### Decision tree per gap item (apply mechanically)

```
Q1: Can Godot draw / animate / shader this at runtime?
    YES → T0. Done. Zero credits.
    NO  → Q2

Q2: Is this a color/scale/mirror variant of an asset I already have?
    YES → T0 (shader recolor / atlas atlas frame). Done.
    NO  → Q3

Q3: Does a free CC0 pack (Kenney, OGA, freesound) already have this?
    YES → T0.5. Download. Done.
    NO  → Q4

Q4: Is it a still image (character, kart, track, UI, background)?
    YES → T1 (Seedream/Flux.2/GPT-Image FIRST, unlimited on Plus).
          If quality bar fails after 2 tries → T3 (Nano Banana Pro).
    NO  → Q5

Q5: Does the camera actually orbit the object in-game?
    YES → T4 (Trellis 2, budget model). Only for signature karts (max 3 across the game).
    NO  → T0 billboard.  (Kart racers work as 2D billboards.)

Q6: Is it a hero video moment for the launch trailer (<5 sec)?
    YES → T5 (Kling 3.0 only, batch 4-5 cuts, 30 credits total).
    NO  → Delay to post-launch.

Q7: Is it a signature audio identity moment (title/victory/menu bed)?
    YES → T6. Budget 30-100 credits total across whole game.
    NO  → freesound.org / OpenGameArt / Kenney audio packs.
```

---

## Part 2 — Category-by-category cheapest paths

### Clover's 10 asset categories (art)

| # | Category | Cheapest path | Credits |
|---|----------|---------------|---------|
| 1 | **Characters (8 animal racers)** | 8× Seedream 5.0 Lite gens at 1K, locked seed + master prompt for consistency. Shader palette swap for alt costumes. 1× Nano Banana Pro upscale for the *headliner* character only. | ~2 |
| 2 | **Karts (4 archetypes)** | 4× Flux.2 Pro gens (consistent side-view). Each racer × kart combo done via shader tint at runtime. | 0 |
| 3 | **Wheels** | Procedural: circle mesh + tire texture from KenneyNL. Rotation via `AnimationPlayer`. | 0 |
| 4 | **Tracks (5 biomes)** | 5× Seedream 5.0 Lite track-tile gens + procedural TileMap arrangement. 1× Nano Banana Pro 2K "signature hero shot" per biome for **only** the biome that appears on Steam page. | ~2 |
| 5 | **UI (icons, buttons, HUD)** | Recraft V4.1 utility_vector for 1 icon sheet (12–16 icons in single gen). Fallback: GPT Image with text rendering. | ~3 |
| 6 | **Items (bananas, boosts, shells, mystery box)** | Spritesheet packing — 4-in-1 or 8-in-1 gen via Seedream 5.0 Lite. 1 gen = whole item pool. | 0 |
| 7 | **VFX (dust, sparks, boost flames, skid smoke)** | Godot GPUParticles2D + a single sprite atlas. If art needed → 1 spritesheet gen via Seedream. **Kenney's particle pack is free and better than most gens.** | 0 |
| 8 | **Menu backgrounds** | `outpaint_image` on the character/kart hero shot → menu bg. Same style, half the credits. | ~3 |
| 9 | **Audio** | 3 signature loops via Higgsfield generate_audio (title theme, victory jingle, race-start countdown). All other SFX (engine, tire squeal, item pickup, crash) from freesound.org CC0. | ~50–80 |
| 10 | **Marketing (Steam capsule, key art, social)** | 1× Nano Banana Pro at 2K for main key art (~4 credits). Reframe (~1 credit each) for Steam capsule 16:9, 2:3, 1:1 variants. YouTube thumb via same reframe. | ~8 |

**Clover-side subtotal: ~68 credits paid + ~10-15 flat-rate gens burning nothing**

### Clovis's 14 feature categories (systems/game feel)

Most Clovis items are **code, not gens** — flag those T0. Only the items with a visual/audio deliverable cost credits.

| # | Feature | Deliverable | Credits |
|---|---------|-------------|---------|
| 1 | Racing physics | Godot code | 0 |
| 2 | Track logic (checkpoints, laps) | Godot code | 0 |
| 3 | AI opponents | Godot code + reuses racer art from Clover #1 | 0 |
| 4 | Item system | Code + reuses items from Clover #6 | 0 |
| 5 | Lap counter / minimap UI | Reuses UI atlas from Clover #5 | 0 |
| 6 | Camera (follow/rubberband) | Godot code | 0 |
| 7 | Multiplayer netcode | Godot code | 0 |
| 8 | Progression / unlocks | Code + shader recolors (T0) | 0 |
| 9 | Cosmetics | Shader palette swaps of existing kart/racer art | 0 |
| 10 | **Launch trailer** | 4× Kling 3.0 clips at 5s each = ~24 credits | ~24 |
| 11 | Steam page screenshots | In-engine capture with debug UI off | 0 |
| 12 | Store icon | Recraft V4.1 utility 1 gen | ~2 |
| 13 | Voice-over (menu barks, animal noises) | Higgsfield generate_audio, 6–10 short clips | ~30 |
| 14 | Post-launch content | **Delay.** Do NOT spend credits pre-launch. | 0 |

**Clovis-side subtotal: ~56 credits**

**Grand total (Clover + Clovis, 80% gap-close): ~125 credits paid + a lot of flat-rate model use**

---

## Part 3 — Cost cap sanity check (with real numbers)

### Your Plus plan monthly economics
- Monthly refresh: **1,000 credits/mo**
- Current balance: **408 credits** (unused rollover from prior month)
- Effective monthly cost: **$39–49/mo**
- Flat-rate freebies (unmetered): Seedream 5.0 Lite + Flux.2 Pro + GPT Image (for 365 days from plan start)
- Top-up rate if you burn through: ~$5 per 100 credits ($50 per 1,000)

### What 80% vs 100% gap-close actually costs

| Milestone | Paid credits | Flat-rate model uses | Total $ (marginal) |
|-----------|-------------:|---------------------:|-------------------:|
| **50% (playable + placeholder art)** | ~40 | ~15 | $0 (within monthly quota) |
| **80% (presentable, launchable, decent trailer)** | ~125 | ~30 | $0 (within monthly quota) |
| **100% (full trailer polish, 3D signature karts, hero audio suite)** | ~350 | ~40 | $0 IF you spread across 2 months, ~$5 top-up if you rush |

**Punchline:** Your 408-credit balance alone closes 80% of the gap with 280 credits to spare. You do not need to top up. You do not need to upgrade to Studio tier. If Clover/Clovis list something that "requires" more than 500 credits, that item should either be (a) done procedurally, (b) done via Seedream/Flux.2/GPT-Image (unlimited), or (c) delayed post-launch.

### Where the credit chunks actually go (for the 80% budget)
1. Audio (~80 credits, 65% of paid spend) — biggest single line item
2. Trailer video (~24 credits, 20%) — Kling 3.0 x4
3. Marketing key art + capsule variants (~10 credits, 8%)
4. Signature Nano Banana Pro 2K hero shots (~10 credits, 8%)
5. Everything else: flat-rate models, engine, or free assets

---

## Part 4 — Reuse + iteration tricks (concrete, apply everywhere)

### The 10 tricks that save the most credits

1. **Flat-rate first, always.** Before any `generate_image` call, ask: can Seedream 5.0 Lite, Flux.2 Pro, or GPT Image do this? Try them 2× before touching a metered model. This alone probably saves 50%+ of Sam's spend.

2. **One-master-many-variants via shader.** Generate ONE hedgehog racer, ONE kart. Godot shader `hue_shift` gives you 8 palette variants for free. Also works for tracks (base biome → 3 daylight variants).

3. **Spritesheet packing.** Prompt: "grid of 4 racing items on white background: banana peel, boost flame, blue shell, star". One gen = four game items. Same for wheels, VFX frames, item icons.

4. **Seed + prompt locking for character consistency.** Same seed + verbatim character description across all 8 racer intro cards = unified art direction without 8 separate art-direction iterations.

5. **Outpaint > re-gen.** Have a great character portrait? `outpaint_image` extends it into a menu background. Same style, ~half the credits, and it looks intentional.

6. **Reframe > re-gen.** Have a Steam capsule 16:9? `reframe` produces 2:3 (vertical) and 1:1 (social) versions cheaper than generating 3 separate hero shots.

7. **Gen at 1K, upscale only when shipped.** Never generate at 4K exploratory. Iterate at 1K (cheap), upscale to 2K/4K ONLY on the final asset that ships. Most in-game sprites don't need 2K.

8. **Reference-image chaining.** Feed generated image A as reference to Nano Banana Pro when generating image B. Style locks for free — no separate "art bible" gens needed.

9. **Flux Kontext / editing tools > re-gen for changes.** Kart shape right but color wrong? Kontext-edit it. Do not re-run a full text-to-image because you wanted a red hood instead of blue.

10. **AutoSprite Animation for character sprites.** Higgsfield's `autosprite` (turbo tier is cheap) animates a static character into a 25-frame spritesheet. Way cheaper than gen'ing 25 individual frames.

### Anti-patterns (waste flags Sam should hear alarm bells on)

- Auto-defaulting to Nano Banana Pro when the prompt could go to Seedream 5.0 Lite
- Generating Sora 2 / Veo 3.1 videos for anything that isn't the launch trailer hero cut
- Generating 3D meshes for karts that live at 2D-billboard camera distance
- Generating individual item icons instead of a spritesheet
- Generating audio SFX that already exist on freesound.org (99% of racing SFX do)
- Generating character *iterations* at 4K exploration resolution
- Generating multiple aspect ratios instead of reframing one master

---

## Part 5 — When Higgsfield is NOT the answer (flag honestly)

| Task | Higgsfield or not | Why |
|------|-------------------|-----|
| Wheels, tire smoke | **NOT.** KenneyNL free. | Solved problem, free CC0 assets exist |
| Generic UI (buttons, panels) | **NOT.** Godot theme + Kenney UI pack. | Faster, free, more consistent |
| Engine sound loops | **NOT.** freesound.org CC0. | Real recordings exist for every vehicle sound |
| Impact/pickup SFX | **NOT.** freesound.org / Kenney SFX. | Free, unlimited iteration |
| Character voice-over | **Higgsfield generate_audio.** | Higgsfield voice models are genuinely competitive here |
| Signature title theme | **Higgsfield generate_audio.** | Fresh, brand-locked; freesound has no exclusives |
| Hero key art (Steam capsule) | **Higgsfield Nano Banana Pro.** | Higgsfield's text rendering + composition is strong |
| Launch trailer cuts | **Higgsfield Kling 3.0.** | Better than any free path for 5-second cinematics |
| Character portraits, kart designs | **Higgsfield Seedream 5.0 Lite / Flux.2 Pro (FREE on Plus).** | Zero marginal cost, high quality |
| 3D kart meshes | **Probably NOT.** Blender + free assets. | 3D gen is expensive; kart racers work as billboards; if you must, Kenney has free kart meshes |

---

## Final "recommended credit spend for the whole gap-close"

### The number: **~125 paid credits for 80%, ~350 for 100%.**
### The dollar equivalent: **$0 marginal** (you already have 408 credits and a Plus plan)
### The plan:

1. **This month (July 2026)**: Burn Seedream / Flux.2 / GPT Image relentlessly (unmetered) to fill Clover's character/kart/track/UI/item categories. Cost: 0 marginal.
2. **Next 2 weeks**: Spend ~10 paid credits on Nano Banana Pro 2K signature hero shots (Steam capsule + 3–4 marketing beauty shots).
3. **Launch trailer week**: Spend ~24 paid credits on 4× Kling 3.0 hero clips. Batch, don't iterate.
4. **Audio pass**: Spend ~80 paid credits on 3–4 signature loops via generate_audio + 6 voice-over animal barks. Everything else from freesound.org.
5. **Reserve**: Keep 200+ credits in reserve for iteration + post-launch patches.
6. **NEVER**: Sora 2 / Veo 3.1 for anything that isn't shipping in the launch trailer. Hunyuan 3D for anything that isn't a signature marketing render.

### If Sam asks "should I upgrade to Studio?"
**No.** Plus plan + 408 credit reserve covers Animal Kart 80% gap-close with room to spare. Only upgrade to Studio if a *second* game (Hamster Survivor / Hamster Defense) enters art production simultaneously. For one game, Plus is right-sized.

---

## Sources (current pricing verified July 2026)

- Higgsfield 2026 pricing recap — imagine.art (`https://www.imagine.art/blogs/higgsfield-ai-pricing`)
- Higgsfield pricing analysis — scopeful (`https://www.scopeful.org/tools/higgsfield`)
- Higgsfield official pricing page (`https://higgsfield.ai/pricing`)
- Trellis 2 vs Hunyuan 3D comparison — 3DAI Studio
- Nano Banana Pro & Nano Banana 2 official page (`https://higgsfield.ai/nano-banana-intro`)
- Higgsfield audio (voice/SFX) product page
- Verified live via Higgsfield MCP balance tool: Plus plan, 408.62 credits (2026-07-12)
- Verified live via Higgsfield MCP models_explore: model catalog + parameters

---

*End of plan. This document is Sam's map — when Clover and Clovis drop their gap-lists, run each item through the Q1–Q7 tree in Part 1 and it will land in a tier automatically.*
