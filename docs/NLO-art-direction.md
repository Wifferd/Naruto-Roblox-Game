# NLO art direction (standing brief, 2026-12-04)

The user's brief: work as Art Director, Lead VFX Artist and Senior UI/UX Designer for a high-end shinobi action RPG,
benchmarked against top anime battlegrounds and open-world ninja games (target feel: Shindo Life class).
Every system, UI element, VFX script and lighting setup is held to this page.
Project rules still win: all names, crests, emblems and faces are **original**. No anime characters, clan names, logos or symbols.

## 1. Look
- No "default Roblox": no plastic UI, flat neon parts or unstyled defaults. Everything is hand-crafted and atmospheric:
  - ink brush textures, scroll motifs and weathered parchment;
  - original crests;
  - sharp geometric HUD framing and high-contrast elemental energy.
- Palette:

  | Role | Colour |
  |---|---|
  | Sumi-ink black | `#0D0F14` |
  | Parchment/bone | `#F3EFE6` |
  | Crimson/vermilion accent | `#E63946` |
  | Lightning | electric cyan |
  | Fire | amber-orange |
  | Wind | jade-emerald |
  | Chakra | cobalt blue |

- No muddy gradients or rainbow clutter.
- Keep backgrounds grounded so effects pop.
- Cel-shaded readability: bold silhouettes, crisp dark outlines (Highlight, inverted hull, 2D strokes), and 2–3 step tonal contrast instead of noisy PBR.

## 2. UI / HUD
- Panels:
  - angled or chamfered corners, sumi-e brush strokes and thin gold/crimson hairlines;
  - dark obsidian fill at BackgroundTransparency 0.15–0.25, with UIStroke and UIGradient.
- Health, Stamina and Chakra bars are slanted and reactive:
  - a delayed damage-trail bar;
  - a pulse when chakra is charged;
  - elemental icons.
- Jutsu hotbar:
  - radial or wipe cooldowns and keybind badges;
  - instant state feedback: locked, ready, active, cooldown.
- Motion:
  - never snap; tween with Quint or Quart, Out, over 0.15–0.25 s;
  - major actions add a small FOV shift, blur or micro-shake.

## 3. Combat VFX
- Each move runs anticipation → action → follow-through:
  - wind-up: hand-sign flash, chakra gather, charge sound;
  - release: an explosive burst;
  - dissipation: smoke, scorch decals, embers, wind rings.
- Layer every ability, never with just one emitter:
  - a bright core;
  - a translucent shell;
  - speed lines and trails;
  - ground shockwave and raycast debris;
  - a PointLight flash.
- Particles:
  - shape them with NumberSequence curves;
  - high Squash for sparks and slashes;
  - LightEmission 0.8–1 on chakra cores, 0 on smoke and ink.
- Heavy hits and ultimates get:
  - hitstop of 0.04–0.08 s;
  - a high-contrast ColorCorrection flash;
  - radial blur;
  - directional camera shake.

## 4. World and lighting
- Lighting:
  - Atmosphere haze and mist;
  - ColorCorrection with warm sun against cool shadow;
  - SunRays;
  - restrained Bloom (Threshold about 1.2–1.5, so only fire and chakra glow).
- Verticality for tree-jumping and wall-running.
- Clear landmark silhouettes: gates, monuments, rooftops, training posts.
- Clean sightlines for PvP and PvE.
- Foliage: orange, gold and yellow-green only, grouped in natural patches (the user's rule, 2026-12-03).

## 5. Code
- `--!strict`, modular Luau.
- Server-authoritative hitboxes and state; all tweens, shakes, hitstop and particles on the client via RemoteEvents.
- Clean up every temporary part, connection and tween (Debris or a janitor/trove).

## 6. Self-critique before presenting anything
1. Does it look like a top-tier anime Roblox game, or still like default Studio?
2. Is it readable in the middle of a fast 1v1?
3. Are colours, type, timing and VFX layers cohesive?

## Notes for the current map
- Bloom threshold is 1.6, a touch above the 1.2–1.5 band. Revisit together with neon window glow so windows don't bloom.
- Tree canopies don't collide yet. Tree-jumping will need invisible branch or canopy platforms once the movement system exists.
- Landmark silhouettes to push in polish: the main gate, the Leader Office, the arena and the mountain carvings.
