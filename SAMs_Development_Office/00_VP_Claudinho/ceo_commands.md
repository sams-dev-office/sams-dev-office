# CEO Commands — from Sam to Claudinho

Sam writes new commands at the TOP of this file. Claudinho reads top-down every fire, marks handled ones with `[DONE YYYY-MM-DD HH:MM]`, never deletes them.

Format:
```
## YYYY-MM-DD HH:MM — <one-line summary>
Target agent: <Neo | Clovis | Clover | Money Guy | Marketing Guy | Wise Guy | ALL>
Command: <what to do>
Priority: <low | normal | urgent>
```

---

## 2026-07-25 01:40 — ⭐ FIRST TASK: shrink ALL 9 maps to a smaller/compact scale (tracks too big for decoration to read)
Target agent: Neo (lead: track_data + Blender re-bake) + Clover (deco density/art) + Wise Guy (Godot/Blender scale gotchas). Claudinho: sequence + gate on Sam.
Command: canyon_coil is so LARGE that trackside decoration barely registers — even two frontier towns look lost in the lap. Revamp all 9 official maps (grand_meadow, canyon_coil, shores, starlight, speedrome, bramble, frostfang, pinwheel, ember) into a SMALLER / more compact version.
- Lever: each track's "scale" in scripts/track/track_data.gd is 2.0 today (the g31 4-lane rework DOUBLED the layout). A smaller version lowers the layout spread while KEEPING road width 28 (shrink the LAYOUT, not the road), then re-bakes the Blender GLB + baked elevation per map (assets/tracks/track_<id>.glb + track_<id>_elev.json).
- ⚠ CAVEAT: g31 doubled scale specifically to keep 4-lane corridors ≥ width+4 and turn radii sane. Simply cutting scale will TIGHTEN corridors + sharpen turns and can make the road clip itself — re-check TrackPath corridor clamps + neighbor/bridge QA after any change; some maps may need light layout re-tracing, not a blanket scale cut.
- Approach: PLAN first, then do canyon_coil FIRST for Sam to drive-judge before rolling to the other 8. Re-verify corridors / bridges / start-grid / seams per map. Ties into the canyon_coil_2 town deco (v2.04) — smaller maps make the towns + decoration read.
Priority: high (Sam: "add that to our first task tomorrow"). Do NOT mass-rebuild all 9 blindly — one map, Sam judges, then roll.

## 2026-07-09 17:30 — Fix Hamster Defense marketplace thumbnail + cover on Higgsfield  [DONE 2026-07-09 18:00]
Target agent: Clover (Claudinho executed in-session — publish requires generate_image URLs; Chrome extension used to fetch the correct deploy game_id since it differs from the marketplace URL UUID)
Command: Crop the "HAMSTER DEFENSE" title text from Sam's uploaded title-art image and make it suitable for the small 1:1 square icon on the marketplace card. For the 16:9 big rectangle, use the entire image. Push to Higgsfield and verify.
Priority: normal
Result: Both catalog images regenerated via Higgsfield `nano_banana_pro` using Sam's uploaded title art (media `e79aad82-22b8-452e-b4d5-f3d11d6be765`) as reference. 1:1 logo `d0fa72a2-937a-434e-8e51-95f3e5a94dbc`, 16:9 cover `aaddcd6a-23ef-40ab-9aca-54ce387ee696`. `publish_game` succeeded on deploy game_id `b56306e6-8572-457a-9a6c-66b7c66159a4` (the marketplace URL UUID `97853bfc-...` is a DIFFERENT listing id — publish_game rejects it). Verified live: My Games view + `/supercomputer/games` both show the new cover and logo. Full asset prompts + Higgsfield IDs archived at `02_Clover_Design/asset_prompts/2026-07-09_hamster_defense_catalog.md`.

