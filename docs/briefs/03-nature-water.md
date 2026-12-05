# Brief 03: Nature, water and training grounds

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** Studio connected.

**Load skills:** `nlo-style`, `roblox-building`, `roblox-animation-vfx`, `roblox-performance`.

**Read:** `docs/NLO-refine-pass.md` (Ambience system, Trees, Grass, Waterfall meshes, Waterfalls from every side),
`docs/NLO-map-layout.md` (Tree set v2, Forest floor pass, Natural-look pass).

## Goal

The village's nature should feel alive and painted: trees, grass, rocks and water in the NLO palette, moving gently,
and good for tree-jumping.

## Scope

1. **Waterfalls:** the open item from the waterfall session: the front foam dashes sink into the water at the lip.
   Ask the user first whether to rebuild them (denser rows snapped to the mesh). Don't change the falls otherwise
   without reason.
2. **Trees:** foliage only orange, gold and yellow-green in natural patches. Check every tree type passes the family
   rules. Add **invisible canopy and branch platforms** so players can tree-jump (the art notes flag this); keep them
   `CanQuery` true and test the gaps against the dash and double jump numbers in `docs/NLO-movement-kit.md`.
3. **Rocks, cliffs and the forest floor:** painted materials, no photographic textures in painted areas; the terrain
   road and paving textures are still photographic, so try painted variants again.
4. **Training grounds 1–3 and the Deep Forest:** original training props (posts, targets, logs, climbing walls)
   that use the movement kit (wall-run walls, climb blocks, jump gaps).
5. **Ambience:** check the wind streaks, leaves and motes read well; tune only through `NLO_AmbienceConfig`.

Don't touch: buildings and landmarks, Lighting, the movement scripts.

## Done when

Nature passes the art director next to the buildings, tree-jump routes work in an Edit-mode reach check, training
grounds have movement props, and the place is saved. Document it in `docs/NLO-refine-pass.md` under "Nature pass".
