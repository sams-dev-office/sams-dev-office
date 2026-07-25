# DEEP PROMPT — Fix multiplayer replication: remote karts don't show the drift-hop or spinning tires

**Symptom (Sam, 2 instances):** Positions sync correctly, but when one player does a **drift-hop**, the *other* player's screen doesn't show the hop, and the **tires don't spin** on remote karts. This prompt explains exactly how the network tick works, why these two things are invisible on remotes, and the precise fix. Work in the `animal-kart` Godot repo. **Verify with two running instances before declaring done.**

---

## PART A — How the multiplayer "tick" actually works (read first)
Host-authoritative over WebSocket. Files: `scripts/net/{net_protocol,net_client,kart_server}.gd`, `scripts/race/race_director.gd`, `scripts/kart/{kart,kart_assembly,racer_rig}.gd`.

1. **Two frame types on the wire** (`net_protocol.gd`):
   - **`STATE`** — the continuous per-kart snapshot, both directions, sent **20 Hz**:
     `{pid, x, z, y, h, v, drift, boost, t}` (positions are WEB space; `h`=heading/yaw, `v`=signed ground speed, `t`=client clock). Built by `NetProtocol.state_frame(...)`, sent by `net_client.send_state(x,z,y,h,v,drift,boost,t)` (`net_client.gd:202`).
   - **`EVENT`** — one-off, rare, *transient* things: `{kind, ...}`. Existing kinds: `EV_ITEM_USE, EV_ITEM_PICKUP, EV_BUMP, EV_CHECKPOINT, EV_LAP, EV_FINISH, EV_SPIN, EV_SHIELD` (`net_protocol.gd:40-47`). **This is the correct channel for a momentary action** — e.g. a hit spin-out is sent as `EV_SPIN` (`race_director.gd:366`: *"a remote human's kart is predicted on their machine — tell them to spin"*).
2. **Client → host → all.** The CLIENT predicts its own kart locally and sends its `STATE` at 20 Hz. The HOST (`kart_server.gd`) is the referee: it gathers every kart's authoritative state and re-broadcasts `STATE` at 20 Hz (`kart_server.gd:311-314`), and simulates AI + the host player.
3. **Remote karts are interpolated GHOSTS.** On each client, opponents are placed **100 ms behind server time** from a snapshot buffer:
   - `net_client.interp_state(pid, render_ms)` lerps between buffered snapshots and returns **only `{x, z, y, h, v}`** (`net_client.gd:228-263`, `_snap()` at 265). **Note: it silently drops `drift` and `boost`, which the STATE frame *does* carry.**
   - `race_director._client_place_remotes()` (`:802`) reads that and hands it to `_place_ai()`.
   - `race_director._place_ai()` remote branch (`:326-329`) does **exactly this and nothing more**:
     ```gdscript
     if a.remote:  # kinematic ghost: placed straight from the network snapshot
         node.position = WebConvert.pos(Vector3(a.rx, a.ry + 0.06, a.rz))
         node.rotation.y = a.rh
         return
     ```
4. **The local kart's "aliveness" (wheel spin, hop, drift lean) lives in `kart.gd` visual code that ONLY runs locally.** `_update_visuals(dt, cmds)` (`kart.gd:511`) is called **only** from `kart.gd:_physics_process` (`:149`), which does **not** run for remote ghosts. So none of that visual logic ever touches a remote kart.

**Mental model:** a remote kart is a puppet moved by strings (position + yaw). Everything that makes it *look* driven — tires rolling, the drift jump, the body lean — is computed in the local physics step, which puppets never run. Anything a puppet should show must be either (a) derivable from the data it IS given (`v`), or (b) sent explicitly as an EVENT.

---

## PART B — Root cause of each bug (grounded in code)

### Bug 1 — Tires don't spin on remote karts
- Wheel spin is `w.spin.rotation.x -= v * dt * 0.9` (`kart.gd:533`) inside `_update_visuals`, driven by the local sim speed **`v`**.
- `_update_visuals` never runs for remotes (see A.4), and even if it did, a ghost's local `v` is 0 — it isn't simulated.
- The **networked speed `v` is available** (sent in STATE, returned by `interp_state`) but is **discarded** — `_place_ai` uses only `rx/ry/rz/rh`, never `v`.
- ⇒ remote wheels never rotate.

