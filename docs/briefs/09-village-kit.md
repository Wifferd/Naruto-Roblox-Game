# Brief 09: Village kit (fill the empty areas)

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** Studio connected. The meshes are finished: `assets/blender/village_kit/` (15 GLBs, a sheet for each).

**Load skills:** `nlo-style`, `roblox-building`, `nlo-blender-mcp`, `roblox-performance`.

**Read:** `docs/NLO-model-audit.md`, `docs/NLO-village-kit.md`, `docs/NLO-map-layout.md` (Districts, Roads).

## Goal

The lawns, main road, plaza edge, yards, rooftops and training grounds stop looking empty, using one matching set of
props. Placement should look like people put things there, never an even scatter.

## Phase 1: confirm the audit (read-only)

1. Walk the areas graded C in the audit and correct any grade that is wrong. The audit was written without seeing the map.
2. Read triangle and part counts per landmark and per district. Record them in the audit.
3. List every open lawn at least 40 × 40 studs with no part, road, lane or water inside (raycast grid, 8-stud steps).

## Phase 2: import and prove one asset

1. Import `Stone_Lantern_v1.glb`. Its size must be 4.84 × 8.23 × 4.27 studs (X, Y, Z). If it isn't, fix the import scale
   once and use that scale for the rest.
2. Check that the front faces −Z, the palette texture is there, and `Body` and `Glow` came in as separate parts.
3. Set it up as in `docs/NLO-village-kit.md` (collision, glow tag), put it next to an existing plaza lantern and run the
   family check. Fix palette differences **now**, in the script's `PALETTE`, before importing the other 14.

## Phase 3: import the rest as templates

Put them in `ServerStorage.NLO_Templates.Village_Kit`. Place only clones, so each mesh is loaded once.

## Phase 4: place

Starting counts. Adjust by eye; fewer, better groups beat more props.

| Where | What | About |
|---|---|---|
| Large lawns between districts | One group each: `Garden_Pond_Bridge` **or** `Roofed_Well` **or** `Wayside_Shrine`, with a bench, a lantern and rocks near it | 8–12 groups |
| Lawns with no landmark in sight | `Fire_Watch_Tower`, at least 350 studs apart, never on the gate-to-mountain sightline | 4 |
| Main road, outside the 70-stud lane | `Tea_Bench_Parasol`, `Market_Handcart`, `Supply_Stack` against shop sides | 10–14 |
| Main road and lanes | Swap or add `Lantern_Post`; archive the ones replaced | as spaced now |
| Plaza edge, r 90–100, between stalls | `Tea_Bench_Parasol` | 4 |
| Residential yards | `Laundry_Line` behind about 1 house in 6; `Bamboo_Fence` runs of 2–4 on some lots | 20 + 60 |
| Roofs of large houses and shops | `Roof_Water_Tank`, one per 5–6 roofs, clear of the jump line | 15–20 |
| Training Grounds 1 and 3 | `Training_Dummy` in rows of 3, `Throwing_Target` in pairs, facing away from paths | 6 + 4 each |
| Deep Forest trail bends | `Wayside_Shrine`, `Stone_Lantern` pairs | 3 |

Rules: at least 8 studs from any door, 6 from lanes, off roads, no overlap with tree trunks. Snap to the ground by raycast.
Turn each clone by a different angle. No 2 identical groups in one view.

## Phase 5: check

- Camera at eye height in each area, at midday and dusk, next to its neighbours.
- Pathfinding from the gate still reaches every building; jump lines between roofs still work.
- Triangles and parts added per district, against the numbers from phase 1.

## Done when

The art director passes the areas as one family, traversal is clean, and the place is saved. Document it in
`docs/NLO-refine-pass.md` under "Village kit pass".
