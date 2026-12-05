# Brief 02: Village buildings and streets

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** Studio connected. Blender MCP is optional (for repeated props such as lanterns, signs, barrels).

**Load skills:** `nlo-style`, `roblox-building`, `roblox-performance`; `nlo-blender-mcp` if you make meshes.

**Read:** `docs/NLO-map-layout.md` (Districts, Roads, and the street, district and residential passes),
`docs/NLO-refine-pass.md` (Painted materials, Residential houses off-centred, Ramen shop), `docs/NLO-claude-2-role.md`.

## Goal

Make the streets feel lived-in and hand-made: every house, shop and clan district building matching the landmarks'
quality (brief 01 sets the bar), with variety but one family look.

## Scope (in this order)

1. Commercial District, both sides of the main street. The ramen shop (Hoshibi Ramen) is the quality reference for
   shops.
2. Residential houses (at least five designs in three sizes). Keep the off-centred placement and `OrigPivot`.
3. Clan districts: Ember, Moonlit, Shadow, Blossom, Hound. Each gets its own original motif (colour accent, roof
   detail, banner pattern) inside the family rules.
4. Street dressing: lanterns, signs with original names, fences, crates, noren, benches. Moderate density; keep
   rooftop jump lines clear.

Don't touch: landmarks (brief 01), trees, grass and water (brief 03), Lighting.

## How

- Work template first: perfect one design, then roll out its variants. Re-check the family after every roll-out.
- Signs and shop names: original Japanese-style names you invent; list them in the doc.
- Roof gaps 10–25 studs; doors at least 10 × 12. Ask `nlo-qa-tester` for the traversal check per district.
- Watch the part count per district; reuse templates and painted MaterialVariants.

## Done when

Every district passes the art director as one family with the landmarks, traversal is clean, part counts are
reported, and the place is saved. Document it in `docs/NLO-refine-pass.md` under "Village buildings pass".
