# Control Surfaces

A hinged flap that moves with your steering. One block covers ailerons, elevators and rudders: what it does depends on
where and how you place it.

**G menu:** Aerodynamics > Aircraft Parts > **Control Surface**

## Sizes

| Variant | Cells | Size |
|---|---|---|
| Small | 3 x 3 x 1 at 0.5 m | 1.5 x 1.5 x 0.5 m |
| Large | 3 x 3 x 1 at 2.5 m | 7.5 x 7.5 x 2.5 m |

The front third is the fixed mount, a flat full-thickness face that attaches to your wing. The back two thirds are the
flap, which turns about the hinge line.

## What it does

- It makes lift like a small wing, with a stall and Mach effects. Deflecting it changes that lift, which turns the ship.
- It works out by itself which way to move for **pitch**, **yaw** and **roll** from where it sits relative to the
  centre of mass and which way it faces. A flap on a wing's trailing edge acts as an aileron (and an elevator if it sits
  well behind the centre of mass). A flap on a vertical fin acts as a rudder.
- The mod's flight controller moves it together with your gyros and thrusters. You just steer.
- **It needs airflow.** At a hover it does nothing. In forward flight it's as strong as the air over it.

## Terminal

| Setting | Default | Range | What it does |
|---|---|---|---|
| **Pitch** / **Yaw** / **Roll** | all on | on / off | Which of your steering axes this surface helps with. |
| **Max Deflection (deg)** | 20° | 0-35° | How far it moves at full input. |
| **Flap / Trim (deg)** | 0° | -35° to +35° | A fixed deflection it holds on top of your steering: use it as a landing flap, or to trim the ship. |

Its on/off switch and power are the game's usual panels. Its settings are saved with the block, so they come along in
blueprints and copy-paste.

## How to build with it

- **Ailerons:** on the trailing edge of each wing, as far out as you can. Leave only **Roll** on if you don't want
  them helping with pitch.
- **Elevator:** on the trailing edge of the horizontal tail, well behind the centre of mass. **Pitch** only works well.
- **Rudder:** on the trailing edge of the vertical fin. **Yaw** only.
- **Flaps:** inboard on the wing trailing edge, all axes off, **Flap / Trim** at 15-30° for slow landings. Remember to
  set it back for fast flight.
- Mirror placement is supported, so symmetric builds come out right.

## Tips and pitfalls

- **Mount the fixed face to the wing**, with the flap trailing behind it.
- **Bigger deflection isn't always better.** A surface stalls once its angle to the air (its deflection plus the
  ship's angle) passes about 15° for a long, slender row of surfaces, or up to 30° for a short, stubby one. Past that
  it gives less turning and more drag (it keeps a little bite even when fully stalled).
- **No authority at low speed.** For VTOL or hovering, use gyros or thrusters for attitude; surfaces take over as you
  speed up.
- **Structure:** the surface's air load goes into its hinge block. A large surface on a thin wing at high speed can
  load that joint hard.
- **Vanilla hinges as flaps:** the world setting *Hinge control surfaces* drives every vanilla hinge on a piloted ship
  as a control surface (off by default, so your own hinges stay yours). See [Settings](Settings).
- **Multiplayer:** the terminal works for the host and in single player only.

> **The older 1x1 control surface** ("Control Surface (old)") is no longer in the G menu. Ships that already have it
> keep it, and it still works.
