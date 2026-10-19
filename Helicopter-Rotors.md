# Helicopter Rotors

A helicopter main rotor. It lifts with the collective, steers by tilting its disc (the cyclic), and twists the ship
the other way. **Every helicopter needs anti-torque.**

**G menu:** Aerodynamics > Aircraft Parts > **Helicopter Rotors** (the [Reversible Rotor](Reversible-Rotor) is in the
same group)

## Sizes and numbers

| Block | Mast | Rotor disc | Blade tip radius | Static thrust | Power at full thrust |
|---|---|---|---|---|---|
| Helicopter Rotor 0.5 m | 0.5 m cube | 5.5 m across (11 x 11 cells) | 2.5 m | 100 kN | 79 kW |
| Helicopter Rotor 1.5 m | 1.5 m cube | 16.5 m across | 7.5 m | 900 kN | 711 kW |
| Helicopter Rotor 2.5 m | 2.5 m cube | 27.5 m across | 12.5 m | 2.5 MN | 1.98 MW |

The disc is one cell layer on top of the mast. All three sizes have the same disc loading, and they draw half the power
per newton of a vanilla atmospheric thruster (0.79 kW per kN).

## Controls

| You do | The rotor does |
|---|---|
| **Up / down thrust** (Space / C) | **Collective:** more or less lift. With dampeners on, the ship holds a hover with real rotor thrust (see [Tips](#tips-and-pitfalls)). |
| **Steer** (pitch / roll) | **Cyclic:** the disc tilts, which tilts the thrust. That turns the ship and also moves it the way it tilts. |
| **Yaw** | Done by your anti-torque (a [Reversible Rotor](Reversible-Rotor), other thrusters, gyros, or surfaces in forward flight). |

- **Spin-up:** turn it on and it takes about **6 seconds** to reach its governed rpm. It gives no lift below 60 % rpm,
  and full lift from about 85 %.
- **Cyclic authority comes from thrust.** A rotor idling on the ground has almost no cyclic. A heavy ship with a small
  rotor turns slowly.
- **Forward speed:** a little extra lift up to about Mach 0.2-0.3 (translational lift), then it falls away. Half lift
  at Mach 0.5, none from Mach 0.6.

| Mach (true airspeed ÷ speed of sound) | Thrust |
|---|---|
| 0 (hover) | 100 % |
| 0.2 | 110 % |
| 0.3 | 105 % |
| 0.4 | 85 % |
| 0.5 | 50 % |
| 0.6 | 0 |

- **Air only.** Thrust scales with air density: none in space, up to 1.25 times rating in very dense air.

## Torque and the limiter

The engine turns the rotor **clockwise seen from above**, so the rotor turns the ship **the other way** (counter-clockwise
from above). It's calibrated like a real helicopter's: at full rated thrust, a sideways thruster at the rotor's tip
radius needs about **3 % of the rotor's thrust** to hold it. Past the rating (in dense air) the torque grows faster than
the thrust.

**The controllability limiter** (always on) caps the rotor's thrust to what your ship can actually hold against that
torque, with a 20 % margin. Everything that can turn the ship about the rotor's axis counts, each once:

- reversible thrusters at an arm (both ways), such as the [Reversible Rotor](Reversible-Rotor);
- ordinary thrusters at an arm that push the countering way;
- gyros;
- control surfaces: only with air over them, so nothing at a hover and a rudder's worth in forward flight.

**No anti-torque at all means no lift.** If your rotor spins up but the ship won't leave the ground, you need
anti-torque.

### How much anti-torque?

| Main rotor | Reaction at full thrust (about) | Enough to hold it fully |
|---|---|---|
| 0.5 m | ~7.5 kN·m | One Reversible Rotor at a short arm (about 0.25 m is enough) |
| 1.5 m | ~200 kN·m | **One Reversible Rotor at 7.5 m** behind the mast (its tip radius) |
| 2.5 m | ~940 kN·m | **Three Reversible Rotors at 12.5 m**, or two at about 16 m (two at 12.5 m hold ~87 %) |

A Reversible Rotor gives 38 kN, so its torque is 38 kN times its distance from the main rotor's axis. Gyros add to it.

## How to build a helicopter

1. **Main rotor** on top, its mast over (or close to) the centre of mass. The higher the hub above the centre of mass,
   the stronger the cyclic.
2. **Tail boom** sticking out behind, with a [Reversible Rotor](Reversible-Rotor) at the end, its axis **sideways**
   (horizontal, at right angles to the boom).
3. **Gyros** help with yaw and steady the ship.
4. **Power:** the 1.5 m rotor draws about 0.7 MW at full thrust.
5. **Keep the disc clear** of the hull, the tail and the ground. See [Rotor Strikes](Rotor-Strikes).

## Tips and pitfalls

- **The ship spins:** not enough anti-torque, or the tail rotor is facing the wrong axis. See
  [Troubleshooting](Troubleshooting-and-FAQ#my-helicopter-spins-or-wont-lift-off).
- **Won't lift off:** the limiter is capping you. Add anti-torque (a longer tail arm is the cheapest) or more gyros.
- **Hovering takes thrust for twice your weight.** Space Engineers 2's world gravity multiplier is 2, so a ship feels
  twice its planet weight. With dampeners on, the mod holds it up with real thrust against that, within your rotors'
  maximum (world setting *Honest dampeners*, on by default). Dampeners on or off, you need rotor thrust above 2x your
  weight to hover: at 2.5x the ship hovers at 80 % and climbs at 0.5 g; at 1.5x it sinks. With *Honest dampeners* off
  you get the game's own hold: with dampeners on, a hover costs thrust for 1x your weight.
- **Counter-rotating rotors aren't available yet.** Every main rotor turns the same way, so two main rotors side by
  side or in tandem add their torque rather than cancel it. You still need anti-torque.
- **Structure:** the rotor's lift, cyclic and torque all go through the mast's mount. A thin mount under a big rotor can
  fail in a hard manoeuvre.
- **Strikes are dangerous.** A spinning rotor touching a hill throws the ship; three full-speed rock strikes break the
  blades.
