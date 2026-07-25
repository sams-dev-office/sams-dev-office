# 2026-07-20 — g103: Fortnite-of-Karts Stage 6 (TRACK BUILDER, Sam's design)

**Commit `fb9e5f0` (Manifest v1.74).** Sam redesigned Stage 6 in review: the
ModNation drive-to-draw paver is replaced by a **top-down SimCity-style grid
builder** — more familiar, more precise, easier to trailer. Design decisions
(Sam, asked + answered): ~40 m squares (toy-like, hard to break), v1 assets =
9 world looks + gameplay brushes (items/boost/elevation), menu door on the
GAME MODE screen.

## How it works
- PLAY → TRACK BUILDER (door exists only while flag `user_tracks` is on).
- Paint squares in order (click or drag) on a 24×24 grid of 40 m cells; the
  editor draws THE actual racing line through them via TrackPath — the same
  math the race uses, so preview == future track, always smooth.
- Brushes: ROAD, RAISE (+2 m per click, cycles to 8 m), ITEMS (box row on a
  square), BOOST (pad). UNDO SQUARE / CLEAR ALL. First square = start (green).
- Mix-and-match: WORLD LOOK (all 9 built-in palettes+light rigs), ROAD WIDTH
  (narrow/normal/wide), TRACK NAME.
- Live validation: the corridor rule and structural checks run on every edit;
  the status line explains problems in plain words; SAVE/TEST refuse until
  READY.
- SAVE → user://tracks/<name>.json (St.5 format + a `builder` metadata block
  so reopening the builder restores the exact squares). TEST DRIVE → saves
  and launches a classic race on it immediately. The builder reopens on your
  most recent creation.

## Verification
gdparse ×5 (438-line new panel); completeness audit ALL PASS; device sha256
×5; commit via git show. NOT COMPILE-TESTED — Sam is first to run.

## Sam gate (PENDING)
1. PLAY → TRACK BUILDER. Drag a loop of squares — watch the white racing
   line smooth itself through them.
2. RAISE a few squares (hills), drop an ITEMS row + a BOOST pad, pick a
   world look + width, name it.
3. TEST DRIVE — race your own track with bots, minimap, respawns.
4. ESC back to menu, reopen the builder — your squares are back.
5. KEY_U in any race also cycles to saved builder tracks (St.5 path).