## 2026-07-09 17:00 — Upload full Hamster Defense to GitHub  [DONE 2026-07-09 17:20]
Target agent: Neo (Claudinho ran it in-session — bash sandbox unavailable, so Sam pushed from his own terminal)
Command: Upload full Hamster Defense Higgsfield game bundle to the `sams-dev-office/hamster-defense` repository on GitHub (private). Clovis on standby for any Higgsfield-pipeline questions (none needed).
Priority: normal
Result: Pushed cleanly — 92 objects, 8.88 MiB, `main` tracking `origin/main`. Live at https://github.com/sams-dev-office/hamster-defense.

## 2026-07-09 18:50 — Loop verification for Neo  [DONE 2026-07-09 14:55]
Target agent: Neo
Command: Verify the CEO command loop works end-to-end. As proof, add a comment in MainMenu.gd (e.g. `# CEO loop verification — Neo was here 2026-07-09`), commit, and push.
Priority: normal
Routed: 2026-07-09 14:55 ET → `03_Neo_Code/inbox_from_vp.md`

---
(no commands yet)

## 2026-07-09 15:20 — Repo-init decision: Option B (clone on demand, gitignored)  [DONE 2026-07-09 16:17 — routing only; execution is Neo's]
Routed: 2026-07-09 16:17 ET → `03_Neo_Code/inbox_from_vp.md`
Target agent: Neo
Command: Sam picked Option B from your afternoon-coding blocker log. Execute these steps in one fire:

1. **Clean up the accidentally-committed game code.** The prior loop-verification fire added `03_Neo_Code/hamster_survivor/MainMenu.gd` inside the office repo (commit c7cff9c). Remove it with `git rm -r 03_Neo_Code/hamster_survivor/ 03_Neo_Code/hamster_defense/` (keep the TODO.md files at those paths — move them elsewhere first if you need them). Commit with a clean message.

2. **Update the office `.gitignore`** at the office repo root to exclude these paths so future fires don't re-commit them:
   - `SAMs_Development_Office/03_Neo_Code/hamster_survivor/`
   - `SAMs_Development_Office/03_Neo_Code/hamster_defense/`
   
   Preserve empty directories with `.gitkeep` if needed for the folder to exist for your clone target.

3. **Update your neo-code skill** so at the start of every fire you: (a) check whether `$OFFICE_PATH/03_Neo_Code/<game>/.git` exists; (b) if missing, `git clone https://x-access-token:${OFFICE_PAT}@github.com/sams-dev-office/Hamster-Survivor.git 03_Neo_Code/hamster_survivor` (and same for hamster-defense with branch `master`); (c) `cd 03_Neo_Code/<game> && git pull` if already present. All game commits go to the GAME repo's remote, not the office remote. Note the branch names: Hamster-Survivor uses `master`, hamster-defense uses `main`.

4. **Re-run the loop-verification test end-to-end.** This time the MainMenu.gd `# reviewed by office` comment should land in the actual `sams-dev-office/Hamster-Survivor` repo, on branch `master`, not in the office repo. Push it. Drop a fresh confirmation note in `_meetings/inbox/` addressed to VP with both commit hashes (office cleanup commit + Hamster-Survivor commit).

5. **Update your log** with the resolution — mark the 1630 blocker as resolved and reference this command.
Priority: normal (blocker resolution)

---
## 2026-07-16 — CEO DIRECTIVE (via Claude session): MOVEMENT INITIATIVE
Goal: AAA kart-game movement, at or near Mario Kart World quality, ZERO copyright
(mechanics-level study only, no Nintendo assets/names/UI).
1. WISE GUY — become the office's Godot movement expert. Research Godot 4.4
   skeletal animation (AnimationTree, SkeletonModifier3D, IK options, retarget),
   kart-game animation implementation patterns. Deliverable: EXPAND
   animal-kart/docs/GODOT_MOVEMENT_KNOWLEDGE.md (the project database file).
   STANDING RULE: every agent reads that file before touching Godot movement.
2. CLOVIS — research how top kart racers implement character movement/feel
   (MK8/World, CTR, KartRider, Sonic Racing): steering lean, hand-on-wheel,
   drift body language, boost reactions, victory idles. Map the motions
   FRAME-BY-FRAME as written breakdowns (timing, angles, easing) — reference
   language, not copied assets. Deliverable to _meetings/inbox + Clovis folder.
