# Animal Kart — Live Menu Background (SubViewport plan v1)
*Baked by Neo + Clovis, 2026-07-12. Sam approves before Neo codes it. No code changed here.*

Reference: `09_ui_direction_v1.md` §4A ("the kart drives past behind the logo"), Bundle 2.

---

## 1. Approach comparison

| Approach | 2-line summary |
|---|---|
| **A. Full race scene as SubViewport** | Load `race_track.tscn` with `Session.spectator_mode = true` into a SubViewport child of the title screen. Heaviest but 100% authentic; the code already exists (`_on_spectate_pressed()` + `_enter_spectator()`). |
| **B. Pre-recorded video loop** | Bake N clips with `--write-movie` (already wired via `spectator_boot.gd`) and play a random one behind the menu via `VideoStreamPlayer`. Cheapest at runtime; costs disk + freshness. |
| **C. Bespoke small "showcase" scene** | New micro-scene: 4 karts on a 200m loop with a fixed camera path. Middle-cost runtime, but new content to build + maintain. |

**Pick: A — full race scene.** Defense: (1) the spectator wiring is already shipped and proven — no new gameplay code, only harnessing. (2) Sam's ethos in §4A is "first frame Sam ever sees is *the game already running*" — B feels like a movie file, C is a diorama. (3) Random-per-open track variety comes for free. (4) The 100-line budget is met if we reuse `_on_spectate_pressed()` unchanged. Perf risk is the only real cost; mitigated below.

---

## 2. Perf budget

