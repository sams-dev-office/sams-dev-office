# Animal Kart — Position Ribbon Spec v1
*Baked by Clovis + Clover, 2026-07-12. Feeds Bundle 1. Neo-implementable, zero questions.*

Design viewport: **1280×720** (Manifest v1.37, canvas_items stretch).
Palette (locked): NAVY `0x1B1F3A`, AMBER `0xE8A33D`, GREEN `0x7BC950`, RED `0xD64545`.
Rank tints: GOLD `0xFFD60A`, SILVER `0xE0E0E0`, BRONZE `0xCD7F32`.

---

## 0. Reference sweep (short)

- **Mario Kart 8 Deluxe** (Game UI Database id=83): bottom-right big rank numeral over "/12"; **no** portrait ribbon in single-player. Minimap dots serve field awareness. Rank number ~130px.
- **CTR: Nitro-Fueled** (id=492): **top-right vertical stack** of stylised portrait chips, one per racer, position ordinal beside portrait, YOU highlighted. Overtake = row slide + swap. This is our direct model.
- **Sonic Racing: CrossWorlds** (id=2241): rank number top-left large + vertical portrait stack right side. Modern glossy chips w/ soft blur backdrop.

We follow **CTR's ribbon**, painted in our navy/amber palette, sized down from CTR (theirs is ~90px wide chips at 1080p; we ship ~132×32).

---

## 1. Anchor + size

- **Container**: `Control`, anchored `top-right` (anchor_left=1, anchor_right=1, anchor_top=0).
- **Offsets from parent** (`RaceHud` CanvasLayer): `offset_right = -24`, `offset_left = -156`, `offset_top = 214`, `offset_bottom = 500`.
  - Ribbon starts at y=214 (below minimap which ends at y=206) and ends at y=500 (well above bottom HUD row at y≈664).
- **Container size**: **132×288** (8 rows × 32 tall + 7 gaps × 4).
- **Vertical stack alignment**: top; VBoxContainer with `separation = 4`.
- **Chip padding**: 8px left / 8px right / 4px top / 4px bottom (inside chip). Portrait+text row spacing 8px.

---

## 2. Chip layout (per row)

- **Chip total**: **132 × 32** (rounded rect, corner_radius = 6, NOT 12 — small-widget half-rule).
- **Row (left→right, inside 8/8/4/4 margin)**:
  - **Rank pill** "P1"…"P8": font 18px, bold, min-width 24, aligned left. Color = tint (gold/silver/bronze for 1..3, `WHITE 0xF5F5F5` for 4..8).
  - **Portrait circle**: **24 diameter**, radius 12, at x=32 inside chip (after rank). Border 1px `WHITE 0xE0E0E0` @ 0.6 alpha. Fill = racer color tint (Manifest.RACERS[i].color) UNTIL painted portrait texture ships (see §9); when texture exists, draw it circular-clipped inside the circle.
  - **Name label**: font 12px, single line, elide right, aligned left from x=64 to x=124. Color `0xF5F5F5`.
- **Background**: `StyleBoxFlat` fill NAVY `0x1B1F3A` @ alpha 0.72, corner_radius 6, no border.
- **YOU state** (chip belongs to human):
  - Background upgrades to `0x2A2F5A` @ alpha 0.90.
  - Border: **2px AMBER `0xE8A33D`**, all four sides.
  - Rank label upsizes 18→20; font weight bump (bold). **No height change** — stack integrity preserved.
- **Top-3 accent bar** (independent of YOU): a **4×32 ColorRect** hugging the chip's left edge (x=0), painted GOLD/SILVER/BRONZE. Not drawn for ranks 4..8.

---

## 3. Data binding

- **Source values (from `race_director.gd`)**:
  - `player_rank: int` → identifies which chip is YOU each frame.
  - `ai: Array[Dictionary]` where each entry has `.name`, `.rank`, `.finished`.
  - **NEW field** added to each ai dict during `_spawn_ai()` and `_spawn_net_field()`: `.racer_id: String` — the id key from Manifest.RACERS ("hamster"/"fox"/"penguin"/"koala") used for color tint + portrait swap later. (One-line addition; already computed as `racers[(i+1) % 4]` in `_spawn_ai`, just needs storing on the dict.)
