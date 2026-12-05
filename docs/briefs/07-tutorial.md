# Brief 07: Tutorial

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** the user's tutorial flow (paste it with this brief). Studio connected. Briefs 04 (tutorial prompt widget)
and 05 (movement fixes) done first. Play mode allowed when no other session is building.

**Load skills:** `nlo-style`, `roblox-code`, `roblox-architecture`, `roblox-networking`, `roblox-data`,
`roblox-ui`, `roblox-analytics`; `roblox-skills:roblox-cinematics` if the flow has camera moments.

## Goal

A first five minutes that teaches the movement kit by doing, in NLO's style, exactly in the order the user wrote.

## Phases

1. **Script:** give the user's flow to `nlo-narrative-designer` to turn into `docs/NLO-tutorial-script.md` (steps,
   locations, triggers, on-screen lines). Gaps it fills are marked; check them with the user in a few lines.
2. **Build:** server-owned tutorial state (saved, so it isn't repeated), client prompts with brief 04's widget,
   step triggers at the real map locations, a skip option.
3. **Measure:** a Glitchless or AnalyticsService funnel event per step.
4. **Test:** a fresh-player run on desktop and phone (Device Simulator), plus a skip run.

## Done when

A fresh player can finish it on every device, it never repeats once done, the funnel fires, and the place is saved.
Document it in `docs/NLO-tutorial.md`.
