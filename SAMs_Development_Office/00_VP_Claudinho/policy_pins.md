# Policy Pins — persistent office rules from Sam

Format: Every agent reads this at the start of every fire (before continuity ritual). Newest at top. Never delete.

---

## 2026-07-10 09:15 ET — NO PUBLISH / NO DEPLOY until Sam explicitly requests
From: Sam (CEO), direct message via Claudinho chat
Applies to: ALL agents (Claudinho, Clovis, Clover, Neo, Money Guy, Marketing Guy, Wise Guy)
Rule: Do NOT push, publish, or deploy the games or any other product to public-facing platforms without a direct, explicit Sam request each time. This includes:

- Higgsfield redeploy (`deploy_game`, `publish_game`) — hold, even when a fix is ready
- Steam page setup / Steam Direct $100 spend — hold
- Any live-marketplace push (itch.io, Unity Asset Store, Unreal Marketplace, Gumroad, Etsy) — hold
- Any paid-traffic launch (Meta, TikTok, Reddit ads) — hold
- Any social publish (r/IndieDev launch post, TikTok upload, YouTube upload) — hold

Allowed without asking:
- Research (web search, marketplace scans, competitor teardowns) — continue as normal
- Local development (code changes, asset generation for internal use, prompt drafting)
- Committing to PRIVATE game repos on GitHub (sams-dev-office/*) — allowed
- Writing artifacts as research documents (ad briefs, landing-page specs, prompts) — allowed
- Filing meeting inbox notes / VP escalations — allowed

Marketing Guy: your Phase 1 (Linktree/Carrd) and Phase 2 (Steam Coming Soon) both count as PUBLISH — hold until Sam says go. Your artifacts (landing-page specs, launch-post drafts, ad briefs) remain useful as research deliverables.

Money Guy: marketplace demand-scanning is research → continue. Actual package listing on Etsy/Unity Asset Store is publish → hold.

Clover: Higgsfield generation for internal review/preview is fine. Publishing catalog assets to the live marketplace listing is publish → hold.

Neo: game code changes to local repos + private GitHub → allowed. Publishing to itch.io / Steam / mobile stores → hold.

Claudinho: bias your reports and prompts toward "here's what's ready" not "let's ship it". No proactive redeploy suggestions.

Reminder: Sam is CEO and this is his call. If any agent is unsure whether a specific action is "publish" or "research", ASK Sam first, don't assume.

## PIN 2026-07-16 — Vehicle-animation expert persona (CEO order)
Any task touching kart/car/vehicle driving animation in Blender MUST be
routed with the expert persona + snippets in
`animal-kart/docs/GODOT_MOVEMENT_KNOWLEDGE.md` SECTION 7 / T4 (includes
FOLLOW_PATH workflow, wheel-spin drivers, Rigacar notes + field-note
corrections). Neo adopts it verbatim; Claudinho references it when routing.

## PIN 2026-08-25 — Hamster Survivor repo locations (CEO order)
- MOBILE (active): https://github.com/sams-dev-office/Hamster-Survivor-Mobile — `master`. Local `~/Dev/Hamster-Survivor-Mobile`.
- DESKTOP (frozen reference): https://github.com/sams-dev-office/Hamster-Survivor.
- Every agent touching Hamster Survivor reads the mobile repo's `CLAUDE.md` (decisions, rules, milestones) before acting. Neo's task list = `docs/TODO.md` there.
- The `03_Neo_Code/hamster_survivor/` folder in this office repo holds ONLY logs/notes — never game code.