- **Kart identity per chip**: chip[i].racer_id → `Manifest.racer(id).color` for tint fallback; when portrait sprites ship, look up `PORTRAITS[racer_id]: Texture2D`.
- **Update cadence**:
  - **Full rebuild**: once on `phase_changed(countdown)`, again on `phase_changed(results)` (exit).
  - **Row order + labels**: refresh on the `player_rank_changed` signal AND every 200 ms (10 hz polling belt-and-braces, cheap — 8 rows).
  - **Overtake callouts**: fire on signal only (never poll).
- **Signal wiring — 2 new signals on RaceDirector**:
  - `signal player_rank_changed(new_rank: int, old_rank: int)` — emit inside `_rank_all()` after `player_rank = i + 1` when value differs from prior.
  - `signal overtake_happened(mover: String, from_rank: int, to_rank: int)` — emit inside `_rank_all()` when any racer's rank changes; ribbon uses only entries where `mover == "player"` OR `to_rank <= 3`.

---

## 4. Animation

- **Overtake row swap**: 0.20s, `Tween.TRANS_CUBIC`, `EASE_IN_OUT`. Two chips tween their `position.y` values (delta = 36) simultaneously. Same class as direction doc §4D.
- **Position swap fallback**: if two chips need to move >1 slot in one frame (e.g. after lag catch-up), reorder instantly WITHOUT tween; queue callout only if delta involves player.
- **Rank pulse (YOU)**: on `player_rank_changed`, scale the rank label 1.0 → 1.15 → 1.0 over **0.15s**, sine-out (matches direction doc "POS number pulses amber briefly").
- **Top-3 entry pulse**: when a racer enters rank 3 or better, pulse the accent bar's modulate alpha 0.6 → 1.0 → 0.85 over **0.20s**, sine-out.
- **Entrance**: ribbon `modulate.a = 0` at build; on `phase_changed(countdown)`, tween 0 → 1 over **0.35s** with 60ms row stagger (top row first).
- **Exit**: on `phase_changed(results)`, tween `modulate.a = 1 → 0` over **0.25s**; ribbon.queue_free() on completion. Results panel takes over the screen.

---

## 5. Callouts (+1 / -1)

- **Text-only for Bundle 1** (graphic upgrade folded into asset shopping list Step 7 racer-intro-card reuse).
- **"+1"**: text "+1", font 18px bold, color GREEN `0x7BC950`, outline 4px black @ 0.8.
- **"-1"**: text "-1", font 18px bold, color RED `0xD64545`, outline 4px black @ 0.8.
- **Size**: 26×20 label rect.
- **Position**: floats to the **left of the YOU chip**, offset_left = -30 from chip's left edge (i.e. hangs just outside the ribbon), vertically centered on chip.
- **Timeline** (total 0.85s):
  - 0.00–0.10s: fade in from alpha 0→1 while sliding x -16 → 0 (arrives from further left), cubic-out.
  - 0.10–0.70s: hold.
  - 0.70–0.85s: fade out alpha 1→0, sine.
- **Triggered only** when the player's own rank changes (not for AI-vs-AI overtakes — reduces visual noise).

---

## 6. Godot node hierarchy

Built in code by `race_hud.gd` (mirroring existing `_make_label()` pattern):

```
RaceHud (CanvasLayer)
└── PositionRibbon (Control) [NEW, added by _make_position_ribbon()]
    ├── VBoxContainer (separation=4, fills parent)
    │   ├── PositionChip_0 (PanelContainer, StyleBoxFlat chip_bg_normal)  # for rank 1
    │   │   ├── AccentBar (ColorRect 4×32, left-anchored, visible only if rank<=3)
    │   │   ├── MarginContainer (8/8/4/4)
    │   │   │   └── HBoxContainer (separation=8)
    │   │   │       ├── RankLabel (Label, font=18)
    │   │   │       ├── PortraitCircle (Control, custom _draw, 24×24)
    │   │   │       └── NameLabel (Label, font=12, size_flags_h=FILL+EXPAND)
    │   │   └── (YouBorder styled via swapping StyleBoxFlat to chip_bg_you)
    │   ├── PositionChip_1 …
    │   … up to PositionChip_7
    └── DeltaCallout (Label, hidden by default, floats over VBox)
```

