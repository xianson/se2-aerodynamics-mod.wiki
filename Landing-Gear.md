# Landing Gear

Retractable landing gear on a real wheel. The leg swings forward into its bay with the wheel, and bay doors close
behind it.

**G menu:** Aerodynamics > Aircraft Parts > **Wheeled Landing Gear**

## Sizes

| Block | Wheel diameter | Full extend / retract time |
|---|---|---|
| Wheeled Landing Gear 0.5 m | 0.5 m | 2.5 s |
| Wheeled Landing Gear 1 m | 1 m | 3 s |
| Wheeled Landing Gear 1.5 m | 1.5 m | 3.5 s |
| Wheeled Landing Gear 2.5 m | 2.5 m | 4 s |

The wheel is the game's own suspension wheel, so its tyre, brakes, parking brake and steering all work as usual.

## How to use it

| Control | Where | What it does |
|---|---|---|
| **Extend Gear** | Terminal | Lowers the gear (greyed out when it's already down). |
| **Retract Gear** | Terminal | Raises the gear (greyed out when it's already up). |
| **Toggle Gear** | Toolbar | Put it on your cockpit toolbar for one-key gear up / down. |
| **Airshock** | Terminal (on by default) | Softens touchdowns (see below). |
| Stiffness, damping, power, on/off | The game's usual panels | As for any suspension. |

The sequence: the bay doors open, the leg folds out (or in), then the doors close again. New gear is built **down**.

### Safety gates

- **It won't retract with weight on the wheel.** On the ground the gear stays down, so you can't drop the ship on its
  belly by accident.
- **It waits if the ground is too close.** While extending near the ground, the wheel only comes out when there is room
  for it, so it doesn't kick the ship.

### Airshock

With **Airshock** on, the suspension goes **stiff and fully damped just before touchdown**: within about half a second
of contact at your sink rate, or 0.3 m above the ground. The hit is then taken over the whole suspension travel without
bottoming out or bouncing. Your own stiffness and damping come back once the ship has settled. Turn it off if you prefer
the plain suspension.

### Stiffness

The gear's stiffness slider goes up to **three times** the vanilla wheel's maximum, so heavy aircraft can stand on their
gear. Airshock uses the top of that range just before touchdown.

## Drag

Gear that is down makes drag: the wheel, the strut and, while the doors are open, the open bay. Stowed with the doors
shut, it's just part of the hull. **Retract it after takeoff** for a noticeably faster cruise.

## Tips and pitfalls

- **Placement:** put the main gear a little **behind** the centre of mass and a nose (or tail) wheel far from it. Gear
  far ahead of the centre of mass makes the ship tip back onto its tail.
- **Landing loads count.** A hard touchdown loads the ship's structure. If the gear itself keeps breaking, the world
  setting *Landing gear sturdiness* makes gear sturdier than an ordinary block (1 = as any block, higher = sturdier;
  [Settings](Settings#advanced-for-server-admins)).
- **The parking brake opens the airbrakes too.** That's useful on the landing roll.
- **Multiplayer:** the terminal works for the host and in single player only.
