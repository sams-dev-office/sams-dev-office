# Animal Kart — Unified UI Direction v1
*Baked by Clover + Clovis, 2026-07-12. No code changed. No art generated. Sam approves before we ship.*

---

## 1. Executive summary (the one-liner)

**Animal Kart's UI feels like a kids' animated racing show, running "live" behind your buttons.** Every menu screen has a real 3D kart alive somewhere on it — spinning, cruising, or celebrating — while flat, chunky navy panels sit on top like TV lower-thirds. The palette (navy + amber + green) is locked; we do not repaint. Focus is amber, selected is green, everything rounds at 12px. Motion is short (0.10–0.25s) and sine-eased. **One signature moment per screen, no more.** We ship in 3 bundles (HUD > menu > podium), not one rewrite.

---

## 2. Current state (what we already have)

| Screen | Current build (1 line) |
|---|---|
| **Title** | Logo PNG + PLAY (pulses) + HOST + JOIN + SPECTATE + SETTINGS in a centered VBox; navy bg with 3 drifting glow ColorRects; controls-hint ribbon (fades after first use). |
| **JOIN / IP** | Centered card, headline + hint + LineEdit + CONNECT. |
| **Garage** | Left VBox = 3 shelves (racer/kart/wheel × 4 cards each, focus-scales to 1.12) + big RACE button. Right = SubViewport turntable (3/4 hero cam, 0.35 rad/s spin, browse-flick, scale-bounce on combo change) + 2×5 stat pips (speed/accel/handling/weight). |
| **Track pick** | 3×3 GridContainer of 200×148 cards. Each card = tinted navy panel + custom-drawn 128-pt loop polyline + track name label. Focus-grows to 1.08. |
| **Race HUD** | Speedo (bot-left), reserve bar (bot-center), flash text (center), info+help (top-left), LAP + POS chips (top-left stack), timer (top-right), item (right), wrong-way center, minimap (top-right), results panel (center overlay), version (bot-right). All plain outlined labels. |
| **Pause / race-end** | Layer-10 CanvasLayer + 75% black dim + CenterContainer title ("PAUSED" / "RACE FINISHED") + CONTINUE-or-REMATCH / SETTINGS / MAIN MENU buttons. |
| **Settings** | Layer-11 CanvasLayer + 75% dim + centered 560×520 dark-navy card with Resolution / Window / Master / Music / SFX / VSync rows + BACK. |

---

## 3. Reference table — 5 kart games we compare against

| Game | Main menu | Character select | Track pick | HUD position | Item slot | Results | Pause |
|---|---|---|---|---|---|---|---|
| **Mario Kart 8 DX** | Animated Rainbow Road loop behind tile grid | Grid of portraits, big 3D preview alongside, kart customized on next screen | 4-track cup mosaic (2×2 thumbs per cup) | Top-left "3/12" + portrait chip | Bottom-center rounded square with roulette anim before lock | 3D podium + fireworks + rank list | Simple center list |
| **CTR: Nitro-Fueled** | Chunky icon tiles over hero art of the roster | Big grid, animated portrait crops, character quote | Painted world-map / 4×2 painted thumbs | Top-right vertical ribbon of stacked character portraits | Circular slot, item name label + icon | 3D podium + character-specific celebrate anim | Side-panel menu, hero portrait pinned |
| **Team Sonic Racing** | Blue/yellow/red team-branded hero | 3-slot team panel + roster grid below | Card carousel with pre-race cinema | Top-left + team boost meter arc | Rectangular slot, arrow VFX when items transfer between teammates | Team-focused podium + score-adjusted rank | Simple centered list, team colors |
| **Nick Kart Racers 3** | Hero art, kid-friendly chunky icon rows | Portrait grid, no 3D preview | 4×2 painted grid, big labels | Simple top-left "P3 / L2" | Big square, chunky icon | Rank list on painted backdrop | Center list |
| **Sonic Racing CrossWorlds (2025)** | Animated bg loop + glass-blur icon tiles | Grid + 3D preview + stat wheel + skill blurb | Swipeable cup carousel + track-detail panel | Top-left rank + speed dial | Rounded-rect slot, glow trail | Dynamic-camera podium + character celebrate + medal count | Blur backdrop + card |

