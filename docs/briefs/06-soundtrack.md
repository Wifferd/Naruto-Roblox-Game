# Brief 06: Soundtrack

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** ComfyUI Desktop with the ACE Step 1.5 template (see `docs/NLO-ai-toolchain.md` §5). Studio connected for
the wiring phase.

**Load skills:** `nlo-style`, `nlo-music`, `roblox-audio`, `roblox-sfx`.

## Goal

An original NLO soundtrack: day and night village themes, training, arena, forest, tutorial and short stingers,
looping cleanly and crossfading by zone.

## Phases

1. **Plan:** ask `nlo-audio-director` for `assets/music/TRACKS.md` (track list, BPM, lengths, exact prompts).
   Show the user the list in a few lines.
2. **Generate (the user):** the user runs the prompts in ComfyUI and saves takes to `assets/music/<id>/`. If the
   ComfyUI API is reachable on this PC, you may queue the prompts yourself; ask the user first.
3. **Pick:** with the user's ear as the judge, pick one take per track, mark the loop range.
4. **Upload (the user):** finals only, because of the monthly audio cap. Collect the ids.
5. **Wire:** one music config module, one client player with zone crossfades and a day/night swap, a volume setting
   hook for brief 04's settings panel. Verify loops and crossfades in Play.

Don't touch: move sound effects (they're done), world builds, Lighting.

## Done when

Tracks are uploaded, wired, looping and crossfading, and the place is saved. Document it in `docs/NLO-audio.md`.
