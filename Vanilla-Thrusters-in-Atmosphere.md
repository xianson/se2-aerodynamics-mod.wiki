# Vanilla Thrusters in Atmosphere

The mod changes how the game's own thrusters behave in the air. **Atmospheric thrusters act as jets.** They lapse a
little up to Mach 0.85, gain from ram air through and above the sound barrier, and care where the air comes from. **Hydrogen
and ion thrusters act as rockets**, with the same thrust at any speed.

## Atmospheric thrusters: the Jet curve

An atmospheric thruster's maximum thrust follows your Mach number (airspeed ÷ the local speed of sound):

| Mach | Thrust (of its rating) | |
|---|---|---|
| 0 | 100 % | |
| 0.6 | 95 % | |
| 0.85 | 85 % | its subsonic low; the ram rise begins |
| **1.0** | **108 %** | |
| 1.1 | 128 % | |
| 1.2 | 148 % | |
| 1.3 | 168 % | |
| 1.45 | 194 % | |
| **1.6** | **198 %** | its peak |
| 1.7 | 185 % | |
| 1.8 | 155 % | |
| 1.9 | 120 % | |
| 2.0 | 82 % | ramjets are stronger from here |
| 2.2 | 45 % | |
| 2.4 | 25 % | |
| 2.8 | 0 | |

- **No transonic dip:** the thrust rises with ram pressure from Mach 0.85, through Mach 1. The wall at Mach 1 is the
  hull's and the wings' drag ([Speed and Engines](Speed-and-Engines#the-mach-wall)).
- **The ram rise:** the ram pressure pushes the engine **above its rating**, to about twice it at Mach 1.6. The power
  draw stays the same, so that's free thrust.
- **The game's own altitude falloff still applies on top.** Atmospheric thrusters lose thrust in thin air as in the
  unmodded game (about a third of their thrust where the air is a third as dense as at sea level, and none near the top
  of the atmosphere).
- It's the game's own thrust being reshaped. No hidden extra force is added.

## Inlet angle: jets want the air from the front

A jet keeps full thrust while the air comes in roughly from the front, and stalls softly when it doesn't:

| Angle between the thruster's intake and the airflow | Thrust |
|---|---|
| 0-28° | 100 % |
| 28-65° | eases down to 60 % (a soft compressor stall) |
| 65-100° (air from the side) | 60 % |
| 100-125° | eases down to 30 % |
| 125-180° (air from behind) | 30 % |

The intake is the thruster's front, opposite its flame. The effect **only bites at real speed**: none below 100 m/s
true airspeed, building to full by 200 m/s (about Mach 0.6). Hovering, taxiing, VTOL take-offs and landings are
untouched.

What it means in practice:

- **VTOL lift thrusters in fast forward flight** (air from the side) give 60 %. Let the wings take over.
- **Braking with retro thrusters** above about 200 m/s gives 30 %. They work fully again below about 100 m/s.
- **Hard sideslip** costs some jet thrust. Turboprops, rotors and rockets don't care about the air angle; ramjets care
  a lot ([Ramjets](Ramjets#the-inlet-keep-it-pointed-into-the-air)).

## Hydrogen and ion thrusters

**No change with speed:** they are rockets, with the same thrust at Mach 0.3 or Mach 3. Their normal game behaviour
(fuel, power, how they work in air) is unchanged.

## Thrust acts where the thruster is

In the unmodded game all thrust is applied at the centre of mass. With this mod **each thruster pushes where it sits**,
so:

- An off-centre thruster turns the ship. A lopsided engine layout yaws or pitches under power.
- The flight controller uses this: it can steer with thrusters as well as gyros and control surfaces.
- The **flames show each thruster's share**, including what it gives to steering. (Client setting *Thruster flames show
  attitude thrust*.)
- To get the game's normal behaviour back, turn off the world setting *Off-centre thrust turns ships*. That also turns
  off the Jet curve and the inlet angle.

## Intakes aren't walls

An atmospheric thruster's intake lets air through: the mod doesn't count it as a flat wall facing the wind, so jet pods
don't add huge drag.

## Tips

- **Breaking Mach 1** takes a sleek ship and plenty of jet thrust. See [Speed and Engines](Speed-and-Engines).
- **Above Mach 2** switch to [ramjets](Ramjets); jets are done by Mach 2.8.
- **Below about Mach 0.65** [turboprops](Turboprops) give far more thrust per kW.
