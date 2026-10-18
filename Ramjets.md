# Ramjets

A supersonic air-breathing engine that burns hydrogen. It has **no static thrust**: it starts working from Mach 0.5, is
at its best around Mach 2.5-3.5, and fades out by Mach 6. Above about Mach 2 nothing beats it.

**G menu:** Aerodynamics > Aircraft Parts > **Ramjets**

## Sizes and numbers

| Block | Size | Built from | Rated thrust (100 %) | Hydrogen at full thrust |
|---|---|---|---|---|
| Ramjet 0.5 m | 0.5 x 0.5 x 2 m | the 0.5 m atmospheric thruster | 60 kN | 0.25 /s |
| Ramjet 1.5 m | 1.5 x 1.5 x 4.5 m | the 1.5 m atmospheric thruster | 430 kN | 1.6 /s |
| Ramjet 2.5 m | 2.5 x 2.5 x 10 m | the 2.5 m atmospheric thruster | 2.27 MN | 4.8 /s |
| Ramjet 7.5 m | 7.5 x 7.5 x 20 m | the largest atmospheric thruster | 23.2 MN | 47.9 /s |

The rating is 1.5 times the vanilla atmospheric thruster each one was built from. It mounts by its four sides, and each
side has a conveyor port. It costs the same to build as the matching hydrogen thruster.

## Thrust vs Mach

| Mach | Thrust (of its rating) |
|---|---|
| below 0.5 | 0 |
| 0.8 | 15 % |
| 1.0 | 35 % |
| 1.5 | 65 % |
| 2.0 | 85 % |
| 2.5 | 100 % |
| 3.0 | **105 %** (its peak) |
| 3.5 | 100 % |
| 4.0 | 85 % |
| 5.0 | 55 % |
| 6.0 | 20 % |
| past 6 | 0 |

- **Air only.** Thrust is proportional to the air density (in kg/m³, at most 1.25x): none in space, and less in thin
  air. A vanilla planet's surface air (1.0) gives the full rating; air of 0.4 kg/m³ gives 40 %. Jets fade differently:
  full thrust down to 0.8 kg/m³, then down to nothing at 0.2.
- **You need a booster** to get to Mach 0.5 and beyond: jets, rockets, turboprops for the first part, or a dive.

## Hydrogen

- It draws **hydrogen through conveyors**, like a hydrogen thruster. Connect it to your tanks.
- It uses **a third of a hydrogen thruster's hydrogen per kN**, because its oxygen comes from the air.
- It only burns hydrogen **for the thrust it actually gives**. Below Mach 0.5, past Mach 6 or in space it burns nothing,
  even with the throttle open.

## The inlet: keep it pointed into the air

A ramjet is **very fussy** about the air coming straight in:

| Angle between the engine's axis and the airflow | Result |
|---|---|
| up to 9° | full thrust |
| 10° | 95 % |
| past 10° | **unstart:** thrust drops to about 2 % within 0.15 s |

- After an unstart, the inlet **relights 1.5 s after** the airflow is back within **6°**, then spools back up over half a
  second.
- Below 20 m/s the airflow counts as straight (not that it matters, since there's no thrust down there), and the effect
  fades in fully by 60 m/s.
- **In practice:** sideslip, hard turns and high angles of attack unstart it. Fly smooth. Mount ramjets lined up with
  the direction you fly, not with the nose if your ship cruises nose-high.

## Looks

- **Inlet spike:** the cone in the intake stays forward below Mach 1.6, then slides back as you speed up and is fully
  back at Mach 3.2. It's only for looks, and it doesn't change the thrust.
- **Exhaust:** an almost clear blue-violet hydrogen flame that appears from Mach 0.5 and grows with the thrust. From
  Mach 1.1 **shock diamonds** appear: more, sharper and brighter with speed.
- **Unstart:** a pop, a short sputter, then the flame goes out until the inlet relights.

## How to use it

1. Build a sleek, supersonic airframe. A brick won't get past Mach 1 (see [Speed and Engines](Speed-and-Engines)).
2. Get it supersonic with jets (vanilla atmospheric thrusters) or [solid rockets](Solid-Rocket-Motors).
3. Past about **Mach 1.9-2.0** the ramjets out-thrust the jets. The jets fade out by Mach 2.8, and the ramjets carry you
   to Mach 3-5.

## Tips and pitfalls

- **"My ramjet does nothing"**: you are below Mach 0.5, out of hydrogen, or the inlet has unstarted (check your
  sideslip).
- **Heat:** past about Mach 2 the hull starts to heat ([How Flight Works](How-Flight-Works#heat-and-re-entry)). Fast,
  low flight can burn blocks.
- **Structure:** a 7.5 m ramjet makes 23 MN. Its mount and the path through your ship have to carry it.
- With the mod's aerodynamics turned off, a ramjet behaves like a plain hydrogen thruster at its rating.
