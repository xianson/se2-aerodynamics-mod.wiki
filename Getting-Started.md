# Getting Started

Three steps: add the launch option, install the mod, and add it to your world. Then go and fly.

## 1. Add -loadScripts to the launch options

**This step is required.** Space Engineers 2 only runs mod scripts when the game starts with `-loadScripts`. Without it
the game still loads the mod's blocks and effects, but none of its code runs. Ships then fly exactly as in the unmodded
game, the new blocks do nothing, and there is no **Aerodynamics** section in the settings.

How to add it:

1. In Steam, open **Library**.
2. Right-click **Space Engineers 2** and choose **Properties**.
3. On the **General** page, find **Launch Options**.
4. Type `-loadScripts`. If something is already there, add a space and then `-loadScripts`.
5. Close the window and start the game.

> **Good to know:** `-loadScripts` turns scripts on for **every** mod you load, not just this one. Only play with mods
> you trust.

## 2. Install the mod

**From the Steam Workshop (recommended):** [subscribe here](https://steamcommunity.com/sharedfiles/filedetails/?id=3822388536), then add it to the world (step 3).

**As a local mod:**

1. Download the release package from _[GitHub Releases](https://github.com/xianson/se2-aerodynamics-mod/releases)_.
   <!-- TODO: confirm a release zip will exist. The repo source alone is NOT a playable mod: the compiled blocks
        (Content/Aero) and the block models are not in git. -->
2. Unzip it so you have a folder called `Aerodynamics Mod` inside `Documents\SpaceEngineers2\Mods\`.
3. Start the game. The mod now shows up in the world's mod list.

The mod needs no other mod. It works with the **Orbital Mod** if you have it (see [Home](Home#requirements)).

## 3. Add it to a world

- **New world:** when you create it, open its **Mods** list and add **Aerodynamics Mod**.
- **Existing world:** **Load**, select the world, open **Mods**, add **Aerodynamics Mod**, then load it.

The first time a world loads, every ship builds its drag table once. Small and medium ships take a few milliseconds.
Very large ships (thousands of blocks) can take up to about a minute and fly a bit roughly until it's done. After that
the table is cached on disk, so the next load is instant.

**Check it's working:** in the world, open the pause menu > **Settings** > **Mods**. You should see an **Aerodynamics**
section. If it isn't there, `-loadScripts` is missing ([Troubleshooting](Troubleshooting-and-FAQ#scripts-not-running)).

## Where the blocks are

Open the build menu (**G**), then the **Aerodynamics** category and the **Aircraft Parts** subcategory. Each family
has its own group:

| Group | Blocks | Page |
|---|---|---|
| Control Surface | Hinged flap, small and large | [Control Surfaces](Control-Surfaces) |
| Wheeled Landing Gear | Retractable gear, 0.5 / 1 / 1.5 / 2.5 m wheels | [Landing Gear](Landing-Gear) |
| Airbrake | 3x3x3 clamshell airbrake, small and large | [Airbrakes](Airbrakes) |
| Turboprops | 0.5 / 1.5 / 2.5 m | [Turboprops](Turboprops) |
| Helicopter Rotors | Main rotors 0.5 / 1.5 / 2.5 m, Reversible Rotor | [Helicopter Rotors](Helicopter-Rotors), [Reversible Rotor](Reversible-Rotor) |
| Ramjets | 4 sizes | [Ramjets](Ramjets) |
| Solid Rockets | Nozzles and segments, 4 sizes | [Solid Rocket Motors](Solid-Rocket-Motors) |

## Your first flight

You don't need any of the new blocks to start. Any ship you already have now flies by its shape.

1. **Build or pick a plane-like ship:** a long body, a pair of flat wings (a few blocks thick is fine), a tail, and
   some atmospheric thrusters pointing backwards. Keep the centre of mass a little ahead of the wings.
2. **Add control surfaces** (optional but nice): put them on the back edges of the wings and the tail. They work out
   by themselves whether they are an aileron, elevator or rudder from how you place them.
3. **Take off:** throttle up and fly forward. As your speed builds, the wings take the weight and you can climb.
   The game's red "not enough thrust" warning stays quiet while the wings hold you up.
4. **Feel the air:**
   - Pull up hard at low speed and the wings stall. Push the nose down to recover.
   - Pull very hard at high speed and you will hear the airframe creak and feel the cockpit shake. Keep going and
     parts start to bend and break.
   - Fly fast enough and you will meet the sound barrier at Mach 1. See [Speed and Engines](Speed-and-Engines).
5. **Land:** slow down with the [airbrakes](Airbrakes) (parking brake, **P**), lower the [gear](Landing-Gear), and
   touch down gently.

Next: [How Flight Works](How-Flight-Works).
