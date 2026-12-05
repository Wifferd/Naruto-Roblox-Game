# Brief 08: Family check and performance

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** Studio connected; every other brief finished. Global changes (Lighting, post effects) are **allowed in
this brief only**, and only to bring the whole village together; note the old values in the doc first.

**Load skills:** `nlo-style`, `roblox-building`, `roblox-performance`; Roblox's `rbx-scene-analysis` and
`rbx-perf-profiling`.

## Goal

Make the whole village read as one game by one studio, and make sure it runs on a phone.

## Phases

1. **Fixed camera tour:** set up 12–15 fixed shots (gate, main street, plaza, each district, each training ground,
   the mountain, a rooftop view, the forest). Capture each at midday and at dusk.
2. **Family review:** give the shots and paths to `nlo-art-director`. Fix the outliers in the order it ranks them:
   colour, material, edge, proportion, detail density.
3. **Lighting pass:** Bloom threshold back into 1.2–1.5 without windows blooming, warm sun against cool shadow,
   Atmosphere depth. Check at the lowest and highest Editor Quality Level.
4. **Performance:** scene analysis and profiling. Report draw calls, triangles, part counts per district and memory.
   Cut what's heavy (merge, reuse, streaming settings) without losing the look.
5. **Final QA:** `nlo-qa-tester` across the whole map.

## Done when

The art director passes the tour, performance numbers are reported against phone budgets, the QA list is clean or
each leftover is named, and the place is saved. Document it in `docs/NLO-refine-pass.md` under "Family check".
