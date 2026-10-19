# Turboprops

A propeller on a turbine. It has huge static thrust for the power it uses, and it's the most efficient engine below
about Mach 0.65. Its thrust falls off as you speed up.

**G menu:** Aerodynamics > Aircraft Parts > **Turboprops**

## Sizes and numbers

| Block | Nacelle | Prop disc (ahead of the nacelle) | Static thrust | Power at full thrust |
|---|---|---|---|---|
| Turboprop 0.5 m | 0.5 x 0.5 x 1 m | 1.5 m across, 0.5 m deep | 76 kN | 24 kW |
| Turboprop 1.5 m | 1.5 x 1.5 x 3 m | 4.5 m across, 1.5 m deep | 684 kN | 219 kW |
| Turboprop 2.5 m | 2.5 x 2.5 x 5 m | 7.5 m across, 2.5 m deep | 1.9 MN | 608 kW |

That's **0.32 kW per kN**. Vanilla atmospheric thrusters need 1.03-2.26 kW per kN, so a turboprop uses 3 to 7 times
less power for the same static thrust.

The block is T-shaped: the nacelle, plus a 3 x 3 x 1 layer of cells for the prop disc in front of it. Mount it by the
top spine or the rear block.

## Thrust vs speed

The turboprop gives full thrust up to **100 m/s** of true airspeed. After that it's "constant power": the thrust falls
as 100 ÷ airspeed. Near the speed of sound the prop tips go supersonic, so the thrust fades from **Mach 0.6** and is
gone at **Mach 0.75**.

| True airspeed (sea level) | Thrust |
|---|---|
| 0-100 m/s | 100 % |
| 150 m/s | 67 % |
| ~205 m/s (Mach 0.6) | ~49 % |
| ~221 m/s (Mach 0.65) | ~30 % |
| ~238 m/s (Mach 0.7) | ~14 % |
| ~255 m/s (Mach 0.75) | 0 |

- **Air only.** It needs air, and its thrust scales with the air's density (none in space, up to 1.25 times rating in
  very dense air).
- **The air angle doesn't matter.** Unlike jets, a turboprop doesn't care if the air comes from the side.

## The prop and the blur

- The prop is governed. With the engine on it **idles at 75 % rpm** and rises to 100 % as you ask for thrust.
- At speed the blades fade into a translucent **blur disc**. That's intended. While the rpm changes you may see a
  brief stipple as the blades and the disc cross-fade.
- The prop can hit things: see [Rotor Strikes](Rotor-Strikes). A broken prop stops dead with no thrust until you weld
  the block back to full.

## How to build with it

- **Leave the disc clear.** The 3 x 3 cells in front of the nacelle belong to the prop. Keep the hull, other props and
  the ground out of them, and remember your gear height.
- **Pairs, mirrored about the centre line**, keep the thrust balanced. One engine off to one side yaws the ship (the mod
  applies thrust where each engine sits).
- Great for **cargo planes, bombers, STOL aircraft and anything that cruises below about 150 m/s**.

## Tips and pitfalls

- **Don't expect speed.** A turboprop ship tops out well below the sound barrier. For faster flight add vanilla
  atmospheric thrusters (jets). See [Speed and Engines](Speed-and-Engines).
- **Mixing:** turboprops for takeoff and climb, jets for the dash, is a good combination.
- **Power:** at full thrust the 2.5 m version draws about 0.6 MW. Plan your reactors or batteries.
