---
name: nlo-music
description: Plan, generate and wire NLO's original soundtrack with ACE-Step 1.5 (run by the user in ComfyUI Desktop on their AMD laptop), then upload and loop it in Roblox. Use for any music, theme, loop, stinger or zone soundtrack; when the user says music, soundtrack, ACE-Step or ComfyUI; and before uploading audio. Short sound effects stay with roblox-sfx.
---

# NLO music with ACE-Step

Load `nlo-style` first. Setup: `docs/NLO-ai-toolchain.md` §5.

## 1. Rules

- **Original only.** Prompts describe style, instruments, mood and tempo. Never name an artist, a game, an anime,
  a soundtrack or a song. No lyrics that quote anything existing.
- Instrumental by default. Vocals only if the user asks.
- Uploads are permanent and capped (about 100 a month ID-verified, 10 if not). Generate several takes, pick the best
  with the user, upload only finals.
- The user uploads through Creator Hub unless the Studio MCP upload permission is granted.

## 2. NLO sound palette

Japanese folk instruments over a modern anime-score bed: shakuhachi, shinobue flute, koto, shamisen, taiko,
kotsuzumi, plus strings, light synth pads and a warm low end for action. Keep it bright in the day, sparse and
airy at night, driving taiko for training and the arena.

## 3. Track list template

Write `assets/music/TRACKS.md` with one row per track:

| id | Where it plays | Mood | BPM | Length | Loop | Prompt |
|---|---|---|---|---|---|---|

Starting set:
- `village_day`: gate, plaza, streets. Warm, hopeful, walking pace (90–100 BPM). 90 s loop.
- `village_night`: same areas after dusk. Sparse koto and flute, soft pads (70–80 BPM).
- `training`: training grounds. Taiko, shamisen riffs, energetic (120–130 BPM).
- `arena`: Exam Arena. Big drums, strings, tension (130–140 BPM).
- `forest`: Deep Forest. Airy flute, wind, mystery (70 BPM).
- `tutorial`: calm, encouraging, simple (95 BPM).
- stingers (3–6 s): rank up, unlock, quest complete.

## 4. Prompt recipe (for ComfyUI's ACE Step 1.5 template)

`<genre words>, <lead instruments>, <rhythm>, <mood>, <BPM> bpm, instrumental, loopable, clean mix, no vocals`

Example: `japanese folk orchestral, shinobue flute lead, koto arpeggios, light taiko, warm strings, hopeful village
morning, 96 bpm, instrumental, loopable, clean mix, no vocals`.

Generate 3–4 takes per track. Save WAVs to `assets/music/<id>/take_N.wav`.

## 5. Choosing a take

- Listen for: a clear melody in the first 8 s, no muddy low end, no sudden ending, no artifacts or warbles.
- Loop: trim to whole bars at the BPM; check the seam has no click or volume jump. A short fade on both ends of
  the loop helps.
- Loudness: keep tracks close to each other. In Studio, measure with an `AudioAnalyzer` (as the move sounds were)
  and even out the `Volume` values. Music sits under sound effects (start around Volume 0.3–0.4).

## 6. Wiring in Roblox

- Ids live in one config module (for example `ReplicatedStorage.NLO_AmbienceConfig.Music` or a new
  `NLO_MusicConfig`), never inline in scripts.
- One client music player: crossfade over 2–3 s between zones (use the zone checks the motes already use),
  day/night swap with the clock, never restart a track on respawn.
- Respect a settings toggle for music volume if the UI has one.
- Verify in Play: the track loads, loops cleanly, crossfades at zone edges.

## 7. Report

Tracks made, takes kept, ids uploaded (or waiting on the user), where they're wired, what's unverified.