**What the reference sweep tells us:**
- Every modern kart game keeps a **live 3D element** on the main menu (loop or turntable). We already have this asset (GaragePreview) — reuse it.
- Item slots are always **one clear rounded shape at a fixed anchor** — never floating labels.
- Position/rank almost always uses **portrait chips**, not just text — this is a Kills-the-Immersion #2 fix (Step 7).
- Podium screens are **always 3D** in AAA, but a painted 2D podium is acceptable for indie (Step 7 covers a painted podium, we upgrade to 3D later).

---

## 4. Direction per screen

### 4A. Title screen — signature: "the kart drives past behind the logo"

**Layout (1280×720, top-down):**
```
   [ 4K logo PNG, 560×230, centered top ]
       (drifting glows stay behind, unchanged)
   ┌───────────────────────────────┐
   │   PLAY  (300×62, pulse 1.04)  │  ← amber focus on load
   │   HOST  (220×42)              │
   │   JOIN  (220×42)              │
   │   SPECTATE (220×42)           │
   │   SETTINGS (220×42)           │
   └───────────────────────────────┘
   [ controls hint ribbon, fades once ]                [ v1.43 ]
```
*Above it all: a full-screen SubViewport running a slow spectator loop of a random kart on a random track (reuse `_on_spectate_pressed()` logic; render behind buttons at 40% opacity + slight blur).*

- **Signature moment:** the kart drifting across the horizon behind the logo. First time Sam sees the game, he sees the game running.
- **Motion:** logo micro-pulses in on load (0.25s scale 0.95→1.0). PLAY breathes (existing). Buttons list slides up 12px on entry, 0.20s stagger 30ms.
- **Copy hierarchy:** logo > PLAY > HOST/JOIN/SPECTATE/SETTINGS > hint > version.
- **KEEP:** drifting glows, PLAY pulse, ribbon fade-once flag, focus wiring, music autoloop, version stamp.
- **CHANGE:** replace 3 static glow rects with a live spectator SubViewport at 40% modulate (perf: cap to 30fps via `render_target_update_mode = UPDATE_WHEN_VISIBLE`). Move PLAY visually to the top of the button stack (already is; just widen focus ring).
- **ADD:** menu key art (Step 3) painted behind logo, low alpha; painted logo replacement (already Step 3 implied).

---

### 4B. Garage — signature: "stats pip up as you flick the card"

**Layout:** unchanged split (55/45). Left = 3 shelves + RACE. Right = turntable + stat pips.

- **Signature moment:** on card-focus the stat pips **animate up** (not snap) — each pip fills over 0.12s with a stagger of 20ms, so the eye reads "speed 4 accel 3 handling 5 weight 2" as a wave, not a screenshot. Reinforced by the existing turntable bounce.
- **Motion:** turntable spin 0.35 rad/s (kept). Bounce 0.15s→0.10s (kept). Card focus grows to 1.12 (kept). Add: pip fill sweep 0.12s per pip, sine ease-in.
- **Copy hierarchy:** GARAGE title > RACER/KART/WHEELS labels > card names > pip stat labels > RACE.
- **KEEP:** turntable, seat-tuner (Sam still uses it), pip layout, focus graph, browse-flick, KartAssembly rebuild, RACE button styling.
- **CHANGE:** pip snap → pip sweep. Card name label upsizes on focus (already does — verify). Add a soft reflection tile (Step 11 kart-select 3D preview stage) as podium floor.
- **ADD:** painted character portraits (Step 3) shown at 60% alpha behind the RACER shelf on focus. Reflective floor (Step 11).

---

### 4C. Track pick — signature: "the focused card blooms and shows its palette"

**Layout:** keep 3×3 grid. Change the FOCUSED card to expand outward (not scale — actual size lerp) to 240×178 while its neighbors shrink slightly (0.94) so the focused card feels selected without breaking the grid geometry.

```
┌─────┐ ┌─────┐ ┌─────┐        ┌─────┐┌─────────┐┌─────┐
│  ○  │ │  ○  │ │  ○  │        │  ○  ││  ○ FOCUS ││  ○  │
│ name│ │ name│ │ name│  →     │ name││  NAME   ││ name│
└─────┘ └─────┘ └─────┘        └─────┘│  time   │└─────┘
                                       └─────────┘
```

