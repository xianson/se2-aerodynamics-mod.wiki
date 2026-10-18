# Airbrakes

A clamshell airbrake: two leaves that split open to slow you down in the air.

**G menu:** Aerodynamics > Aircraft Parts > **Airbrake**

## Sizes

| Variant | Cells | Size | Power |
|---|---|---|---|
| Small | 3 x 3 x 3 at 0.5 m | 1.5 m cube | small draw (about 0.2 kW) |
| Large | 3 x 3 x 3 at 2.5 m | 7.5 m cube | small draw (about 1 kW) |

## How to use it

- **Open:** turn on the **parking brake** (**P**). Every working airbrake on the ship opens together.
- **Close:** turn the parking brake off.
- The leaves move at about 35° a second, so they're fully open in about a second.
- The block must be **on, powered and not broken** to open.

## Terminal

| Setting | Default | Range | What it does |
|---|---|---|---|
| **Max Opening (deg)** | 35° | 0-35° | How far the leaves open. The leaves always stay inside the block's 3x3x3 box. |

The setting is saved with the block, so it comes along in blueprints and copy-paste.

## How it works

The open leaves act as a flat plate across the airflow. The drag grows with how far they are open and with the square
of your airspeed: gentle at landing speed, very strong when fast. The drag acts at the airbrake block, so its load goes
into the airbrake's mount.

## Tips and pitfalls

- **Place them symmetrically**, or about the centre of mass. One airbrake on one wing tip yaws the ship hard.
- **Above or below the centre of mass** they pitch the ship when they open (above: nose up; below: nose down).
- **The parking brake also brakes your wheels.** That's handy after touchdown, but don't use it on the takeoff roll.
- **Use a smaller Max Opening** for a gentle speed brake in fast flight.
- **Structure:** a large airbrake opened at very high speed puts a big load on its mount. Build a sturdy mount.
- **Multiplayer:** the terminal works for the host and in single player only.

> **The older 1x1 airbrake** ("Airbrake (old)") is no longer in the G menu. Ships that already have it keep it.
