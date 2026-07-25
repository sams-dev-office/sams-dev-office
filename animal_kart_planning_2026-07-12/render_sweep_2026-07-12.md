# Animal Kart — Static Render Defect Sweep (v1.46, 2026-07-12)
**Author:** Wise Guy + Clovis static code review (no runtime)  
**Method:** Cross-reference every track-generation file against per-track configs in `track_data.gd`. Zero speculation — every path/line pointer verified against source.

## Ranked defects

### 1. Pinwheel "jump gap" is fully filled in — road ribbon AND collider span the void (HIGH · hard) — FIXED in v1.47
- Root: `is_fall: bool = t.get("fall", false)` gates every "remove road at jump gap" branch. No track in `track_data.gd` sets `"fall": true`.
- Sites: `track_surfaces.gd:147, 165, 280, 285` (visual `road_filter`, `road_col`, collider `jump_filter`), and `track_env.gd:56` (water plane + `KillVolume` also gated on `is_fall`).
- Symptom: on `pinwheel` (t=0.28–0.30, `{"jump": true}`) the road strip draws through the gap tinted `0x3A3F45`, the trimesh collider is present, and there is no water/kill volume. The mandatory pier-to-pier leap is neutralized — the player just drives across; nobody ever "falls."
- v1.47 fix: derived `is_fall` from `t.gaps.any(g.jump)` in all three sites.

### 2. Ember: bridge pillars never drawn on either arch (HIGH · med, Sam's known residual) — FIXED in v1.47
- Site: `track_features.gd:384` — `if h < 2.5 or p.deck[i] != 1: continue`.
- Ember `elev` keeps both `t_under` and `t_over` at ~6 m (`[0.22,6]…[0.28,6.3]…[0.3,6]` on arch 1; `[0.68,6],[0.72,6]` on arch 2), so `TrackPath._deck_spans()` never marks any sample as deck (needs `ys[i]-ys[j] ≥ 3.5`). Result: `p.deck` is all-zero on ember → `bridge_supports()` bails on every sample. The 6 m amber road ribbon floats with no columns.
- v1.47 fix: `_deck_spans()` extended with t_over-proximity fallback → deck spans now flag ember arches → pillars draw.

### 3. Ember: grass aprons + earth skirts still climb the arch approach (HIGH · med, same residual family) — FIXED in v1.47
- Site: `track_surfaces.gd:181–182` (`deck_seg` gates `apron_filter`) and `_skirt()` `track_surfaces.gd:249`. Both skip only when `p.deck[i]==1`.
- Because ember `p.deck` is all zeros, aprons draw at 5–6 m along the arch approach (t≈0.15–0.18, 0.30–0.34, 0.60–0.62, 0.72–0.75) and `_skirt()` extrudes a solid earth wall from that height down to y=-0.05. The arches read as giant dirt hills instead of steel girders bridging lava.
- v1.47 fix: cascaded automatically from Fix #2. Same `p.deck` array now flags ember arches, so `apron_filter` and `_skirt()` both stop drawing on the arches.

### 4. Boost pads and slow zones ignore road banking (MED · easy) — FIXED in v1.47
- Sites: `track_features.gd:293` (`boost_pads`) and `:331` (`slow_zones`). Both use `pt.y + DECAL_Y` and only `rotation.y = pt.h` — no `rotation.z = pt.bank` like ramps do (`:272`).
- Worst offenders: speedrome (`bank_k=1.6` MAX camber, boost pads at t=0.2 and 0.72), frostfang slow zone t=0.38–0.43 on 4-5m climb, shores slow zone overlapping ramp descent.
- v1.47 fix: added `q.rotation.z = pt.bank` to both.

### 5. Ember: two ramps back-to-back at t=0.44 and t=0.48, len 0.03 each (MED · easy) — FLAGGED
- `track_data.gd:197` — `[{"t":0.44,"len":0.03},{"t":0.48,"len":0.03}]`. Ramp bodies are 8 m long along travel (`track_features.gd:232`), placed at `r.t+0.006`. The wedges are only ~30 m apart on a widened 18 m corridor — likely reads as one confused double-wedge, and the two colliders can intersect the kart on landing. Elevation at both t values is 0 (knots at 0.4 and 0.6 both = 0), so they lie on flat road with no jump payoff.
- v1.47 disposition: LEFT AS-IS. Could be intentional double-jump section. Sam decision needed before touching data.

### 6. Ember item row at t=0.68 sits inside the second bridge gap (LOW–MED) — OUT OF SCOPE
- `track_data.gd:195` — `item_rows: [0.12, 0.4, 0.68, 0.9]`. Gap 2 is t=0.62–0.72. Item spawner code not in `scripts/track/` — depends on race_director / item_spawner behavior. Flag for follow-up.

### 7. Pinwheel launch ramp overlaps the (broken) jump gap (LOW · trivial) — NON-ISSUE after v1.47
- `ramps: [{"t":0.265,"len":0.03}]`, gap 0.28–0.30. Wedge center placed at t=0.271, but the 8 m body extends ~4 m into the gap span. With v1.47 the gap is a real void and the wedge tail hanging over lava IS the launch pad edge.

### 8. Ramp bank match uses `absf(sin(bank))·half_w` (LOW · med) — LATENT
- `track_features.gd:269–272`. Road's inside edge is clamped at `-0.35`, ramp lift assumes full geometric camber. On sharp banked corners the ramp's inside edge sits ~0.3 m above the road (float) while the outside is flush. No current track puts a ramp on hard bank, so latent only.

### 9. `TrackData.by_id` silent fallback to grand_meadow (LOW · easy) — LOGGED, DEFERRED
- `track_data.gd:208–216` — `push_error` fires but still returns `TRACKS[0]`. Log-only mitigation is in place.

## Sweep results for scan checklist

- `TODO / FIXME / HACK / XXX / WORKAROUND` in `scripts/track/*.gd`: **none**.
- `z_index / render_priority / depth_test`: **none**. Z-stability is handled purely by per-strip `Y` offsets (`EDGE_Y=0.012 … DECAL_Y=0.20`). Risk sites are the ones without bank match (defect #4), not depth flags.
- `push_warning / push_error`: only two intentional ones — `track_data.gd:215` (unknown id) and `track_surfaces.gd:125` (g9 no-COLOR guard). `print` calls are benign build/probe logs.

## Per-track quick verdicts (post-v1.47)

- **grand_meadow** — bridge (t_under=0.5645 elev 0, t_over=0.6738 elev 6): clean, deck fires, pillars draw. OK.
- **canyon_coil** — two crossings within 0.045 lap; decks fire independently; twin bridge should look fine. OK.
- **shores** — slow zone overlaps ramp descent (defect #4 fixed). OK.
- **starlight** — trivially flat, no bridges/gaps. OK.
- **speedrome** — highest bank (`bank_k=1.6`) — defect #4 fixed. OK.
- **bramble** — mild #4 case, fixed. OK.
- **frostfang** — big 5.5 m hill; slow zone at 4–5 m elev — #4 fixed. OK.
- **pinwheel** — #1 fixed. #7 non-issue.
- **ember** — #2 + #3 fixed. #5 flagged for Sam.
