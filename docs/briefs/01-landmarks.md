# Brief 01: Landmarks

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** Studio connected. Blender MCP connected (see `docs/NLO-ai-toolchain.md` §3); if not, use the scripted
Blender fallback in `nlo-blender-mcp`.

**Load skills:** `nlo-style`, `roblox-building`, `nlo-blender-mcp`, `roblox-performance`.

**Read:** `docs/NLO-map-layout.md` (Landmarks, and the passes since "Landmark silhouettes"), `docs/NLO-refine-pass.md`
(Leader Hall V3, Rook brazier, Waterfalls), `docs/NLO-reference-breakdown.md`.

## Goal

Make every landmark a clear, beautiful silhouette you could recognise from across the village, in NLO's painted
anime style. These set the quality bar the rest of the village is matched to.

## Scope (in this order)

1. Main gate (south wall, around (0, 1000)): the first thing every player sees.
2. `Leader_Hall_V3`: finish and polish; don't redesign the shape the user approved.
3. Ninja Academy and its courtyard tree and swing.
4. Exam Arena.
5. Hospital and Library.
6. Leaders' Mountain and the Cliff Sanctuary (twin waterfalls, temple, stairs). Don't edit the waterfall scripts
   (`NLO_FallFlow`, `NLO_FallPaths`, the waterfall block of `NLO_Ambience`); the water belongs to brief 03.

Don't touch: other buildings (brief 02), Lighting and workspace settings, scripts outside your scope.

## How

- For each landmark: survey it, write its three-line spec, then run the perfecting loop.
- Hero details that parts can't do well (roof ornaments, crests, carved beams, lanterns, the gate's crest) go to
  `nlo-blender-artist` as a spec. You place the GLB; if the upload fails once, hand it to the user for Import 3D.
- Every crest and emblem is an original NLO design. Write a one-line description of each new symbol in the doc.
- Keep roofs walkable and collision simple (invisible boxes under detailed meshes).
- `nlo-art-director` reviews each landmark; `nlo-qa-tester` checks the set at the end.

## Done when

Each landmark passes the art director, reads clearly from the gate, the plaza and a rooftop, has clean collision, and
the place is saved. Document it in `docs/NLO-refine-pass.md` under a new "Landmarks pass" section.
