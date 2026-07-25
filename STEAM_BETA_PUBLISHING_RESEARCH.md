# STEAM BETA / PUBLISHING RESEARCH — Animal Kart
**Saved 2026-07-21, the day Steamworks went OFFICIAL.** 🍾
Companion to `STEAMWORKS_ENTITY_SETUP.md` (the entity/tax playbook that got us here).
Living doc — agents append findings; VP mirrors decisions into `00_VP_Claudinho/steam_beta_roadmap.md`.

## 1. The tool that matches Sam's ask exactly: STEAM PLAYTEST
Source: partner.steamgames.com/doc/features/playtest
- **Free** for us and for players, no matter how long it runs.
- Separate **child appID** linked to the main game — playtest playtime, reviews,
  refunds, wishlists are all ISOLATED from the real game's metrics.
- Players click **"Request Access" on our store page** — no keys, no friction.
  Two modes: **limited signup** (we approve batches — closed beta) or **open
  signup** (auto-accept — open beta). Keys are also possible if we want them.
- **Duration is fully ours**: run it a few days, weekend windows, or 24/7;
  deactivate anytime and restart later. So Sam's "few days or 24/7 depending on
  cost" = on Steam's side there is NO cost difference. The only cost variable is
  our own servers (see §4).
- No monetization allowed in a playtest (it must be free — fine for beta).
- Review checklist for the playtest app is tiny: capsule images + icons only.
- No hard tester cap (Valve only suggests switching to open signup past ~50k).

## 2. Store page + release mechanics (the clock we must respect)
Source: partner.steamgames.com/doc/store/releasing, /doc/store/coming_soon
- **$100 Steam Direct fee per appID** (recoupable once the game passes $1,000
  adjusted gross). The Playtest child app does NOT need its own fee.
- Store ("Coming Soon") page review: **3–5 business days** (submit 7+ days early).
- Page must be public **≥2 weeks** before release ("coming soon" minimum).
- **Wishlists start accumulating the moment the page is live** → the page should
  go up MONTHS before launch, and the playtest button rides on that page.
- Build review is a separate checklist before release.

## 3. Steam Next Fest (the big wishlist engine — ONE shot per game, ever)
Source: partner.steamgames.com/doc/marketing/upcoming_events/nextfest/2026october
- **October 2026 edition: Oct 19–26. Registration closes Aug 31, 2026.**
  Requires: published store page + a playable DEMO live by fest start + release
  AFTER Oct 26. Next edition: **February 2027**.
- A game may participate in exactly ONE Next Fest — do not burn it early.
- DECISION FOR THE OFFICE: is Animal Kart demo-polished by mid-October (register
  by Aug 31), or do we target Feb 2027 with the UGC track builder as the hook?

## 4. Multiplayer / server cost reality for the beta
- Animal Kart MP today = **player-hosted host/join (WebSocket, port 7777)** —
  a beta of race + builder + local modes costs **~$0 in servers**.
- **Steam Datagram Relay (SDR)** is free for Steam games: relays traffic over
  Valve's backbone, gives NAT traversal + IP privacy (no port forwarding for
  hosts). Needs Steamworks SDK networking integration (GodotSteam for Godot 4.4)
  — Wise Guy to build the knowledge file before Neo touches netcode.
- Dedicated servers only become a cost topic at Stage 8 scale (15–100 player
  stress ladder). Few-days windows vs 24/7 only matters THEN — and even then the
  lever is how many regions/instances, not Steam.

## 5. Draft "road trip" skeleton (for the office to attack, NOT final)
1. **NOW → gate-clearing:** Sam finishes the pending drive-gates (g96–g104);
   stability pass; builder polish. Meanwhile: create the Animal Kart app in
   Steamworks ($100), start the Coming Soon page assets (Clover).
2. **Page live** (wishlists on) + Playtest app created (free).
3. **Closed playtest** — limited signup, small batch, a few days. Feedback loop.
4. **Open playtest windows** (weekends) → **24/7 open beta** once stable.
5. **Next Fest** (Oct 2026 if demo-ready — register by Aug 31 — else Feb 2027).
6. **Launch** after 2-week Coming Soon minimum + build review.

## 6. Open questions for agents
- Clovis: comparable indie kart/MP betas — sizes, durations, retention, what worked.
- Money Guy: full cost model (fee, capsule art, trailer, any server line) + Steam's 30% rev share context.
- Marketing Guy: playtest-signup funnel + wishlist campaign + Oct-vs-Feb Next Fest rec.
- Clover: complete store-page asset checklist w/ dimensions.
- Wise Guy: GodotSteam integration path (achievements, SDR, lobbies) for Godot 4.4.
