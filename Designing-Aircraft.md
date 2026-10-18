# Designing Aircraft

This page is for building a ship that flies well: one that holds its line, stays controllable, and goes as fast as you
want it to. It goes deeper than [How Flight Works](How-Flight-Works) and [Speed and Engines](Speed-and-Engines), so
read those first.

Everything here is what the mod actually works out. Where a real-world design rule **doesn't** apply in this mod, the
page says so.

## The one rule: balance

Every force acts **where it is made**, and turns the ship about its **centre of mass** (CoM):

| Force | Where it acts |
|---|---|
| Hull pressure and friction | On each exposed face of the hull |
| Wing lift and drag | At each detected wing's own lift point |
| Control surfaces, gear, airbrakes | At their own blocks |
| Thrust | At each thruster ([Off-centre thrust](Settings)) |

All the air's forces together act along one line. The point on that line nearest the CoM is the **centre of pressure**
(CoP).

- **CoP behind the CoM:** the ship points into the wind by itself, like a dart. **Stable.**
- **CoP ahead of the CoM:** the air turns the ship away from the wind. **Unstable.** Only your gyros, thrusters and
  surfaces keep it straight.
- **CoP on the CoM:** the air neither rights it nor flips it. **Neutral.**

The CoM is the game's. The mod reads it again every tick, so anything that moves it (fuel burning off, a wing shot away)
changes the balance at once.

## Offset thrust: balance your engines

**Offset thrust is core to this mod.** Each thruster pushes where it sits, so thrust is a force *and* a turn:

- **Balance thrust around the CoM.** In each direction you thrust, the engines' combined line should pass through the
  CoM. The build hints show it: the blue line is the thrust, the **amber arm** means it misses the CoM by 0.25 m or more.
- **Losing an engine on one side yaws you** (or pitches you, for engines above or below). Out of fuel, damaged, shot
  off: the other side's thrust now turns the ship. Engines close to the centreline cost less when one quits.
- **Gyros and control surfaces hold it only within their real authority.** The flight controller uses the thrusters
  themselves to steer as well, but it never adds torque your parts can't make. If the turn from lopsided thrust is more
  than they can hold, the ship turns anyway, and **CONTROL LIMIT** / **LOSS OF CONTROL** warn you first.
- **Centre of mass moves, thrust lines don't.** Fuel burning off or cargo moving shifts the CoM, so a balanced layout
  can drift out of balance in flight. Keep tanks near the CoM.
- The world setting *Off-centre thrust turns ships* ([Settings](Settings)) turns this off and gives the game's normal
  thrust at the CoM, but it also turns off the engines' Mach curves and steering by thrust.

## See it while you build: the build hints

With the **Orbital Mod** installed, holding a block to place while aiming at a ship shows the design hints. Without the
Orbital Mod you get none of this, and no stall or control warnings either.

**The wind comes from your camera.** The ship flies toward you. Look at its nose for straight flight. Look at the nose
from a little below to see it nose-up, or from the side to see it in a sideslip.

| You see | Meaning |
|---|---|
| **Yellow ring with a cross** | The centre of mass. |
| **Filled dot** | The CoP at **Mach 0.5**. |
| **Ring** | The CoP at **Mach 2**. A faint line joins the two. |
| Dot / ring colour | **Green** stable, **grey** neutral, **red** unstable. |
| **Blue line with an arrow** | The thrust along that way, through the centre of thrust. |
| **Amber arm** | The thrust line misses the CoM by 0.25 m or more. That much leverage turns the ship. |
| **O key** | Drag overlay: off / Mach 0.5 / Mach 2. The faces the air hits, green (little) to orange (most). |

Four boxes sit beside the game's speed and altitude readouts:

