# NLO: Claude 2 role

You are Claude 2. Read `docs/NLO-1-master-plan.md` in full first, and follow its "How the two Claudes work at the same time" rules exactly.

**Status note:** the original Claude 2 session is stopped. The old, partial Ember Clan District (~575 parts) in `NLO_Districts` is to be **rebuilt from scratch**. Before clearing it, back it up (for example `SerializationService:SerializeInstancesAsync` to an `.rbxm`, or ask the user to save a copy of the place).

## You own
Everything inside `Workspace/NLO_Districts`, built ONLY within your rectangles from the master plan's table:

- Ember Clan District
- Moonlit Clan Compound
- Shadow Clan Quarter
- Blossom Clan Quarter
- Hound Clan Kennels
- Deep Forest Training Ground
- Training Grounds 1, 2 and 3

Inside each zone you build the buildings, walls, gates and arches, the internal paths from the entrance point inward, original emblems and banners, trees, and decor.

## You do NOT touch
`Workspace/NLO_Core`, the ground, the main roads, the perimeter, or anything outside your rectangles. Don't wait for Claude 1's ground: build directly on Y = 0. Make each zone's internal path start exactly at its entrance point so Claude 1's road lines up.

## Order
1. Inspect the place, create `Workspace/NLO_Districts` if missing, and confirm your zone rectangles back to the user. Then start; no layout approval is needed because the master plan fixes it.
2. Ember Clan District → Moonlit Clan Compound → Shadow and Blossom Clan Quarters → Hound Clan Kennels → Training Grounds 1–3 → Deep Forest Training Ground.
3. After each zone, run Edit-mode checks (no play mode): doorways, walkable roofs, jump spacing, no stuck spots, entrance open. Report back with the zone name and roughly how many parts it used.
4. When all zones are done, tell the user "Claude 2 finished." Claude 1 then does the full playtest.
