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
- **Not enough rotor for a hover.** The world's gravity multiplier is 2, and with dampeners on the mod holds the ship
  up with real thrust (world setting *Honest dampeners*, on by default). So dampeners on or off, a hover needs thrust
  above **2x your weight**. Size the rotor for about 2.5x (it then hovers at 80 %). Turn *Honest dampeners* off for the
  game's own hold, where dampeners hover you on 1x.

How much anti-torque each rotor needs: [Helicopter Rotors](Helicopter-Rotors#how-much-anti-torque).

## I can't break Mach 1

Mach 1 is meant to be a wall. Check:

1. **Shape:** a blocky ship stalls out below Mach 1 whatever its thrust. You need a long, pointed, smooth body with a
   small frontal area.
2. **Thrust:** the sleekest test fighter needs jet thrust of about **1.6 times its weight at sea level**, or about
   **1.2 times at high altitude**.
3. **Wings:** thick, straight wings add a lot of wave drag near Mach 1. Thin, swept ones much less.
4. **Engines:** turboprops give nothing past Mach 0.75. Jets (vanilla atmospheric thrusters) are at their subsonic low
   at Mach 0.85 (85 %) and gain from ram air from there. Hydrogen thrusters and [solid rockets](Solid-Rocket-Motors)
   are flat with speed.
5. **Drag you forgot:** gear down, airbrakes open (is the parking brake on?), blocks sticking out.
6. **Sideslip** costs jet thrust at speed. Fly straight into the air.
7. **Climb or dive:** it's easier high up, and a shallow dive can push you through.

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
