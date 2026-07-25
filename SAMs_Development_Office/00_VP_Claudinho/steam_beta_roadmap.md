# STEAM BETA ROADMAP — "Road Trip to Next Fest October 2026"
**Owner:** VP Claudinho (keep alive, update every fire that touches it)
**Locked by Sam (CEO) 2026-07-21:** target = **Steam Next Fest Oct 19–26, 2026**.
**Demo scope (Sam's call):** Grand Prix on our 1–2 MOST POLISHED tracks + the
**TRACK BUILDER as the hook** ("build a track, race it instantly"). Multiplayer
in the demo ONLY if time allows. Sam may bring collaborators aboard mid-route.
Sam is also investing 2h/day in prompt-craft to speed the whole pipeline up.
Sister docs: office root `STEAM_BETA_PUBLISHING_RESEARCH.md`, `STEAMWORKS_ENTITY_SETUP.md`.

## Hard external dates (Valve's clock, not ours)
| Date | What |
|---|---|
| **Aug 31, 2026** | Next Fest registration CLOSES (needs a PUBLISHED store page) |
| Sep 21, 2026 | Demo build deadline for Press Preview inclusion (optional but valuable) |
| **Oct 5, 2026** | FINAL deadline: all required items incl. playable demo build |
| Oct 19–26, 2026 | NEXT FEST (demo must be live at start) |
| After Oct 26 | Earliest allowed launch (game must release after fest) |

## Countdown plan (working backward, ~13 weeks from 2026-07-21)
### Phase A — NOW → Aug 8: "Make it not rough" (game quality sprint)
- Sam clears the pending drive-gates (g92–g104) so we know what's actually broken.
- Attack Sam's rough list: **menu polish, track fixes** (frostfang-class conform
  fix applied to remaining 8 tracks + VERIFY_SEAM all 9), **player positions**
  (ranking correctness + floating-bots fix from backlog).
- Pick THE 1–2 demo tracks (candidates: grand_meadow + one looker) — all polish
  hours flow there first.
- Builder demo-loop hardening: draw → curve → test drive → re-edit, zero crashes.
### Phase B — Aug 3 → Aug 24: Store page (parallel to A)
- Create the Animal Kart app in Steamworks ($100) — needs Sam's go.
- Clover: capsule art set, screenshots, 30–60s trailer (record from best tracks).
- Page copy (Marketing Guy) → submit for review by **Aug 17** (buffer for redo),
  page LIVE + wishlists collecting by **Aug 24**.
### Phase C — Aug 24 → Aug 31: REGISTER for Next Fest ✅ (goal #1)
### Phase D — Sep 1 → Oct 3: Demo build + closed playtest
- Cut the demo appID build: 1–2 tracks, GP, builder, gamepad+KB polish, crash-free.
- **Steam Playtest (free) in limited-signup mode = our closed beta**: friends +
  collaborators + small community batches, weekend windows. Feedback → fix loop.