| Box | Shows |
|---|---|
| **TOP** | Top speed at full thrust along that way. |
| **T/W** | Thrust along that way (at Mach 0.5) over weight. |
| **M0.5 / M2** | The stability state (the one the **O** key's Mach shows), and the **margin**: how far the CoM sits ahead of the CoP, as a % of the ship's length. **+** is the stable side. This box can also say **flyable** (amber). |
| **L/D** | Lift over drag for the wind as you look. |

How the state is decided:

- **Neutral:** the CoP is within **5 %** of the ship's length of the CoM.
- **Stable:** outside that, and the air turns the ship back when it's yawed or pitched 2° off.
- **Flyable:** not stable, but its gyros and thrusters can hold it 5° off the wind at that speed.
- **Unstable:** neither.

Good to know:

- The hints work out the **whole ship**, including subgrids on rotors, hinges and pistons.
- They use **1.225 kg/m³** air. A vanilla planet's air at the surface is a little thinner (1.0 kg/m³ on the game's
  scale), so the real drag at ground level is a little lower than the hints assume.
- They count the **hull and the detected wings**. They leave out the control surfaces' own flap lift, the gear's drag
  and the airbrakes' drag.
- Static grids (stations, bases) get no hints.

**In the air**, the same boxes show the state and margin **at your current Mach**, live L/D, and (on the ship you fly)
STRUCT (structure load) and HEAT (hottest skin, K).

## Stability, axis by axis

### Pitch

- **Put the main wing at or a little behind the CoM.** A wing far ahead of the CoM moves the CoP forward.
- **A horizontal tail is a wing behind the CoM.** It's what pulls the CoP back. The farther back, the more leverage.
- **The tail always gets clean air.** The mod has no downwash from the wing onto the tail and no wake behind the
  fuselage. A tail right behind the wing works as well as one high up.
- **A canard is a wing ahead of the CoM.** It lifts ahead of the balance point, so it moves the CoP forward. It's fine
  for control, but it doesn't add stability.
- **Thrust above or below the CoM pitches the ship.** Engines high on the tail push the nose down.
- **Built-in incidence and camber count.** The mod reads a wing's tilt and curve from its cells. A flat-bottomed wing
  with a stepped-up top lifts at zero angle; a flat slab doesn't. (The built-in angle is capped at about 11°.)

### Yaw

- **Fins are wings too.** The mod finds wings in all three of the grid's planes, so a vertical fin gives side force
  like a wing gives lift. A fin behind the CoM is your weathervane.
- **Hull faces count as well.** Flat side area behind the CoM helps. A long, flat-sided nose far ahead of the CoM turns
  the ship away.