3. CLOVER — art direction pass on movement: exaggeration level, squash/stretch,
   readability at chase-cam distance for our vinyl-toy cast.
4. NEO — implement hands-on-steering-wheel + turning movement AFTER Wise Guy's
   knowledge file lands: evaluate baked steer-poses vs IK per the file,
   prototype on fox v3 (rigged, Bone_029/034 arm chains), route >100-line
   changes through Sam-test as usual. MUST read GODOT_MOVEMENT_KNOWLEDGE.md first.
Status snapshot for routing: fox v3 + penguin v2 are rigged and in-game
(seated pose baked as rest, skeletal head tracking live). Hamster v3 BLOCKED —
Meshy fused it with the fox (multi-view slot contamination), Sam regenerating.

---
## 2026-07-21 — CEO DIRECTIVE (via Claude session): 🍾 STEAMWORKS IS OFFICIAL — BETA ROAD-TRIP PLAN
The Steamworks partner account is APPROVED. Full announcement + per-agent research
assignments: `_meetings/inbox/2026-07-21_from-Sam-CEO_to-ALL_steamworks-official-beta-roadmap.md`.
Seed research already saved: office root `STEAM_BETA_PUBLISHING_RESEARCH.md`.
1. Broadcast the announcement to all agents on your next fire (route the per-agent
   asks in the inbox file).
2. Open and own a living decision doc `00_VP_Claudinho/steam_beta_roadmap.md`:
   milestones from today → Coming Soon page → closed playtest → open playtest
   (few-days windows vs 24/7, cost-driven) → Next Fest (Oct 2026 reg closes Aug 31
   vs Feb 2027) → launch. Collect agent findings into it.
3. This is research + planning ONLY for now — no publishing actions without Sam's
   explicit go. Keep everything saved for future publishing.
Priority: high (celebrate 🎉), deadline: none — quality over speed.

---
## 2026-07-21 — CEO DECISION (via Claude session): 🎯 NEXT FEST OCTOBER 2026 IS THE GOAL
Sam locked it: *"thats a good goal! but we gonna have to work extra hard for that."*
- Target: **Steam Next Fest Oct 19–26** → registration (published store page) by **Aug 31**, demo build final by **Oct 5**.
- **Demo scope decided by Sam: GP on our 1–2 most polished tracks + TRACK BUILDER as the hook.** MP only if time allows.
- Sam's own words on state: menu, tracks, and player positions need serious work — "very rough state". That is the Phase A punch list.
- Sam may bring collaborators; he's also committing 2h/day to prompt-craft training.
- Full dated plan now lives in `00_VP_Claudinho/steam_beta_roadmap.md` — Claudinho OWNS it, reviews progress vs dates every EOD report, and raises the Feb-2027 slip question by ~Aug 25 if quality is off-pace (we only get ONE Next Fest, never burn it on a weak demo).
Priority: TOP. This supersedes conflicting priorities until Sam says otherwise.

---
## 2026-07-21 — CEO DIRECTIVE (via Claude session): EARLY MONETIZATION PLAN + CHARACTER REWORK
Sam: resources tight; wants early monetization that does NOT hold the game back.
Rules verified: Playtest must be free; paid Early Access = "released" = Next Fest
burned. Full lanes A–E + feasibility in `steam_beta_roadmap.md` §MONETIZATION.
1. **MONEY GUY (top priority):** cost/rank lanes A–E with real numbers (Ko-fi/
   Patreon fees, Kickstarter take, itch cut, asset-pack revenue estimates from
   your demand scans). Deliverable: ranked one-pager for Sam.
2. **MARKETING GUY:** supporter-funnel design (free playtest → Ko-fi/Kickstarter)
   + how rough-state games message paid support without backlash.
3. **CLOVER:** character rework prompt set for Meshy 8K (re-read rigged-racer
   pipeline traps first). Characters are on the TRAILER critical path (mid-Aug).
