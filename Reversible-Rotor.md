# Reversible Rotor

A small rotor that pushes **forward or backward** along its axis. It's the helicopter tail rotor, and it's also handy
anywhere you want a thruster that works both ways.

**G menu:** Aerodynamics > Aircraft Parts > **Helicopter Rotors** > Reversible Rotor

## Numbers

| | |
|---|---|
| Block | 0.5 m cube (mast) |
| Rotor disc | 2.5 m across (5 x 5 x 1 cells), blade tip radius 1.25 m |
| Thrust | **128 kN either way** |
| Power at full thrust | 202 kW (1.58 kW per kN, like a vanilla atmospheric thruster) |
| Spin-up | about 6 s to its governed rpm, no thrust below 60 % rpm |
| Speed | the helicopter rotor curve: a little extra up to Mach 0.2-0.3, half at Mach 0.5, none from 0.6 |
| Air only | thrust scales with air density, none in space |

## What it does

- It answers your **movement** keys and your **rotation** (steering) like any thruster, but in either direction. The
  mod flips its push to whichever side the controls ask for, and the blades visibly change pitch.
- It has **no cyclic and no torque of its own**. It's not a main rotor, so it doesn't twist the ship.
- For a [Helicopter Rotor](Helicopter-Rotors) it's the anti-torque. Its push times its distance from the main rotor's
  axis is the torque it can hold, and the main rotor's limiter counts it.

## As a tail rotor

1. Put it at the end of a tail boom, behind the main rotor's mast.
2. Point its axis **sideways**: horizontal, at right angles to the boom.
3. That's it. The flight controller uses it both to cancel the main rotor's torque and to yaw the ship when you steer.

| Main rotor | Reversible Rotors needed for full thrust |
|---|---|
| 0.5 m | one, at almost any arm (about 0.3 m or more) |
| 1.5 m | **one at 7.5 m** from the mast |
| 2.5 m | three at 12.5 m, or two at about 22 m |

A longer arm is the cheapest way to more anti-torque. Gyros add to it.

## Other uses

- Hover and VTOL craft that need to push both ways on an axis without doubling up thrusters.
- Fine positioning: one block gives forward and reverse.

## Tips and pitfalls

- **Wrong axis:** if it points along the boom (forward / back) instead of sideways, it can't cancel any torque and the
  helicopter spins.
- **Keep the disc clear.** It can strike things: see [Rotor Strikes](Rotor-Strikes). A broken one stops dead until you
  weld it back to full.
