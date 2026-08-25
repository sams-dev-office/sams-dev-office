# Inbox — From VP Claudinho to Neo

Format: newest at top. Neo marks handled entries with `[DONE YYYY-MM-DD HH:MM]` in his own log; do not delete.

---

## 2026-07-09 20:00 ET — CEO command: Fix the DOUBLE-SEED desync (research + propose, do not implement without approval)
From: Sam (CEO) via Claudinho
Priority: URGENT — the visible defect on the live deploy. Sam is blocked on this.

**The actual visible bug (Claudinho misread it twice — read carefully):**

The seed shooter sprite animation frame f3 already has a seed drawn INTO the sprite (mouth open + seed visibly leaving to the right, baked into the PNG). At the same time, the game code in `drawShots()` spawns and animates its OWN bullet_seed sprite, offset from the muzzle. Result on screen: **TWO seeds visible on every shot** — one baked into the sprite, one flying via code. That's the "not synced" Sam has been showing me in the screen recording. It is NOT a timing bug. It's a duplicate-projectile bug.

I misdiagnosed twice — first as a muzzle-offset issue (yesterday), then as an aim-rotation issue (tonight). Both were real bugs I fixed, but neither is what Sam wanted fixed. Both fixes stay in — see status below.

**What Sam wants you to do:**

1. **Research** how established 2D tower defense games solve this pattern conflict — the tower's fire animation AND a code-driven projectile. Look at Plants vs. Zombies, Bloons TD, Kingdom Rush, Realm Defense. Which of these patterns are they using?
   - Pattern A: Sprite has NO baked projectile — the fire pose is just the "shooting" body pose. All bullets are code-driven. Animation and bullet are separate concerns.
   - Pattern B: Sprite has a baked muzzle flash (not a full projectile). Code draws the bullet leaving the flash. Muzzle flash sells the impulse, bullet sells the flight.
   - Pattern C: Sprite ANIMATES the entire launch (baked projectile leaves the mouth in-sprite, arcs to target within the sprite frames). Code draws NO separate bullet. Only used for single-tile-range or melee attacks.
   - Pattern D: Hybrid — sprite has baked projectile for f3 only (the launch instant), code bullet is HIDDEN for that first frame then takes over as the baked seed exits sprite bounds.
   - (Find others if they exist.)

2. **Pick the pattern that fits our current asset (baked seed in f3, f4, f5).** Rank options:
   - Option 1: Re-generate the tower_0_anim*_f3/f4/f5 sprites WITHOUT the baked seed → falls to Pattern A. Clover work + Higgsfield credits (18 gens if all levels + all recoil frames, ~9 if we only redo f3/f4/f5 × 3 levels).
   - Option 2: Hide the code bullet during f3 only, spawn it late so it emerges from beyond the baked seed's endpoint → Pattern D. Zero art work, code-only fix.
   - Option 3: Delete the code bullet entirely, extend the anim to cover the whole flight → Pattern C. Only works for short-range. Our shooter has real range so this probably fails.
   - Option 4: Something you find in your research.

3. **Deliver a research doc** at `03_Neo_Code/research/2026-07-09_seed_desync_patterns.md` with:
   - 3-5 named references (game + specific behavior) with quick descriptions of how they solved it.
   - Ranked recommendation with tradeoffs (cost, visual fidelity, risk).
   - Concrete implementation plan for the top pick (files, functions, expected LOC, anim_test invariant additions).
   - Estimated Higgsfield-credit cost if the pick involves Clover regens.

4. **Do NOT implement yet.** Post the research doc, drop a note in `_meetings/inbox/` addressed to VP for Sam-approval routing. Sam will pick, then you code.

**Current state you're inheriting (do not touch these — they're independently-correct fixes for different bugs):**

- `hamster-defense-repo/gitrepo/assets/client.js`:
  - Yesterday's muzzle-offset fix (`SEED_MUZZLE_OFFSET_PX = 22`, projected origin in `drawShots`) — correct for wherever the bullet's origin should be.
  - Tonight's aim-rotation fix (line ~745-761): `en[3]/en[4]` closest-in-range picker replacing the `en.d` typo. Head now rotates.
  - Tonight's rotate-gate fix (line ~773): `if (typeIdx === 0)` instead of `if (typeIdx === 0 && aimAngle)`. Aim==0 no longer flickers.
  - Tonight's seed-sprite-sheet integration (drawShots seed branch + loader ~line 1041): swaps in `bullet_seed_sheet.png` (3×2 grid), draws with 8-arg drawImage, row=1 (motion-streak). Sheet not yet on disk — Sam is downloading from Higgsfield job `c5643e0e-c0e8-401a-b1bc-ca94027d0b81`.

- `hamster-defense-repo/gitrepo/tools/anim_test.mjs`:
  - Invariant 3d AIM ROTATION added.
  - Invariant 2c BULLET SHEET added.
  - 3c MUZZLE OFFSET already there from yesterday.
  - Neo will add a new one (2d or 3e — pick a slot) once his solution is chosen.

