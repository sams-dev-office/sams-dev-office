# Hamster Defense — Strategic Roadmap

**Date:** 2026-07-09
**Author:** Claudinho (synthesizing Clovis + Clover + Neo + Wise Guy + Money Guy + Marketing Guy fires)
**Trigger:** Sam manual poke — "brainstorm what's done and what's needed to make it smoother and better, e.g. ranked mode and server memory for player saves"

---

## Where we are today (verified from the shipped repo)

- **Live:** https://shiny-cafe-676.higgsfield.gg/ — 1v1 real-time PvP tower defense, 144 plays, 5 users.
- **Stack:** vanilla JS + Canvas 2D client; Cloudflare Workers + Durable Objects (one DO per game shard) server. Server-authoritative already (cheat-resistant baseline).
- **Balance:** single source of truth in `assets/balance.js`, compiled into `server.js` via `tools/build_server.py`. Patch cycles are trivial.
- **Test suite:** mechanics + smoke + fire + animation invariants — all four gates a release.
- **What is NOT built:** player accounts, persistent stats, unlocks, cosmetics, ranked mode, ELO/MMR, seasons, leaderboards, replays, tournaments, monetization surfaces.

The architecture is well-positioned. Everything the specialist agents recommend below plugs into Cloudflare-native services with no framework migration.

---

## The three-phase roadmap (ranked by impact ÷ effort)

### PHASE 1 — Accounts & saves (2-3 weeks, cheap, unlocks everything else)

Nothing else on this roadmap is possible without persistent identity. Ship this first.

- **Auth: OAuth-only (Discord + Google), no passwords.** Cloudflare Workers has no first-class end-user auth product; skipping passwords dodges the argon2/bcrypt WASM detour. Session tokens in KV (30-day TTL). If Sam wants email/magic-link, Clerk verifies JWTs in Workers in ~2 ms and has a generous free tier — cleanest bolt-on.
- **Storage: D1 as truth, DO storage as per-match hot cache.** Schema is small — `users`, `player_stats`, `unlocks`, `sessions`. One D1 write per player per match (batched at match end); never write to D1 mid-tick.
- **Anti-cheat foundation:** provisional MMR for the first 10 matches (hidden, non-rank-affecting) + KV per-IP account-creation counter (5/day). Kills smurf farming before rank pressure exists.

**Deliverable:** players log in, see their W/L, come back to the same identity across sessions. Nothing else visible yet — but the foundation is in.

### PHASE 2 — Ranked mode + seasons (3-4 weeks)

This is the flagship feature Sam asked about. Genre research is emphatic on the pattern.

- **Rating: Glicko-2.** Justified over open Elo because Glicko-2's rating deviation converges new players ~3× faster and shields veterans from smurf shock — worth the ~40 lines of extra math for a 1v1 competitive game.
- **Season length: 4 weeks with a weekly mini-season pulse.** Industry standard (Clash Royale ~34 days, Marvel Snap ~1 month, Bloons TD Battles 2 = 28 days split into 4 weekly minis, Brawl Stars 28-35). *Tension flagged:* Marketing Guy leaned toward 6-8 weeks given the small (~144) player pool needing time to fill queues. Recommendation: **start at 4 weeks, monitor season-1 queue times, extend to 6 weeks in season 3 if fill is thin.**
- **Soft reset, not hard reset.** ~25 % trophy loss capped at 20 trophies. Every ranked TD that matters uses this — full resets destroy small-ladder retention.
- **Tier names — GARDEN, not medals.** Clover's pick: **Sprout → Sapling → Bloom → Harvest → Golden Sun → Legendary Oak.** Skip bronze/silver/gold entirely — clashes with the cozy cartoon vibe. Badges as embroidered patches or seed-packet stickers, no metallics.
- **Season themes tied to the garden cycle:** Spring Bloom (new-player-friendly patch), Summer Sun (biggest tournament), Autumn Harvest (cosmetic-heavy season pass), Winter Frost (experimental modes). This maps cleanly onto the aesthetic AND gives predictable content beats.
- **Leaderboards:** D1 indexed query for correctness; KV cache refreshed every 60s for hot reads. Promote to a `LeaderboardDO` (in-memory skip-list) if concurrent viewers exceed ~10k.
- **Ranked onboarding:** unlock at 10 casual wins OR account level 5, whichever first. Gate too high = empty queues; too low = new players get stomped. 3-match "placement garden" with a friendly hamster tutor for the first ever ranked run.

