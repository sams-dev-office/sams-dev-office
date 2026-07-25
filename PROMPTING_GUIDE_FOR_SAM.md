# SAM'S PROMPTING GUIDE — Getting the best out of Claude on Animal Kart
*Written 2026-07-21 by Claude, from our actual sessions together. Your 2h/day
companion. Every example below is real — it happened in this project.*

---

## The one rule that beats all others
**Tell me the OUTCOME you want and the CONSTRAINTS, not the method.**
You already do this naturally — your best prompts in our history were outcome-shaped:

> ✅ *"once you cross it you cant come back its a one way trap, around the entire
> map on that area so make it a way to get back to the track"*

That prompt was perfect: what happens (one-way), where (around the entire map),
what you want (a way back). I found three stacked root causes from it. You didn't
need to know the word "collider" — describing the EXPERIENCE was enough.

---

## 1. Bug reports — the F.E.W. formula
**F**eel — what it felt like in-game. **E**xact place — track, area, menu screen.
**W**hen — always? sometimes? after doing what?

| Weak | Strong (your style, sharpened) |
|---|---|
| "the game is broken" | "as Im driving my kart gets a slowdown" + when I asked where: "in some turns, and random places" |
| "menu is wrong" | "the menu looks a little off I would put game mode before the window of the track picks" |

**Level-up move:** attach a screenshot. Your Godot debugger screenshot of the
Grand Prix crash let me find an orphaned-else bug in minutes instead of hours.
A 10-second screenshot saves a 30-minute back-and-forth.

**Best level-up:** tell me how to REPRODUCE it. "Start Grand Prix on frostfang,
drive off the road on the left after turn 2" = I can verify the fix is real.

## 2. Feature asks — say the dream, then let me ask
Your track-builder prompt is the gold standard from our whole history:

> ✅ *"the building mode would be like a simcity way to build, top down camera and
> player can create and add the road in each square, something easy, and all the
> assets stays available for the player to pick mix and match... wouldn't this way
> be more consumer friendly?"*

Why it worked: a REFERENCE (SimCity), the FEEL (something easy), the RULE (all
assets available), and the WHY (consumer friendly). I could design everything
else around that.

**Your own invention that you should keep using:** *"ask me 2 questions to see if
you understand this prompt."* That line catches misunderstandings BEFORE I build
the wrong thing. Cheapest insurance there is.

## 3. Priorities — say what matters most when asking for several things
When you ask for 3 things in one message, add one line: "the most important is X."
Otherwise I pick the order. Example that worked great:
> ✅ *"I just tested other tracks and gave me this bug lets fix them first before
> hitting stage 5"* — clear priority flip. Zero wasted work.

## 4. Reviewing my work — grade the outcome, not the effort
The fastest sessions we had were when you tested and reported in this shape:
- "looking really good, lets go for stage 4" → green light, momentum.
- "well those buttons are cut off by the resolution limitation, can you edit it
  into a visible area" → exact defect + desired end state. Fixed in one pass.

If something is 80% right, say which 20% is off. "The curve is good but too wide
on hairpins" beats "not quite right".

## 5. Big asks — give me the vision once, then reference it
You did this perfectly with ANIMAL_KART_VISION.md ("Fortnite of Kart Games").
Because that canon exists, a short prompt like "what do we have for stage 5?"
carries a whole strategy behind it. For any NEW big initiative: one vision doc
first, then short prompts forever after.

## 6. The magic words that change my behavior
- **"ask me N questions first"** — forces me to check understanding before building.
- **"search about it then ask me showing what you learned"** — your standing rule;
  invoke it explicitly on anything new and I'll research before touching code.
- **"don't change anything yet, just explain"** — safe exploration mode.
- **"make it a button/press"** — your no-code-fiddling rule. Keep saying it for
  anything testable; it's why KEY_T/KEY_Y/KEY_U exist.
- **"save this for the future"** / "keep in memory" — I write it to project memory
  and it survives every future session.
- **"step by step"** — makes me reason out loud before answering hard questions.

## 7. What NOT to worry about
- Grammar, spelling, typos: zero effect on me. Never rewrite for polish.
- Technical vocabulary: describing the experience ("invisible wall", "floating
  bots", "one way trap") is often BETTER than guessing at technical terms —
  a wrong technical word can send me down the wrong path; a feeling never lies.
- Being too short IS a real cost though: "fix the menu" forces me to guess.
  One extra sentence of what/where/why doubles the hit rate.

## 8. A template for your 2h practice (copy, fill, fire)
```
GOAL: what should be true when you're done
WHERE: track/screen/file/mode it applies to
FEEL/REFERENCE: what it should feel or look like (name a game if it helps)
MUST KEEP: things that must not change
PRIORITY: if asking multiple things, which first
CHECK: "ask me 2 questions before you start" (for anything big)
```
Practice drill: take something you'd normally say in 5 words ("make bots better")
and expand it with the template. Compare my two answers. You'll feel the difference
in one day.

## 9. Official study material (your 2h/day curriculum)
- Anthropic prompt-engineering overview:
  https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview
  Start with: "Be clear and direct", "Use examples (multishot)", "Let Claude
  think (chain of thought)", "Give Claude a role".
- Skim one page per day, then apply it to that day's real Animal Kart prompt.
  Applying beats reading — you learn prompting by shipping with it.

---
*Living doc — as we discover new patterns that work, tell me "add that to the
prompting guide" and I will.*