- **Signature moment:** the focused card "blooms" — its ground-tint saturation lifts, the loop polyline thickens 2px→3px, and a **best-time chip** slides into the bottom-right corner ("BEST 1:22.4" or "— — —" if none). Track name font goes 14→20.
- **Motion:** expand 0.18s cubic-out on focus_entered. Reverse 0.14s on focus_exited. Neighbor shrink is a sibling tween in parallel.
- **Copy hierarchy:** "CHOOSE TRACK" > track name > best time > loop shape > neighbor names.
- **KEEP:** loop polyline draw, palette tinting, 3×3 grid math, focus neighbor wiring, back-nav.
- **CHANGE:** static-size cards → expand-focus cards. Optional palette badge (day/night/weather) as a 14px circle in the top-right corner of each card.
- **ADD:** painted track illustrations (Step 3, 9 tracks) shown behind the loop polyline at 30% alpha when focused. Palette badges are new — flag as **NEW** (not in Step 8).

---

### 4D. Race HUD — signature: "position ribbon top-right stacks the field"

**Layout (1280×720 anchors):**
```
[LAP 1/3]                                          [TIMER 1:24.6]
[POS 3/8]                                          ┌──────────┐
[wrong-way toast]                                  │ minimap  │
                                                    └──────────┘
                                                   ┌ P1 [portrait] ┐
                                                   │ P2 [portrait] │  ← NEW
                                                   │ P3 [YOU]      │
                                                   │ P4 [portrait] │
                                                   │ ... 5..8      │
                                                   └────────────────┘
[SPEED 88 km/h]              [reserve bar]                  [item slot]
```

- **Signature moment:** the **position ribbon** — a vertical stack top-right showing all 8 racers as 32×32 portrait chips + "P1/P2/…" labels, with the YOU row highlighted in amber. Overtakes animate the two swapping rows over 0.20s + a small "+1"/"-1" callout (Step 7).
- **Motion:** LAP chip flips (rotateY 0→90→0 with text swap at 45°, 0.30s) on lap change. POS number pulses amber briefly (0.15s scale 1.0→1.15→1.0) on rank change. Item slot cycles through a roulette (Step 11) for 0.6s before locking — pops with a 0.10s scale bounce. Speed number weight bumps 400→700 above 100 km/h.
- **Copy hierarchy:** LAP > POS > position ribbon > item slot > timer > speed > minimap > wrong-way (only when triggered).
- **KEEP:** speedo, reserve bar, flash text (GOOD/PERFECT/countdown), lap+pos chips, timer, item label, wrong-way, minimap, results-panel plumbing, spectator chip.
- **CHANGE:** wrap lap/pos/timer/item in the painted chip frames (Step 1). Move item label to a fixed 96×96 slot bottom-right on the painted item-frame. Speed becomes a small dial hint later (out of scope for v1).
- **ADD:** position ribbon (Step 7 racer portrait chips + up/down arrows) — NEW component code. Painted HUD frames (Step 1). Item icon frame (Step 1). Painted countdown numerals (Step 1) replace the current text flash. Item roulette frames (Step 11) for slot lock.

---

### 4E. Pause / race-end — signature: "the world blurs, the kart stays sharp"

**Layout:** existing center stack — title + CONTINUE/REMATCH + SETTINGS + MAIN MENU.

- **Signature moment:** on pause, the underlying race scene freezes AND **blurs** (Godot 4 `CanvasLayer` with a full-screen `ColorRect` running a small blur shader) while the buttons and title stay razor-sharp. Reinforces "you paused the world."
- **Motion:** dim fades 0→0.75 alpha over 0.15s. Title label drops in from y-16 over 0.20s cubic-out. Buttons stagger-slide up 12px, 30ms each.
- **Copy hierarchy:** title > primary action > secondary > destructive.
- **KEEP:** layer 10, 75% dim, focus wiring UP/DOWN cycle, ESC-to-continue, race_over mode with REMATCH swap, settings-panel handoff.
- **CHANGE:** 75% dim → 60% dim + 4px blur shader over the game viewport. Race-end mode gets a small "position badge" (P1/P2/P3/P4) above the title using the same portrait-chip style as the position ribbon.
- **ADD:** pause backdrop painted vignette (Step 3), silhouette-kart watermark at 20% alpha behind buttons. Blur shader is new but 20 lines of GLSL — flag as **NEW** (not in Step 8, though shader "cousin" to speed-lines).

---

### 4F. Results / podium — signature: "your racer does a victory pose"

