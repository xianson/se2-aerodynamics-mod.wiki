# Solid Rocket Motors

Stack propellant segments on a nozzle, set the power level, and light it. A solid rocket gives huge thrust, works in
air and in space, and **burns until it's empty: once lit, it can't be shut down.**

**G menu:** Aerodynamics > Aircraft Parts > **Solid Rockets**

## The blocks

| Block | Sizes | Shape | Mounts |
|---|---|---|---|
| **Solid Rocket Nozzle** | 0.5 / 1.5 / 2.5 / 7.5 m | 1 x 3 x 1 cells (7.5 m: 3 x 7 x 3 on the 2.5 m grid) | top face only |
| **Solid Rocket Segment** | 0.5 / 1.5 / 2.5 / 7.5 m | 1 x 2 x 1 cells (7.5 m: 3 x 5 x 3 on the 2.5 m grid) | top and bottom |

Segments cost the same as the matching hydrogen tank, nozzles the same as the matching hydrogen thruster. A new segment
comes **full**.

## Building a motor (stacking)

1. Place a **nozzle**, its bell pointing the way the exhaust should go.
2. Stack **segments of the same size** straight on the nozzle's **top face**, one on another, in a single column.
3. The column of segments touching face to face is the motor's propellant.

Rules:

- **Same size only.** A segment of another size, or one turned, offset or with a gap before it, ends the stack.
- **Broken segments end the stack.** Anything above a broken segment is cut off until you repair it.
- **A segment not in a stack does nothing.** Its terminal says so ("In a motor stack (else inert)").
- **A nozzle at each end of one stack** makes one motor with two nozzles. They share the stack's thrust between them.

### The red couplings: its own conveyor network

The red hatches on the segments' ends are the motor's own **conveyor ports**. They link **only** to solid rocket blocks
of the **same size**, and **never** to your normal conveyor network. That means:

- You can't fill segments from cargo or tanks, and you can't drain them into anything else.
- A stack can't branch. It's always one straight column.
- **Segments can't be refilled.** Once spent, a segment is an empty shell. Build new ones.
- The game's tank controls on a segment (Charge / Discharge, on / off) are reset by the mod, so a motor can't be shut
  off that way.

## Power level (set it BEFORE ignition)

The nozzle's **thrust override** slider sets the motor's power level, **before** you light it:

| Thrust override | Power level |
|---|---|
| unset (0) | **100 %** |
| 1-50 % | 50 % (the minimum) |
| 50-100 % | that value |

- The terminal shows it as **"Power level (%) - set with thrust override before ignition"**.
- The level is **locked at ignition**. After that the slider shows the rocket's own throttle and any change you make is
  put back.
- **Lower power burns longer** for the same total push. 50 % burns twice as long at half the thrust.

## Ignition

- Press **Ignite** in the nozzle's terminal, or put **Ignite** on a toolbar.
- Before it's lit, the nozzle is switched off: **your thrusters, dampeners, hover and the flight controller never fire an
  unlit motor**.
- Once lit it burns until the stack is empty. **There is no shutdown.** On/off and the override are put back if you try.
- A burning motor is saved and keeps burning after you load the world.
- A nozzle broken while lit gives no thrust while broken. Repair it and it burns on.

## Thrust and burn time

Full thrust for one segment is **2 times the vanilla hydrogen thruster of its size** at sea level. It grows with
falling air pressure, to 10 % more in vacuum. Thrust doesn't depend on speed.

| Size | Sea-level thrust (1 segment) | Vacuum thrust (1 segment) | Propellant per segment |
|---|---|---|---|
| 0.5 m | 120 kN | 132 kN | 392 kg |
| 1.5 m | 719 kN | 791 kN | 2,346 kg |
| 2.5 m | 3.79 MN | 4.17 MN | 12,367 kg |
| 7.5 m | 38.8 MN | 42.7 MN | 126,608 kg |

### Stacks: the √n rule

**n segments burning together give √n times the thrust and burn √n times as long** as one segment does. Every segment
in the stack burns at once. The nozzle's throat caps this at **3 times** (9 segments); a taller stack burns longer at 3
times.

| Segments | Thrust (x one segment) | Burn at 100 % | Burn at 50 % |
|---|---|---|---|
| 1 | 1.00 | 8 s | 16 s |
| 2 | 1.41 | 11.3 s | 22.6 s |
| 3 | 1.73 | 13.9 s | 27.7 s |
| 4 | 2.00 | 16 s | 32 s |
| 6 | 2.45 | 19.6 s | 39.2 s |
| 9 | **3.00** (the cap) | 24 s | 48 s |
| 12 | 3.00 | 32 s | 64 s |
| 16 | 3.00 | 42.7 s | 85.3 s |

(Each segment holds 8 s of full single-segment thrust. Up to 9 segments, burn time = 8 s x √n at 100 %. Past 9, it's
8 s x n ÷ 3. Halve the power to double the time.)

### Mass loss

Segments really do get lighter as they burn (1 litre of propellant = 1 kg). A rocket that weighs a lot on the pad
accelerates harder and harder as it burns out.

## Steering when lit

Once lit, the flight controller may throttle a motor **between 50 % and 100 %** to help turn the ship. It holds the
level you set and only moves for steering.

- **Strap-on boosters steer by throttling one side down.** Two or more motors off the centre line give pitch / yaw
  control.
- At 100 % a motor can only throttle down, so 80-90 % leaves room both ways.
- A single motor on the centre line has no leverage and just holds its level.
- An **unlit** motor is never used for steering.

## Looks and sound

- A big bright **orange-white plume**. Its length follows the thrust, so stack size, power level and steering all show.
- A **thick white-grey smoke trail** that hangs in the air.
- In thin air and space the plume **balloons** wide and dim and the smoke thins away.
- At burnout: a short sputter, then nothing.

## Tips and pitfalls

- **Think before you light it.** There's no shutdown. Point it somewhere safe.
- **Steering margin:** for boosters you want to steer with, set the power level below 100 %.
- **Separation:** if you want to drop spent boosters, build them so they can be detached from the main ship.
- **Structure:** 38 MN through one mount is a lot. The nozzle is rigid, but its mount and the ship's frame carry the
  push.
- **The thrust override slider reads oddly after ignition:** it now shows the rocket's own throttle, as a share of the
  nozzle's 3-segment maximum. A 1-segment motor at 100 % reads about 30 %. That's normal.