**Deliverable:** the game has a ranked ladder players actually want to climb.

### PHASE 3 — Monetization + retention (4-6 weeks after Phase 2)

**Day-1 monetization (cheapest, ships this month once Phase 1 is in):**
1. **Rewarded video** (Unity LevelPlay or AdMob) — one afternoon integration, global eCPM $10-$22, +30-66 % ARPDAU lifts typical, 62 % of devs report retention held or improved. "Watch ad → 10 soft currency" pattern. Zero pay-to-win risk.
2. **Cosmetics-only IAP** — one starter emote pack ($1.99), one hamster skin ($4.99). Legion TD 2 does ~$9.4 M revenue purely on cosmetics.

**Growth-phase monetization (once DAU > 1,000):**
3. **Season Pass ($4.99/mo)** — Pass Royale template. Cosmetic rewards only. Battle-pass buyers make +25 % more secondary purchases; ~85 % of top live-service games use one; well-run passes drive 15-20 % conversion at 1-40 % of total revenue.
4. **One limited-drop cosmetic per season** — mild FOMO, keeps veterans checking back.

**THE TRAP TO AVOID:** never lock gameplay-affecting content (towers, upgrades, ranked access) behind money. That's the Bloons TDB2 VIP mistake AND the Clash Royale Evolutions mistake — Clash Royale's revenue dropped from $74 M → $36 M in three months after gameplay-affecting P2W, and that was on a top-10 grossing game. Cosmetics-only is not a limitation; it's the moat.

**Retention hooks (parallel to monetization):**
- **Weekend "Garden Cup" tournaments** — single-elim, in-client bracket, auto-seeded by rank. Copies Rocket League's in-client tournament model. Weekly cadence, no ops overhead once the bracket runs itself.
- **"Plant a Friend" referrals** — invitee finishes 3 ranked matches → both get a cosmetic seed skin. Requires actual play, not just install.
- **Auto-clip share** — 15-sec MP4 of the match's largest HP swing with a Share button. HIGHEST leverage viral loop identified across all four research passes, but ALSO the biggest engineering lift. Schedule as a distinct 2-week project once Phase 3 monetization is stable.
- **Post-match "Which Hamster Are You?" MVP screen** — auto-generated silly title ("Carrot Baron", "Wall Whisperer"), auto-clip preview, rank progress bar as a seed-growing animation. Every match ships a shareable *moment*, not a stat sheet.
- **Discord community structure** — copy Balatro's: `#patch-notes`, `#looking-for-match`, `#clips`, `#tournament-signup`, weekly dev voice chat. Small-studio winning move is *dev presence*.

---

## Budget expectations (Cloudflare paid, mid-2026)

