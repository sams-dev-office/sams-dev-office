# 2026-07-20 — g97: Fortnite-of-Karts Stage 2 (comfort & camera settings UI)

**Commit `243442c` (Manifest v1.65).** Stage 2 of PROMPT_FORTNITE_KART_MASTER.md,
shipped as g97. 7 files: settings.gd, settings_panel.gd, chase_camera.gd,
kart_input.gd, kart.gd, features_test.json, manifest.gd.

## What shipped
- Settings menu **COMFORT & CAMERA** section (built only while flag
  `comfort_settings` is on): Cam Shake / Smart Steer / Auto Gas toggles,
  FOV Kick 0–100%, Cam Distance 50–150%, Cam Height 50–150%, Field of View
  80–120% (Sam-approved short list), RESET button.
- Persistence: `user://settings.cfg` `[comfort]` section; every read AND
  every setter clamped (house rule).
- Camera: Settings layer read LIVE per frame on top of the g92 JSON layer
  (pause-menu slider changes apply immediately); shake trigger double-gated
  (`_t.shake_enabled and c_shake`); snap() gets the same scales.
- Auto-gas: injected in `KartInput.gather()` only when neither gas nor brake
  held; `auto_gas` marker makes the countdown rev block skip injected gas —
  otherwise auto-accel users would over-rev into the wheelspin penalty every
  launch (found in design, not by Sam).
- Smart-steer: carrot-assist racing-line pull at ~1/4 gain
  (`features_test.json comfort.smart_steer_gain` = 0.55), grip-only (never in
  drift/spin), never for autopilot, v > 5 only.

## Verification done
gdparse on all 6 .gd; guard/identity audit script ALL PASS (defaults =
100%/on/off = pre-g97 math; all seven earlier flags preserved); device
sha256 match on all 7 files; commit verified `git show --name-status`.
NOT COMPILE-TESTED — Sam is the first to run it.

## Sam gate (PENDING)
1. Settings (title screen or pause mid-race): new COMFORT & CAMERA section.
2. Drag Cam Distance / Height / FOV mid-race from pause — feel changes live.
3. Toggle Cam Shake off → boost has no shake; FOV Kick 0% → no speed zoom.
4. Auto Gas ON → kart drives itself forward; brake still brakes; launch is
   neutral (no boost, no wheelspin).
5. Smart Steer ON → gentle pull toward the line at speed; off = today.
6. RESET button → everything back to today's exact feel.
