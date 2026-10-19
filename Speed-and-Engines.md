# Speed and Engines

Each engine is best at its own speeds, and **Mach 1 is a real wall**. This page helps you pick engines and get through
the sound barrier.

How to shape a ship for speed and keep it stable: [Designing Aircraft](Designing-Aircraft).

## The speed ladder

| Speed | Best engine | Why |
|---|---|---|
| **0 to ~Mach 0.6** | [Turboprop](Turboprops) | Full static thrust for very little power (0.32 kW per kN). Constant power past 100 m/s, so its thrust falls with speed. Fades from Mach 0.6, gone at 0.75. |
| **~Mach 0.6 to 2** | Vanilla atmospheric thruster, the **jet** ([details](Vanilla-Thrusters-in-Atmosphere)) | 85 % at Mach 0.85, then ram air lifts it: 108 % at Mach 1, **198 % at Mach 1.6**. Gone at Mach 2.8. |
| **~Mach 2 to 6** | [Ramjet](Ramjets) | No thrust below Mach 0.5, 100 % at Mach 2.5-3.5, fades by Mach 6. Burns hydrogen. |
| **Anywhere, including space** | Hydrogen / ion thrusters, [solid rockets](Solid-Rocket-Motors) | Same thrust at any speed. |
| **Hovering, slow flight** | [Helicopter rotors](Helicopter-Rotors) | Lift up to about Mach 0.4, gone at 0.6. |

Where they cross over (sea level, per kW of power):

- **Turboprop → jet:** from about **Mach 0.65-0.7**: Mach 0.655 against the largest atmospheric thruster (the most
  power-efficient vanilla one), 0.685-0.705 against the others.
- **Jet → ramjet:** from about **Mach 1.9-2.0**, at sea level and at altitude alike.

## The curves

All plots are at sea level, at full throttle, from the mod's own curves and block ratings. The curves' small wiggles
are real: the game smooths between the curve's points.

**Each engine's thrust as a share of its rating:**

![Thrust by Mach as a share of the rating](images/engine_curves.png)

**One block of each kind, by size class.** These are raw thrust figures, so they ignore power, fuel and the space each block
takes up:

![Thrust by Mach for one block of each kind, per size class](images/engine_thrust_by_size.png)

- On raw thrust the 2.5 m turboprop leads its atmospheric thruster up to about **Mach 0.4**, the smaller ones to about
  Mach 0.6. Its real strength is **thrust per kW** (next plot): a turboprop plane flies on a fraction of a jet's power.
- The jets peak at **Mach 1.6** (198 % of their rating), well above anything else air-breathing there.
- The ramjets take over from about **Mach 1.9**.
- Hydrogen thrusters and solid rockets are flat at every speed. Solid rocket stacks give up to 3x (√ of the segments).

**Thrust per kW of power** (the electric engines):

![Thrust per kW by Mach: turboprop against the vanilla atmospheric thrusters](images/engine_thrust_per_kw.png)

**Air from the side.** The angle between the intake and the airflow:

![Thrust against the angle of the airflow, per engine](images/engine_inlet_angle.png)

## The Mach wall

Near Mach 1 two things happen at once:

1. **The hull's drag spikes.** A sleek hull meets a sharp drag peak right at Mach 1, then slips through to a supersonic
   cruise. Its drag falls back fast past Mach 1.1. A **blocky** ship meets a much bigger wall (up to about 5 times its
   subsonic drag) and stalls out below Mach 1.
2. **The wings' wave drag rises.** Thick, straight wings pay the most; thin, swept ones much less
   ([Designing Aircraft](Designing-Aircraft#wings-what-the-mod-reads)).

The jets don't dip there: their ram rise starts just below Mach 1. So the **crossing** is the hardest part. Once through,
holding Mach 1.1-1.4 takes no more thrust than the crossing did.

### How much thrust to break Mach 1?

Thrust-to-weight (T/W) below means **the jets' full rated thrust ÷ the ship's weight**, measured on the mod's sleekest
test fighter (43 t, pointed nose, smooth body), flying level:

| Where | T/W needed to break Mach 1 | Top speed on that thrust |
|---|---|---|
| **Sea level** | **about 1.55** | about Mach 1.44 |
| Mid altitude (air about 2/3 of sea level) | about 0.92 | |
| **High altitude** (air about 1/3 of sea level) | **about 1.17** | about Mach 1.44 |

- **At altitude it's easier.** The thin air cuts the drag to a quarter but the jets only to a third.
- With T/W 1.5 at high altitude the test fighter cruises at about **Mach 1.64**. With T/W 2.5 at sea level it reaches
  about **Mach 1.74**.
- **A blocky ship with the same thrust stalls out around Mach 0.45.** Shape matters more than thrust.

### How to break the barrier

- **Be sleek:** a long, pointed nose, a smooth body, no blocks sticking out into the wind. Thin, swept wings. A small
  frontal area for your weight.
- **Climb first.** It's easier at high altitude.
- **Dive through it.** Gravity can add the last push you need at Mach 0.95-1.0.
- **Retract the gear** and close the airbrakes. Line up with the airflow: sideslip costs jet thrust.
- **Use rockets to punch through.** A short [solid rocket](Solid-Rocket-Motors) burn gets you past Mach 1, then the
  jets' ram rise holds you there.
- **Don't count on turboprops.** They give nothing past Mach 0.75.

## Choosing engines

| You want | Use |
|---|---|
| A cargo plane, a bomber, short take-offs, endurance | [Turboprops](Turboprops), perhaps jets for extra climb |
| A fast jet, Mach 1-2 | Vanilla **atmospheric thrusters** on a sleek airframe |
| A Mach 3+ interceptor or spaceplane | Jets or rockets to Mach ~2, then [ramjets](Ramjets), hydrogen for space |
| A helicopter | [Helicopter Rotor](Helicopter-Rotors) + [Reversible Rotor](Reversible-Rotor) tail + gyros |
| A VTOL | Atmospheric thrusters pointing down for lift (full thrust while hovering), wings for cruise |
| A launch booster, a big kick | [Solid rocket motors](Solid-Rocket-Motors) |
| Space and atmosphere alike | Hydrogen thrusters (flat with speed, in air and space) |

## Heat warning

Past about **Mach 2** the hull heats. Long fast flight low in the atmosphere can burn blocks, especially exposed
edges. See [How Flight Works](How-Flight-Works#heat-and-re-entry).