Assumes ~5 matches/DAU/day, [hibernatable WebSockets](https://developers.cloudflare.com/durable-objects/best-practices/websockets/#websocket-hibernation) so idle ticks aren't billed, 1 D1 write per player per match.

| Line | 1 000 DAU | 10 000 DAU |
|---|---|---|
| Workers Paid base | $5 | $5 |
| Worker requests (matchmaking, HTTP) | ~$3 | ~$30 |
| DO requests + duration (game shards) | ~$25 | ~$250 |
| DO storage (<5 GB) | ~$1 | ~$5 |
| D1 reads/writes | $0 | ~$10 |
| KV | ~$0 | ~$2 |
| **Total** | **~$35/mo** | **~$300/mo** |

Break-even math against monetization: at 1 k DAU, a $4.99 season pass at 15 % conversion + $0.05 ARPDAU from rewarded video ≈ **$2 250/mo revenue**. 64:1 gross margin on hosting alone. This is why cosmetics-only wins.

**Cost sanity check:** [a SvelteKit dev racked up $134/mo on D1 alone from an accidental full-table scan](https://fullstacksveltekit.com/blog/cloudflare-d1-bill). Keep the leaderboard index paginated.

---

## Launch campaign concept (Marketing Guy, ready to brief)

**"Which Hamster Are You?" placement quiz → ranked funnel.**

> Every hamster has a fighting style. Are you a Carrot Baron, a Wall Whisperer, or a Sneaky Sprout? Take the 60-second quiz, get your starter loadout, and jump straight into Ranked Season 1: Spring Bloom. First 1,000 players get the golden Sunflower badge — forever. Play free in your browser.

Runs as a 15-sec quiz-result reveal on TikTok/Reels. Each result skin is inherently shareable ("I got Carrot Baron, what'd you get?"). First-1000-badge FOMO drives conversion. Zero paid-media required for MVP — organic first, then boost the top-performing creative.

---

## Immediate follow-ups for the office (routing needed at next fire)

1. **Neo** — spike Phase 1 (auth + D1 schema + session KV) in a sandbox branch. Estimate: 3 dev-days for a working PoC. Do NOT touch `server.js` template yet — auth service lives in a separate Worker to keep game-shard DOs pure.
2. **Wise Guy** — evaluate Clerk vs Workers-native for auth; produce a cost/effort matrix. Report back at next afternoon deep-dive.
3. **Clover** — draft asset prompts for the 6 garden-tier badge patches (Sprout → Legendary Oak) + season-1 "Spring Bloom" theme kit. Style-lock to the Hamster Defense catalog cover we just shipped.
4. **Money Guy** — confirm rewarded-video eCPM assumptions with 2 comparable browser TD case studies. Propose the exact three IAP SKUs for day-1 (starter pack, hamster skin, emote pack) with pricing tests.
5. **Marketing Guy** — draft the "Which Hamster Are You?" quiz + 3 platform-specific hooks (TikTok, YouTube Shorts, Discord). Include a Discord server template based on Balatro's.
6. **Clovis** — one afternoon fire: research whether any 2026 browser PvP TD has broken out since our last scan. If yes, note their monetization and season structure.

---

## Sources cited across all four research passes

**Genre & competitive design**
- [Bloons TD Battles 2 — Battle Seasons wiki](https://bloons.fandom.com/wiki/Battle_Seasons)
- [Rush Royale seasons & battle pass guide](https://vocal.media/gamers/rush-royale-seasons-and-battle-pass-rewards-complete-guide-for-2025)
- [Random Dice PvP wiki](https://randomdice.gg/wiki/pvp)
- [Legion TD 2 Ranked page](https://beta.legiontd2.com/ranked/)
- [GameAnalytics — battle-pass design](https://www.gameanalytics.com/blog/designing-battle-passes-in-mobile-games)

**Backend & rating**
- [Cloudflare D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/)
- [Durable Objects pricing](https://developers.cloudflare.com/durable-objects/platform/pricing/)
- [Cloudflare: building real-time games with Workers + DOs](https://blog.cloudflare.com/building-real-time-games-using-workers-durable-objects-and-unity/)
- [Team Up: Glicko vs Elo vs TrueSkill](https://teamupgg.com/blog/glicko-vs-elo-vs-trueskill-rating-systems)
- [Full Stack SvelteKit: $134 D1 bill postmortem](https://fullstacksveltekit.com/blog/cloudflare-d1-bill)

**Monetization**
- [MAF — Rewarded ads 2026 stats](https://maf.ad/en/blog/rewarded-ads-stats/)
- [PocketGamer.biz — Random Dice ad revenue share](https://www.pocketgamer.biz/comment-and-opinion/73897/unique-gameplay-intelligent-marketing-fuels-the-growth-of-111-percents-random-dice/)
- [AppSpy — Clash Royale Evolutions revenue drop](https://www.appspy.com/clash-royale/revenue-decline/)
- [Gamalytic — Legion TD 2 revenue](https://gamalytic.com/game/469600)
- [Which Button Is Jump — paywall psychology](https://whichbuttonisjump.com/you-shall-not-pass-the-4-types-of-paywall-in-mobile-games/)

**Retention & UX**
- [Marvel Snap end-screen design (Marvel Snap official)](https://www.marvelsnap.com/)
- [Fall Guys seasonal themes](https://www.fallguys.com/)
- [Slay the Spire Ascension system reference](https://www.slaythespire.com/)
- [Balatro Discord as small-studio community template](https://www.playbalatro.com/)

---

*Filed by Claudinho for Sam's review. Recommend routing the six follow-ups above at the 07:30 fire tomorrow.*