- Submit demo for Press Preview by **Sep 21** if ready (free press exposure).
### Phase E — Oct 5 → Oct 19: Freeze + fest
- All items in by **Oct 5** (Valve's deadline). Demo FROZEN except crash fixes.
- Fest week: Marketing Guy runs the wishlist push; open-signup playtest can run
  in parallel 24/7 (costs $0, MP is player-hosted).
### Phase F — post-fest: read the data, plan launch window + open beta cadence.

## Risks / decision gates
- [SAM-GO] $100 app creation + store page start (Phase B trigger).
- [DECISION] Which 1–2 tracks are THE demo tracks (drives all art/fix priority).
- [DECISION] Demo includes MP host/join? Default NO unless stability proves out.
- [RISK] Trailer + capsules are the long pole for Aug 31 — Clover starts early.
- [RISK] One-shot rule: if by ~Aug 25 quality clearly won't make October, we
  consciously slip to **Feb 2027** rather than burn our only Next Fest. VP calls
  a meeting file, Sam decides.
- [COLLAB] Sam may add collaborators — onboarding notes + repo rules needed when
  the first one lands (Neo/Wise Guy to draft when it happens).

## Agent standing assignments (from the 2026-07-21 announcement, now goal-locked)
Clovis: kart-demo/beta comparables → what makes fest demos convert to wishlists.
Clover: store asset checklist + production (capsules/screenshots/trailer).
Money Guy: cost sheet ($100 fee, art outsource if any, trailer, $0 servers v1).
Marketing Guy: wishlist campaign calendar keyed to page-live date + fest week.
Wise Guy: GodotSteam/Steamworks SDK knowledge file for Neo (demo appID, playtest).
Neo: keep shipping game fixes; demo-cut branch plan when Phase D opens.

---
## §MONETIZATION — early revenue WITHOUT burning Next Fest (added 2026-07-21, Sam's ask)
**Context from Sam:** resources getting tight; wants to monetize early even in rough
state; beta possibly as soon as 1–2 weeks. Current stage-phases finish first, THEN beta.

**The two iron rules (verified on partner.steamgames.com):**
1. **Steam Playtest must be FREE** — charging for playtest access is prohibited.
2. **Launching paid Early Access = the game is "released"** → INELIGIBLE for Next
   Fest forever (FAQ: fine to PLAN Early Access, but the game "must not yet be
   released to remain eligible"). So: NO paid EA before Oct 26 unless we
   consciously trade Next Fest away.

**Safe early-revenue lanes (keep Next Fest alive) — Money Guy to cost/rank these:**
- **A. Supporter income around a FREE beta:** Ko-fi/Patreon tiers — early builds
  off-Steam, name-in-credits, and our own killer perk: **founder gamertag plaque
  on a featured track** (St.7 moat feature doubles as a supporter reward).
- **B. Kickstarter** timed to the wishlist wave (page live + playtest buzz = the
  campaign demo). Crowdfunded games keep Next Fest eligibility.
- **C. Off-Steam paid supporter build (itch.io)** — pay-what-you-want beta;
  Steam release status untouched. Low ceiling but instant.
- **D. Office asset-pack revenue (Money Guy's core beat):** package our OWN kart/
  track/prop/texture pipeline outputs for marketplaces — revenue now, zero game risk.
- **E. Design (don't sell yet) the in-game shop:** cosmetics-first Fortnite model
  (characters/karts/wheels skins, NO pay-to-win) spec'd now → ready to switch on
  at EA/launch day one.
**Anti-lane:** paid EA in current rough state also risks permanent negative reviews
— reviews from EA carry to launch. Revisit EA-now ONLY if cashflow forces it; that
is a Sam-decision meeting, not an agent call.

**Beta in 1–2 weeks feasibility:** possible via Playtest IF Sam green-lights the
$100 app + rush capsule set (page review 3–5 business days). Alternative: off-Steam
itch.io closed beta in days, zero Steam dependencies. VP: put both on Sam's desk.

## §CHARACTERS REWORK — now on the store-page critical path (added 2026-07-21)
Sam: current characters "do not look good"; Meshy now offers 8K rendering — expects
better outcomes. IMPLICATION: capsules + trailer + demo all show characters →
rework must land BEFORE trailer/screenshot production (Phase B, mid-Aug).
- Clover: new character-gen prompt set for Meshy-8K era (cartoon cast, art canon).
- Pipeline traps already documented (memory g51-52): multi-view slot contamination
  (hamster/fox fusion!), pose-baked-as-rest, export_current_frame lies — re-read
  the rigged-racer pipeline notes before ANY regeneration.
- Order: hero character (fox) first → validate 8K pipeline end-to-end → batch rest.

- 2026-07-22 (Sam 7am): Builder upgraded to 2-page flow — St.6.5 spec at office root PROMPT_BUILDER_2PAGE_SPEC.md (g105 3D decorate page, g106 deco zones). Strengthens the demo hook; buildings asset-gated behind the Meshy-8K batch.
