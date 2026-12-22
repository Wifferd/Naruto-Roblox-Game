# Brief 12: Mist village, survey and layout

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** a local session with Studio connected and the **mist village** place open. It isn't recorded anywhere in this
repo, so nothing about it is known yet. Don't assume its size, name or style.

**Load skills:** `nlo-style`, `roblox-studio-mcp`, `roblox-building`, `roblox-performance`.

**Read:** `docs/NLO-model-audit.md` (the format to copy), `docs/NLO-village-kit.md`, `docs/NLO-gate-and-arena.md`.

## Goal

The whole layout is reworked first, as a simple blockout the user approves. Detailed models come after that.

## Phase 1: survey (read-only, change nothing)

1. Call `list_roblox_studios` and confirm with the user which open place holds the mist village. It may be the NLO place or a
   separate one.
2. Record its bounds, the ground and water heights, the spawn, and how players get there from the main village.
3. List every building, bridge, dock, path, prop group and terrain area: position, size, part count, materials and colours.
4. List scripts, tags, lights and particle emitters, and what depends on them.
5. Look at it from above and at eye height along each main path.
6. Write `docs/NLO-mist-village.md`: the inventory, a grade and main weakness for each item, and the empty areas.
7. Ask the user what they like about it now. Keep that.

## Phase 2: layout plan (no building yet)

One page in the same doc: districts, water, main and side paths, landmarks, sightline from the entrance, rooftop routes,
what fills each empty area, and what is kept, moved or replaced. Then **stop and get the user's approval**.

Starting ideas, to be dropped where they don't suit what is already there:

- Water shapes the plan: canals or an inlet, with bridges as the meeting points.
- One tall landmark that shows through the haze from the entrance.
- Tall, rounded, weathered buildings in cool stone and dark timber, with a few warm lamps to steer players.
- It must not look like a recolour of the leaf village, and must still feel like the same game.

## Phase 3: blockout

- Build with simple parts in a new folder beside the old village, with a player-height figure for scale.
- Every path is walkable from the entrance, and doors are at least 10 × 12.
- Haze comes from local ParticleEmitters. Don't change Lighting or Atmosphere unless the user agrees.
- The old village stays in place until the blockout is approved, then moves to `ServerStorage.NLO_Archive`.

## Rules that matter most here

- Original names, emblems and faces only. No village symbol, clan crest or character from the anime.
- Never delete, never publish, and no global setting changes without asking.

## Done when

The user has approved the blockout, the place is saved, and `docs/NLO-mist-village.md` lists the models to make in
Blender, in order. A cloud session can build those from the list without Studio.
