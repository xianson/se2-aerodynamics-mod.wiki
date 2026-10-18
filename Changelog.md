# Changelog

The full, detailed changelog is
[`CHANGELOG.md`](https://github.com/xianson/se2-aerodynamics-mod/blob/master/CHANGELOG.md) in the repo.

## 1.0.0 - first public release

The first Workshop release. What you get:

- **Ships fly by their shape.** Drag, lift, stall, the sound barrier and supersonic flight come from the hull you
  built, and wings are found from your blocks. Wind and ground effect count, and damage changes how a ship flies at once.
- **Aircraft parts** in the G menu (Aerodynamics > Aircraft Parts): hinged control surfaces, retractable landing gear
  in four wheel sizes, clamshell airbrakes (open with the parking brake), turboprops, helicopter main rotors with cyclic
  steering, the Reversible Rotor, ramjets in four sizes, and solid rocket motors you stack from segments.
- **Engines by speed.** Atmospheric thrusters lose thrust through Mach 1 and gain from ram air above it. Jets lose
  thrust with the air from the side or behind. Ramjets only work at high speed.
- **A structure that can break.** Air, thrust and impact loads run through the ship you fly. Overloaded parts wear,
  fatigue, bend, crack across and tear off, with sound, shake and smoke.
- **Rotor strikes.** Rotor and prop blades break on what they hit. Weld the block to repair them.
- **Re-entry.** Plasma, vapour and wingtip trails, hull heating with heat damage, and scorch marks.
- **Warnings** for stall and coming loss of control (on the Orbital Mod's HUD), and an optional Mach readout.
- **A settings menu** under pause menu > Settings > Mods, plus text files for hosts.

Good to know:

- Add **`-loadScripts`** to the game's Steam launch options, or the mod's scripts never run.
- The first time a world loads, every ship builds its drag table once. Very large ships take up to about a minute and
  fly roughly until it's done. After that the table is cached on disk.
- Single player and hosting only for now. English only.
- The companion mod "Aerodynamics Mod Blocks" is now part of this mod. Remove it from old worlds' mod lists; ships keep
  their blocks.
