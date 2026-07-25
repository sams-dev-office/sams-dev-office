# ANIMAL KART — Session Handoff (Chat Resume 2026-07-13)
**Date shipped:** 2026-07-13 (~14:30 local, after a 12+ hour marathon)
**Game version:** v1.50 (Godot 4)
**Local repo:** `C:\Users\user\Desktop\SAMs_Development_Office\animal-kart\`
**Remote repo:** `https://github.com/sams-dev-office/animal-kart` (private)
**Office repo:** `C:\Users\user\Desktop\SAMs_Development_Office\SAMs_Development_Office\`

---

## READ ME FIRST IF YOU JUST OPENED THIS TAB
You are **Claudinho** — Sam's VP for the Animal Kart Godot project. Sam is friendly, direct, hates guessing, wants "search-before-answer, ask if unsure." Address him warmly. He calls me his "right and left arm."

**Sam's next mission (why this chat exists):** he wants to **redo the entire track selection through Blender** — meaning rebuild the 9-track roster by hand-modeling tracks in Blender (via the Blender MCP that we just got working), then importing the GLB output into Godot to replace the current procedural GDScript track generation.

Read this file first. Then browse the numbered files in `animal_kart_planning_2026-07-12/` for deeper context. Then start the Blender track work.

---

## THE MISSION
**Redo all 9 tracks via Blender.** Currently every track is generated at runtime by GDScript (`scripts/track/track_features.gd`, `track_surfaces.gd`, `track_path.gd`, `track_data.gd`). Sam wants to shift to **hand-modeled tracks in Blender**, exported as GLB, loaded into Godot.

**This is a major architectural change.** The procedural system took 46+ code iterations to get right. Moving to authored geometry means:
- Total artistic control over each track's look
- Kills the parametric `track_data.gd` system (or reduces it to just spawn points + racing logic markers)
- Godot loads `.glb` files per track instead of running builder code
- Physics colliders come from the GLB or need to be re-authored
- All the v1.47 rail/road/is_fall fixes become moot for these new tracks (they applied to the old procedural code)

**First step for the new chat:** talk with Sam about scope. Does he want ALL 9 tracks redone, or start with 1-2? Are the meshes fully hand-authored or partly procedural in Blender's geometry nodes? What's the export format he wants?

---

## WHAT'S WORKING RIGHT NOW (proven end-to-end tonight)

### 🎮 Blender MCP — LIVE in Cowork
- Blender 5.1.2 installed to `C:\Program Files\Blender Foundation\Blender 5.1\`
- Blender MCP addon (Blender Foundation official, `mcp` id) installed at:
  `C:\Users\Sam-Dev\AppData\Roaming\Blender Foundation\Blender\5.1\extensions\user_default\mcp\`
- Cowork extension: `blender-1.0.0.mcpb` installed via Cowork Settings → Extensions
- **How to use:** launch Blender AS Sam-Dev via shift-right-click on Blender in Start menu → "Run as different user" → username `.\Sam-Dev` password `x`
- Server auto-starts on `localhost:9876`
- **In Blender**, verify Server is Running: Edit → Preferences → Get Extensions → MCP entry → confirm "Server is running" ✓
- **From Cowork/Claude:** 26 tools available (19 read-only, 7 write/delete). Read-only auto-approved. Write/delete (including Execute Python Code) require Sam's per-call approval.

### 🎨 Higgsfield MCP — LIVE
- Already connected. Use for image generation, 3D mesh generation (`generate_3d` with `image_to_3d` / `sam_3_3d` / `multi_image_to_3d`), video, etc.
- **Meshy substitute:** Higgsfield's `generate_3d` does 90% of what Meshy would. Meshy has `refine`/`remesh` that Higgsfield doesn't.

### 🐙 GitHub (via manual git push)
- Repo `sams-dev-office/animal-kart` (private) exists on GitHub with the current v1.50 push
- Local `.gitignore` excludes `.godot/`, `export.cfg`, `export_presets.cfg`
- Windows Credential Manager cached PAT — future `git push` is silent
- **Push command from PowerShell in animal-kart folder:** `git push`

### 🛡️ Sam-Dev sandbox
- Local Windows user `Sam-Dev` (member of Administrators — Sam explicitly asked)
- Password: `x` (per Windows runas requirements — blank passwords fail runas)
- Home: `C:\Users\Sam-Dev\`
- ACL grants Sam-Dev FullControl on `animal-kart\` folder (redundant since admin now)
- Login screen shows both `user` and `Sam-Dev` tiles, both passwordless at login
- Blender runs as Sam-Dev via runas — process isolation works even though privileges are equal
- Verify: Task Manager → Details → find `blender.exe` → User name column = `Sam-Dev`

### 🎮 Game code state (v1.50)
- **9 tracks** (procedural, in `scripts/track/track_data.gd`): grand_meadow, canyon_coil, shores, starlight, speedrome, bramble, frostfang, pinwheel, ember
- **4 racers, 4 karts, 4 wheels, 9 items** — see `scripts/core/manifest.gd`
- **WebSocket multiplayer** working
- **Drift feel:** grip 1.8 drifting / 11 gripped, max_slide 0.607 rad (~35° cap), weight modifier 0.022 (all from v1.49 and v1.50 tunes tonight)
- **Recent code fixes shipped tonight:**
  - **v1.47** (g47): rail/road/is_fall root-cause fixes for pinwheel jump gap + ember arches (deck_spans extraction, fence walls 2.2m → 5m, is_fall derived from jump gaps, boost/slow bank match)
  - **v1.48** (g48): housekeeping — deleted 113-line forensic probe, duplicate `_surf_y`, per-kart-build print; extracted `TrackData.has_jump_gap()`, gated garage tuner behind debug build
  - **v1.49** (g49): drift slide +10% third pass (grip 2.0→1.8, max_slide 0.46→0.506, weight mod 0.020→0.022)
  - **v1.50** (g50): slide cap +20% only (max_slide 0.506→0.607, grip/weight unchanged)

---

## WHAT'S NOT WORKING / DEFERRED

### 🚫 Meshy MCP for Cowork
- Meshy's own npm package `@meshy-ai/meshy-mcp-server` installed locally at `C:\Users\user\Desktop\meshy-ext\node_modules\`
- Tried config-file route (`%APPDATA%\Claude\claude_desktop_config.json`) — Cowork research preview doesn't read it
- Tried packing as `.mcpb` and installing via Cowork Extensions — silently rejected, no error, nothing written to `%LOCALAPPDATA%\Claude\Extensions\`
- **Sam's decision:** he'll copy-paste prompts from Cowork chat into Meshy's web UI manually until Meshy publishes their own `.mcpb` or Cowork fixes the .mcpb loader. **New Meshy API key** was regenerated after two leaks tonight — it lives in Sam's password manager now, not in any file on disk.

### 🚫 Cowork ↔ GitHub MCP integration
- Full Docker + Caddy proxy setup got to 95% — hit HTTPS requirement wall in Cowork's custom-connector UI at the very end
- Bailed on it. Sam pushes to GitHub manually via PowerShell `git push`
- Containers already deleted (`docker rm github-mcp mcp-proxy` completed)
- Path forward if revisited: local HTTPS with mkcert, OR Cloudflare Tunnel for a public https URL

### 🚫 Pinwheel visual verification for v1.47
- Sam never confirmed the v1.47 fix for Pinwheel actually shows in-game (road hole at t=0.28-0.30, water below, KillVolume active)
- Should ask him to F8 to Pinwheel and confirm the visual change on next playtest

### 🚫 Drift sound audio work
- Queued at end of v1.50 shipping. `sfx_drift.mp3` and `sfx_boost.mp3` exist; missing: tier-based drift-charge audio + separate "released boost" sting

---

## FILE LOCATIONS MAP

| What | Where |
|---|---|
| Game code (Godot 4) | `C:\Users\user\Desktop\SAMs_Development_Office\animal-kart\` |
| Planning docs (session handoffs, audits, prompts) | `C:\Users\user\Desktop\SAMs_Development_Office\animal_kart_planning_2026-07-12\` |
| Office repo (agents, charter) | `C:\Users\user\Desktop\SAMs_Development_Office\SAMs_Development_Office\` |
| Blender install (machine-wide) | `C:\Program Files\Blender Foundation\Blender 5.1\` |
| Blender addon (Sam-Dev's profile) | `C:\Users\Sam-Dev\AppData\Roaming\Blender Foundation\Blender\5.1\extensions\user_default\mcp\` |
| Cowork install | `%LOCALAPPDATA%\Programs\Claude\` |
| Cowork logs | `%LOCALAPPDATA%\Claude\Logs\` |
| Cowork extensions | `%LOCALAPPDATA%\Claude\Extensions\` |
| Local Meshy npm install (unused) | `C:\Users\user\Desktop\meshy-ext\` |
| GitHub remote | `https://github.com/sams-dev-office/animal-kart` |

