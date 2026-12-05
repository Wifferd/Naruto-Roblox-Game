# NLO movement kit (2026-12-04)

This is an original battlegrounds-style ninja movement kit. It was built in Studio through the MCP and playtested in Edit and Play mode.

## Where it lives

| Piece | Path | Role |
|---|---|---|
| Config | `ReplicatedStorage.NLO_Movement.Config` | Every feel number: speeds, times, FX amounts, the sound list (`Sfx`) |
| FX | `ReplicatedStorage.NLO_Movement.FX` | The look and sound of every move, for any character, including the anime animation runtime |
| Poses | `ReplicatedStorage.NLO_Movement.Poses` | The hand-keyed anime animation clips (dashes, air jumps, wall moves, landings, sprint) |
| MoveFX | `ReplicatedStorage.NLO_Movement.MoveFX` (RemoteEvent) | Sends FX messages from client to server to the other players |
| Relay | `ServerScriptService.NLO_MovementRelay` | Validates FX messages, rate-limits each kind on its own budget (`Config.RemoteBudget`) and forwards them to everyone else |
| Progress | `ServerScriptService.NLO_MovementProgress` | Movement Rank, XP and saving; the rank cap; the Studio test level |
| StudioTestLevel | `ReplicatedStorage.NLO_Movement.StudioTestLevel` (RemoteEvent) | Made at run time **only in Studio** by Progress, for the test level bar. It never exists in a live server |
| Controller | `StarterPlayer.StarterPlayerScripts.NLO_Movement` | The moves, input, HUD, dash cloud, test level bar and touch buttons |

The previous FX module is archived at `ServerStorage.NLO_Archive.Movement_FX.FX_v1_2026-12-04`.

- The client owns its character's physics, so moves run locally. Only cosmetic FX messages go through the server.
- The character carries a `MoveMode` attribute (`None`, `Dash`, `WallRun`, `Climb` or `Kick`). Combat code can read it later.
- No global settings were changed. FOV and camera shake apply only to the local camera, and shake goes through `Humanoid.CameraOffset`.

## Moves and controls

| Move | Keyboard | Gamepad | Touch |
|---|---|---|---|
| Sprint (16 → 30, FOV 70 → 80) | Ctrl toggles; double-tap W | L3 | 走 button |
| Directional dash (12–40 studs and 1–3 charges, by Movement Rank) | Q, with WASD for direction | B | 迅 button |
| Air jumps (1–3 per airtime by rank, front flip) | Space in the air | A in the air | Jump again in the air |
| Wall-run (1.15 s, rises then sinks) | Automatic: jump beside a head-high wall while moving | same | same |
| Wall jump (about 14 out and 7.5 up; refills the air jump and dash) | Space during a wall-run or climb | A | Jump |
| Climb (about 22 studs, once per airtime) then a ledge vault | Jump into a wall you face | same | same |

How each move behaves:
- **Front dash:** turns into the move and flows straight into a sprint.
- **Side and back dashes:** keep facing the camera, so they read as a sidestep rather than a turn.
- **Wall jump:** holds its outward push for 0.22 s (the `Kick` mode) so Humanoid air control can't swallow it.
- **Dash into a wall, a crate, stairs or a ramp:** see [Dash obstacle handling](#dash-obstacle-handling-v144).
- **Climb:** keeps pulling up until the hips clear the ledge as well as the chest, then vaults.

The rules from the roblox-input skill are followed:
- One input gate covers typed text, the Roblox menu and gamepad UI focus.
- A press refused during a cooldown is dropped, never queued.
- Touch buttons show only when `PreferredInput` is Touch.
- Key badges come from `GetStringForKeyCode` and `GetImageForKeyCode`.
- Reserved keys are avoided, so Shift stays mouse lock.

## Dash obstacle handling (v144)

Before this pass, a rank-10 dash into a wall tripped the Humanoid and could fling it up the wall. Now every dash frame checks what the body will reach by the next frame:

| The dash meets | What happens |
|---|---|
| A wall at a shallow angle (how far the dash points into it: 0.05–0.42) | The dash keeps its burst and turns to run along the wall. A front dash turns the body with it |
| A wall head-on (0.42 and up) | It slows so it reaches the wall on the next frame, never passing through, and the lean straightens up. At the wall it stops with a dust puff, a thud and a small shake, and keeps whatever slide along the wall a slanted hit gives |
| A wall too close to start from | If the leaning pose alone would reach the wall, the press is refused and the charge is kept |
| A crate or a step | Up to 2.2 studs (`MAX_STEP`) is a step the dash rides over. Anything taller is a wall |
| Stairs or a ramp going up | The dash rides the floor (see below) |
| Stairs going down | It arcs off the top step and lands with a soft thud |
| Something the checks can't see (a post's foot, an odd edge) | If the body moves at under 35% of the dash speed after 0.05 s, the dash lets go where it stands, with a small puff and thud, and keeps none of the rebound |

