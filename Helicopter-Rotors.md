# Helicopter Rotors

A helicopter main rotor. It lifts with the collective, steers by tilting its disc (the cyclic), and twists the ship
the other way. **Every helicopter needs anti-torque.**

**G menu:** Aerodynamics > Aircraft Parts > **Helicopter Rotors** (the [Reversible Rotor](Reversible-Rotor) is in the
same group)

## Sizes and numbers

| Block | Mast | Rotor disc | Blade tip radius | Static thrust | Power at full thrust |
|---|---|---|---|---|---|
| Helicopter Rotor 0.5 m | 0.5 m cube | 5.5 m across (11 x 11 cells) | 2.5 m | 67 kN | 53 kW |
| Helicopter Rotor 1.5 m | 1.5 m cube | 16.5 m across | 7.5 m | 600 kN | 474 kW |
| Helicopter Rotor 2.5 m | 2.5 m cube | 27.5 m across | 12.5 m | 1.67 MN | 1.32 MW |

The disc is one cell layer on top of the mast. All three sizes have the same disc loading, and they draw half the power
per newton of a vanilla atmospheric thruster (0.79 kW per kN).

## Controls

| You do | The rotor does |
|---|---|
| **Up / down thrust** (Space / C) | **Collective:** more or less lift. With dampeners on, the game's hover hold works as usual. |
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
radius needs about **10 % of the rotor's thrust** to hold it. Past the rating (in dense air) the torque grows faster than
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
| 0.5 m | ~17 kN·m | One Reversible Rotor at a short arm (even about 0.3 m), or gyros |
| 1.5 m | ~450 kN·m | **One Reversible Rotor at 7.5 m** behind the mast (its tip radius) |
| 2.5 m | ~2,100 kN·m | **Three Reversible Rotors at 12.5 m**, or two at about 22 m (two at 12.5 m hold ~87 %) |

A Reversible Rotor gives 85 kN, so its torque is 85 kN times its distance from the main rotor's axis. Gyros add to it.

## How to build a helicopter

1. **Main rotor** on top, its mast over (or close to) the centre of mass. The higher the hub above the centre of mass,
   the stronger the cyclic.
2. **Tail boom** sticking out behind, with a [Reversible Rotor](Reversible-Rotor) at the end, its axis **sideways**
   (horizontal, at right angles to the boom).
3. **Gyros** help with yaw and steady the ship.
4. **Power:** the 1.5 m rotor draws about 0.5 MW at full thrust.
5. **Keep the disc clear** of the hull, the tail and the ground. See [Rotor Strikes](Rotor-Strikes).

## Tips and pitfalls

- **The ship spins:** not enough anti-torque, or the tail rotor is facing the wrong axis. See
  [Troubleshooting](Troubleshooting-and-FAQ#my-helicopter-spins-or-wont-lift-off).
- **Won't lift off:** the limiter is capping you. Add anti-torque (a longer tail arm is the cheapest) or more gyros.
- **Dampeners off means double gravity.** Space Engineers 2's world gravity multiplier is 2. With dampeners on, the game's gravity hold cancels your weight before that doubling, so hovering costs thrust equal to 1x your weight. With dampeners off there is no hold: you must out-thrust 2x your weight yourself. A helicopter that hovers at half its rotor with dampeners on can't climb with them off. Size the rotor for 2x weight (hover under about 40 % of its thrust with dampeners on) if you want to fly with dampeners off.
- **Counter-rotating rotors aren't available yet.** Every main rotor turns the same way, so two main rotors side by
  side or in tandem add their torque rather than cancel it. You still need anti-torque.
- **Structure:** the rotor's lift, cyclic and torque all go through the mast's mount. A thin mount under a big rotor can
  fail in a hard manoeuvre.
- **Strikes are dangerous.** A spinning rotor touching a hill throws the ship; three full-speed rock strikes break the
  blades.
