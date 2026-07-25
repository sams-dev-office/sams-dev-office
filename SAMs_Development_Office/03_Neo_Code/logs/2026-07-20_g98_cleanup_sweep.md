# 2026-07-20 — g98/g98.1: the g89/g90 cleanup sweep (PROMPT_g90 Step 5)

**Commits `c521ad7` + `b60bb5f` (Manifest v1.66).** Sam's drive verdict given
("looks good", sweep requested) — the gate that held this since 2026-07-19.

- `G89_DEBUG_AUTO_ITEM` const (race_director.gd) + applier (race_track.gd)
  DELETED — items come from boxes only; grep for G89_DEBUG is clean.
- 83 one-off files (G89_*.py fix scripts, _g89_/_g90_ renders+json+logs,
  _markcheck_/_markings logs, _RUN_ALL_MARKINGS.bat, BLENDER_ROAD.py.bak_g93)
  MOVED to office-root `_to_delete_g89_g90_sweep/` — nothing hard-deleted;
  Sam purges the folder himself. Berry re-roll scripts G90_BERRY_R1/R2 kept.
- The 4 tracked one-offs also git-removed (g98.1). Sam's own pending worktree
  deletions left untouched.
- Office-root zips (animal-kart.zip 682 MB etc.): spec says "if Sam agrees" —
  ASKED, awaiting answer.
- Blender-side mkdir at office root = Access denied (Sam-Dev can write inside
  the repo but not create root-level folders) — moves done via device_bash mv.

**Sam smoke test:** one full race; expect NO item at start (boxes only), and
the T / Y debug keys + new COMFORT & CAMERA settings all still work.
**Stage 3 entry criteria are now MET.**