The 8 chips are pre-built once and their **contents mutated** on rank refresh; ribbon never rebuilds mid-race (avoids VBoxContainer relayout jitter).

---

## 7. What to reuse vs new

- **Reuse**: `_make_label()` font+outline pattern from `race_hud.gd`; `WebConvert.rgb(int)` for color conversion; `Manifest.RACERS[i].color`; existing CanvasLayer parent.
- **New styleboxes** (built in `race_hud.gd` as private consts):
  - `chip_bg_normal`: `StyleBoxFlat`, bg=`Color(0x1B1F3A) @ 0.72`, corner_radius_all=6.
  - `chip_bg_you`: `StyleBoxFlat`, bg=`Color(0x2A2F5A) @ 0.90`, corner_radius_all=6, border_all=2, border_color=`Color(0xE8A33D)`.
- **New signals on RaceDirector**:
  - `signal player_rank_changed(new_rank: int, old_rank: int)`
  - `signal overtake_happened(mover: String, from_rank: int, to_rank: int)`
  - Emit both inside `_rank_all()` immediately after ranks are written back; `_rank_all()` already runs every physics tick so no new cadence added.
- **New RaceDirector field per AI dict**: `.racer_id: String` (stored in `_spawn_ai` + `_spawn_net_field`).

---

## 8. Split-screen answer

**RECOMMENDATION: hide the ribbon in local split-screen (2P+ couch); keep it in solo AND online multiplayer.**

Rationale: at 2P split each viewport is 640×360; the ribbon eats 21% of horizontal width and portraits become ~12px illegible. The existing `pos_label` ("P3/8") stays visible in each viewport top-left — that's enough for a couch-play player who is already staring at their sibling's screen anyway. Ribbon requires field awareness that split-screen inherently degrades. In online play each client renders one viewport, so ribbon works normally.

**Implementation gate**: `PositionRibbon.visible = not Session.local_split_active` (Neo can wire this to whatever flag `RaceTrack` uses when spawning multiple cameras; for Bundle 1 it defaults to `visible = true` because split-screen isn't in yet).

---

## 9. Portrait chip source

**RECOMMENDATION: both — ship with color-tint circles now, upgrade to painted portraits in Bundle 2.**

Path:
- Bundle 1 (this week): each portrait circle draws a solid fill using `Manifest.racer(racer_id).color`. Zero credit spend. Ships alongside the rest of Bundle 1.
- Bundle 2 (Step 7 art landing): add optional `portrait_texture_path` per racer to Manifest.RACERS; if set, ribbon draws the texture inside the circle (with `TextureRect` under a `CanvasGroup` clip). Fallback to color tint stays intact for any racer without a portrait.

This future-proofs the code (`PortraitCircle` already handles both paths on day one) and lets Bundle 1 ship without waiting for Higgsfield gens.

---

## 10. Numbers cheatsheet

| Thing | Value |
|---|---|
| Container | 132 × 288 @ top-right, offset (-156, 214) to (-24, 500) |
| Chip | 132 × 32, corner 6, gap 4 |
| Portrait circle | 24 dia, 1px border @ 0.6 |
| Rank label | 18 px (bold), YOU=20 |
| Name label | 12 px |
| YOU border | 2 px AMBER `0xE8A33D` |
| Accent bar | 4 × 32, gold/silver/bronze left edge |
| Overtake swap | 0.20 s cubic-in-out |
| Rank pulse | 0.15 s sine-out, 1.0→1.15→1.0 |
| Callout | 0.10 in / 0.60 hold / 0.15 out (0.85 total) |
| Entrance | 0.35 s fade, 60 ms stagger |
| Exit | 0.25 s fade |

---

*End of spec. ~1,320 words. Every number concrete. Signals and dict field flagged as the only RaceDirector edits Neo needs to make.*
