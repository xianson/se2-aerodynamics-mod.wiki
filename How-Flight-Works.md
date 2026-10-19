# How Flight Works

This page explains what the mod does to your ship in the air, without the maths.

## The air

- **Density.** The air is thickest at the ground and thins out with height, as the game's own atmosphere does. Thinner
  air means less drag, less lift and less thrust from air-breathing engines.
- **Thin upper air.** Past the visible edge of the atmosphere the air keeps thinning out smoothly, so a fast ship meets
  faint drag up there instead of hitting a wall. (Setting: *Thin upper air*.)
- **Speed of sound and Mach.** The mod works out the speed of sound from the air you're in, so Mach 1 comes a bit
  earlier in thin, cold air than at sea level. Mach shows on the Orbital Mod's flight boxes, or in the speed readout if
  you turn on *Mach in speed readout*.
- **Wind.** The game's wind moves the air. A headwind, crosswind or gust changes your airspeed and pushes the ship like
  real wind. (Setting: *Wind*.)
- **Space.** No air, no aerodynamic forces. Everything here only happens inside an atmosphere.

## Drag and lift come from the whole ship

The mod measures the outside of your ship (the exposed hull, not hidden insides) and works out how every face meets the
air:

- **Drag** comes from faces pushing into the air, from faces hidden behind other parts (shadowing), from skin friction,
  and from turning (rotation is damped by the air).
- **Lift** comes from anything that meets the air at an angle. **Wings are found automatically** from flat parts of
  your ship, including wide low plates. They give strong lift, with a stall at high angles and changes near the speed of
  sound. A fuselage or a flat brick also makes some lift. Nothing needs to be tagged as a wing.
- **Shape matters.** A long, pointed, smooth ship has far less drag than a box of the same size, and it slips through
  the sound barrier much more easily (see [Speed and Engines](Speed-and-Engines)). Thin, swept wings have less wave
  drag than thick, straight ones.
- **Ground effect.** Close to the ground (within about a wingspan), wings get a bit more lift and less drag.
- **Damage changes it at once.** Lose a wing and the ship's forces update within a fraction of a second. A badly
  damaged ship flies like one.

> **Tip:** the aerodynamic centre should sit **behind** the centre of mass, as on a dart. Then the ship points into the
> wind by itself. A ship whose centre of mass is behind its wings will try to flip around.

## Control surfaces and steering

- **Control surfaces** are hinged flaps that move with your steering: aileron, elevator or rudder, depending on how
  they are placed. They need air flowing over them: at a hover they do nothing, and at speed they're strong. See
  [Control Surfaces](Control-Surfaces).
- **One flight controller.** The mod flies your gyros, thrusters, control surfaces and rotors together toward where you
  steer, and it knows what the air is doing. There's no invisible "magic" torque: if your ship can't turn, it's because
  its real parts can't turn it.
- **Thrust pushes where each thruster sits.** A thruster that isn't lined up with the centre of mass turns the ship.
  An unbalanced engine layout yaws or pitches, and the flight controller uses this to steer. The flames show each
  thruster's share. (Setting: *Off-centre thrust turns ships*. Turned off, you get the game's normal thrust.)
- **Unpiloted ships** (you got out, a drone, a broken-off piece) only have their spin damped. Their surfaces don't
  pull them back to where they were.

## Stalling

A wing gives more lift as you raise its angle to the air, up to a point. Past that point the air stops following it
and the lift drops: that's a **stall**. The mod checks the **whole ship's** lift, not just one wing.

- **Close to the stall:** an amber warning.
- **STALL:** pulling further only loses lift. Lower the nose and add speed.
- Slower flight needs a higher angle for the same lift, so stalls happen most at low speed and in hard turns.

The stall warning is drawn by the **Orbital Mod's flight HUD**. Without the Orbital Mod the stall still happens, but you
won't see a warning.

## The structure

On the ship you fly, the mod works out the loads in its structure a few times a second: air, engine thrust, gyros, the
ship's own turning, and bumps and landings.

| What happens | When |
|---|---|
| **Creaks and groans** | From about 60 % of the structure's strength, louder toward 100 %. |
| **Cockpit shake** | From about 50 %, clearly felt near 100 %. |
| **Fatigue** | Joints loaded above half their limit slowly tire, faster the harder you fly. A tired ship fails at a lower load. Cruising never tires a ship. |
| **Permanent bends and dents** | A joint pushed past its limit that holds stays bent: a wing tip sets a little up after a hard pull. |
| **Wear-through** | Past its limit a joint wears through over a second or several. A brief spike only dents it. |
| **Snapping** | A violent overload (about 2.75 times the limit) breaks a joint at once. |
| **Cracks and tearing** | A failing section cracks across over a fraction of a second: the stretched side tears first, the squashed side crumples and goes last. A large piece hangs on for a moment, swings, then tears free. Smoke comes from the torn edges. |

How strong is a ship? With the default strength, a small-block airliner starts to yield near **3 g** and sheds parts
past about **4 g**. A light large-block plane yields near **8 g** and breaks past about **12 g**.

- **Engines are rigid.** Thrusters and engine blocks are never bent or broken from the inside. If an engine pulls too
  hard, its **mount** breaks and the engine leaves whole.
- **Engine and gyro loads count.** A huge engine on a thin arm can rip the arm off.
- **Landings count.** A hard touchdown or a crash loads the structure too. Landing gear can be made sturdier in the
  settings.
- **The flight controller protects you.** It never steers the ship harder than the structure can take (setting:
  *Protective autopilot*). Your own hard inputs and the engines can still overload it.
- **Welding repairs it.** Fatigue and wear are stored in the blocks' health, so welding them back to full fixes them.
- **Only ships players fly.** AI ships and wrecks don't get structural damage.

## Heat and re-entry

Very fast flight heats the hull.

- The hull heats toward the air's **total temperature** (the air's own plus speed² / 2010, in K), never past it. In dense
  air, functional blocks start to weaken from about **Mach 2.3** and armour from about **Mach 2.5**; it's less in thin,
  cold air. Sharp noses and thin edges heat fastest. Details: [Designing Aircraft](Designing-Aircraft#heat).
- The **plasma** glow starts at about Mach 2.
- You get **plasma** glowing around the hull, **vapour** around the edges near the sound barrier, and **wingtip trails**.
- Blocks hotter than they can take **lose health**, and heat weakens the structure either way.
- Hot spots leave **scorch marks**. Heat shields can take far more heat than armour.
- With the Orbital Mod, its railed re-entries heat and load the hull like a real one.

## HUD and warnings

| Warning | Where | Meaning |
|---|---|---|
| **STALL** (amber when close) | Orbital Mod HUD | The whole ship is at or near its best lift. Lower the nose. |
| **CONTROL LIMIT** | Orbital Mod HUD | Holding the attitude you're asking for needs nearly all the turning power your gyros, thrusters and surfaces have at this speed. |
| **LOSS OF CONTROL** | Orbital Mod HUD | It needs more than they have. Slow surfaces lose to the air. Ask for less, or add control authority. |
| Structural failures | Orbital Mod HUD (toast) | A part of the seated ship failed or burned through. |
| Game's "thrust overload" | Game HUD | Stays quiet while the wings carry the weight. |
| Game's own stall text | Removed by default | The game's version ignores wing lift, so the mod hides it. You can turn it back on in the settings. |
| Mach | Game speed readout | Optional, for example `312 m/s · M 0.92` (setting *Mach in speed readout*). |

All warnings are **predictive**: they work out from the physics what will happen, so you get them before the ship
departs, not after.