### Bug 2 — Drift-hop doesn't show on remote karts
- The hop is a **visual-only** vertical arc: `_visuals.position.y = sin((0.22 - hop_t) / 0.22 * PI) * 0.5 if hop_t > 0.0 else 0.0` (`kart.gd:514`), driven by the local timer **`hop_t`**, set to `0.22` at the local hop trigger (`kart.gd:267` / `:273`).
- The hop is **not in the body transform** (it's an offset on the child `_visuals` node), so replicating `y` wouldn't carry it anyway.
- It is **never replicated**: no hop field/event exists, and `interp_state`/`_snap` even drop the `drift` flag that is on the wire.
- ⇒ a remote ghost's `hop_t` is always 0 → no hop, ever.

### Secondary (same root) — drift lean & boost visuals also missing on remotes
`drift` and `boost` are **sent** in STATE but **dropped** by `interp_state`/`_snap`, so remote karts also don't show the drift body-lean/yaw offset (`kart.gd:512-515`) or boost FX. Fixing the pipe fixes these too.

---

## PART C — The fix (do all three)

### Fix 1 — Drive remote wheel-spin (and the rig) from the networked speed `v`
The data is already there; just stop throwing it away and apply it every frame to the ghost.
1. In `net_client._snap()` keep `v` (it already does) — good. Also add `drift` and `boost` (see Fix 3).
2. Carry `v` onto the actor when placing remotes: in `_client_place_remotes()` / the host fold path, set `a.rv = s.v` (and `a.rdrift = s.drift`).
3. Add a **remote visual tick** that runs every frame for ghosts (they have no `_physics_process`). Cleanest: a small public method on the kart visual, e.g. `Kart.remote_visual_tick(dt, speed, drift, boost)`, that:
   - spins each wheel: `for w in parts.wheels: w.spin.rotation.x -= speed * dt * 0.9` (reuse the exact local factor so remote and local match);
   - feeds the rig: `parts.rig.set_speed(speed)` (`kart.gd:545` already does this locally; the rig self-derives steer from yaw change via `racer_rig _meas_speed/_proxy`, so this keeps limbs/lean alive);
   - decays and applies the hop (Fix 2) and the drift lean from `drift`.
   Call it from `_place_ai`'s remote branch (or right after placement in `_client_place_remotes`/host fold) with the ghost's `a.rv`, `a.rdrift`.
   - *Fallback if wiring `v` is awkward:* derive speed from the ghost's own position delta this frame (`(node.position - last_pos).length() / dt`), mirroring how `racer_rig._meas_speed` already estimates speed for remote rigs. Prefer the networked `v` — it's cleaner and already smoothed by interpolation.

### Fix 2 — Replicate the drift-hop as an EVENT (mirror the existing `EV_SPIN` pattern)
The hop is a momentary action, so send it as an event, not in the 20 Hz snapshot (edge-detecting a boolean across a 100 ms interpolation buffer is fragile).
1. `net_protocol.gd`: add `const EV_HOP := "hop"   # both ways {pid}`.
2. Emit it where the hop triggers (`kart.gd:267/273`, right where `hop_t = 0.22`): the kart's owner sends it. On a CLIENT that's `Session.net_client.send_event(NetProtocol.EV_HOP, {})` (server stamps pid); on the HOST, broadcast `EV_HOP {pid}` for host-owned karts (player + AI). Route/relay it the same way `EV_ITEM_USE` is relayed client→host→all.
3. On receipt (`net_client._on_state`/event handler → `race_director`), find that pid's ghost actor and set `a.rhop_t = 0.22`.
4. In the remote visual tick (Fix 1), decay `a.rhop_t` by `dt` and apply the identical arc:
   `kart_visuals.position.y = sin((0.22 - a.rhop_t) / 0.22 * PI) * 0.5 if a.rhop_t > 0.0 else 0.0`.
   (Use the same `0.22`/`0.5` constants so the remote hop is pixel-identical to the local one.)

### Fix 3 — Stop dropping `drift`/`boost` in interpolation (restores drift lean + boost FX on remotes)
- In `net_client._snap()` and the interpolation return, include `"drift": bool(s.drift)` and `"boost": bool(s.boost)` (booleans: carry the **nearest** snapshot's value, don't lerp).
- Carry to the actor (`a.rdrift`, `a.rboost`) and apply in the remote visual tick: the drift body-lean/yaw offset (`kart.gd:512-515`) and any boost FX, driven by `a.rdrift`/`a.rboost` instead of local input.

---

## PART D — Verify (mandatory, two instances)
1. Launch host + client (or two clients to a host). Have one kart drive and drift-hop.
2. On the OTHER screen confirm: **wheels rotate at a rate proportional to speed** (stop = still, fast = fast; direction correct), and a **drift-hop shows the vertical bounce + drift lean** at the right moment (allow the ~100 ms interpolation delay — the hop should land within ~1 frame of the position change).
3. Add a temporary debug print on the receiver: log `EV_HOP` arrival + `rv` per ghost per second; remove after.
4. Edge cases: rejoin mid-race (ghost buffer empty → no crash), packet gap (hop event lost → no stuck hop, `rhop_t` still decays), host's own AI karts also hop/spin on clients.

## PART E — Gotchas / why it's built this way
- **Interpolation lag is intentional** (100 ms behind = smooth). Don't "fix" the hop by predicting it early; send the event and let it play when the interpolated position gets there.
- **Booleans don't lerp.** Carry drift/boost/hop as nearest-snapshot or events, never `lerpf`.
- **Match local constants exactly** (`* 0.9` wheel factor, `0.22`/`0.5` hop arc) so remote and local look identical — mismatches read as "laggy," not "wrong."
- **Puppets have no `_physics_process`.** Anything visual for a remote must be pushed by the director's per-frame remote path, not assumed to run in the kart.

## Definition of done
On the other player's screen: tires spin with speed and drift-hops (bounce + lean) are visible and correctly timed, verified live with two instances; `EV_HOP` added to the protocol; `interp_state` no longer drops `drift`/`boost`; no regressions to local play.

*File:line anchors — STATE: `net_protocol.gd:32`; send_state: `net_client.gd:202`; interp/_snap: `net_client.gd:228-266`; remote placement: `race_director.gd:326,802`; EV_SPIN precedent: `race_director.gd:366`; wheel spin: `kart.gd:533`; hop visual: `kart.gd:514`; hop trigger: `kart.gd:267,273`; rig set_speed: `kart.gd:545`.*
