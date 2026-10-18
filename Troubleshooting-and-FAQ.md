# Troubleshooting and FAQ

## Scripts not running

**What you see:** the mod's blocks are in the G menu, but ships fly exactly as before, rotors and ramjets do nothing
special, and there's no **Aerodynamics** section under pause menu > Settings > Mods.

**Why:** the game was started without **`-loadScripts`**, so it loaded the mod's blocks but none of its code.

**Fix:** Steam > Library > right-click Space Engineers 2 > Properties > General > Launch Options, add `-loadScripts`,
and restart the game. Full steps: [Getting Started](Getting-Started#1-add--loadscripts-to-the-launch-options).

## My helicopter spins or won't lift off

A main rotor twists the ship the other way (counter-clockwise seen from above). **You must counter it.**

- **It spins:** your anti-torque is too weak or missing. Add a [Reversible Rotor](Reversible-Rotor) on a tail boom,
  its axis **sideways** (horizontal, at right angles to the boom), and some gyros.
- **The rotor spins up but the ship won't leave the ground:** the controllability limiter is capping the rotor's thrust
  to what your ship can hold against its torque. With no anti-torque at all you get **no lift**. Add anti-torque (a
  longer tail arm is the cheapest way) or more gyros.
- **Spin-up:** give it about 6 seconds after switching it on. There's no lift below 60 % rpm.
- **Dampeners off means double gravity.** Space Engineers 2's world gravity multiplier is 2. With dampeners on, the game's gravity hold cancels your weight before that doubling, so hovering costs thrust equal to 1x your weight. With dampeners off there is no hold: you must out-thrust 2x your weight yourself. A helicopter that hovers at half its rotor with dampeners on can't climb with them off. Size the rotor for 2x weight (hover under about 40 % of its thrust with dampeners on) if you want to fly with dampeners off. (Vanilla behaviour, not a mod bug.)

How much anti-torque each rotor needs: [Helicopter Rotors](Helicopter-Rotors#how-much-anti-torque).

## I can't break Mach 1

Mach 1 is meant to be a wall. Check:

1. **Shape:** a blocky ship stalls out below Mach 1 whatever its thrust. You need a long, pointed, smooth body with a
   small frontal area.
2. **Thrust:** the sleekest test fighter needs jet thrust of about **2 times its weight at sea level**, or about
   **1.5 times at high altitude**.
3. **Engines:** turboprops give nothing past Mach 0.75. Jets (vanilla atmospheric thrusters) are at their weakest right
   at Mach 1 (76 %). Hydrogen thrusters and [solid rockets](Solid-Rocket-Motors) don't pinch.
4. **Drag you forgot:** gear down, airbrakes open (is the parking brake on?), blocks sticking out.
5. **Sideslip** costs jet thrust at speed. Fly straight into the air.
6. **Climb or dive:** it's easier high up, and a shallow dive can push you through.

More: [Speed and Engines](Speed-and-Engines#the-mach-wall).

## My turboprop looks blurry or flickery

That's intended. At speed the blades fade into a translucent **blur disc**, and a turboprop idles at 75 % rpm, so the
disc shows whenever it's on. While the rpm changes you may briefly see a stipple as the blades and disc cross-fade.

If the prop shows **only a stub and no blades** and gives no thrust, the blades are broken from a
[rotor strike](Rotor-Strikes). Weld the block back to full to repair them.

## Other common questions

**My ramjet gives no thrust.** It needs **Mach 0.5 or more**, hydrogen through conveyors, and the air coming straight
into the intake (within about 10°). Past that the inlet unstarts and needs 1.5 s of straight flight to relight.
[Ramjets](Ramjets)

**My solid rocket won't light / does nothing.** The segments must be the **same size** as the nozzle, stacked straight
on its **top face**, touching, unbroken. Use **Ignite** on the nozzle's terminal or toolbar. Your normal throttle never
fires it. [Solid Rocket Motors](Solid-Rocket-Motors)

**My solid rocket won't stop.** By design: once lit, it burns until empty.

**My VTOL loses lift in forward flight.** Atmospheric thrusters pointing down get the air from the side in fast
forward flight and drop to 60 % above 100-200 m/s. Let the wings take over, or slow down.
[Vanilla Thrusters in Atmosphere](Vanilla-Thrusters-in-Atmosphere#inlet-angle-jets-want-the-air-from-the-front)

**My ship flips around / won't fly straight.** The centre of mass is probably behind the wings, or the thrust is
lopsided. Thrust pushes where each thruster sits.

**Parts of my ship broke off in a turn.** You overloaded the structure. Fly smoother, build stronger joints, or raise
*Structural strength* in the settings (or turn off *Structural damage*). Welding repairs fatigue and wear.

**My huge ship handles strangely right after loading.** Very large ships build their drag table in the background for
up to about a minute. It's cached afterwards.

**I don't see the stall warning.** The stall and loss-of-control warnings are drawn by the **Orbital Mod's** flight HUD.
Without it they aren't shown.

**Where are the ducted fans / the 1x1 control surface / the 1x1 airbrake / the scoop?** They're no longer in the G
menu. Ships that already have them keep them.

**I loaded a world that used "Aerodynamics Mod Blocks".** That companion mod is now part of this one. Remove
"Aerodynamics Mod Blocks" from the world's mod list (Load > the world > Mods) before loading. Your ships keep their
blocks.

## Known issues

- **Single player and hosting only.** A remote multiplayer client sees the game's normal flight.
- **Block terminals** (control surface, gear, airbrake settings) work for the host and in single player only, and aren't
  toolbar actions (except Toggle Gear and Ignite).
- **A world setting you change in the menu is saved with the world's next save.**
- **English only.**
- **Early access:** a Space Engineers 2 update can break the mod until it's updated.

## Reporting a bug

1. Open a [GitHub issue](https://github.com/xianson/se2-aerodynamics-mod/issues).
2. Say what you did, what you expected, and what happened. A screenshot or a blueprint helps a lot.
3. **Attach your game log:** `%APPDATA%\SpaceEngineers2\Temp\Logs\` (the newest file). Paste
   `%APPDATA%\SpaceEngineers2\Temp\Logs` into the Windows Explorer address bar to get there. The mod's lines start with
   `[AERO`. Warnings and failures are always logged.
4. Mention your game version, the mod version, and any other mods you use.