- **A fin above the CoM also rolls the ship** when it slips, because its side force acts above the balance point.
- **Sideslip costs engine thrust.** Jets lose thrust with the air from the side, and ramjets **unstart past 10°**
  ([Vanilla Thrusters in Atmosphere](Vanilla-Thrusters-in-Atmosphere#inlet-angle-jets-want-the-air-from-the-front),
  [Ramjets](Ramjets#the-inlet-keep-it-pointed-into-the-air)).

### Roll

Roll is the axis the air holds least.

- **No dihedral effect.** A wing's lift is always square to one of the grid's planes. A wing tilted up at the tips is
  read as flat pieces, and a sideslip doesn't change a flat wing's angle to the air. **Dihedral does nothing.**
- **One wing, one lift point.** Wing halves in one plane (through the fuselage or across a small gap) are joined into
  one wing, with one lift point near the middle. It doesn't right a bank by itself.
- **The flight controller holds the roll.** It uses your gyros, ailerons and thrusters. Put ailerons far out on the
  wings for leverage.

### The air damps rotation

- The hull resists turning. The resistance grows with airspeed and air density.
- Each wing meets the air at its own position, including the ship's own turning.
- There is **no scripted spin**: what a spinning ship does comes from those two things and from where its parts sit.

## Gyros and surfaces vs built-in stability

**A piloted ship in air is flown by one controller.** It flies the gyros, thrusters and control surfaces together
toward where you steer, and it knows the air's torque this instant. It never adds torque your parts couldn't make.

So an unstable ship **can** be flown, if its parts can hold it. Two things to know:

- **The air's torque grows with the square of your speed. Gyro torque doesn't.** A ship that's "flyable" at Mach 0.5 can
  run out of authority at Mach 1.5. Control surfaces get stronger with speed like the air does, but they do nothing at a
  hover.
- **The warnings are predictive.** Holding your commanded attitude, and the attitudes on the way there, needs:
  **90 %** of the available torque: **CONTROL LIMIT**. **100 %**: **LOSS OF CONTROL**. You get it before the ship
  departs ([How Flight Works](How-Flight-Works#hud-and-warnings)).

**Nobody at the controls** (you got out, an unpiloted drone): with dampeners on, the gyros, thrusters and surfaces only
damp the rotation. Nothing holds an attitude. With dampeners off, nothing at all. **Built-in stability is all an empty
ship has.**

**Control surfaces are small wings even at zero input.** They make lift from the airflow wherever they sit, so tail
surfaces add to the tail's stability as well as steering. See [Control Surfaces](Control-Surfaces).

## What moves the balance in flight

| Cause | What the mod does |
|---|---|
| **Hydrogen** | The mod weighs the fuel in hydrogen tanks: **1 kg per litre**. The game itself doesn't. A full tank far from the CoM moves the CoM as it drains. |
| **Solid rocket propellant** | Weighed the same way, and lost as it burns ([Solid Rocket Motors](Solid-Rocket-Motors)). |
| **Cargo and blocks** | Whatever the game counts as mass. The mod reads the CoM every tick. |
| **Landing gear** | Drag from the wheel (Cd 1.0), the strut (Cd 1.2) and the open bay (Cd 0.5), at the gear. Gear below the CoM pitches the nose down when it comes out. See [Landing Gear](Landing-Gear#drag). |
| **Airbrakes** | A flat plate (Cd 1.2) times how far open, at the block. Above the CoM: nose up. Below: nose down. Off-centre: yaw. See [Airbrakes](Airbrakes). |
| **Flaps / trim** | A control surface's *Flap / Trim* setting holds a fixed deflection: extra lift (and a pitch change) where it sits. |
| **Mach** | The CoP moves. See [Supersonic design](#supersonic-design). |
| **Ground effect** | Within about a wingspan of the ground, wings lift more and drag less: lift x1.27, induced drag x0.63 at a twentieth of a span up. |
| **Damage** | A destroyed wing cell takes its share of that wing's force the same frame. The wings are then found again from what's left, so a ship that lost one wing rolls. Lost mass moves the CoM too. |

### Stalling

A wing stalls past its stall angle: lift falls away and drag rises toward a flat plate's. The stall angle is the
wing's best lift (1.2) over its lift slope, so **long, slender wings stall at lower angles** than short, stubby ones.
Thick wings have less best lift.

| Wing (low speed) | Stalls at about |
|---|---|
| Aspect ratio 2 | 26° |
| Aspect ratio 4 | 18° |
| Aspect ratio 8 | 14° |
| Aspect ratio 4, thickness 25 % of the chord | 14° |

The **STALL** warning looks at the **whole ship's** lift, not one wing: the best lift within reach from 15° below to 60°
above where you fly. See [How Flight Works](How-Flight-Works#stalling).

## Wings: what the mod reads

| Feature | In this mod |
|---|---|
| **What counts as a wing** | A flat plate lying in one of the grid's planes: aspect ratio 1.5 or more (or 0.5 or more and at least 2 m²), at most half as thick as its chord. Nothing needs tagging. |
| **Thickness** | Up to **12 %** of the chord: full best lift (1.2). Thicker: less. 25 %: about 0.97. 50 %: about 0.52. |
| **Aspect ratio** (span² / area) | Higher: a steeper lift slope and **less induced drag**. |
| **Pieces of one wing** | Pieces in one plane, overlapping fore and aft and meeting along the span, fly as one wing with the tip-to-tip aspect ratio. |
| **Stacked wings** (biplanes) | Wings above each other, overlapping, rob each other of lift and add induced drag. |
| **Camber and incidence** | Read from the cells (see [Pitch](#pitch)). |
| **Profile drag** | Friction on both skins. |
| **Sweep** | Read from the planform. It only changes the Mach number the wing's lift "feels" (Mach x cos sweep). **No drag effect.** |

## Design checklist

1. **CoM first.** Put the heavy things (engines, tanks, cargo) where you want the CoM, then build the wing around it.
2. **Main wing at or slightly behind the CoM.** A tail far back. A fin behind the CoM.
3. **Tanks near the CoM.** Then burning fuel doesn't move it far. Check the hints with **full and empty** tanks.
4. **Thrust line through the CoM** in every direction you thrust. No amber arm in the hints, or one you meant. Check
   what one engine out on each side does: enough gyro and surface to hold it?
5. **Hints say stable** (green dot) with the nose toward you. Check a little nose-up and a little sideslip too.
6. **Going supersonic? The ring must be green as well.**
7. **Enough control at your top speed.** Gyros don't scale with speed; surfaces do. Fly it and watch for CONTROL LIMIT.
8. **Symmetry.** Airbrakes, gear and surfaces in mirrored pairs.
9. **Gear just behind the CoM**, and retract it after takeoff.

## Supersonic design

The Mach wall in this mod is three things at once:

1. **The hull's wave drag:** a multiplier on the hull's whole drag, set by how streamlined it is (next section).
2. **The hull's pressures change law.** Faces facing the air go from the subsonic law to the supersonic one
   (pressure ~ 2 x cos² of the face's angle to the air, and no pressure recovered at the tail). For a blocky hull the
   change runs from about Mach 0.6 to 1.2. A **sleek** hull holds its subsonic pressures from about Mach 0.8 to 1.6, then
   gives way fully by **Mach 3**.
3. **Jets are at their weakest:** 76 % at Mach 1 ([details](Vanilla-Thrusters-in-Atmosphere)).

What that adds up to, from the mod's own bench: the sleek F-6 test fighter against a plain box of the same frontal area.
The numbers are each one's drag coefficient as a multiple of its own at Mach 0.6.

| Mach | F-6 (sleek) | Box (blocky) |
|---|---|---|
| 0.8 | x1.00 | x1.7 |
| 0.9 | x1.06 | x3.4 |
| **1.0** | **x1.12** | **x5.1** |
| 1.2 | x1.03 | x5.3 |
| 1.5 | x1.00 | x4.4 |
| 2.0 | x1.51 | x3.6 |
| 2.4 | x2.56 | |
| 3.0 | **x3.58** | x2.9 |

- The sleek hull's wall is a **sharp, low peak right at Mach 1**, gone by Mach 1.3.
- The box's wall is **five times** its subsonic drag and falls off slowly. On the thrust that takes the F-6 through
  Mach 1, the box stalls out at **Mach 0.5**.
- **Past Mach 1.7 even a sleek hull's drag climbs again**, to 3.6 times by Mach 3, as its pressures move over to the
  supersonic law. Mach 2-3 is a second wall: slower to build than Mach 1's, but higher.

### Streamlining: how the mod scores your shape

The mod gives your hull **one streamlining score per flight direction**: its subsonic drag over the drag of a flat wall
the size of its frontal area.

| Drag on the frontal area | Streamlining | Wave drag peak |
|---|---|---|
| 0.88 (a block face-on) or more | 0 | **x3.2** at Mach 1.05, falls slowly |
| about 0.70 | 0.33 | x2.5 at Mach 1.05 |
| about 0.62 | 0.5 | x2.2 at Mach 1.05 |
| about 0.48 | 0.75 | x1.7 at Mach 1.03 |
| **0.35 (a fine nose of about 2:1) or less** | **1** | **x1.12 at Mach 1.0**, gone by Mach 1.4 |

The wave drag also starts later on a sleek hull (Mach 0.8 against 0.7).

**What lowers your score's drag figure:**

- **Slopes, not steps.** Slope blocks are read as smooth slopes. Each step of a staircase of big blocks is a flat face
  to the air. Nose shapes on the same 4 x 4 m body (bench, drag on the 16 m² front):

  | Nose | Drag on the front |
  |---|---|
  | Flat | 0.98 |
  | 45° in 1 m steps | 0.49 |
  | 45° slope | 0.38 |
  | 2:1 slope | 0.35 |
  | 4:1 slope | 0.22 |

  A face takes pressure as cos² of its angle to the air: a 45° face about half a flat wall's, 2:1 about a fifth, 4:1
  about a sixteenth.
- **A gently tapered tail.** Where the hull narrows behind by **less than about 18°** (fading out by 30°), the air stays
  attached and pushes the hull forward again. A flat back, a step or a blunt tail drags. This counts below Mach 1 and,
  on a sleek hull, up to Mach 1.6.
- **Nothing blunt sticking out.** One score covers the **whole hull**, and the wave drag multiplies the **whole hull's
  drag**. One flat-faced block in the wind lowers the score, and raises the Mach wall for the entire ship.
- **Hide things behind other things.** Faces in the shadow of other parts, seen from the air, take no pressure.
- **Engine intakes are open.** The intakes and exhausts of atmospheric thrusters and ramjets are flow-through, not
  walls. So is a cowling up to 3 m in front of or behind the engine.
- **A small frontal area for your weight.** Drag scales with it. Friction is the floor of a sleek hull's drag, and it
  falls a little per m² on longer ships.

### What doesn't matter in this mod

| Real-world idea | Here |
|---|---|
| **Area rule** (pinching the body at the wings) | **Not modelled.** The wave drag is one multiplier on the whole hull. Shape the nose, the tail and what sticks out instead. |
| **Swept wings for less drag** | **No effect on drag.** Wings have no wave drag of their own. Sweep only delays the Mach changes to a wing's lift. |
| **Thin wings for less wave drag** | Thin wings help for other reasons: their front and tip edges are hull faces (less frontal area), and thick wings lose best lift. |
| **Dihedral** | Not modelled (see [Roll](#roll)). |
| **Wing twist, winglets** | Not modelled. Each wing has one angle to the air; aspect ratio is span² / area. |
| **Tail blanking, downwash on the tail** | Not modelled. |
| **Prop wash over the wings** | Not modelled. |

### The centre of pressure moves past Mach 1

Three things shift it:

- **The hull's pressures change law** (above), which moves where the hull's force acts.
- **Wing lift changes with Mach.** A wing's lift slope rises toward Mach 1, then falls past it. When the front and rear
  wings change by different amounts, the CoP moves.
- **Each wing's lift point slides along its chord** by up to **22 % of the chord**, from Mach 0.7 to 1.3 (of the speed
  across its leading edge).

On the F-6, a little nose-up in dense air, the CoP sits furthest forward near **Mach 0.9** and moves about **0.7 m
back** by **Mach 3**. Your ship will differ: **check both the dot (Mach 0.5) and the ring (Mach 2)** in the hints, and
keep both green.

### Engines

| Speed | Engine | Key numbers |
|---|---|---|
| To Mach 0.6 | [Turboprop](Turboprops) | Fades from Mach 0.6, gone at 0.75. |
| Mach 0.6-2 | Atmospheric thrusters (jets) | 76 % at Mach 1, **180 % at Mach 1.7**, gone at Mach 2.8. Full thrust in air of 0.8 kg/m³ or more, a third at 0.4, none at 0.2. |
| Mach 2-6 | [Ramjet](Ramjets) | Nothing below Mach 0.5, 100 % at Mach 2.5, **105 % at Mach 3**. Thrust x the air density (in kg/m³, at most x1.25). Unstarts past 10° off the airflow. |
| Anywhere | Hydrogen, ion, [solid rockets](Solid-Rocket-Motors) | Flat with speed. |

Jets hand over to ramjets at about **Mach 1.9-2.0**. More: [Speed and Engines](Speed-and-Engines).

### Altitude

The F-6 on the bench, level flight, thrust as static jet thrust over weight:

| Air | T/W to break Mach 1 | Then reaches |
|---|---|---|
| 1.225 kg/m³ | 1.94 | Mach 1.62 (Mach 1.74 on T/W 2.5) |
| 0.8 kg/m³ | 1.15 | |
| 0.4 kg/m³ (speed of sound 298 m/s) | 1.46 | Mach 1.62 (Mach 1.64 on T/W 1.5) |

- **Thin air cuts drag faster than it cuts jet thrust**, down to 0.8 kg/m³ where jets still have full thrust. Below
  that the jets fade too, but at 0.4 kg/m³ you still need less than in dense air.
- Mach 1 comes at a **lower speed** in thin, cold air.
- A vanilla planet's surface air is 1.0 kg/m³, between the first two rows.

### Heat

Fast flight heats the hull. The rules that matter for design:

- **A skin heats toward the air's total temperature and never past it:** the air temperature plus speed² / 2010
  (in K, speed in m/s). It also radiates heat away, so it stays below.

  | Flight | Total temperature |
  |---|---|
  | Mach 2, 1.225 kg/m³ | 519 K |
  | Mach 2.5, 1.225 kg/m³ | 648 K |
  | Mach 3, 1.225 kg/m³ | 807 K |
  | Mach 3, 0.4 kg/m³ | 619 K |
  | Mach 4, 0.4 kg/m³ | 928 K |
  | Mach 5, 0.4 kg/m³ | 1326 K |

- **What each kind of block takes:**

  | Block | Weakens from | Down to 5 % strength at | Burns from |
  |---|---|---|---|
  | Armour, detailing | 650 K | 1250 K | 1450 K |
  | Functional blocks | 600 K | 1100 K | 1050 K |
  | Heat shields | 1300 K | 2300 K | 2500 K |
  | Atmospheric thrusters | 800 K | 1400 K | 1500 K |
  | Hydrogen thrusters | 1000 K | 1800 K | 2000 K |
  | Ion thrusters; mounts (gyros, gear, hinges, rotors, control surfaces, airbrakes) | 650 K | 1200 K | 1300 K |

  A burning block loses **8 % of its health a second per 100 K** over its limit.
- So: in dense air, functional blocks can start to weaken from about **Mach 2.3** and armour from about **Mach 2.5**.
  Nothing can burn below about **Mach 3.6** in dense air, or **Mach 4.3** at 0.4 kg/m³ (functional blocks burn first).
- **Sharp noses and thin edges heat fastest.** The heat flowing in goes as 1 / √(the local radius of the shape). A
  needle nose and a knife-edge wing heat much faster than a broad, blunt face. That's the trade against drag: a fine
  nose is good for drag and bad for heat.
- **Fly fast, fly high.** The same Mach in thin, cold air means a lower total temperature and less heat flowing in.
- The plasma glow from Mach 2 is the visual effect. See [How Flight Works](How-Flight-Works#heat-and-re-entry).

## Worked examples

These are layouts that follow the rules above. The figures quoted are from the mod's bench or its block ratings; your
ship's own numbers will differ. Build, then read the hints.

### 1. A stable subsonic cargo plane

**Role:** heavy lift, long range, short strips. Cruise below Mach 0.6.

- **Fuselage:** a long box. A sloped nose (45° or finer) and a tail that narrows gently, by less than 18°. No flat back.
- **Wing:** one straight wing through the fuselage, a little behind the CoM, aspect ratio around 6-8. Keep it thin: at
  most 12 % of its chord thick for full best lift (on large blocks, a 2.5 m thick wing needs a 21 m chord for that).
- **Mass:** cargo containers and hydrogen tanks clustered over the wing, around the CoM.
- **Engines:** [turboprops](Turboprops) on the wing, their thrust line close to the CoM's height.
- **Tail:** a horizontal tail and a vertical fin as far back as the fuselage allows.
- **Surfaces:** ailerons far out on the wing (Roll only), elevator (Pitch), rudder (Yaw). Inboard flaps with all axes
  off and *Flap / Trim* 15-30° for landing; set back to 0 for cruise.
- **Gear:** mains just behind the CoM, a nose wheel far forward.
- **Check:** green dot, margin **+5 % or more**, with tanks full and empty. Gear down and flaps out shouldn't turn it red.

### 2. A Mach 1.6 fighter

**Role:** break Mach 1 in level flight and cruise supersonic on jets. The mod's own F-6 test fighter is this kind of
ship: 43 t, small blocks, streamlining 1.0 nose-first.

- **Nose:** a long slope of 2:1 or finer. Nothing flat facing forward. Fair the cockpit in with slopes.
- **Body:** a small frontal area for the weight. Slopes, not steps. Taper the tail.
- **Engines:** atmospheric thrusters in the tail, lined up with the direction of flight. Their intakes are open, so a
  cowling in front of them costs nothing. Static jet thrust **about 2x the weight** in dense air, **1.5x** at
  0.4 kg/m³.
- **Wings:** thin, low aspect ratio is fine. Ailerons out at the tips.
- **Tail:** fins and a horizontal tail far back. They must keep the **ring (Mach 2) green**, not just the dot.
- **Control:** strong gyros, and surfaces. The air's push (dynamic pressure) at Mach 1.6 is about ten times what it
  is at Mach 0.5, and gyro torque doesn't grow with it.
- **Flying it:** gear up, airbrakes shut. Climb first. If it sticks at Mach 0.95-1.0, a shallow dive or a short
  [solid rocket](Solid-Rocket-Motors) burn gets you through, and then the jets' ram rise holds you there.

### 3. A Mach 3 ramjet interceptor

**Role:** fast, high dash. Jets or rockets to get there, ramjets to stay there.

- **Shape:** as the fighter, but stricter: a long, fine nose, nothing sticking out. Above Mach 1.7 the drag climbs
  again (3.6x by Mach 3 on the F-6), so every bit of frontal area costs.
- **Boost:** atmospheric thrusters to about Mach 2, or solid rockets. Ramjets give **nothing below Mach 0.5** and take
  over from about Mach 1.9-2.0.
- **Ramjets:** lined up with the flight path, not just the nose. Past **10°** off the airflow they unstart, and need
  1.5 s of straight flight to relight. Fly smooth, no hard sideslip.
- **How much thrust:** the F-6's hull at Mach 3 has about **18 MN** of drag in 1.225 kg/m³ air, about **4.5 MN** at
  0.4 kg/m³. One 2.5 m ramjet gives 2.27 MN x 1.05 x 0.4, about **0.95 MN** there. So that hull needs about five
  of them up high.
- **Altitude:** cruise in thin air. At Mach 3 and 0.4 kg/m³ the skin can't pass **619 K**: under armour's 650 K
  (functional blocks, from 600 K, weaken a little). In dense air at Mach 3 it heads toward **807 K**, and armour and
  functional blocks lose strength.
- **Nose and edges:** the sharpest parts heat fastest. Keep functional blocks back from the nose and leading edges.
  Heat shields (blocks with "HeatShield" in their name) at the nose if you push past Mach 3.6.
- **Stability:** keep the **ring green**. Check the hints from the front and from a little below.
- **Hydrogen:** the tanks feed the ramjets and weigh 1 kg per litre. Put them around the CoM.

## Common failures and fixes

| Symptom | Likely cause | Fix |
|---|---|---|
| **Flips around** as it speeds up | CoP ahead of the CoM | Move weight forward, or the wing back, or add tail. Read the margin. |
| **Fine when full, unstable when empty** | Tanks far from the CoM | Move tanks to the CoM. Check the hints at both ends. |
| **Flies until you get out** | It's "flyable", not stable | An empty ship only damps rotation. Make it green. |
| **Wallows in roll, won't level its wings** | No roll stability in this mod | Ailerons far out, enough gyros. Dihedral won't help. |
| **Yaws away in a slip** | Too little fin behind the CoM, or a long flat nose | Bigger fin, farther back. Slope the nose's sides. |
| **Pitches down when the gear comes out** | Gear drag below the CoM | Expected. Trim, or use less gear drag. |
| **Noses up or down when the airbrakes open** | Airbrakes above or below the CoM | Move them level with the CoM, in pairs. |
| **Pitches as you throttle up** | Thrust line misses the CoM | Line the engines up. Watch for the amber arm. |
| **Stuck below Mach 1** | Blocky shape, or not enough thrust | Fine sloped nose, no flat faces, nothing sticking out. T/W about 2 in dense air. Climb. |
| **Breaks Mach 1, then tumbles** | CoP moves forward past the CoM at that Mach | Get the ring (Mach 2) green too: more tail, CoM forward. |
| **CONTROL LIMIT at high speed** | The air's torque outgrows the gyros | More stability (less to fight), more control surface. |
| **Ramjets cut out in turns** | Inlet past 10° off the airflow | Smoother turns. Align the ramjets with the flight path. |
| **Nose blocks burn at Mach 3** | Dense air, sharp nose | Climb, heat shields at the nose, functional blocks further back. |
| **Rolls after taking damage** | A wing lost on one side | Expected. Land, weld. |
| **Stalls early** | Thick or slender wings at a high angle | Thinner wing (12 % of the chord or less), more wing area, more speed. |