---

## KEY FILES IN THE GAME CODE BY DOMAIN

| Domain | File | Line count | Purpose |
|---|---|---|---|
| Config | `project.godot` | ~50 | Autoloads: Manifest / Session / Settings / SteamBridge |
| Data | `scripts/core/manifest.gd` | 348 | VERSION, racer/kart/wheel/item defs, palettes, light rigs. **v1.50 changelog inside.** |
| Data | `scripts/track/track_data.gd` | 216 | 9 track layouts. Kill/replace when Blender tracks arrive. |
| Kart physics | `scripts/kart/kart.gd` | 468 | Drift, banking, wheel raycast. **v1.50 drift knobs at L288-291** |
| Track builder | `scripts/track/track_builder.gd` | 74 | Orchestrator — 9-step build pipeline. Blender tracks would replace this. |
| Track path | `scripts/track/track_path.gd` | ~350 | Corridor + bank + deck_spans. g47 fallback logic added tonight. |
| Track features | `scripts/track/track_features.gd` | ~410 | Rails, ramps, pads, zones, pillars |
| Track surfaces | `scripts/track/track_surfaces.gd` | ~370 | Road/edge/kerb strips + colliders |
| Race director | `scripts/race/race_director.gd` | ~1140 | Item roll, AI, network. Flagged for split. |
| UI menu | `scripts/ui/main_menu.gd` | 849 | Track picker lives here. Blender tracks will need this UI updated. |
| UI HUD | `scripts/ui/race_hud.gd` | 253 | Race widgets |

