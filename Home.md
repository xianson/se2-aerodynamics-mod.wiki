# Aerodynamics Mod for Space Engineers 2

**Real aerodynamics for Space Engineers 2.** Every ship flies by its own shape: a sleek hull slips through the air, a
brick fights it, wings give lift and stall, the sound barrier pushes back, and re-entry heats the hull until it glows.
The air also loads the ship's structure, so if you pull too hard the ship can bend, crack and tear apart.

You don't set anything up on your blocks. The whole ship's shape counts, wings or no wings.

> **Version 1.0.0** - first public release. Made and tested on Space Engineers 2 **2.4.0.95**.
>
> **You must add `-loadScripts` to the game's Steam launch options**, or the mod's scripts never run and ships fly
> exactly as in the unmodded game. See [Getting Started](Getting-Started).

## Features

| | |
|---|---|
| **Drag and lift from the shape** | Every exposed face meets the air. Wings are found from your blocks and give lift, with stall and Mach effects. Wind and ground effect count too, and damage changes the forces at once. [How Flight Works](How-Flight-Works) |
| **Offset thrust (core)** | Every thruster pushes **where it sits**, not at the centre of mass. Thrust off the centre of mass turns the ship, and losing an engine on one side yaws you. Gyros and control surfaces hold it only within what they can really give. This is central to how the mod flies: balance your thrust. [Designing Aircraft](Designing-Aircraft#offset-thrust-balance-your-engines) |
| **Flight controls through real parts** | Control surfaces move with your steering. Gyros, thrusters and surfaces fly the ship together, aware of the air. Thrust pushes where each thruster sits, so an unbalanced ship turns. [Control Surfaces](Control-Surfaces) |
| **Engines that care about speed** | Atmospheric thrusters lose thrust through the sound barrier and gain from ram air above it. Jets stall with the air coming from the side or from behind. [Vanilla Thrusters in Atmosphere](Vanilla-Thrusters-in-Atmosphere), [Speed and Engines](Speed-and-Engines) |
| **New aircraft parts** | [Control Surfaces](Control-Surfaces), [Airbrakes](Airbrakes), [Landing Gear](Landing-Gear), [Turboprops](Turboprops), [Helicopter Rotors](Helicopter-Rotors), [Reversible Rotor](Reversible-Rotor), [Ramjets](Ramjets), [Solid Rocket Motors](Solid-Rocket-Motors) |
| **A structure that can break** | Air, thrust, gyro and impact loads run through the ship you fly. Overloaded parts wear, fatigue, bend, crack and tear off, with creaks, shake and smoke. [How Flight Works](How-Flight-Works#the-structure) |
| **Rotor strikes** | Spinning rotors and props are damaged by what they hit, and they damage it back. [Rotor Strikes](Rotor-Strikes) |
| **Re-entry** | Plasma, vapour cones and wingtip trails, hull heating with heat damage, and scorch marks. |
| **Warnings** | A stall warning and a predicted loss-of-control warning (shown on the Orbital Mod's flight HUD), plus an optional Mach readout. |
| **Settings** | Pause menu > Settings > **Mods** > Aerodynamics. Everything can be tuned or switched off. [Settings](Settings) |

## Requirements

- **Space Engineers 2, version 2.4.x.**
- **`-loadScripts` in the launch options.** [How to add it](Getting-Started#1-add--loadscripts-to-the-launch-options)
- No other mod is needed.
- **Optional: the Orbital Mod.** Its flight HUD shows this mod's stall and loss-of-control warnings, and its railed
  re-entries heat the hull like a real one.
- **Single player or hosting only.** A remote multiplayer client sees the game's normal flight. See
  [Troubleshooting and FAQ](Troubleshooting-and-FAQ#known-issues).

## Links

- **Steam Workshop:** [Aerodynamics Mod](https://steamcommunity.com/sharedfiles/filedetails/?id=3822388536)
- **Report a bug or ask a question:** [GitHub Issues](https://github.com/xianson/se2-aerodynamics-mod/issues)
  (how to attach your log: [Troubleshooting and FAQ](Troubleshooting-and-FAQ#reporting-a-bug))
- **Source code:** [github.com/xianson/se2-aerodynamics-mod](https://github.com/xianson/se2-aerodynamics-mod)
- **What changed:** [Changelog](Changelog)
- **For other mod authors:** [For Modders](For-Modders)
