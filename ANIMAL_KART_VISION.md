# ANIMAL KART — VISION (canon, carry into EVERY future prompt)

> Written 2026-07-20 from Sam's directive. This file is the north star. Any future prompt,
> agent fire, or implementation touching Animal Kart must read this FIRST and must not
> contradict it. If a proposed feature conflicts with a principle here, escalate to Sam
> instead of implementing.

## North star

**Animal Kart is the Fortnite of Kart Games.**
A fun, dynamic kart racer where different types of characters clash. The long-term business
goal is to close deals with external character IPs — cartoons, mascots, brands, creators —
and have them all racing in the same chaotic, joyful game. Fortnite proved the crossover
model: the game is the stage, the characters are the show.

## The 6 principles (every implementation must respect these)

1. **Character-agnostic systems.** No mechanic, animation hook, or stat may be hard-wired to
   a specific character. Characters are DATA: a rigged GLB on the standard rig (pose-baked
   rest + runtime hand-IK, per docs/GODOT_MOVEMENT_KNOWLEDGE.md) + a JSON stat/voice/VFX
   entry. Onboarding a licensed IP must never require touching game code. Our existing
   fox/penguin rig pipeline IS the future IP-onboarding pipeline — protect it.

2. **Nothing hard-coded. Everything tunable, everything reversible.** New gameplay ships
   behind feature flags in JSON config, on a test build first. If it looks off, we flip a
   flag or revert one commit — never surgery. (This session establishes the flag system.)

3. **UGC is the retention moat.** Players will be able to CREATE TRACKS in-game. On a
   weekly or monthly cadence (Sam decides later) the best community track is promoted into
   the main game, permanently displaying the creator's gamertag. This is the single most
   important long-term feature: Trackmania's Track of the Day and Fortnite Creative prove
   creators + featured pipelines hold players for years.

4. **Fun clash over simulation.** Readable chaos, comeback mechanics, spectacle. Depth for
   veterans (drift mastery, lines) but the fantasy is characters colliding in a party, not
   lap-time purism. Scales to large lobbies (the 15–100 player ambition stands).

5. **Art direction stands: realistic environments, cartoon characters.** (Locked 2026-07-13.)
   IP characters will arrive in many styles — the cartoon-character layer is what makes them
   all sit together on realistic tracks.

6. **Monetization is cosmetics-first, never pay-to-win.** Characters, karts, and cosmetics
   sell; speed does not. Disney Speedstorm is the cautionary tale of an IP kart racer that
   burned goodwill on aggressive monetization — we take its roster idea and reject its shop.

## What "Fortnite of karts" implies for every subsystem

- **Movement/feel:** best-in-class baseline handling (Mario Kart is the bar), with every
  constant in JSON so karts/characters can differentiate via data.
- **Items:** big, readable, funny. Item odds by race position (comeback curve) live in a
  tunable table, never in code.
- **Tracks:** themed spectacle, alternate routes, hazards — and buildable by players.
- **Modes:** rotating variety (GP, time trial + ghosts, knockout/elimination, battle, team) —
  the mode framework must make new modes cheap to add, like Fortnite's rotating playlists.
- **Cameras:** feel is half camera. All camera constants tunable; accessibility options.
- **Live-service shape (future):** seasons, character drops, featured community tracks.

## Pointers

- Decisions + research from the 2026-07-20 all-office session: `FORTNITE_KART/`
- Staged implementation plan: `PROMPT_FORTNITE_KART_MASTER.md`
- Design/asset items awaiting Sam's generation decision: `FORTNITE_KART/DESIGN_GENERATION_QUEUE.md`
