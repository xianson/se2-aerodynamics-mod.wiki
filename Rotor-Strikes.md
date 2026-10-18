# Rotor Strikes

A spinning rotor or prop that hits something gets damaged, and it damages what it hit. This covers
[Helicopter Rotors](Helicopter-Rotors) (all sizes), the [Reversible Rotor](Reversible-Rotor) and
[Turboprop](Turboprops) props. Ramjets and rockets don't strike.

## What counts as a strike

- Any rotor turning above **3 % rpm** checks its disc many times a second for anything inside it.
- It notices **terrain, other ships, your own ship's blocks, and players**.
- It's a strike if the blade hits at **2 m/s or more**. Blade speed grows with rpm and with distance from the hub. At
  100 % rpm every rotor's tips move at 200 m/s.
- An obstacle that stays in the disc is hit again on every blade pass, many times a second.

## Damage to the blades

How much one strike hurts depends on **what** you hit and **how fast** the blade was moving there:

| Hit at full tip speed | Strikes to break the blades |
|---|---|
| **Rock / terrain** | **3** |
| Metal (a block) | 5 |
| A person | 20 |

- Damage grows with the **square** of blade speed. A brush at 30 % rpm is only a nick (about 3 %), and a touch at 5 %
  rpm is next to nothing.
- **Broken blades:** the rotor **stops dead**, gives **no thrust**, and shows only a stub (no blades, no blur).
- Blade damage is saved with the world.

## Repair: weld it

The blades are part of the block, so each strike also takes some of the **block's** health (half the blade wear, at
least 1 %). A broken rotor has lost at least half its health.

**Weld the block back to full integrity and the blades are whole again.**

If the world's rules don't allow damage to that block, its blades take no wear either.

## Damage to what you hit

| Target | Effect (at full tip speed) |
|---|---|
| **A block** (another ship's or your own) | Real damage. The 1.5 m rotor's tip takes about **16 %** of a block's health per strike, the 2.5 m rotor's about **45 %**, the Reversible Rotor's about 0.5 %. |
| **A player** | One strike in the outer three quarters of a full-speed disc **kills** (a normal death; the respawn screen says it was an accident). A disc barely turning (5 % rpm) only bruises, at most 5 % health. The player is also knocked away (up to 15 m/s). |
| **Terrain** | Damages the blades. The ground isn't dug up. |

Damage to blocks and players only happens where the world's rules allow it.

## What it does to your ship

- Every strike gives the ship a **real kick** at the strike point, against the blade's motion.
- When the blades break, the rotor's spin is dumped into the ship: **a helicopter that skims a hill gets thrown.**
  For example, a 1.5 m rotor at full rpm with a wall 0.3 m into its disc breaks its blades in a quarter of a second,
  then the ship takes the rotor's whole spin about the mast.
- The strike also loads the structure, mainly the **rotor's mount**. A hard strike can damage a thin mast.
- A strike on your own ship's blocks damages them, but doesn't push the ship (it's an internal force).

## Effects

Sparks at the strike point (and a burst of rock on terrain), a crunch that depends on what was hit, and a breaking
sound when the blades go.

## Avoiding strikes

- **Keep discs clear** of the hull, the tail, other rotors and props, and the landing gear.
- **Mind the ground:** check rotor and prop clearance with the gear down and with the suspension compressed on a hard
  landing.
- **Slow down near obstacles.** Lower rpm means far less damage.
- **Watch your crew.** A full-speed disc is lethal.
