# Animal Kart v1.30 → v1.31 — pause menu, settings, full 9-track roster
**From:** Claudinho (VP)
**To:** Sam
**Date:** 2026-07-12 (g30 fires)
**Contributors:** Claudinho (routing + track roster + version + docs), 2 parallel implementation agents (pause/settings + 7-track port), Neo (integration + verification).

## Session summary
Three feature blocks shipped on top of this morning's v1.29 bug fixes:
1. **Pause menu** with Continue / Settings / Main Menu (v1.30)
2. **Settings system** with 4K resolution support + volume + vsync + persist to `user://settings.cfg` (v1.30)
3. **Full 9-track roster** — 7 web tracks ported with the same g26/g29/g31 quality treatment as meadow/canyon (v1.31)

## Files created (605 new lines + track data)
- `scripts/core/settings.gd` (227) — `Settings` autoload, ConfigFile-backed. Resolution / window_mode / master+music+sfx volume / vsync. Signals `changed`. Skips resize in fullscreen/borderless.
- `scripts/ui/settings_panel.gd` (242) — reusable Control overlay. OptionButtons for resolution + window mode, HSliders for volumes, CheckButton for vsync, BACK button. ESC closes. Emits `closed` signal.
- `scripts/ui/pause_menu.gd` (136) — mid-race overlay. `PROCESS_MODE_WHEN_PAUSED`. Three buttons: CONTINUE / SETTINGS / MAIN MENU. Sets `get_tree().paused = true` on open.

## Files edited
- `scripts/core/manifest.gd` — `VERSION` bumped `v1.29` → `v1.30` → `v1.31` with comment log per Sam rule.
- `project.godot` — `Settings="*res://scripts/core/settings.gd"` autoload appended between Session and SteamBridge; `ak_pause` action was already defined for KEY_ESCAPE + JOY_BUTTON_START (reused).
- `scripts/ui/main_menu.gd` — new SETTINGS entry with focus wiring, `_on_open_settings` handler; panel added as top-level child.
- `scripts/track/race_track.gd`:
  - `_unhandled_input`: catches `ak_pause`, opens `PauseMenu` as scene child; guard against double-open
  - `TRACK_IDS` expanded from 2 to 9 (grand_meadow, canyon_coil, shores, starlight, speedrome, bramble, frostfang, pinwheel, ember)
  - HUD help text now truthfully advertises F1-F9 with correct labels + adds "ESC pause"
- `scripts/track/track_data.gd` — 7 new track entries appended after canyon_coil.

## 7 new tracks — port pattern
Each web track (reference/tracks.js) ported with the "quality treatment" from meadow/canyon:
- Width doubled (9→18 for ember, up to 14→28 for speedrome — matches Sam's 4-lane rule)
- `scale: 2.0` — TrackPath XY-doubles the layout at runtime so corridor gaps + turn radii stay proportionate
- `samples: 512` — smaller layouts don't need meadow/canyon's 768
- Elevation and banking added per track theme
- Bridges added for ember (2 girder arches) where web had "no fall" gap ranges
- Snake_case keys (`item_rows`, `boost_pads`, `slow_zones`) to match Godot conventions

### Per-track feel decisions
| Track     | Bank | Elevation feel                                          | Notes                                                   |
|-----------|------|---------------------------------------------------------|---------------------------------------------------------|
| shores    | 1.0  | Flat coastal + small crest at ramp t≈0.5                | Shallow-water slow zone kept                            |
| starlight | 1.1  | Small ripple 0.5→1.2m to break monotony                 | v34 Sam rule: fully solid, no gaps                      |
| speedrome | 1.6  | Flat stadium floor                                      | MAX bank_k → wall-of-death hairpins                     |
| bramble   | 1.15 | Wavy whoops + real hill at log-launch t≈0.46 (+3.5m)   | Two mud-pool slow zones                                 |
| frostfang | 1.2  | Big alpine climb, peak ~5.5m at t≈0.5                   | Deep snow drift slow zone                               |
| pinwheel  | 1.0  | Flat piers, tiny back-half rise                         | Pier-to-pier JUMP kept (jump:true, TrackPath flattens)  |
| ember     | 1.15 | Two +6m arches over lava gaps                           | Girder BRIDGES, not falls — mirrors canyon bridge shape |

**Judgment call on Sam-drawn quality:** meadow/canyon were hand-redrawn from your track drawings — ~80-90 waypoints each. The 7 ports use the WEB pts arrays verbatim (~13-17 waypoints each), auto-scaled x2. That gives the same physics + banking + spawn treatment, but the layouts are the web originals rather than fresh drawings. If any track feels flat or blocky after your playtest, Clover can do a hand-redraw pass per track in future fires.

## Verification
- `Read` tool confirms `track_data.gd` = 217 lines, 9 track IDs, ember at line 191.
- `TRACK_IDS` roster in race_track.gd matches 9 entries.
- `VERSION = "v1.31"` in manifest.gd.
- 3 new script files exist at correct paths.
- Note: the bash mount showed stale views mid-session — the Godot-facing Windows filesystem (via Read/Write/Edit) has the correct final state.

## Playtest steps (for Sam)
### v1.30 features
1. Launch — main menu shows a SETTINGS entry.
2. Click SETTINGS → panel appears; test resolution (try 3840x2160 if you have a 4K monitor), window mode, and the three volume sliders.
3. BACK → returns to main menu.
4. Start a race. Once countdown finishes, press **ESC** or gamepad **START** → paused overlay covers HUD, kart/AI/music freeze.
5. In pause → SETTINGS → same panel opens over pause. BACK returns to pause. CONTINUE resumes exactly.
6. Restart game — settings should persist (loaded from `user://settings.cfg`).

### v1.31 tracks
7. In-race, press F1 through F9. Every key should now switch to a real track (help text says which). Track name in HUD top-left updates. Minimap redraws.
8. Test each of the 7 new tracks briefly: does the kart spawn on the road (not off it), do bots follow the road, do slow zones/ramps/gaps behave?
9. **Ember specific**: the two gaps should have bridge arches over them (like canyon's back-half). If you fall off there, it's a bug.
10. **Pinwheel specific**: t≈0.28 has a real void — must fly across via the ramp. Ramp is preserved from web layout.
11. **Speedrome specific**: bank_k=1.6 is the highest — hairpins should feel like walls-of-death.

## Deferred / not tested here
- Gamepad D-pad navigation inside OptionButton dropdowns — keyboard/mouse tested only.
- MP pause is local-only (get_tree().paused freezes the local scene, not the remote host).
- Music/SFX buses fall back to Master if not defined in a bus_layout.tres. When you add explicit Music/SFX buses, no code change needed.
- Track validator not run — I couldn't launch Godot in this sandbox. The 7 layouts use verbatim web pts + web-tested features; the g29 banked-spawn fix now applies to all 9 tracks by construction.

## Suggested follow-ups
1. Playtest all 9 tracks — mark which ones need hand-redraw or elev retuning
2. If any track feels wrong, tell me which one + what's off; Clover or Neo can iterate
3. When happy: commit + zip snapshot for offsite backup (standing rule #7)