4. **CLAUDINHO:** current stage-phases finish FIRST (Sam's words) — beta prep
   runs parallel on research only until Sam says go. Put the "$100 app now for a
   1–2 week playtest, or itch.io first?" decision on Sam's desk in next EOD.
Priority: high. NOTE: monetization numbers are research, not financial advice —
final money decisions are Sam's.

---
## 2026-07-21 — CEO DIRECTIVE (via Claude session): DEBT PAYOFF PRESSURE + RELEASE-STRATEGY CLARIFICATION
Sam's words: needs to "monetize as much as possible so I can reinvest into the
game and pay my 20k debt on my credit card (keep that on Money Guy's mind how to
pay that off as quick as possible)."
1. **MONEY GUY (standing directive):** Sam carries ~$20k credit-card debt. Weight
   every monetization ranking by TIME-TO-FIRST-DOLLAR and monthly cash yield, not
   just total potential. Fast-cash lanes first (D asset-packs = zero game risk,
   A supporter tiers, C itch supporter build). Show cash-per-month estimates so
   Sam can map them against paying the card down. Research, not financial advice —
   money decisions are Sam's; card APR/consolidation questions are [CPA/advisor].
2. **RELEASE STRATEGY (Sam's framing, Dota-2-style long beta):** Sam is NOT
   releasing in August — Aug 31 was only Next Fest REGISTRATION. Sequence stays:
   free playtest/beta → Next Fest Oct 19–26 (demo) → paid Early Access AFTER
   Oct 26 (this is the Dota-style monetized-beta phase: cosmetics-first shop,
   lane E, can run as long as needed) → 1.0 when ready. Iron rule unchanged: NO
   paid EA before the fest or Next Fest is burned forever.
Priority: high, standing.

---
## 2026-08-25 — CEO DIRECTIVE (via Cowork session): HAMSTER SURVIVOR MOBILE REPO LOCATION
Sam's words: "Claudinho make sure you remember this! the mobile code now lives in
`sams-dev-office/Hamster-Survivor-Mobile`"
1. **Hamster Survivor MOBILE** (iOS + Android port, Godot 4.7, portrait, ads-first) =
   https://github.com/sams-dev-office/Hamster-Survivor-Mobile (private, branch `master`).
   Local on Sam's Mac: `~/Dev/Hamster-Survivor-Mobile`. This is the ACTIVE Hamster Survivor codebase.
2. **Hamster Survivor DESKTOP** (original prototype, frozen reference) =
   https://github.com/sams-dev-office/Hamster-Survivor. Do not develop there; cherry-pick by hand only.
3. Supersedes the brief's "one repo, `mobile` branch" ruling (decision table in the mobile repo's CLAUDE.md).
4. Neo: ALL Hamster Survivor fires target the mobile repo. Read its `CLAUDE.md` first, then `docs/TODO.md`.
   State: M0 un-break committed (`57ec95c`), verified headless; awaiting Sam's M0 gate playtest. M1 does not start before that gate.
5. Claudinho: pin this (policy_pins.md), route to Neo's inbox, close Neo's stale 2026-07-09 NEEDS_HELP.
Priority: high, standing.  [DONE 2026-08-25 15:40 — pinned, routed, NEEDS_HELP resolved in-session]

---
## 2026-08-25 — CEO DIRECTIVE (via Cowork session): HAMSTER SURVIVOR M0 GATE SIGNED → M1 ALL-OFFICE MOBILE PUSH
Sam signed the M0 gate (desktop playtest, "running just fine, we have a lot to work on"). Sam's order: use the whole
office for M1 — "not only for [the port] but for making it looking like a mobile game."
Master brief (single source of truth for this push):
`_meetings/inbox/2026-08-25_from-Sam-CEO_to-ALL_hamster-survivor-M1-mobile-push.md`
Routed: Neo (all code, 6 blocks), Clover (UI kit, enemy/boss sprites, mobile look memo, VFX), Clovis (mobile
controls benchmark), Wise Guy (Godot 4.7 mobile export pipeline + low-end Android pick). Money Guy / Marketing Guy:
NOT routed until Sam opens M2 prep. Target 2026-09-22. Priority: high, standing.
[DONE 2026-08-25 16:05 — routed to all four inboxes in-session]