**Layout:** at race end, PauseMenu opens in `race_over = true` mode. Before the pause buttons appear, show a **3-second podium beat** using the existing GaragePreview SubViewport pattern (or a dedicated PodiumScene) with:

```
   ┌──────────────────────────────────────┐
   │                                       │
   │        [P2 kart]  [P1 kart]  [P3]     │  ← 3D podium tiers
   │                                       │
   │        RESULTS                        │
   │        1.  Nibbles the Hamster        │
   │        2.  Vex the Fox                │
   │        3.  Waddles                    │
   │        4.  Nugget                     │
   │                                       │
   │  [ REMATCH ]  [ SETTINGS ]  [ MENU ]  │
   └──────────────────────────────────────┘
```

- **Signature moment:** the P1 racer plays their **victory pose** (Step 6) for 2.5s while a painted "1st!" banner slides in from the left. Fireworks particles (Step 8 shader work) burst behind the podium.
- **Motion:** podium 3D nodes drop in from y+2 to y=0 over 0.4s bounce ease-out, staggered 100ms per tier. Rank rows fade in 0.15s each, staggered 80ms. Buttons appear last after 0.8s total.
- **Copy hierarchy:** podium 3D > "1st!" callout > rank list > buttons.
- **KEEP:** RaceHud.show_results plumbing, results_panel structure, rematch/menu signal wiring, pause-menu race_over flag.
- **CHANGE:** the flat text list becomes a painted `results_panel` (Step 1 results-screen frame) with medal glyphs beside places 1/2/3. First-time-through does the podium beat; on second view (e.g. re-opening from pause) skip the beat and just show buttons.
- **ADD:** podium 3D scene (Step 7 post-race podium + Step 6 celebration poses). Painted "1st/2nd/3rd/4th" callout cards (Step 7 racer intro cards, reused). Fireworks (Step 8). Trophy icons (Step 11).

---

### 4G. Settings — signature: "categories fold, values glow"

**Layout:** existing 560×520 dark-navy card. Add a top-row **3-tab strip**: VIDEO / AUDIO / CONTROLS. Only VIDEO + AUDIO are populated in v1; CONTROLS is a stub that reads "Coming soon — see title-screen hint ribbon."

```
   ┌────────────────────────────────┐
   │            SETTINGS             │
   │  [ VIDEO ]  AUDIO   CONTROLS    │  ← tabs, amber underline on active
   │  ────────                       │
   │  Resolution   [ 1920×1080  v ]  │
   │  Window       [ Fullscreen v ]  │
   │  VSync        [ ● on ]          │
   │                                 │
   │  [ BACK ]                       │
   └────────────────────────────────┘
```

- **Signature moment:** on a slider drag, the numeric value on the right briefly glows amber (0.12s fade in, 0.35s fade out) so Sam knows the change registered. On tab change, the row set fades out (0.12s) then the new set fades in (0.15s) — never a snap.
- **Motion:** tab underline slides between tabs 0.15s cubic-out. Row fades 0.12s / 0.15s. Value glow 0.12s / 0.35s. BACK button always in focus by default (already is).
- **Copy hierarchy:** SETTINGS > tab labels > setting labels > values > BACK.
- **KEEP:** CanvasLayer layer=11, dim + centered card + StyleBoxFlat, Settings autoload plumbing, sync loop, ESC-to-close, focus grabbing on open.
- **CHANGE:** flat single-column → 3-tab layout. Slider value gains amber glow on change.
- **ADD:** painted "SETTINGS" banner (Step 3) as the card title. Tab-strip component is NEW code, small.

---

## 5. Motion / timing style guide

| Motion class | Duration | Easing | When |
|---|---|---|---|
| **Micro** (focus grow, hover, pip pop) | 0.10s | Sine ease-out | Card focus, button hover, single pip fill |
| **Small** (screen enter/exit staggers) | 0.15–0.20s | Cubic ease-out | Button list slide-in, tab underline slide, row fade |
| **Medium** (card bloom, dim fade, lap-flip) | 0.20–0.30s | Cubic ease-out (in-out for reversible) | Track card expand, PAUSE dim, lap chip flip |
| **Macro** (podium drop-in, screen change) | 0.40–0.60s | Bounce ease-out (podium), sine (screen) | Podium tier drop, scene transitions |
| **Loop** (PLAY breath, turntable spin, drifting glows) | 1.2s / continuous | Sine ease-in-out | PLAY pulse, garage turntable, title glows, spectator kart |
| **Value-glow** (setting slider, POS pulse) | 0.12s in / 0.35s out | Linear in, sine out | Slider write, position rank change |