How it works:
- **The lean counts.** The dash poses carry the body well ahead of the root, so braking for the root alone let the head hit the wall.
  - Measured reach of the collidable parts along the dash, standing → full pose: front 0.68 → 1.88 studs (2.30 on the mirrored chained pose), air 0.67 → 2.09–2.74 (by jump phase), side 1.00 → 1.57, back about 0.75.
  - The pose comes in over about 3 frames. For the first 0.1 s the brake allows for the whole lean the pose will reach. That is the current reach plus `LEAN_GAIN` times half the root's height: front 1.7, back 0.1, sides 0.9, air front 2.15.
  - After that, it allows for the lean growing twice as much again as it did last frame.
- **Riding the floor.** On the ground, when the floor ahead rises more than 0.15 studs in a frame, the dash mover lifts the body itself (it drives Y as well).
  - At dash speed the Humanoid's hip spring lags and soaks up a one-off push. A step edge used to catch and tip the body, and it then overshot off the top.
  - The lift aims for standing height over the floor at the end of each frame, and no more than 1 stud under it half way.
  - The body never rises faster than the floor does, so it doesn't launch off a crest.
- **Pushing through the centre of mass.** The mover's attachment moves to the body's centre of mass every frame. That sits about 0.5 studs below the root's centre, and pushing above it pitched the body forward on the first frame.
- **No tripping.** FallingDown is switched off during a dash, so an edge the body clips can't knock it over. It comes back on when the dash ends.
- **A soft end.** The burst eases off over its length and hands over 26 studs/s (`DashEndSpeed`). On the ground the end keeps at most 12 studs/s of upward speed, so finishing on a slope or a stair doesn't throw the body up.

### Climb and vault (v144)

- When the chest reaches open air at the top of a wall, the climb keeps pulling up until the hips clear the ledge too, and only then vaults.
- Vaulting as soon as the chest cleared pitched the vault pose 37° into the ledge corner.
- Holding back the vault's forward push instead made it worse: the body was dragged down and missed the vault.

### Other fixes in the same pass (v144)

- **Sprint:** a sprint turned on while standing still waits 1.5 s for you to move. Standing still for 0.3 s (`SprintStopDelay`) ends it. Speed eases between walk and sprint (`SprintAccel`) instead of snapping.
- **Landings:**
  - For 0.3 s after an air jump, wall jump or vault, a floor reading under the rising feet is not a landing. It used to cut the flip short and refill the jumps.
  - An ordinary jump lands at about 53 studs/s and stays quiet. The soft-landing stomp needs a fall faster than 60.
  - Landing in water makes no thud, shake or flash.
