# STAGE 3 — MULTIPLAYER 2-INSTANCE GATE (drive checklist) — 2026-07-24

This is the beta-sweep's **§4 "beta gatekeeper."** Per the plan, nothing downstream
(achievements wiring, any further `net/` or `race_director.gd` work) proceeds until this
passes. It's also the **first real 2-instance drive** of the MP path — so expect it may
surface genuine breakage; that's the point of the gate.

---

## STATIC PREP RESULT — net stack reads STRUCTURALLY SOUND
Verified in code so you don't burn the session on my uncertainty:

- **Build must print `v2.01`** (`manifest.gd:344`). A different number = stale build → stop, rerun.
- **Transport:** host-authoritative WebSocket. HOST (player 1) runs `KartServer` on **port 7777**; JOIN connects to `Session.net_address`, **pre-filled to `127.0.0.1:7777`** — a same-PC test needs zero typing. (`session.gd:19`)
- **Menu path:** Main Menu → **MULTIPLAYER** → **HOST RACE** (instance A) / **JOIN RACE** (instance B). MP forces classic Race in v1. (`main_menu.gd:295`)
- **Field = 8 karts** (2 humans + 6 AI fill). (`kart_server.gd`, `FIELD=8`)
- **Handshake:** hello → welcome → lobby → clock-sync (5 pings, median offset) → start (grid) → countdown (absolute server go-time) → race. Countdown fires on an ABSOLUTE server timestamp, so a skewed local clock can't launch early. (`net_client.gd`)
- **State:** each client sends its kart at **20 Hz**; remotes render **100 ms interpolated** behind; drift/boost booleans ride the nearest snapshot (never lerped). (`net_client.gd`)
- **Events:** 10 host-authoritative kinds (item_use / pickup / bump / checkpoint / lap / finish / spin / shield / hop / warn). Item outcomes flow host→victim, so both instances should agree. (`net_protocol.gd`, `race_director.gd`)
- **Grid:** ONE shared slot formula (`TrackPath.grid_slot`) paints the boxes AND spawns every kart (g87). (`kart_server.gd:273`)
- **Item flags** (`double_item_boxes`, `counterplay_items`) are **ON** in `features_test.json` (verified in the Stage 1 static prep), so the item tests below will actually exercise.

## THREE THINGS THAT WON'T WORK IN MP — BY DESIGN, NOT BUGS
Don't report these as failures:

1. **Hold-behind shield trail** (`item_hold_shield`) is LOCAL-races-only (`race_director.gd:115`, `net_mode == LOCAL`). Holding the item button in MP won't trail a shield.
2. **Trailed-item "eats a rear hit"** adjudication is also local v1 (host adjudication for remote trailers = the St.3 follow-up).
3. **Knockout / Time Trial** aren't available over the wire (MP = classic Race in v1; MP modes = the St.4 follow-up).

---

## HOW TO RUN TWO INSTANCES (pick one)
- **Easiest — editor:** Debug menu → **Run Multiple Instances → Run 2 Instances**, then F5. Two windows from one editor.
- **Cleaner teardown — exported build:** run an exported `.exe` twice (or editor + one `.exe`). Bonus: this also lets you compare an `.exe` close vs the editor close for the parked whole-PC-freeze-on-close bug.
- Same PC is fine — only the HOST binds 7777; JOIN talks to it over loopback.

## SETUP
1. Both instances: confirm the build print says **`v2.01`**.
2. Instance A → MULTIPLAYER → **HOST RACE** → pick kart → land in **HOST LOBBY** ("Listening on port 7777").
3. Instance B → MULTIPLAYER → **JOIN RACE** → IP pre-filled `127.0.0.1:7777` → **JOIN LOBBY** → you should appear in A's roster.
4. Instance B: press **READY** (green pip). Instance A: press **START RACE**. Both load the track and count down together.

Report each item **✅ / ❌ (+ what you saw)**. Order is chosen so a lobby failure stops you before the race items.

### 1. Lobby + join  *(do first)*
- B's name shows in A's roster within ~1 s; READY flips the pip on BOTH screens.
- **PASS =** roster + ready state agree on both instances.

### 2. Countdown sync
- After START, both instances GO at the same instant.
- **PASS =** no early/late launch on either screen.

### 3. Grid agreement (g87)
- At the line, all 8 karts sit inside their painted grid boxes — same layout on both screens.
- **PASS =** no kart floating between/outside a box; host and client see the same grid.

### 4. Remote movement / interpolation  *(the core)*
- Drive near each other; watch the OTHER kart on your screen — smooth motion, corners track cleanly.
- **PASS =** remote kart moves smoothly (100 ms behind is normal); no jitter, rubber-band, teleport, or snap.

### 5. ⚠ Cropped puppet  *(KNOWN OPEN BUG — the main thing to pin down)*
- Look hard at the other player's kart. Is any part clipped / cropped / missing (body, wheels, driver)? Note exactly WHEN and WHERE — spawn? at speed? drifting? a certain camera angle?
- This one's already on the board unfixed. **Your precise description here IS the repro that lets me fix it.**

### 6. Drift-hop replication (EV_HOP)
- When the other player drift-hops, their kart should visibly hop (small arc) on your screen.
- **PASS =** remote hops show.
- **Watch (not a bug):** start-line **wheelspin is NOT sent over the wire** (it's not in the state schema and not an event), so a remote kart's over-rev wheelspin visual likely won't show — just confirm it doesn't look broken.

### 7. Item events across the wire  *(St.3 — the headline of this gate)*
Run each with the other player; confirm BOTH instances see the SAME outcome:
- **Acorn throw:** hit them → they spin out (EV_SPIN) and see the ~2 s warning (EV_WARN) just before impact.
- **Bump:** ram each other → both screens show the knock.
- **Double box:** grab a double item box → you get 2 charges (EV_ITEM_PICKUP); count is right on-screen.
- **Magpie Drone:** use it → the leader visibly bleeds speed (repeated EV_SPIN slow) on BOTH screens.
- **Air Horn:** use it → it pops the target as expected on both screens.
- **PASS =** every outcome matches host + client — no "spun on my screen but not on theirs."

### 8. Puppet animation (8 karts)
- The 6 AI + the remote human animate cleanly — no frozen / T-posed / popping rigs.
- *(Note: with only 8 karts everything stays full-detail — the anim-LOD freezing starts above 10, which MP can't reach — so this just confirms puppets animate; it's not a true LOD stress.)*

### 9. Laps / rank / finish / results
- Both instances agree on lap counts, live rank order (RANK), finish order/times (EV_FINISH), and the final results table (RESULTS).
- **PASS =** identical standings + results on both screens.

### 10. Clean disconnect  *(optional)*
- Close instance B mid-race → A should drop B cleanly (host sweeps after ~12 s, sends BYE): no crash, no freeze.
- ⚠ Note whether CLOSING either instance freezes the whole PC (the parked teardown bug — good moment to observe editor vs `.exe`).

---

## REPORTING
Plain words is fine — e.g. *"lobby good, grid good, 5 = the other kart's back wheels vanish when it drifts, 7 magpie only slowed on my screen not his."* Every ❌ becomes a `SAM_GATE_TRACKER.md §E` hunt finding with your words as the repro. If the whole gate passes, **the beta gatekeeper is cleared** — achievements wiring + further net work unblock.
