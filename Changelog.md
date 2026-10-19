# Changelog

The full, detailed changelog is
[`CHANGELOG.md`](https://github.com/xianson/se2-aerodynamics-mod/blob/master/CHANGELOG.md) in the repo.

## 1.0.1

- **No transonic dip in the jets.** Atmospheric thrusters lapse to 85 % at Mach 0.85, then ram air lifts them: 108 % at
  Mach 1, **198 % at Mach 1.6** (was 76 % at Mach 1 and 180 % at Mach 1.7). Ramjets still take over at Mach 1.9-2.0.
- **Wings have their own wave drag**, from their thickness, sweep and lift: thin, swept wings cross Mach 1 far more
  cheaply than thick, straight ones. Block wings count as 0.4 of their real thickness. Lift costs more drag past Mach 1.
  The sleek test fighter now breaks Mach 1 at T/W about 1.55 at sea level (was 1.94). See
  [Speed and Engines](Speed-and-Engines#the-mach-wall).
- **Wings lead with the edge facing the air**, whichever way the ship was built.
- **Turboprops:** constant power from **100 m/s** (was 40), so they keep full thrust longer.
- **Helicopter rotors 1.5x:** 100 kN / 900 kN / 2.5 MN; same power per kN.
- **Lower helicopter torque:** a tail at a rotor's tip radius now needs 3 % of its thrust (was 10 %); the Reversible Rotor is 38 kN.
- **Honest dampeners** (world setting, on): the dampeners hold a ship up with real thrust against the doubled gravity.
  A hover needs thrust above 2x the planet weight, dampeners on or off. Off gives the game's own dampeners.
- **Weaker gyros:** a quarter of their vanilla torque by default (*Gyro strength*), and they fade under a long one-way
  load (*Gyro saturation*).
- **Helicopters stay level unpiloted** when the rotor isn't right over the centre of mass: the cyclic trims it out.
- **Quick launch (creative only):** seated, Ctrl + T lifts the ship to 1 km over the ground, levels it and sends it
  off at cruise speed. Moved here from the Orbital Mod.
- **Fixed:** a crash in the wingtip trails when a ship splits (for example after a rotor strike).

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
