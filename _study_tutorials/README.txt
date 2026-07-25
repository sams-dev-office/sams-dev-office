STUDY TUTORIALS — drop zone for reference videos Claude should learn from.

THE DEAL (Sam + Claude):
1. Sam downloads reference videos INTO this folder (it's inside the office folder,
   so Claude can read it directly — no copy/rename step).
2. Claude watches them (extracts frames + transcript), then DIGESTS the techniques
   into a persistent knowledge file:
       animal-kart/docs/GODOT_VFX_KNOWLEDGE.md   (VFX)
       animal-kart/docs/GODOT_MOVEMENT_KNOWLEDGE.md  (movement/rig, existing)
3. Once the learnings are SAVED to the knowledge file, Claude DELETES the video
   from this folder (keeps the repo small — videos are 50-200 MB each).

Naming tip: simple names, NO square brackets (PowerShell treats [ ] as wildcards).
Download command uses: -o "$dst\vfx_<id>.%(ext)s"
