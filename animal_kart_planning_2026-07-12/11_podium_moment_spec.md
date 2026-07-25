# Animal Kart — Podium Moment Spec (the 3-second beat)
*Clover + Clovis, 2026-07-12. No code changes. Sam approves before bundle 3 ships.*

Signature moment: **the race ENDS on an emotional beat. Player feels the win.** Everything below is timed against the concrete race_director `phase = "results"` fire.

---

## 1. The 3-second beat (frame-by-frame)

Timeline from `RaceDirector._to_results()` → `pause menu` opens. Every value is concrete ms.

| ms | Event | Ease / duration |
|---|---|---|
| **000** | `phase = "results"` fires; `phase_changed` emit; `race_track._on_phase("results")` catches it | — |
| 000 | Kart control_locked stays true; kart.autopilot → idle; physics keeps rolling ~400ms so the finish doesn't slam (CTR does this) | — |
| 000 | Race music begins fade -0dB → -20dB | 400ms linear |
| 100 | Camera blend command issued to PodiumCamera target | 500ms cubic in-out |
| 300 | "Final flag" whip sting (250ms one-shot) | — |
| 500 | Podium scene spawned; camera arrives at podium target; blurred backdrop reveals | — |
| **600** | Tier **P2** drops y+2.5 → y=0; P2 racer drops with it | 300ms cubic-out |
| 700 | Tier **P1** drops (same drop shape) | 300ms cubic-out |
| 800 | Tier **P3** drops | 300ms cubic-out |
| 700/800/900 | Landing thump per tier, staggered 100ms (bass one-shots) | — |
| 1100 | P2/P3 begin looping "clap" pose (1.2s loop) | ease-in 200ms |
| 1100 | P1 victory pose plays: 0.4m jump peak at 1300ms, fist-hold, settle at 2000ms | 900ms one-shot |
| 1200 | Painted **"1st!"** callout slides x=-260 → x=-120 | 300ms cubic-out |
| 1300 | Victory fanfare stinger fires (1500ms trumpet); race music duck to -35dB | — |
| **1500** | Fireworks burst #1 spawns behind podium (800ms life) | staggered 200ms × 3 |
| 2000 | Track name + total time text fades in below callout | 200ms alpha |
| 2500 | "FASTEST LAP · 0:42.13 · NIBBLES" chip fades in bottom-left | 200ms alpha |
| 2800 | Crowd cheer bed layers under fanfare tail, continues under menu | — |
| **3000** | Pause menu (REMATCH / SETTINGS / MAIN MENU) appears; REMATCH grabs focus; music returns to -20dB | existing g33 path, deferred via 3000ms Timer |

**Why 3000ms:** CTR is ~4.5s cross-to-controls, MK8 Grand Prix (which dropped its ceremony!) still spends ~3s on the trophy zoom. 3s hits the ceiling before rematchers get annoyed and the floor above where the beat feels rushed.

---

## 2. 3D scene composition

**Podium mesh** — three procedural BoxMeshes (no gen credit):
- P1 (center): 2.4w × 1.8h × 2.0d
- P2 (screen-left): 2.4w × 1.2h × 2.0d
- P3 (screen-right): 2.4w × 0.7h × 2.0d
- 0.05 seam between them; painted trim on the front face

**Base color:** Manifest.PALETTE.navy (0x0F1E3D) for the base; **the current track's palette accent** as the tier trim + trophy inset. Reads as "your race, on your track" without needing 9 podium variants. Amber trophy glyph 14×14 on each tier front.

**Camera:** position (0, 2.8, 6.5) looking at (0, 1.6, 0), FOV **42°** (tight — showcases faces). Chase camera blends there in 500ms cubic-in-out. On exit, blend back or dispose.

**Lighting:** dedicated DirectionalLight3D 45° above-behind camera, warm-white 5800K, energy 1.6 (stage-lit). Race scene ambient drops from 0.6 → 0.35 so tiers pop.

**Backdrop:** race track keeps rendering behind, **blurred 5px** (subviewport → shader) + a 40% alpha navy dim ColorRect over it. Cheap; reinforces "where you just raced." No curtain, no separate podium environment mesh.

---

## 3. Racer placement

- **Reuse KartAssembly** with a new `kart_visible := true` argument (default true, unchanged). Podium calls `KartAssembly.build(mount, racer, kart, wheel, Manifest, kart_visible=false)`. MK8 and CTR both hide the kart on the podium — the ceremony is character-focused.
- Racer stands at tier top-center, y-offset +0.05 to kill z-fight.
- **P1 pose:** `victory` — jump peak +0.4m at 1300ms, fist pump apex 1400ms, land+hold at 2000ms.
- **P2/P3 pose:** `clap` — 1.2s loop, arms rise + meet at 0.6s.
- **RacerRig additions:** three new pose ids — `victory`, `clap`, `slouch`. Rig currently has body-roll + head-yaw only; new poses are keyframed curves on an AnimationPlayer child of the rig root that override `_pose_body`/`_pose_arms` while active (existing lerp smoothing stays).
- **Name label under each tier:** 20pt bold, white + 6px black outline (matches `hud._make_label` style). Text: "NIBBLES", "VEX", "WADDLES". Anchored to tier world-position via Label3D or Screen-space overlay (Label3D is cheaper).

---

## 4. Text callouts