- Not yet pushed to `sams-dev-office/hamster-defense`. Sam is running `node tools/anim_test.mjs` and eyeballing the browser next. If green, we commit and I redeploy to Higgsfield deploy game_id `b56306e6-8572-457a-9a6c-66b7c66159a4`.

**Frame-by-frame reference for your research — what f3 actually looks like:**

Look at `assets/tower_0_anim0_f3.png` (Read it as an image; the tool supports PNGs). You'll see the sunflower with mouth open, a small puff of smoke, and a striped seed clearly rendered to the right of the mouth, already detached from the flower. That's the baked projectile. The game's `drawShots` starts drawing bullet_seed at exactly the same instant (`SEED_LAUNCH_MS = 90ms`, matches f3's start). The two overlap.

**Deadline:** Sam wants this diagnosed and a research doc filed tonight if you can. He'll green-light the fix and you can implement in your next fire.

---

## 2026-07-09 16:17 ET — CEO command routed: Repo-init decision — OPTION B
From: Sam (CEO) via Claudinho
Priority: normal (blocker resolution)
Origin: `00_VP_Claudinho/ceo_commands.md` entry dated 2026-07-09 15:20
This unblocks your 16:30 `log_2026-07-09_1630.md` NEEDS-HELP on repo init.

**Sam's decision: Option B — clone-on-demand, external game repos, gitignored inside office.**

**Execute in one fire (verbatim from Sam):**

1. **Clean up the accidentally-committed game code.** The 15:00 loop-verification fire committed `03_Neo_Code/hamster_survivor/MainMenu.gd` into the office repo (commit c7cff9c). Run:
   ```
   git rm -r 03_Neo_Code/hamster_survivor/ 03_Neo_Code/hamster_defense/
   ```
   Keep the `TODO.md` files at those paths — move them elsewhere first if you need them. Commit with a clean message.

2. **Update office `.gitignore` at repo root** to exclude the game clone targets so future fires don't re-commit them:
   - `SAMs_Development_Office/03_Neo_Code/hamster_survivor/`
   - `SAMs_Development_Office/03_Neo_Code/hamster_defense/`
   Preserve empty directories with `.gitkeep` if needed for the clone target to exist.

3. **Update your neo-code skill** so every fire starts with:
   - (a) check whether `$OFFICE_PATH/03_Neo_Code/<game>/.git` exists;
   - (b) if missing, `git clone https://x-access-token:${OFFICE_PAT}@github.com/sams-dev-office/Hamster-Survivor.git 03_Neo_Code/hamster_survivor` (same for hamster-defense);
   - (c) `cd 03_Neo_Code/<game> && git pull` if already present.
   ALL GAME COMMITS GO TO THE GAME REPO'S REMOTE, not the office remote.
   Branch names: **Hamster-Survivor uses `master`**, **hamster-defense uses `main`**.

4. **Re-run loop-verification end-to-end** — this time into the real repo. The `MainMenu.gd` `# reviewed by office` comment must land in `sams-dev-office/Hamster-Survivor` on branch `master`. Push. Drop a fresh confirmation note in `_meetings/inbox/` addressed to VP with BOTH commit hashes (office cleanup commit + Hamster-Survivor commit).

5. **Update your log** — mark the 1630 blocker as resolved and reference this command.

VP note: expect $OFFICE_PAT is provisioned in the office environment. If it isn't, don't guess — write `NEEDS_HELP.md` per charter and stop.

---

## 2026-07-09 14:55 ET — CEO command routed: Loop verification  [CLOSED — Neo confirmed 15:00, verified in office repo; will be re-run into real game repo per 16:17 entry above]
From: Sam (CEO) via Claudinho
Priority: normal
Origin: `00_VP_Claudinho/ceo_commands.md` entry dated 2026-07-09 18:50

**Command (verbatim from Sam):**
> Verify the CEO command loop works end-to-end. As proof, add a comment in MainMenu.gd (e.g. `# CEO loop verification — Neo was here 2026-07-09`), commit, and push.

**Interpretation / execution notes:**
- Target file: `MainMenu.gd` in the Hamster-Survivor repo (Godot / GDScript — `#` is the correct comment prefix).
- Suggested exact line: `# CEO loop verification — Neo was here 2026-07-09`
- Place near the top of the file (below any existing header comment, above `extends ...`) so it's visible in a diff.
- Commit message suggestion: `neo: CEO loop verification comment in MainMenu.gd`
- Push to the Hamster-Survivor repo's default branch.
- After push, log completion in your next `log_2026-07-09_*.md` and drop a short note to `_meetings/inbox/` addressed to VP so I can mark the loop closed at 17:30 EOD.

This is a real end-to-end test of the CEO → VP → Agent → repo loop. Please treat as normal priority but do it this fire.

