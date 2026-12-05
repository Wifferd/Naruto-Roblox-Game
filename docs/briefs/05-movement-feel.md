# Brief 05: Movement and effects feel

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** Studio connected. The user's playtest notes (ask for them in your first reply if the user didn't paste
them). Play mode is allowed when no other session is building.

**Load skills:** `nlo-style`, `roblox-physics`, `roblox-input`, `roblox-camera`, `roblox-animation-vfx`, `roblox-vfx`,
`roblox-sfx`.

**Read:** `docs/NLO-movement-kit.md` in full, especially "Dash obstacle handling" and both Verified lists.

## Goal

Movement that feels like a top anime battlegrounds game: snappy, readable, satisfying, never glitchy.

## Scope

1. Work through the user's playtest notes first, one by one, and confirm each fix in Play.
2. Check the sounds actually play (the last pass couldn't hear them because asset fetches timed out). Replace any
   that don't load, via `roblox-sfx`.
3. Effects polish: anticipation → action → follow-through on dash, air jump, wall jump, landing. Layered, palette
   colours, phone-safe particle counts.
4. Tree-jumping: once brief 03's canopy platforms exist, tune air jumps and dashes across them.
5. Server & Clients test (Test → Server & Clients) to check other players see the effects.

Don't touch: the dash obstacle constants without re-measuring (see the tuning notes), world builds, Lighting.
Keep `Config.Progression.RankCap = 1` unless the user says otherwise.

## Done when

Every playtest note is fixed or answered, sounds are confirmed, the multi-client check is done, no script errors,
and the place is saved. Update `docs/NLO-movement-kit.md` with a new Verified list.
