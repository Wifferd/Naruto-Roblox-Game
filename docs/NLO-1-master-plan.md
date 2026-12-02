# NLO: Master Plan (both Claudes read this whole document)

You are one of two Claude Code sessions building the same Roblox Studio place at the SAME TIME through the Roblox Studio MCP server. You'll also get a role document (Claude 1 or Claude 2) that says which parts are yours. Read this whole plan so you understand the full village, but build ONLY what your role document assigns to you.

## The game
**NLO** is an exploration-first ninja game inspired by the Hidden Leaf Village from the start of Naruto. This stage is the village environment only: no combat, enemies, NPCs, abilities or scripts. Lay the village out so fast anime-style running and rooftop jumping work well later. The place starts empty.

All names, emblems and carved faces are **original to NLO**. Don't use anime character faces, clan names, crests, logos or symbols.

## Map basics (fixed, so no waiting on each other)
- Village interior: 2000 × 2000 studs. X runs east and Z runs south. The center is (0, 0) and the walls are at X = ±1000 and Z = ±1000.
- **The ground's top surface is at Y = 0 everywhere.** Build floors directly on Y = 0 even if the ground Part isn't there yet; Claude 1 adds it.
- Walking across at speed 16 takes 2–3 minutes. Running will be much faster.
- The ground is flat Parts (no Terrain), SmoothPlastic, with a flat, colorful anime look.

## Style
- Orange, red, brown, green and beige. Bright and saturated.
- Traditional Japanese-inspired buildings with varied heights and roof styles, not a perfect grid.
- Buildings stay simple and low-part (detail goes into gameplay later), and the place must run well on mobile.
- Each building is a Model with a PrimaryPart and a descriptive name. Reuse templates with variations.

## Movement rules (everyone follows these)
- Every roof is solid and walkable.
- Rooftops are 10–25 studs apart at varied heights so players can jump between them.
- Doorways at least 10 wide × 12 tall. Main street 60–80 studs wide, side streets 30–40.
- Stairs get a smooth hidden ramp Part.
- No gaps where players get stuck, no invisible walls, and every interior is reachable on foot (no teleports).

## Full village layout
**North (administrative area, base of the cliff):** Monument cliff just outside the north wall (Z ≈ -1050) with 4 original carved faces, visible from everywhere. LeaderOffice at (0, -750): a round, tiered red/orange building with an entrance hall, stairs to an upper floor, desks, and the leader's desk with a wide-brimmed leader's hat. LeaderResidence at (150, -780). Academy at (-200, -700): a classroom with desks, a chalkboard and a practice yard. Library at (250, -650).

**Center:** Central plaza at (0, 0), radius about 120. Main gate on the east wall at (1000, 0): two tall open wooden doors, an archway and a guard booth. The main street runs from the gate to the plaza.

**Commercial strip (main street, X 150–800):** RamenShop (counter, stools, cloth curtain at the entrance, kitchen, two tables), 6–10 shops and eateries, and a Hospital at about (500, -150) with reception and a ward with beds.

**Northeast:** ExamArena at (500, -500): an oval with a walk-in entrance, tiered seating, a flat fighting floor and a high wall. Cemetery at (800, -850): fenced, with stone markers and trees.

**Clan districts and training grounds (Claude 2's zones).** Exact rectangles and entrance points:

| Zone | X range | Z range | Entrance point (road meets here) |
|---|---|---|---|
| Ember Clan District (walled, homes, training yard, plaza with a large original flame emblem) | -250 to 250 | 450 to 850 | (0, 450), north side |
| Moonlit Clan Compound (walled estate, main hall, courtyards, private training yard) | -900 to -500 | -200 to 200 | (-500, 0), east side |
| Shadow Clan Quarter (homes beside a small grove) | -950 to -550 | -850 to -450 | (-550, -650), east side |
| Blossom Clan Quarter (homes plus a flower shop) | -550 to -350 | -600 to -300 | (-450, -300), south side |
| Hound Clan Kennels (homes, kennels, dog runs, training field) | 450 to 850 | 400 to 800 | (650, 400), north side |
| Deep Forest Training Ground (dense tall trees, high fence, side gate, central tower) | -950 to -500 | 475 to 925 | (-725, 475), north side |
| Training Ground 1 (posts, targets, logs) | -425 to -275 | 175 to 325 | (-350, 175), north side |
| Training Ground 2 | 275 to 425 | 225 to 375 | (350, 225), north side |
| Training Ground 3 | -325 to -175 | -325 to -175 | (-250, -175), south side |

Each clan district has its own entrance arch or gate and its own original emblem on banners. Ordinary residential houses fill all remaining gaps outside these zones.

## How the two Claudes work at the same time
1. **Separate top-level folders, so nobody creates the same folder:**
   - Claude 1 → `Workspace/NLO_Core`
   - Claude 2 → `Workspace/NLO_Districts`
   - Never create, edit, move or delete anything inside the other Claude's folder.
2. **Separate space.** Claude 2 builds only inside its rectangles above. Claude 1 builds only outside them, with two exceptions: the ground Part under everything, and road ends that stop exactly at each entrance point.
3. **The fixed numbers in this plan are the contract:** ground at Y = 0, the rectangles, and the entrance points. Neither Claude waits for the other.
4. **No play mode while both are building.** Starting a playtest changes Studio for both sessions and can wreck the other Claude's work. Check your work in Edit mode with raycasts and overlap checks: doorway clearance, roof walkability, gaps and stairs.
5. **No global changes.** Don't change Lighting, workspace settings, StarterPlayer, Camera, or anything outside your folder. Don't run "select all" or clear-type commands.
6. When you finish a stage, report back to the user with what you built and its folder.
7. **Final check:** when both are done, the user tells Claude 1 (the lead) to run the full playtest and walkthrough. Claude 1 reports any problems inside Claude 2's zones to the user instead of fixing them, unless the user says otherwise.