- **Blocked states:** while seated, on `PlatformStand`, in scripted physics, ragdolled, fallen down, getting up or dead, new moves are refused and a running one ends (`movesBlocked`).
- **Relay budgets:** each FX kind has its own token bucket per player (`Config.RemoteBudget`, `{ per second, burst }`). Dash spam can't starve the message that ends a wall-run or climb loop on other screens. A kind missing from the list is never relayed.
- **Sounds:** see [Sounds](#sounds-2026-12-04).

## Look (art-direction palette)

| Move | Animation (anime clip) | Effects and sound |
|---|---|---|
| Front dash | A low lunge: arms swept straight back, lead leg reaching. The lead leg alternates dash to dash | Wind-white afterimages, body dust, a pale smear, ground dust and debris, speed lines, FOV kick, small shake. Whoosh that rises in pitch for the 2nd and 3rd dash in a row |
| Side dash | A low skating push, leaning into the move (mirrored for left and right) | as above |
| Back dash | A crouched backstep with a guard up | as above |
| Air dash | The body tips nearly flat and glides, arms trailing, toes pointed | as above, without ground dust |
| Air jump 1 / 2 / 3 | 1st a tucked front flip, 2nd a corkscrew spin, 3rd a laid-out flip that opens into a split | A burst of white lines and a ring under the feet, bigger each jump; from the 2nd jump a second, jade ring. A punchy whoosh that rises in pitch each jump |
| Sprint | Arms-back ninja run layered over the normal run (above 23 studs/s), plus a knee-up leap when you jump out of a sprint | FOV widens (70 to 80) |
| Wall-run | Body tips away so the feet run on the wall, arms back, fast run cycle (mirrored by wall side) | Wall dust, footstep stomps on the wall, a swoosh as it starts |
| Wall jump | Turns away from the wall, kicks off with the rear leg, dives out arms first, tucks into a front flip and opens with arms spread | A burst of lines on the wall and a puff, a heavy whoosh |
| Climb | Running straight up the wall, high knees, looking up | Hand scuffs and a grab thud |
| Vault | Both hands plant on the ledge, then a tucked front flip over it | A small burst and a swish |
| Soft landing | A quick crouch that soaks up the drop (ends early if you keep running) | A light stomp |
| Hard landing | Over 90 studs/s: one knee and one hand down, head bowed, then it rises | Debris, a large burst and ring, a shake and an impact. Over 125: a short white flash |

Other players see the clips, afterimages, bursts and dust through the relay, and their sprint and leap clips are worked out on each client from their speed, so nothing extra is sent for them.

### How the animation works

- The clips are hand-keyed poses in `Poses`, not uploaded animation assets, so nothing needs publishing or permission.
- `FX` writes each R15 joint's `Transform` on `RunService.Stepped`, after the Animator, so the clips sit on top of the normal walk, run and fall animations. It works with Motor6D and AnimationConstraint rigs.
- Three layers: 1 the sprint overlay (added on top of the run), 2 the wall-run and climb loops, 3 the one-shots (dashes, jumps, landings, vault). A new clip on a layer crossfades from the old one, and when nothing drives a joint it goes back to the Animator's pose.
- Clips only run for characters within 300 studs of the camera.

### Screen speed lines

- 26 white, round-ended lines at the screen edges that slide inward and fade toward the centre. **No outline.**
- About a third are crisp solid white; the rest are softer and see-through.
- Shown on dashes (strongest), air jumps, wall jumps and, lightly, through a wall-run. `Config.SpeedLines = false` turns them off.

### HUD

- A slanted obsidian dash meter with a crimson hairline and a key badge.
  - It is **one continuous bar** for all charges, never split into pieces.
  - The solid part is what you can spend now. It slides shorter when you dash, and a see-through edge shows the next charge filling in.
  - The bone-to-chakra colour stays painted on the bar as it shortens.
  - It pulses when the dash is ready.
- A controls card shows for 14 s after joining.
- **Dash cloud:** a small white cloud floating on the meter's top-right corner shows how many dashes you have, `1x` to `3x`. It bobs and sways, pops bigger with a soft pop sound when a charge comes back, squashes when you spend one and dims at `0x`.
- The movement level itself is not shown anywhere.

## Movement Rank (progression, v71)

Movement starts weak and grows with play. Rank runs from 1 to 10, and the curves live in `Config.Progression`.

| Rank | Dash distance | Recharge per charge | Dash charges | Air jumps |
|---|---|---|---|---|
| 1 | 12 studs | 2.5 s | 1 | 1 (double jump) |
| 4 | 21 | 2.0 s | 2 | 1 |
| 5 | 24 | 1.8 s | 2 | 2 (triple jump) |
| 8 | 34 | 1.3 s | 3 | 2 |
| 9 | 37 | 1.2 s | 3 | 3 (quadruple jump) |
| 10 | 40 | 1.0 s | 3 | 3 |

- **How XP is earned** (`ServerScriptService.NLO_MovementProgress`, all server-side):
  - 1 XP for each active minute, meaning the character moved more than 40 studs that minute.
  - Small amounts for each move: dash, air jump, wall-run, wall jump, climb and vault. Move XP is capped at 5 a minute, so spamming doesn't level you.
  - XP thresholds are in `Config.Progression.RankXP`. Rank 10 needs 720 XP, roughly 8–12 hours of play.
  - Later, campaign rewards can call `Progress.AddXP(player, amount)`.
- **Saving:** XP is saved per player in the DataStore `NLO_Movement_v1`, with key `player_<UserId>`. It saves on leave, autosaves every 150 s and saves on shutdown. In Studio, a separate store `..._Studio` is used.
  - Studio is currently refused DataStore access (`StudioAccessToApisNotAllowed`), so Studio sessions neither load nor save rank.
  - A failed load is tried 3 times, then the session starts from 0 XP and still sets `MoveLoaded`, so play carries on normally.
  - Saves use `UpdateAsync` and keep the larger XP, so a failed or stale load can never roll anyone back.
- **Charges:** each charge refills on its own timer, one at a time. Charges also work in the air; there is no separate air-dash limit.
- **HUD:**
  - The dash meter is one continuous bar that drains as you dash and refills as charges come back.
  - The dash cloud counts down and back up (`3x`, `2x`, `1x`, `0x`).
  - The rank is not shown.
  - When a rank change unlocks something, a toast names it (for example "DASH CHARGE UNLOCKED · Dash up to 2x in a row"), with a pop sound and a burst of lines at your feet.
  - Joining never shows a toast. The rank that loads on join, and the charges it adds, arrive with no toast and no chime.

### Rank cap: everyone is low for now (2026-12-04)

- `Config.Progression.RankCap = 1`, so every player plays at rank 1: a 12-stud dash, one charge (`1x`) and one air jump (a double jump).
- XP still builds up and saves in the background.
- To let players use the ranks they have earned, raise `RankCap` (up to 10). Nothing else needs changing.

### Testing a higher level in Studio

- In a Studio playtest, a **Studio test level** bar sits on the right edge of the screen. Drag its handle from 1 to 10. Under it you can read what that level gives (for example `2x DASH · 1 AIR JUMP`), and it ticks at each notch.
- Let go and the server switches you to that level for the session; the cloud, the meter and the toast follow, exactly as a real rank-up would.
- If the server doesn't answer within 1.5 s (for example while the save is still loading), the bar goes back to the level you really have.
- It ignores the rank cap and only changes that one playtest. It is never saved.
- It exists only in Studio. In a live server the bar is never built and its remote is never created.
- The older way still works: the `StudioRank` attribute on `ServerScriptService.NLO_MovementProgress` (1–10, 0 = off). The bar wins when both are set.

Verified (v71 playtest):
- Rank 1: a 13-stud dash, and a second press during the recharge was refused.
- Rank 10: four dashes of 35–40 studs in 1.5 s (three charges plus one refill).
- Rank 10: 5 jump presses gave 4 jumps, about 26 studs of height.
- No script errors.

## Sounds (2026-12-04)

All sounds are free Creator Store audio from Roblox's own licensed library, used by id; nothing was uploaded. Each was loaded in Studio and its loudness and timing were measured before it was picked. The ids, volumes and pitches live in `Config.Sfx`, and `FX.Sound(name)` plays them.

- Your own moves and the HUD play in 2D, so they are always crisp and never panned.
- Other players' moves play in 3D at their character, so you hear them by distance.
- Each sound is built once as a template in `SoundService.NLO_MoveSounds` (client side) and preloaded, so a clone starts at once. Before this, the first play of each sound came about a second late.

| Name | Plays on | Sound (Roblox library) |
|---|---|---|
| Dash | every dash; the 2nd and 3rd in a row pitch up | Whooshes Fast Wipes Quick Airy Slices 3 |
| AirJump | each air jump, pitched up per jump | Whoosh Heavy Punches 3 |
| WallRun | the start of a wall-run | Web Whoosh Fast Heavy Swooshes 1 |
| WallStep | each step on the wall | Foot Stomp 1 |
| WallJump | the kick off a wall | Whoosh By Fast Airy Swooshing Whipping Thuds |
| Climb | grabbing the wall to climb | Wood Grab Muted Thuds 20 |
| Vault | the vault over a ledge | Wood Swish Ruler Whoosh Fast Movement In Air |
| LandSoft | an ordinary landing | Foot Stomp 4 |
| LandHard | a hard landing | Debris Impact 2 |
| UiCharge | a dash charge coming back (pitched up with the count) | Roblox_UI_Cute_Pop |
| UiPop | an unlock toast | Roblox_UI_Tonal_Stinger |
| UiTick | each notch on the Studio test level bar | Roblox_UI_Bright_Click |

To swap a sound, change its id in `Config.Sfx`; no code changes. An entry with no id stays silent.

## Reference video

`20261204_171428000_iOS.MP4` is a screen recording of a YouTube Short, a cut cinematic called "Roblox anime characters fight". It shows the effects language, but not real gameplay timing.

What the kit takes from it:
- radial speed lines
- coloured energy smears
- flying debris
- flash and shake

What it does not take: the video's characters, crests and eye designs, which come from existing anime. A raw gameplay recording would let us tune distances and timing against a real match.

## Verified (2026-12-04 playtest)

- Ground dash: about 15 studs, then a sprint at 30. Side dash about 13 studs.
  - Later tuned (v69): 23 studs, with a 1.5 s recharge. A press during the recharge is refused.
- Double jump: about 7 + 7 studs. A third press is refused.
- Wall-run catches the wall at walk or sprint speed.
- Wall jump: about 14 studs out and 7.5 up.
- Climb then vault lands you on an 18-stud block.
- On the iPhone 17 Pro in the Device Simulator:
  - The touch buttons sit beside the jump button, fully on screen.
  - A tap on 迅 dashes.
- Gamepad B dashes and L3 sprints.
- No script errors in the console. The only output is the known Glitchless DataStore note in Studio.

Not verified:
- Multi-client FX: this needs Test → Server & Clients.
- Real phone thumb reach.
- Console hardware.

## Verified (2026-12-04 QA pass, v144)

Played at rank 10 on a test course built during Play (it was gone once Play stopped). The body stayed upright in every run:
- Stairs up (10 steps of 1 stud): over the top with 0.2 studs of overshoot.
- Stairs down: arcs off the top and lands with a soft thud.
- 25° ramp: over the crest with 0.2 studs of lift.
- 3.5-stud crate: stops 0.43 studs clear.
- Head-on after a long run-up: stops 0.31 studs clear.
- A 20° glancing hit turns and runs along the wall. At 45° it stops and slides.
- Short dashes from 3–4.5 studs: a small move and a clean stop. From 2 studs: refused, charge kept.
- Side dash into a wall: stops 0.66 studs short. Back dash: 0.52 short.
- Air dash into a wall, from close and from far: a clean stop.
- Climb then vault: clean. Wall-run along the whole wall, and the wall jump.
- Console: no NLO script errors. The only output is the Studio DataStore refusals and the known Glitchless note.

Not verified:
- Hearing the sounds in this pass: Roblox asset fetches timed out during the playtest.
- Multi-client FX: this needs Test → Server & Clients.
- Saving and loading rank on a live server (Studio has no DataStore access right now).

## Tuning notes

- The feel numbers are in `Config`. The dash's obstacle constants (`MAX_STEP`, `LEAN_GAIN`, `LEAN_GAIN_AIR`, `RIDE_SLOPE`, `RIDE_CLEAR`) sit at the top of the controller, because they are measured from the avatar and its poses rather than tuned by feel. Re-measure them if the avatar or the dash poses change.
- If dashes feel short, raise `Config.Progression.DashDistance` (studs at rank 1 and at max rank). The dash speed is worked out from it and `DashTime`.
- If wall-runs catch too easily in narrow streets, raise `WallRunMinSpeed` back to 18 so only sprints catch walls.
- `SpeedLines = false` turns the screen lines off.
