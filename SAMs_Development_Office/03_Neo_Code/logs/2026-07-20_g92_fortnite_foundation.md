# Neo log — 2026-07-20 — g92 Fortnite-of-Karts Stage 0 (special all-office fire)

**Fire type:** CEO special initiative (not a scheduled block). Chair: Claudinho.
**Repo:** animal-kart, commit `38ef0e7` on main, Manifest v1.60 → v1.61.

## Done
- Read-only audit delivered → `FORTNITE_KART/AUDIT_current_state.md` (hook points file:line).
- Implemented meeting decision D1 (all flag-gated, `assets/config/features_test.json`):
  FeatureFlags autoload · camera_tuning.json externalization (defaults = old literals verbatim) ·
  slipstream (director-side, WEB fwd = (sin h, cos h)) · GLB boost-pad revival (track_features wiring verbatim, `find_child("BoostPad")` classic-guard) · GameStrings.SLIPSTREAM.
- kart.gd deliberately untouched; puppet mirrors untouched; g89 auto-grant untouched.
- Verified: gdparse ×5 clean, JSON ×2 valid, race_director tail byte-identical, commit contains exactly 8 files (checked via `git show --name-status`, NOT `git diff HEAD~1` — that compares to worktree!).

## Traps hit (logged for the office)
- Stale `.git/index.lock` + undeletable `tmp_obj_*` from the sandbox → cleared lock via Blender-side `os.remove` (the documented workaround; needed TWICE — git re-leaves a lock it can't unlink after every operation from the sandbox. Assume a Blender lock-clear after any sandbox git commit in this repo).
- gdparse installs to `~/.local/bin` (not on PATH).

## HANDOFF
- **Sam gate:** drive test per `FORTNITE_KART/G92_TEST_REPORT.md`. Until his verdict, do not promote flags anywhere or build on g92 behavior.
- **Next stage:** master plan Stage 1 (movement-literal extraction) — `PROMPT_FORTNITE_KART_MASTER.md`. Entry criteria: none, but prefer after Sam's g92 verdict.
- **Standing:** every future Animal Kart prompt loads office-root `ANIMAL_KART_VISION.md` first (canon).
- Open Sam gates unchanged: g89-g91 items drive test, g87 grid reimport check, "other player cropped" cosmetic.