| Element | Position | Size | Color | Timing |
|---|---|---|---|---|
| **"1st!"** painted card | anchor-left, mid-y, final x=-120 | 96pt | Manifest.PALETTE.amber | slide-in 1200ms |
| **Track name · total time** | below "1st!" | 18pt | white 80% | fade-in 2000ms |
| **FASTEST LAP chip** | bottom-left, 240×48 painted frame | 16pt | amber label on navy chip | fade-in 2500ms; only if lap belongs to a P1–3 or the player |
| **Rank list (existing results_panel)** | center overlay | keep 22pt | white | rendered *behind* pause menu at 3000ms via existing `show_results` |
| **Player "P5" callout** (see §6) | same slot as "1st!" | 72pt + 18pt subtitle "You finished 5th" | white | 1500ms slide-in when player NOT top 3 |

Callout cards are 8 assets (1st–8th), one Step 7 gen batch, reusing the racer-intro card frame.

---

## 5. Audio timing

- **000ms** race music -0dB → -20dB, 400ms linear fade (never silent — keep the bed).
- **300ms** final-flag whip sting, 250ms one-shot.
- **700 / 800 / 900ms** three staggered tier-landing thumps.
- **1300ms** victory fanfare stinger fires, 1500ms; race music cross-ducks to -35dB.
- **2800ms** crowd cheer bed layers over the fanfare's tail 200ms; continues under menu.
- **3000ms** menu opens; race music returns to -20dB (cheer sits under it).

Sam's audio shopping list Step 10: "victory fanfare" + "cheer stinger" fold cleanly into this — no new SFX categories.

---

## 6. When the player is NOT in Top 3

**Decision: Option B — player kart parks in the foreground, watches the podium.**

The player kart drives 500ms into a fixed foreground mark (bottom-left of frame, ~3.2 units off camera, facing the podium), stops. Racer plays a new **`slouch`** pose (head pitch -0.20 rad, arms droop for penguin, body neutral). The "1st!" slot is repurposed at **1500ms** for a **"P5"** big-glyph + "You finished 5th" subtitle.

**Why B over A (invisible spectator) or C (skip podium):**
- A removes the player from the shot → the loss doesn't emotionally register.
- C reduces to a text list → kills the signature moment we just budgeted 7 credits for (bundle 3).
- B **keeps the ritual AND makes the loss visible without piling on**. CTR uses this exact treatment. The kart is on-screen, the character is on-screen, but the tier is theirs, not yours. Reads correctly.

---

## 7. Godot implementation notes

- **New scene:** `scenes/results/podium.tscn` — root Node3D → DirectionalLight3D + Camera3D (`PodiumCamera`) + three tier MeshInstance3D + three Node3D mount points + Fireworks GPUParticles3D × 3 + AnimationPlayer.
- **New script:** `scripts/results/podium_scene.gd` (extends Node3D). Method `play(results: Array, palette: Dictionary, player_place: int) -> void` builds tier racers via KartAssembly, drives the AnimationPlayer timeline, emits `beat_done` at 3000ms.
- **KartAssembly reuse:** add `kart_visible := true` arg. Default preserves current behavior; podium calls with `false`.
- **Camera cut:** prefer `PodiumCamera.make_current()` swap over blending the ChaseCamera — cleaner, no leak of podium state back to gameplay. On exit `cam.make_current()` restores.
- **AnimationPlayer** on podium root drives tier position tracks + method-call tracks that fire pose triggers, UI callout slides, and audio one-shots at the exact ms above.
- **Race track wiring:** `race_track._on_phase("results")` currently calls `hud.show_results(...)` immediately. It spawns PodiumScene first, `await get_tree().create_timer(3.0).timeout`, then instantiates PauseMenu as today. `hud.results_panel` renders under the podium/menu stack unchanged.

---

## 8. Reuse vs new

**Reuse (no asset spend):**
- KartAssembly (+ kart_visible flag).
- RacerRig (+ 3 new pose curves).
- PauseMenu race_over branch (g33) — just deferred by 3000ms.
- `results_panel` layout in `race_hud.gd`.
- Existing GPUParticles for fireworks (Step 8 shader work).

**New assets:**
- Tier meshes — procedural BoxMesh, no gen credit.
- 8 painted "1st!/2nd!/…/8th!" callout cards — Step 7, one batch.
- FASTEST LAP chip frame — Step 1 painted frame set.
- Victory / clap / slouch pose curves — hand-authored keyframes.
- Podium audio: fanfare + tier-thump + whip sting + cheer bed — Step 10 shopping list.

---

## 9. Multiplayer / spectator considerations

- **Runs on every client.** Podium is rendered, not simulated. Each client reads its own `director.results` (host-authoritative Phase 6, already synced via `send_results`) and builds an identical podium locally.
- **Determinism:** once `results` is delivered, tier order + racer/kart/wheel per tier is fully specified. No re-sim, no drift risk.
- **Dropped player:** if a pid drops mid-race unfinished, `_ranked_names()` still slots them by progress and their cached ed.racer/kart/wheel from `_spawn_net_field()` populate the tier. If a pid never sent hello (edge case), tier uses fallback racer + name label "—". **No empty tier.**
- **Spectator mode:** skip the 3-second beat entirely, jump straight to the standings list. Spectators didn't race — watching a ceremony they aren't in reduces retention. `Session.spectator_mode` already gates HUD scope; extend the guard here in `_on_phase`.

---

*End. Word count ~1,470. Every ms is concrete; every asset links back to Steps 1/7/8/10 or is procedural. Ready for Sam's approval to green-light bundle 3.*