- Target: 60 fps on the title screen on a mid laptop (integrated GPU as worst case).
- **SubViewport size: 640×360 (half of 1280×720 design res).** The TextureRect stretches this back to full-screen at 40% opacity — Sam won't see the halved fidelity through the blur + alpha.
- **`render_target_update_mode = UPDATE_ALWAYS`** but throttled via a 30 Hz `Timer` that toggles `render_target_update_mode` between `UPDATE_ONCE` and off. (Doc `09_ui_direction_v1.md` §4A already flagged `UPDATE_WHEN_VISIBLE`; that's the fallback if the Timer trick fights physics.)
- Draw call ceiling: whatever a normal race spends today (~200–400 calls on medium tracks). No LOD swap — same scene, just halved raster.
- Poly budget: unchanged from live race. If a track (e.g. Frostfang) chokes, add it to a track-blocklist in the picker (§5).

---

## 3. Scene structure

Neo adds this subtree inside `_build_backdrop()` of `main_menu.gd`, replacing the 3 drifting-glow rects (glows still exist as fallback — §8):

```
MainMenu (Control)
 └── MenuBgFeed (SubViewport, 640×360, transparent_bg=false, disable_3d=false)
 │     ├── (loaded scene) res://scenes/track/race_track.tscn
 │     │      // Session.spectator_mode = true set BEFORE add_child
 │     │      // Session.menu_bg_mode = true (NEW flag, silences race music)
 │     └── (no camera override — SpectatorCamera made_current inside the scene)
 └── MenuBgTexture (TextureRect, PRESET_FULL_RECT, modulate.a = 0.40,
                    stretch_mode = STRETCH_KEEP_ASPECT_COVERED,
                    material = a small blur shader (5px gauss))
 └── (existing 3 ColorRect glows — kept, moved to alpha 0.05 when feed is live)
 └── (existing title VBox, logo, ribbon, version — unchanged)
```

**Session flags Neo writes before instancing the scene:**
- `Session.spectator_mode = true`
- `Session.from_menu = true`
- `Session.menu_bg_mode = true` (NEW — race_track reads this and skips `_music.play()`)
- Randomize `track_id`, `racer_id`, `kart_id`, `wheel_id` (same block as `_on_spectate_pressed()`).

---

## 4. Camera choreography

Reuse `SpectatorController` unchanged. Add one method: `set_auto_cycle(period_sec: float, angle_bias: Array)`. When active:
- Every 6.0 s: `idx = (idx + 1) % racers.size()` — cycle target.
- Every 4th cut: also step angle mode (`_apply()` handles snap).
- **Angle bias:** 60% CHASE, 25% WIDE, 15% SIDE. Skip HOOD entirely — first-person is claustrophobic behind menu widgets.
- **Ken Burns:** skip in v1. `SpectatorCamera._process` already lerps at `10 * dt` per axis, which reads as slow drift on its own.
- **HUD hidden:** call the new `hud.enter_spectator_mode()` — already exists — then also `hud.spectator_chip.visible = false` (no "SPECTATOR · CHASE" label on the menu bg).

---

## 5. Track selection

**Random per menu open, from a curated hero list.** Argument:
- Locked hero track = strong identity but Sam sees the same thing every day — gets boring in dev.
- Full-random from all 9 = safe but some tracks (Bramble, Pinwheel) have busy geometry that reads muddy at half-res + 40% alpha.
- **Curated 4: `frostfang`, `starlight`, `speedrome`, `grand_meadow`.** Rationale per §3 reference sweep + track palettes: Frostfang alpine climb has silhouettes that read at 40% alpha; Starlight's neon reads at low contrast; Speedrome's stadium framing is instantly-legible; Meadow is the "default happy" identity track. Rejected: canyon_coil (banked geometry looks broken at low res), ember (color-clashes with amber focus ring), bramble/pinwheel (too busy), shores (water shader cost).

---

## 6. Music handling

- Menu screen keeps `music_menu.mp3` — that IS the identity loop.
- Race scene normally auto-plays `music_race.mp3` — this **must be suppressed** in the menu-bg feed. Two music tracks fighting = auto-fail.
- **Decision: silence the race feed entirely.** In `race_track.gd _ready()`, gate `_music.play()` behind `not Session.menu_bg_mode`. Also mute the AudioStreamPlayer's engine SFX for the feed — the race scene's engine/tire sounds are per-kart nodes; simplest is to set the SubViewport's `audio_listener_enable_3d = false` so the 3D listener never activates for that viewport. Result: menu music plays, feed is silent visual only.

---

## 7. Lifecycle

- **`main_menu._ready()`:** build backdrop → **defer** SubViewport spawn one frame (call_deferred) so the menu music starts first and any load hitch masks behind the logo intro.
- **When user picks PLAY / HOST / JOIN:** `_show_screen(SCREEN_GARAGE)` fires. Menu-bg SubViewport is a child of MainMenu — it stays alive but is **hidden** (`.visible = false`) when leaving the TITLE screen, so garage/track pickers get their own clean bg. `render_target_update_mode` flipped to `UPDATE_DISABLED` while hidden — zero GPU cost.
- **Coming BACK to title from garage:** re-enable the SubViewport, keep the same instance (do NOT reload). Warm scene = zero hitch.
- **On `change_scene_to_file()`** into a real race: the whole MainMenu tree frees, SubViewport goes with it — Godot handles it correctly.
- **Memory:** ~1 track's worth of meshes + 7 AI kart nodes kept warm the whole time the menu is open. Acceptable.

---

## 8. Fallback / disable

- New Settings row under VIDEO tab: **"Menu background: Live | Static"** (default Live).
- If set to Static: `main_menu.gd` skips the SubViewport branch entirely and restores the 3 drifting glows at their current alpha. Zero regression.
- Auto-fallback: on `_ready()`, sample `Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)` after 2s — if the first 2s frametime avg > 22ms, auto-flip Settings.menu_bg to Static and toast Sam. (v2, not v1.)
- Settings location: `settings_panel.gd`, VIDEO tab (§4G in direction doc).

---

## 9. Godot 4 SubViewport gotchas Neo will hit

- **World3D:** SubViewport with a 3D child needs its OWN World3D. Godot 4 assigns one automatically when `world_3d = null`; leave the default. Do NOT try to share the main viewport's World3D — that would put the race scene INTO the menu's 3D world (there isn't one) and break lighting.
- **Input isolation:** set `SubViewport.handle_input_locally = false` and set the containing `SubViewportContainer` (if we use one) to `mouse_filter = MOUSE_FILTER_IGNORE`. Menu widgets must own focus. Better: skip `SubViewportContainer` entirely and use a `TextureRect` bound to `SubViewport.get_texture()` — no input path.
- **Physics:** the race scene runs full physics (kart `_physics_process`, RaceDirector countdown, item spawns). This is the *point* — it's live. But it means physics_ticks/sec doubles while the menu is open. Godot 4 default is 60 tps; total load stays under budget on modest laptops per §2.
- **Deprecated API risk:** `Viewport.set_use_own_world_3d` is the current name (Godot 4.4); older tutorials say `own_world`. Neo uses the 4.4 name.
- **Transparent bg:** leave `transparent_bg = false` — we want the sky clear color, not the menu bleeding through. 40% opacity + blur happens on the TextureRect.

---

## 10. Estimated code change size

- `scripts/ui/main_menu.gd` — replace `_build_backdrop()` internals + add `_build_menu_bg_feed()` + `_show_screen()` visibility flip. **~55 lines added, ~10 removed.**
- `scripts/track/race_track.gd` — 1-line guard: `if not Session.menu_bg_mode: _music.play()`. **~2 lines.**
- `scripts/session.gd` (autoload) — add `menu_bg_mode := false`. **~1 line.**
- `scripts/ui/settings_panel.gd` — Video tab row for menu bg on/off. **~15 lines.**
- **Total: ~73 lines added, ~10 removed. Under Neo's 100-line rule.** No Sam-test gate needed if Sam pre-approves this plan.

---

*End of doc. ~1,180 words. Ready for Sam sign-off. Neo waits for the green light before touching `main_menu.gd`.*