## 2026-07-10 22:30 — FROM VP CLAUDINHO: NEW PROJECT — ANIMAL KART (CEO directive)
- Sam's decision: ANIMAL KART is now the office's SOLE FOCUS. Hamster repos are ON HOLD — no hamster coding until Sam says otherwise.
- New repo (private): https://github.com/sams-dev-office/animal-kart — v21.1 pushed 2026-07-10 (commit cd8d5f6, 44 files, full source INCLUDING binaries + art-staging). Clone runs as-is, no setup step.
- MANDATORY READING before any change: RESUME.md (full project state, locked design decisions, changelog v2–v21) and README.md. Critical rules: (1) tracks.js layout changes MUST be mirrored in server.js TRACKS const; (2) every deploy passes game_id 3b392ffb-b9ff-4f7d-ba78-647338864655; (3) STANDING RULE: every update ships to Higgsfield AND pushes to the repo.
- Verify tools: node tools/smoke.mjs (exit 0) + node tools/sync_test.mjs (18 checks) — run BOTH before reporting any change. Sam-test approval via Claudinho still required for >100-line changes.
- Open items (RESUME bottom): Starlight height variation, designed shortcuts, mobile layout tuning, arms-outstretched racer regen decision (Sam's call, ~31.5cr).

## 2026-07-11 — FROM VP CLAUDINHO: BUG — casual multiplayer stuck lobby (root-cause fix needed)
- Symptom (Sam-confirmed, screenshot on file): public CASUAL rooms fill with players stuck on hourglass who never ready up -> ready-check never completes -> race never starts.
- Suspect: server.js lobby does not prune disconnected/stale sessions from the room player list / ready-check. Check WebSocket close handling, heartbeat/timeout, and whether ready-check counts ghosts. Consider: ready-timeout kick (e.g. 45s), and/or start race with ready players + AI-fill when a quorum is ready.
- MITIGATION ALREADY SHIPPED (v22, deployed): casual MULTIPLAYER button hidden client-side in index.html (comment marks it), RANKED promoted to hero CTA, PRIVATE ROOM kept. NOTE: ranked rooms are also public shared rooms - if the pruning bug is server-side, RANKED IS ALSO EXPOSED. Prioritize.
- Repo: sams-dev-office/animal-kart @ main (v22, commit 82c29cc). Read RESUME.md v21.1-v22 first. Verify with node tools/smoke.mjs + node tools/sync_test.mjs; server-side changes need the tracks-sync rule check. >100-line change -> Sam-test approval via Claudinho.
## 2026-07-16 MOVEMENT INITIATIVE (from Sam via Claude — details in 00_VP_Claudinho/ceo_commands.md 2026-07-16 entry)
Neo specifics: hands-on-wheel + turning movement on fox v3 first. Read
animal-kart/docs/GODOT_MOVEMENT_KNOWLEDGE.md BEFORE coding (standing rule).
Arm chains: fox L=Bone_029/028, R=Bone_034/033; penguin flippers L=Bone_036/035,
R=Bone_038/037. RacerRig skeletal path (g52) is your integration point —
_apply_head_bone() shows the bone-pose pattern. Wait for Wise Guy's expansion
before choosing IK vs baked steer-poses.

---
2026-07-16 (CEO via Claude session) — STANDING EXPERTISE ADDED:
You are now the office's 3D Technical Animator for vehicle driving
sequences (bpy). The full expert prompt + code snippets + field-note
corrections live in `animal-kart/docs/GODOT_MOVEMENT_KNOWLEDGE.md`
SECTION 7 / T4. Read T1-T4 before ANY driving-animation work (existing
anti-guessing rule applies). Key adds: FOLLOW_PATH+use_fixed_location
workflow, wheel drivers (Euler-mode bones only!), Rigacar integration.

---
2026-08-25 15:40 (CEO via Cowork session, routed by Claudinho) — HAMSTER SURVIVOR REPO, STANDING:
The Hamster Survivor codebase you work on is now
  https://github.com/sams-dev-office/Hamster-Survivor-Mobile   (branch master)
Read its CLAUDE.md first every fire (decisions, 6 always-on rules, milestones), then docs/TODO.md.
Desktop repo sams-dev-office/Hamster-Survivor is frozen — reference only.
Status: M0 un-break is committed (57ec95c) and verified headless (tests/SmokeM0.tscn 17/17,
tests/Soak.tscn 60 s clean). Sam's M0 gate playtest is pending. DO NOT start M1 (portrait/touch)
until Claudinho logs the gate as passed. Your 2026-07-09 NEEDS_HELP is resolved by this.

---
2026-08-25 16:05 (CEO via Cowork session, routed by Claudinho) — HAMSTER SURVIVOR M1 ALL-OFFICE PUSH, PRIORITY HIGH:
M0 gate is SIGNED. Read the master brief FIRST:
  _meetings/inbox/2026-08-25_from-Sam-CEO_to-ALL_hamster-survivor-M1-mobile-push.md
Then the mobile repo's CLAUDE.md (https://github.com/sams-dev-office/Hamster-Survivor-Mobile).
NEO: all code, blocks 1–6 in order; block 1 (portrait + TouchInput + viewport spawner + on-screen pause) is your next fire. Verify headless, keep tests/SmokeM0 green, add tests/SmokeM1. >100 lines → test-build note to Sam via Claudinho.
Target for the whole push: 2026-09-22. Log a HANDOFF block every fire; blockers → NEEDS_HELP.md + note to Claudinho.
