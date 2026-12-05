---
name: nlo-style
description: NLO's taste and style contract. Load FIRST in every NLO session, before building, modelling, UI, VFX, sound or writing anything the player will see or hear. Holds the art direction in short form, the "family" rules that make every model belong to the same village, the per-model perfecting loop, the self-critique gate, and the user's standing working rules. Use whenever judging whether something looks, sounds or reads right for NLO, before saying any piece is done, and when briefing a subagent.
---

# NLO taste and style

NLO is an original anime ninja village game, in the Shindo Life class. The full brief is
`docs/NLO-art-direction.md`; this skill is its working form. Read both before your first build.

## 1. The look in one paragraph

A bright, warm, hand-painted anime village: saturated orange, red, brown, green and beige under a warm sun with
cool shadows. Bold silhouettes, crisp dark edges and 2–3 tone steps per surface, not noisy realism. Effects and UI are
ink-and-parchment with a crimson accent. Backgrounds stay grounded so effects pop. Nothing looks like default Roblox:
no plastic UI, no flat neon, no unstyled grey parts.

| Role | Colour |
|---|---|
| Sumi-ink black | `#0D0F14` |
| Parchment / bone | `#F3EFE6` |
| Crimson / vermilion accent | `#E63946` |
| Wind | jade-emerald |
| Chakra | cobalt blue |
| Fire | amber-orange |
| Lightning | electric cyan |

Foliage is orange, gold and yellow-green only, grouped in natural patches.

## 2. Family rules (every model must pass these)

A model is only done when it sits next to its neighbours and looks like the same artist made both.

1. **Palette:** colours come from the palette above or from colours already used in that district. Sample the
   neighbours (read their `Color`) before choosing. No new hue without a reason.
2. **Materials:** the painted MaterialVariants from the refine pass (`docs/NLO-refine-pass.md`, "Painted
   materials"). Reuse them; don't mix photographic textures into painted areas.
3. **Edges and tone:** dark trim or outline on silhouettes (roof edges, beams, frames); 2–3 tone steps per surface
   (dark base, mid, light top).
4. **Proportion:** the avatar is about 5 studs tall. Doors at least 10 × 12. Roofs walkable and 10–25 studs apart.
   Chunky, readable shapes over fine detail.
5. **Detail density:** match the neighbours. A hero landmark may carry more, a background house less, never a
   single over-detailed prop in a plain street.
6. **Silhouette first:** squint at it from 60+ studs. If the outline doesn't read, detail won't save it.
7. **Original only:** every name, crest, face, emblem, sign and symbol is NLO's own. Never recreate a specific
   anime's characters, places, logos or soundtrack, even renamed.

## 3. Perfect each model, then the family (the user's rule)

For each model, in order:
1. Write three lines first: its purpose, its silhouette, its 3–5 colours and materials.
2. Build or fix it.
3. Look closely from **four views**: front, three-quarter, side, and from player height at 30 studs. Set
   `workspace.CurrentCamera.CFrame` for each shot and wait about 3 s before a capture near terrain (terrain LOD lies).
4. Fix everything you saw. Repeat 3–4 until nothing is left to fix. Usually that's 2–4 rounds.
5. Then capture it **with its neighbours** in one wide shot and run the family rules (§2). Fix the outlier, whichever
   it is.

Only then move to the next model. Spend time here; the user wants quality over speed.

## 4. Self-critique gate (before calling anything done)

1. Does it look like a top-tier anime Roblox game, or still like default Studio?
2. Is it readable at speed, in the middle of a fast chase or 1v1?
3. Do colour, type, timing and effect layers match the rest of NLO?
4. Does it run on a phone? (Part and triangle count, particle counts, no huge unions.)
5. Is anything copied from an existing anime? If unsure, change it.

When it helps, ask the `nlo-art-director` agent for an outside review: give it the paths and the camera shots, not
your own verdict.

## 5. Motion, UI and sound in short

- UI: chamfered dark obsidian panels (BackgroundTransparency 0.15–0.25), thin crimson or gold hairlines, brush
  strokes. Tweens Quint or Quart Out, 0.15–0.25 s; never snap. No outlines on screen speed lines.
- Effects: anticipation → action → follow-through; layered (core, shell, lines, ground, light). Wind is white and
  jade, chakra cobalt.
- Sound: short, punchy, one hit per action, licensed or original. Music original only (`nlo-music`).

## 6. Working rules the user has set

- Build straight through; don't stop to ask before each stage. Keep working when blocked on something else.
- No screenshots sent to the user. Your own QA captures are fine.
- Save the place after each phase (`save_place`). Never publish. Commit only when asked.
- No global changes (Lighting, workspace settings, StarterPlayer, Camera) unless your brief says so.
- No Play mode while another Claude may be building. Verify in Edit mode.
- Archive instead of deleting: move old versions to `ServerStorage.NLO_Archive`.
- Uploads are permanent. If a model upload fails once, hand the GLB to the user for Import 3D, then reapply the
  palette, anchor and place it.
- After a screen capture, reset `workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed` and save, or the edit
  camera stays stuck.
- Never read, print or ask for API keys. Report only whether a key is set.
