# 2026-07-20 — g96: Fortnite-of-Karts Stage 1 (movement/stats/odds → JSON)

**Commit `96857f6` (Manifest v1.62), repo animal-kart.** Stage 1 of
PROMPT_FORTNITE_KART_MASTER.md shipped as **g96** (plan said g93; g93–g95 were
consumed by the seam-seal sessions).

## What shipped
- `assets/config/movement_tuning.json` — every kart.gd retune literal from
  AUDIT §1.4 (47 keys incl. tier arrays), flag `movement_tuning`. kart.gd
  caches them in `_load_tuning()` (runs each rebuild/race restart) and prints
  `[MovementTuning g96] flag=<bool> checksum=<int>` in BOTH flag paths —
  identical checksum = identical numbers.
- `assets/config/character_stats.json` — racer stats + kart mods overrides
  consulted inside `Manifest.kart_stat()` (audit §8 option b), flag
  `character_stats_json`. The future IP-onboarding stat surface.
- `assets/config/item_odds.json` — ITEMS roll weights (flag `item_odds_json`),
  pushed into `Manifest.ITEMS` by `FeatureFlags.reload()`; invalid rows fall
  back per-item to shipped weights. ITEMS is now `var` (literal verbatim).
- All three flags ON in features_test.json (Sam's call); every JSON value
  copied VERBATIM, so feel is identical either way.

## Deliberate exclusions
- Tumble/spin CURVE internals (`Kart.tumble_offset`, `TUMBLE_DUR`) stay const:
  shared player/AI/puppet statics (audit Appendix B trap 2).
- Sacred drift trio (grip 1.8 / 0.607 / 0.022) externalized VERBATIM.
- hop_time README warns about the `_remote_visual_tick` mirror.

## Verification done
gdparse on all 3 .gd; JSON↔code literal cross-check script ALL PASS (values,
flag-off identity, g92 flags preserved); mount byte-hash match on all 7 files
(device-side sha256 vs container copies — uploads-cache staleness worked
around); commit content verified via `git show --name-status` (7 files, no
strays). NOT COMPILE-TESTED — Sam is the first to run it.

## Sam gate (PENDING)
Drive grand_meadow + one night track. Feel must be UNCHANGED. Then flip
`movement_tuning` false in features_test.json, restart the race, compare the
two checksum prints — they must be equal.

## g96.1 addendum — button-operated test (commit `476c74a`, Manifest v1.63)
Sam: "can I do a button press? not a fan of messing with codes." Added **KEY_T**
in-race (debug builds): flips `movement_tuning` via a SESSION-ONLY FeatureFlags
override (JSON files never written), re-runs the kart's `_load_tuning()`, and
flashes `TUNING JSON ON/OFF — numbers MATCH / DIFFER` on the HUD. With the
stock JSON it must say MATCH in both directions — that IS the Stage-1 gate,
no file editing required. Standing rule going forward: every Sam gate ships
with a button or UI, never a file edit.