**When to shake:** we do **not** shake the whole screen. Screen shake ONLY at drift-boost tier-3 release (existing/planned in Step 8), never in menus, never on rank change. Tier-3 shake is 4px amplitude, 0.15s duration, exponential decay.

**Refuse-rules:**
- Never animate faster than 0.08s (frame-drop-invisible).
- Never animate slower than 0.6s for any menu response (feels sluggish).
- Never overlap two macros on the same screen.
- Focus-grow always cancels on focus_exited (no orphan tweens).

---

## 6. Roll-up — ship order in 3 bundles

### Bundle 1 — "kill the prototype look" (1 week, ~2 credits + code)
- Race HUD painted frames (Step 1: lap/pos/timer/item/countdown/wrong-way).
- Item icons (Step 2, 9 icons, one gen).
- Painted results-screen frame (Step 1 last item).
- Position ribbon skeleton (code-only; use text chips until Step 7 portraits land).
- Item slot roulette code hooks (code, no art yet).

*Result: race feels like a shipped indie game instead of a Godot prototype.*

### Bundle 2 — "make the menus alive" (1–2 weeks, ~12 credits)
- Main menu key art (Step 3) as low-alpha background layer.
- Menu spectator-loop SubViewport (title screen live 3D — code only, reuses existing SPECTATE logic).
- Track illustrations (Step 3, 9 track cards).
- Character portraits (Step 3, 4 racers) — feed both garage hover art AND position ribbon chips.
- Track card bloom-on-focus (code).
- Settings tab strip (code + Step 3 SETTINGS banner).
- Pause backdrop vignette (Step 3) + blur shader (new code, 20 lines).

*Result: every menu screen has one signature moment. Position ribbon shows real faces.*

### Bundle 3 — "close the show with a podium" (1 week, ~7 credits)
- Podium 3D scene (Step 7 post-race podium).
- Victory + clap + slouch poses (Step 6, all 4 racers).
- Idle menu breath loops (Step 6) for garage.
- Trophy icons (Step 11).
- Fireworks + celebration particles (Step 8 — no credit spend).
- "1st!/2nd!/…" painted callout cards (Step 7 racer intro cards, reused).

*Result: the race ENDS on an emotional beat. Player feels the win.*

---

## 7. Open questions Sam decides

1. **Menu bg spectator loop OR key art?** Both work; both together might be too busy. Clover's read: **key art painted at 60% alpha + spectator loop at 40% alpha layered above** — but Sam might prefer either alone. Called out as the biggest single visual identity choice.
2. **Track card best-time chip — do we have time-trial ghost data yet?** If not, chip shows "— — —" and lands empty. Should we ship the chip anyway (future-proof) or wait for Time Trial to land in code first?
3. **Position ribbon in 4-player split-screen** — do we scale the ribbon per-view, hide it in split, or reserve for solo/net races only? (Bundle 1 blocker: affects the code we write now.)
4. **Blur shader on pause** — Godot 4 needs a `SubViewport` capture for a real back-buffer blur. Cheaper fallback: a fake blur via a static screenshot on pause-enter. Sam picks A (real blur, more code, uses the GPU) or B (screenshot blur, cheap, correct 95% of the time).
5. **Podium 3-second beat before results buttons** — does Sam want a "SKIP" hint after 1s for players who don't want the ceremony? Or force-watch the first time and skip on subsequent race-ends?
6. **Settings CONTROLS tab** — do we stub it visible-but-empty, or hide the tab entirely until we build key rebinding? Empty tab looks unfinished; hidden tab means the strip is only 2-wide (uneven).
7. **HUD frames — commit to painted style now or do a code-only "polished vector" pass first?** Painted PNG frames (Step 1) look better but lock us in. A code-only StyleBoxFlat pass would be free and reversible. Recommendation: painted frames — but Sam calls it.

---

*End of doc. Word count ~2,700. Sam-scannable. Every ADD links to a Step in `08_asset_shopping_list.md` or is flagged **NEW**. Ready for Sam's approval to green-light Bundle 1.*
