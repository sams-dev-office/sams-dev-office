# ALL-OFFICE MEETING — "Fortnite of Kart Games" Initiative
**Date:** 2026-07-20 · **Chair:** VP Claudinho · **Attending:** Clovis, Clover, Neo, Money Guy, Marketing Guy, Wise Guy
**Inputs:** `RESEARCH_A_features_movement_items.md` (Clovis), `RESEARCH_B_maps_modes_reviews_ugc.md` (Clover), `AUDIT_current_state.md` (Neo), `ANIMAL_KART_VISION.md` (Sam's north star, canon)
**Mandate from Sam (CEO):** compare the top 10 kart racers against Animal Kart, decide what comes to our game, implement code-side in a reversible test build, list all design work as prompts only (zero generation), and carry the Fortnite-of-karts vision into everything.

---

## 1. THE GAP TABLE — genre vs Animal Kart today (the list Sam asked for)

Sources: Research A feature matrix + Research B modes/cameras/UGC + Neo's audit. "HAVE" = verified in repo.

| # | Feature (genre) | Top-10 status | Animal Kart today | Meeting verdict |
|---|---|---|---|---|
| 1 | Manual drift + tiered mini-turbo | Table stakes (10/10) | **HAVE** — 3 tiers [0.8/2.2/4.0s → 0.6/1.7/2.6s] + CTR tap layer w/ reserve (kart.gd) | Keep; externalize numbers (St.1) |
| 2 | Rocket start on countdown | Table stakes | **HAVE** — rev>0.6 boost / rev>0.95 wheelspin penalty | Keep; tune via JSON (St.1) |
| 3 | Ramp tricks → landing boost | 6/10 | **HAVE** — trick_window 0.2s → ramp_boost 0.8s | Keep |
| 4 | Position-weighted item odds | MK-documented pattern | **HAVE** — Manifest.ITEMS weights[8] per position | Keep; it's already our comeback curve |
| 5 | Anti-leader comeback item | 5/6 item games | **HAVE** — berry/seeker (g90) | Keep; Sam gate pending |
| 6 | Defensive shield | All item games | **HAVE** — bubble shield (g91) | Keep |
| 7 | Data-driven stats/classes | 8/10 | **HAVE** — Manifest.kart_stat (4 racers × 4 karts) | Keep; JSON override hook (St.1) — this IS the IP-onboarding surface |
| 8 | **Slipstream/draft** | MK8D/HWU2/TSR confirmed | **MISSING** | **ADOPT NOW (g92)** — pure director logic, low net risk |
| 9 | **Boost pads that work** | Universal | **BROKEN** — data exists, no Area3D on any GLB track (audit §6.4) | **FIX NOW (g92)** — it's a shipped-feature bug |
| 10 | Camera tuning/feel settings | MKW innovated mid-race adjust | **MISSING** — 0 of ~20 camera constants configurable | **ADOPT NOW (g92)** — externalize all + flag |
| 11 | Motion-comfort toggles (shake/FOV kick separate) | **NO competitor does it cleanly** (Research B P3) | MISSING | ADOPT (St.2) — cheap, real differentiator |
| 12 | Assists (smart steer / auto-accel) | MK-documented accessibility | MISSING (carrot assist is item-only) | ADOPT (St.2) |
| 13 | Item drag/hold-behind shield | MK8D confirmed | MISSING | ADOPT (St.3, after g89-g91 Sam gate) |
| 14 | Double item slot / double box | MK8D | MISSING | ADOPT (St.3) |
| 15 | Item-vs-item counterplay (UFO/EMP pair) | KRD only — cheap, sharp | MISSING | ADOPT (St.3) — design queue has concepts |
| 16 | Battle modes (5 rulesets in MK8D) | 7/10 | MISSING — one mode only (3-lap race) | ADOPT (St.4) — mode framework first |
| 17 | **Knockout/elimination race** | MKW Knockout Tour = "genre highlight"; F-Zero 99 | MISSING | **ADOPT (St.4)** — the Fortnite-shaped mode; checkpoint-elimination pattern (netcode-friendly per Research B) |
| 18 | Time Trial + ghosts | Table stakes | MISSING | ADOPT (St.4) — also the track-creator validation tool (Author Medal!) |
| 19 | **Player track creator** | HWU2 only ("best in genre"); ModNation/Trackmania playbook | MISSING — but Neo: **HIGH feasibility**, procedural builder still ships, TrackPath eats dicts at runtime | **ADOPT (St.5-7)** — our structural hook |
| 20 | Featured community track + permanent credit | Trackmania ToTD/Author Medal; Fortnite Discover | MISSING | ADOPT (St.7) — Sam's "gamertag forever" = Author Medal + plaque |
| 21 | Mid-race world swap (CrossWorlds portals) | SRC signature, best-rated new idea 2025 | MISSING | EXPLORE (St.9) — candidate signature mechanic for "IPs clashing across worlds" |
| 22 | Wall-ride / rail-grind / charge jump | MKW trio (new) | MISSING | LATER — high cost, watch adoption; don't chase gimmicks (anti-grav/TSR cut precedent) |
| 23 | Vehicle transform (land/sea/air) | SASRT/L2KD beloved | MISSING | REJECT for now — rig/art cost explodes across IP characters; violates cheap-IP-onboarding |
| 24 | Open world hub | MKW/L2KD, divisive ("mostly empty" — NYT) | MISSING | REJECT for now — scope trap; UGC is our world |
| 25 | Coins/rings speed economy | 4/10 | MISSING | LATER (St.3 option) — flag-gated experiment |
| 26 | Track gimmicks (moving hazards, alt routes) | Genre memorability driver | PARTIAL — bridges/gaps/night rigs exist; no movers | ADOPT via track pipeline + creator pieces (St.5+) |
| 27 | Team modes | TSR (cut by its own sequel) | MISSING | LATER — Race Park-style optional mode, not core |
| 28 | Rewind | MKW solo-only | MISSING | REJECT for MP; maybe creator-test tool later |
| 29 | 12-24+ player races | MK8D 12, MKW 24, FZ99 99 | PARTIAL — 8 humans + AI fill; F10 stress to 100 | Stress-test stage (St.8) before promising more humans |
| 30 | Live-tunable item odds patching | MKW patches odds openly | PARTIAL — weights in Manifest consts | ADOPT (St.1/St.3) — move to JSON |

## 2. AGENT POSITIONS (brainstorm minutes)

**Clovis (genre):** The table-stakes list is nearly covered — that surprised me; our movement core is already MK-grade in structure (tiers + tap layer + tricks + rocket start). The two loud absences a genre player feels in 5 minutes: no slipstream, and boost pads that don't fire. Fix those and the moment-to-moment reads "complete." Then stop chasing parity: MKW cutting anti-gravity and CrossWorlds cutting team play prove sequels kill even beloved gimmicks — parity features don't compound, signature systems do. Our signature should be the UGC loop, with the portal/dynamic-swap idea as the second bet to prototype cheaply. KRD's flat-stats philosophy died with it; we keep stat spread + assists.

**Clover (design):** Research B's camera finding is a gift: FOV pump + kart-lean feedback + hold-look-back is the proven trio (we have all three), and NO competitor ships clean separated motion-comfort toggles — that's a free differentiator that also widens our audience. Camera constants must become data today so Sam can feel-tune without code. For tracks: memorability comes from background LIFE (Coconut Mall cars, CTR's dancing penguins), not geometry count — our lamp/night rigs already point there; the design queue lists ambient-life assets as prompts only. Creator UX: ModNation's drive-to-draw + auto-populate is the on-ramp; LBP Karting proves removing the easy ramp kills the feature.

**Neo (code):** Everything decided today must respect: puppets-not-Kart-instances (visuals via _remote_visual_tick or EV_ events), WEB-space math, the g89 auto-grant stays until Sam's gated sweep, Edit tool banned on this mount (atomic scripted writes + gdparse), VERSION bump per visible change, git add file-by-file. Slipstream is director-side detection + boost_t grant — the boost flag already replicates in state frames, so netcode cost ≈ zero. Boost pads: data already in track_data; I spawn Area3Ds from it at director/track-build time. Camera: full rewrite of chase_camera.gd with a tuning dict, defaults byte-equal to today's literals; missing JSON = today's behavior, guaranteed. Track creator verdict stands: HIGH feasibility v1 (dict → TrackPath → strip-mesh grey-box is all live code today); the real new work is editor UI + share format + MP transfer.

**Money Guy:** The graveyard is the headline: KartRider Drift dead, LEGO 2K Drive delisting, Speedstorm on life support — all killed by monetization, none by driving quality. Vision principle 6 (cosmetics-first) is now evidence-backed policy. Revenue shape that survives: characters/cosmetics + eventual IP collab drops (Fortnite model), UGC as free content engine (Fortnite paid creators $722M cumulative — creator economy can wait, creator CREDIT cannot). Never gate creator materials behind grind (ModNation's #1 complaint). Speedstorm's 127-character roster proves the IP-mashup appetite; its 68 score proves the shop can poison it.

**Marketing Guy:** Review theme #5 is our positioning memo: "derivative-but-good" caps at ~75-83; a structural hook breaks 90 or breaks you. Our hook is player-created tracks with a weekly featured ritual — appointment content (ToTD → same-day event) beats infinite scroll, and the creator's gamertag-forever is organically shareable ("my track is in the game"). Every featured week is a content beat, a community post, and a creator who markets FOR us. Also: MKW's route-bias patch caused literal review-bombing — when we ship discovery/featuring, every algorithm change needs a same-day revert switch. Knockout mode is the clip-generator for shorts.

**Wise Guy (stack/frugality):** Approved the elevated search budget for this one-off (81 agent searches total vs the usual 5/fire — justified, it feeds a quarter of roadmap). Flagging for the record: implementation today must stay in the flag system so we never pay a re-research/re-decide cost on a revert; the master prompt carries all context forward so future fires start warm. Token-waste watch: the four near-duplicate item self-effect blocks in race_director (FOLLOWUP.md) will tax every item stage — schedule the extraction inside St.3, not as a casual refactor.

**Claudinho (VP, synthesis):** Consensus reached, no dissents. Ship order: foundation + feel-completeness today (g92), then the staged ladder below. The vision file is canon; every stage prompt must load it. Sam gates stay sacred (g89-g91 drive test pending — nothing today touches item flow or the auto-grant).

## 3. DECISIONS (ratified)

**D1 — ADOPT NOW, g92 test build (this session, all flag-gated in `assets/config/features_test.json`, reversible by flag or single revert):**
1. `FeatureFlags` autoload + config system (house loader discipline: exists → parse → type-check → defaults → push_warning, never crash; missing file = every flag off = today's game).
2. Camera tuning externalized: every chase_camera constant → `assets/config/camera_tuning.json` (defaults = current literals verbatim; includes new optional knobs: drift yaw, shake toggle, FOV-kick scale).
3. Slipstream/draft (flag `slipstream`): director-detected, config-tuned (dist/angle/hold-time/boost), grants existing boost_t → replication free via state boost flag.
4. Boost pads live on GLB tracks (flag `boost_pads_runtime`): director spawns Area3Ds from track_data boost_pads at surface_y; restores a designed-but-dead feature on all 9 tracks.
- Constraint: no edits to item logic, no removal of G89_DEBUG_AUTO_ITEM, no puppet-mirror constant changes, VERSION bump, per-file git adds.

**D2 — STAGED ROADMAP (PROMPT_FORTNITE_KART_MASTER.md, one stage ≈ one future fire):**
St.1 movement-literal extraction to JSON (verbatim values; sacred drift trio untouched numerically) + item-odds/stats JSON override hooks. St.2 camera/comfort/assist settings UI (shake + FOV-kick separate toggles — the open differentiator). St.3 item expansion after Sam's g89-g91 gate (drag-shield, double slot, UFO/EMP-style counterplay pair, odds table live-tuning; includes the 4-block extraction). St.4 mode framework at the race_track:175 seam + Knockout MVP + Time Trial & ghosts. St.5 runtime track builder core (dict loader + grey-box strips). St.6 creator UI MVP (drive-to-draw + auto-populate). St.7 share format + validation run + featured-week pipeline + permanent gamertag plaque. St.8 15-100 player stress + netcode hardening (fulfils the deferred stress-test reminder). St.9 signature-mechanic exploration: mid-race world-swap prototype (CrossWorlds precedent) — prototype before promising.

**D3 — REJECTED (with reasons on record):** open-world hub (cost + "empty world" criticism), vehicle transforms (breaks cheap IP onboarding), anti-gravity chase (cut by its own inventor), flat stats (KRD died), any pay-to-win or creator-material grind-gating (graveyard evidence), MP rewind.

**D4 — REVIEW-THEMES → POLICY:** (1) cosmetics-only monetization is permanent policy; (2) our signature = UGC featured ritual, second bet = dynamic world-swap — we do NOT ship feature-checklist parity as identity; (3) content-per-dollar solved by UGC + character drops; (4) online stability is a product: 2-instance gate before every net-touching merge, discovery-algorithm changes ship with same-day revert; (5) feel-tuning velocity (JSON everything) is how we escape the "graded vs Mario Kart" ceiling.

**D5 — VISION CARRY-FORWARD:** `ANIMAL_KART_VISION.md` at office root is canon and referenced by every future Animal Kart prompt; saved to agent memory. Design/generation requests live ONLY in `FORTNITE_KART/DESIGN_GENERATION_QUEUE.md` as prompts for Sam — zero generation without his word (standing order honored today: none run).

*Filed by Claudinho. Meeting record mirrored to `_meetings/decided/`. EOD report will reference this file.*