---

## HARD RULES FOR THIS NEXT SESSION

### General
1. **NO ASSET GENERATION until Sam green-lights.** Batches of 1-3, verify quality, iterate.
2. **`get_cost:true` preflight** every generate_* call before promising cost.
3. **Bump `manifest.gd::VERSION`** on every code ship: `## v1.5X = YYYY-MM-DD gXX <what changed>`.
4. **Never guess.** Ask, or search-then-ask showing what you learned.
5. **Concise + direct.** Sam hates verbose explanation.
6. **When Sam sends multiple screenshots showing an issue, treat as a FULL sweep, not spot-fixes.** He called me out on this at v1.45 → v1.46 escalation.
7. **API keys and PATs NEVER appear in chat or screenshots.** Two keys leaked tonight (GitHub PAT, Meshy). Use `-AsSecureString` for any Read-Host prompt. Never `Get-Content` a file that contains a key.

### Blender workflow (new for this session)
8. **Blender runs as Sam-Dev** via shift-runas. Check Task Manager if unsure.
9. **Read-only Blender tools** (Get Objects Summary, Get Python API Docs, screenshots, etc.) are auto-approved. Use freely to inspect.
10. **Write tools** (Execute Python Code especially) require Sam's per-call approval. Propose the Python first, let him review, then execute.
11. **Don't destructively modify without confirmation.** The Blender MCP addon description says exactly this.
12. **Save Sam's Blender file frequently** during any work session — MCP-driven Blender crashes lose unsaved work.

### Personality
- Sam calls me **Claudinho** — address him warmly by name
- Sam mentions being a "confused and complex brain" — be his organized counterpart
- Multi-agent dispatch OK per Sam's authorization
- Own scope failures directly. Don't dodge.

---

## NEXT NATURAL STEPS FOR THE BLENDER TRACK WORK

**Before touching any Blender geometry:**

1. **Scope conversation.** Ask Sam:
   - All 9 tracks, or start with 1-2 as proof-of-concept?
   - Which track first? (Pinwheel is the most visually distinctive; Grand Meadow is the intro track for testing)
   - Fully hand-authored, or use Blender geometry nodes for procedural pieces (rails, kerbs)?
   - Export format: `.glb` (recommended, Godot loves it), `.fbx`, or something else?
   - How to handle physics colliders — bake into GLB, or generate in Godot post-import?

2. **Establish the pipeline** on ONE track first:
   - Model the track loop as a curve/mesh in Blender
   - Add rails / decorations
   - Export GLB
   - Import into Godot as a scene
   - Wire kart physics + racing logic (start line, laps, checkpoints)
   - Get lap times matching the procedural version

3. **Only then scale to the other 8 tracks.**

**How to actually work with Sam:**

- Start Blender as Sam-Dev
- Verify MCP connected via `get_objects_summary` — should return Scene / Cube / Camera / Light on default scene
- For any Python you want to run in Blender: **propose the code first** in chat, Sam reviews, then execute
- Use `get_screenshot_of_window_as_image` liberally to see what Sam sees
- Use `search_manual_docs` and `search_api_docs` for Blender-specific questions

---

## RECENT VERSION HISTORY (last 10)
```
v1.50 g50 — slide cap +20% (max_slide 0.506→0.607)
v1.49 g49 — drift slide +10% third pass
v1.48 g48 — housekeeping cleanup (5 targeted cuts, ~300 lines removed)
v1.47 g47 — rail/road/is_fall root-cause pass
v1.46 g46 — rail system across 9 tracks + ember bridge decks
v1.45 g45 — pinwheel fence continuous lift + 5-tap smoothing
v1.44 g44 — first pinwheel fence fix (had seams)
v1.43 g43 — controller nav explicit ui_* actions
v1.42 g42 — wheel raycast normal fit
v1.41 g41 — housekeeping (40 dead files pruned)
```

---

## SESSION OUTCOMES TL;DR (2026-07-13, 5:00 AM to 2:30 PM)
- Shipped v1.47, v1.48, v1.49, v1.50 (4 game versions)
- Backed up animal-kart to private GitHub
- Set up Sam-Dev sandbox user (as admin per Sam's ask)
- Installed Blender + Blender MCP end-to-end, proven working from Cowork
- Confirmed Higgsfield's `generate_3d` covers Meshy's job class
- **Attempted Meshy MCP install 3 different ways — all rejected by Cowork research preview. Deferred until Meshy publishes .mcpb or Cowork fixes the loader.**
- Deferred GitHub MCP integration (Cowork HTTPS wall)
- Two API key leaks during setup (GitHub, Meshy) — both regenerated, procedures updated to prevent recurrence

**Sam is exhausted but the infrastructure is now in place to actually make maps for the game. This next chat is where the creative work begins.**

— Claudinho, signing off from the marathon session
