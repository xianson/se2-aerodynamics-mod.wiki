# Settings

Everything in the mod can be tuned or switched off.

## Where to find them

In a world: pause menu > **Settings** > **Mods** tab > section **Aerodynamics**.

- The **Mods** tab only exists **inside a world** (mods don't run in the main menu). It's shared with other mods that
  use it, such as the Orbital Mod.
- Each group shows its everyday settings. More are under a collapsed **Advanced** part, and each group has a **Reset to
  defaults** button.
- **World settings** (flight model, structure, heat, performance, quick launch) are the same for everyone in the world and are saved
  **with the world**. Only the host, or you in single player, can change them. A change is written into the save the
  next time the world is saved.
- **Client settings** (HUD, feel and audio, visual effects, controls) are your own, on your PC.
- A world setting the host has fixed in their settings file shows as **locked**.

## World settings

### Flight model

| Setting | Default | What it does |
|---|---|---|
| **Aerodynamics** | On | The whole mod's physics. Off gives you the game's normal flight. Turning it back on rebuilds every ship's air model. |
| **Drag strength** | 1× | Multiplies drag (0-10). |
| **Lift strength** | 1× | Multiplies lift from wings, control surfaces and the hull (0-10). |
| **Off-centre thrust turns ships** | On | Thrusters push where they sit, and the flight controller steers with them. Off gives the game's normal thrust (applied at the centre of mass, no Mach curve, no inlet angle). |
| **Gyro strength** | 0.25× | Every gyro's torque (0.05-1; 1 is vanilla). Weaker gyros let the air, control surfaces and off-centre thrust matter. |
| **Wind** | On | The game's wind moves the air you fly through. |
| **Hinge control surfaces** | Off | Drive vanilla hinges carrying flaps as control surfaces on piloted ships. |

Under **Advanced**:

- **Honest dampeners** (on): dampeners hold the ship up with real thrust against the gravity it feels (the world's
  gravity multiplier, 2, included), within the thrusters' maximum. A hover then needs thrust for twice the planet
  weight, and super dampeners brake with real thrust. Off: the game's own dampeners, which hover on one weight of thrust.
- **Gyro saturation** (on): gyros held hard in one direction fill up and fade to a quarter of their torque, and recover
  when eased off. **Gyro momentum capacity** (15 s) sets how long a full-torque hold takes to fill them.

### Structure and damage

| Setting | Default | What it does |
|---|---|---|
| **Structural loads** | On | Work out the loads in the structure (and the hull's heating) in the background. |
| **Structural damage** | On | Overloaded joints of a ship a player flies wear and break. AI ships and wrecks never do. |
| **Structural strength** | 7× | Every block's strength. At 7 a small-block airliner yields near 3 g; a light large-block plane near 8 g. |
| **Metal fatigue** | On | Hard flying slowly tires joints even below their limit. Welding repairs it. |
| **Slow tearing** | On | Large broken-off pieces tear loose over a moment instead of vanishing at once. |
| **Permanent bends** | On | An overloaded joint that holds stays bent. |
| **Dents** | On | Overloaded armour dents as its joints wear. |
| **Cracks run across the break** | On | A failing section cracks across over a fraction of a second, instead of all at once. |
| **Jagged break lines** | On | Breaks step around blocks instead of being ruler-straight. |

### Re-entry heat

| Setting | Default | What it does |
|---|---|---|
| **Re-entry heating** | 1× | How much the air heats the hull (0-10). |
| **Heat damage** | On | Blocks hotter than they can take lose health. |
| **Scorch marks** | On | Hot spots leave burn marks on the hull. |

### Performance (host)

All of these are under **Advanced** (see below).

### Quick launch

| Setting | Default | What it does |
|---|---|---|
| **Quick launch in creative** | On | In creative, seated in a cockpit, the quick launch key (Ctrl + T) lifts the ship over the ground, turns it level and sends it along its nose. Never in survival. |
| **Launch altitude** | 1000 m | How high over the ground (100-5000). |

## Client settings (your PC)

### HUD

| Setting | Default | What it does |
|---|---|---|
| **Stall warning** | On | STALL / amber warning from the whole ship's lift (drawn by the Orbital Mod's HUD). |
| **Loss-of-control warning** | On | CONTROL LIMIT / LOSS OF CONTROL, predicted (drawn by the Orbital Mod's HUD). |
| **Mach in speed readout** | Off | Adds Mach to the game's speed readout, for example `312 m/s · M 0.92`. |
| **Game's own stall text** | Off | The game's big red stall text. It ignores wing lift, so it's hidden by default. |

### Feel and audio

| Setting | Default | What it does |
|---|---|---|
| **Airframe creaks** | On | Creaks and groans as the structure is loaded, and cracks when blocks break. |
| **Creak volume** | 1× | 0-2. |
| **Load shake** | On | The cockpit shakes with structural load, with a jolt when a block breaks. |
| **Load shake strength** | 1× | 0-5. |

### Visual effects

| Setting | Default | What it does |
|---|---|---|
| **Aero visual effects** | On | Master switch for every aero effect. |
| **Re-entry plasma** | On | Plasma over the hull at high Mach. |
| **Transonic vapour** | On | Vapour along the hull's edges near Mach 1. |
| **Wingtip trails** | On | Vapour trails from the wing tips. |
| **Plasma glow light** | On | The plasma lights up the hull. |
| **Smoke from breaks** | On | Smoke and debris where the structure breaks. |

### Effects quality

| Setting | Default | What it does |
|---|---|---|
| **Ships with effects** | 4 | How many ships (nearest first) show flight effects at once (1-32). |
| **Effect distance** | 4000 m | Ships further away show no flight effects. |

### Controls

| Setting | Default | What it does |
|---|---|---|
| **Quick launch key** | T | A letter, or Off. |
| **Quick launch modifier** | Ctrl | Held with the key: None, Ctrl, Shift or Alt. |

---

## Advanced (for server admins)

### The settings files

The same settings live in two text files, re-read about every 2 seconds while you play:

| File | What |
|---|---|
| `%APPDATA%\SpaceEngineers2\ModSettings\AerodynamicsMod.world.cfg` | **Host overrides.** Created by the mod with every line commented out. Uncomment a line to **force** that world setting: it wins over the world's save and shows as locked in the menu. |
| `%APPDATA%\SpaceEngineers2\ModSettings\AerodynamicsMod.client.cfg` | Your client settings, with descriptions. |

Format: `name = value`, `#` starts a comment, switches are `true` / `false`. Example:

```
Structure.Strength = 10
Structure.Damage = false
```

Settings marked **rebuild** below make every ship rebuild its air model (a few seconds on big ships).

### Every world setting

**Flight model**

| Name | Menu label | Default | Range | What it does |
|---|---|---|---|---|
| `Aero.Enabled` | Aerodynamics | true | | The whole simulation. Off = the game's own flight. |
| `Aero.DragMultiplier` | Drag strength | 1 | 0-10 | Drag x this. |
| `Aero.LiftMultiplier` | Lift strength | 1 | 0-10 | Lift x this. |
| `Aero.ThrustTorque` | Off-centre thrust turns ships | true | | Thrust at each thruster, attitude steering by thrust, the Jet curve and the inlet angle. |
| `Weather.Wind` | Wind | true | | The game's wind in the air model. |
| `Control.HingeSurfaces` | Hinge control surfaces | 0 | 0-1 | 0 off, 1 every hinge on a piloted grid. |
| `Control.HingeMaxDeflection` | Hinge flap travel | 20° | 1-60 | Hinge surfaces' travel at full input. |
| `Model.LargeGridCellScale` | Hull detail (large grid) | 2 | 1-4 | Hull resolution: 1 = 0.25 m (finest, slowest), 2 = 0.5 m, 3 = 0.75 m, 4 = 1 m. **Rebuild.** |
| `Aero.GroundEffect` | Ground effect | true | | More lift and less drag near the ground. |
| `Aero.UpperAtmosphere` | Thin upper air | true | | Air thins smoothly past the atmosphere's edge. Off = the game's hard edge. |
| `Control.ThrustTurnRate` | Thruster steering max turn rate | 0.8 rad/s | 0.1-3 | The fastest turn thruster steering asks for. |
| `Gyros.TorqueScale` | Gyro strength | 0.25 | 0.05-1 | Every gyro's torque x this. |
| `Physics.HonestDampeners` | Honest dampeners | true | | The dampeners' gravity hold and braking use real thrust. Off = the game's own dampeners. |
| `Gyros.Saturation` | Gyro saturation | true | | Gyros fill up and fade under a steady load. |
| `Gyros.SaturationSeconds` | Gyro momentum capacity | 15 s | 2-120 | Seconds of full torque one way before they're full (they fade from half). |

**Structure and damage**

| Name | Menu label | Default | Range | What it does |
|---|---|---|---|---|
| `Structure.Loads` | Structural loads | true | | Compute structural loads and hull heat. |
| `Structure.Damage` | Structural damage | true | | Wear and breakage on player-flown ships. |
| `Structure.Strength` | Structural strength | 7 | 0.1-100 | Every block's strength x this. |
| `Structure.Fatigue` | Metal fatigue | true | | Fatigue below the yield. |
| `Structure.Tear` | Slow tearing | true | | Big pieces tear loose over `Structure.TearSeconds`. |
| `Structure.Bends` | Permanent bends | true | | Joints past their yield stay bent. |
| `Structure.Dents` | Dents | true | | Overloaded armour dents. |
| `Structure.Crack` | Cracks run across the break | true | | Cracks run over `Structure.CrackSeconds`. |
| `Structure.Jagged` | Jagged break lines | true | | Breaks step around blocks. |
| `Structure.SplitBlocks` | Split broken blocks | true | | A failed joint breaks only its block's pieces on the failing side. |
| `Structure.BySection` | Fail whole sections | true | | A weak neck fails across its whole section at once. Off = block by block. |
| `Structure.MountJoints` | Joints by mount points | false | | Full strength only where mount points mate. **Rebuild.** |
| `Structure.TouchingShare` | Touching face strength | 0.75 | 0-1 | With MountJoints: strength of faces that only touch. **Rebuild.** |
| `Structure.CrackSeconds` | Crack run time | 0.3 s | 0.05-3 | How long a crack takes to cross a section. |
| `Structure.JaggedShare` | Break line roughness | 0.4 | 0-1 | How rough jagged breaks are. |
| `Structure.CrushUtil` | Crush load | 2 | 1.05-10 | Above this the squashed side is crushed; below, it crumples and stays as a stub. |
| `Structure.CrumpleDepth` | Hinge crumple depth | 0.15 m | 0-0.25 | How far a crumpling hinge folds in. |
| `Structure.CrackSmokes` | Smoke puffs per crack | 3 | 1-10 | Smoke puffs along a crack. |
| `Structure.ThrustLoads` | Engine mount loads | true | | Engine thrust loads the structure (mounts can break). |
| `Structure.EntryLoads` | Re-entry braking loads | true | | Orbital Mod railed re-entries load the structure (up to ~5 g). |
| `Structure.GyroLoads` | Gyro loads | true | | Gyro torque loads the structure. |
| `Structure.ComponentLoads` | Component loads at their blocks | true | | Control surfaces, airbrakes, gear and intakes load their own blocks. |
| `Structure.Contacts` | Impact and landing loads | true | | Collisions and touchdowns load the structure. |
| `Structure.GearSturdiness` | Landing gear sturdiness | 1 | 0-5 | Landing gear's share of touchdown loads x this (higher = sturdier gear). |
| `Control.RespectStructure` | Protective autopilot | true | | The flight controller never overstresses the ship. |
| `Structure.BreakAt` | Wear-through load | 1.5 | 1.05-10 | At this many times its yield a joint loses `WearRate` health per second. |
| `Structure.WearRate` | Wear rate | 0.45 /s | 0-100 | Health lost per second at `BreakAt`. |
| `Structure.SnapUtil` | Instant snap load | 2.75 | 1.05-100 | A joint snaps at once at this many times its intact yield. |
| `Structure.FatigueRate` | Fatigue speed | 0.005 /s | 0-1 | Fatigue at the yield (a tenth in 20 s; ~5 min at 70 %). |
| `Structure.EnduranceUtil` | Fatigue-free load | 0.5 | 0-1 | Joints below this share of their yield never tire. |
| `Structure.CompressionFatigueShare` | Compression fatigue (solid members) | 0.2 | 0-1 | Fatigue from compression in stocky members. |
| `Structure.BucklingFatigueShare` | Compression fatigue (buckling walls) | 1 | 0-1 | Fatigue from compression in thin walls. |
| `Structure.TearSeconds` | Tear duration | 1.2 s | 0.1-10 | How long a big piece takes to tear loose. |
| `Structure.TearMinMass` | Slow-tear minimum mass | 2000 kg | 0-10,000,000 | Lighter pieces pop off at once. |
| `Structure.TearAnchors` | Tear anchor points | 6 | 3-8 | Points a tearing piece hangs from. |
| `Structure.TearPeelFirst` | Tear peel start | 0.35 | 0.05-1 | When the first anchor lets go, as a share of the tear time. |
| `Structure.BendPerUtil` | Bend amount | 0.05 rad | 0-1 | How much a joint bends per unit of overload. |
| `Structure.BendMax` | Maximum bend | 0.3 m | 0-1 | The most any point is bent. |
| `Structure.BendMaxBlocks` | Largest bendable part | 300 | 1-5000 | Parts bigger than this aren't bent. |
| `Structure.HingeToCompression` | Bends fold at the pushed side | 1 | 0-1 | Where a bend pivots (1 = the squashed edge, 0 = the centre). |
| `Structure.TearHold` | (files only) | 6 g | 0-50 | How hard a tearing piece is held at first. |

**Re-entry heat**

| Name | Menu label | Default | Range | What it does |
|---|---|---|---|---|
| `Heat.Multiplier` | Re-entry heating | 1 | 0-10 | Hull heating x this. |
| `Heat.Damage` | Heat damage | true | | Overheated blocks lose health. |
| `Heat.Scorch` | Scorch marks | true | | Burn marks where it got hot. |
| `Entry.OnsetMach` | Heating starts at Mach | 2 | 0.5-25 | Must stay under `Entry.FullMach`. |
| `Entry.FullMach` | Full heating at Mach | 2.506 | 0.6-30 | Must stay over `Entry.OnsetMach`. |
| `Entry.HeatLag` | Heat-up / cool-down time | 2 s | 0.05-30 | How fast the hull heats and cools. |
| `Heat.ScorchSpots` | Scorch marks per ship | 4 | 0-16 | The most scorch marks per ship. |

**Quick launch**

| Name | Menu label | Default | Range | What it does |
|---|---|---|---|---|
| `QuickLaunch.Creative` | Quick launch in creative | true | | The creative quick launch key works in this world. |
| `QuickLaunch.AltitudeM` | Launch altitude | 1000 m | 100-5000 | Height over the ground. Never lower than the ship is. |
| `QuickLaunch.SpeedMps` | Launch speed (0: cruise) | 0 m/s | 0-1000 | Speed along the nose. 0 = the ship's cruise speed (its top speed at 3/4 throttle; 150 m/s if it has none). |

**Performance (host)**

| Name | Menu label | Default | Range | What it does |
|---|---|---|---|---|
| `Perf.FrameBudgetMs` | Aero time budget per frame | 1 ms | 0.1-16 | Past it, unpiloted ships wait a few frames. Piloted and fast ships are exempt. |
| `Perf.Workers` | Background threads | 2 | 1-16 | Cores for hull and force-table builds. |
| `Perf.TableCache` | Reuse force tables | true | | Cache built tables on disk (`%TEMP%\AeroMod\tables`). |
| `Perf.TableCacheMB` | Force-table cache size | 256 MB | 16-4096 | Least recently used tables are dropped first. |
| `Perf.LocalUpdates` | Partial hull updates | true | | Update only the changed part of a hull. |
| `Structure.Rate` | Structure updates per second | 4 Hz | 1-20 | Structure evaluations per second for a player's ship. |
| `Perf.ChunksPerUpdate` | (files only) | 8 | 1-64 | Hull chunks updated per pass. |
| `Perf.MinSpeedForUpdates` | (files only) | 10 m/s | 0-1000 | Below this a damaged hull waits before updating. |
| `Perf.QuietBeforeFullRebuild` | (files only) | 5 s | 0.5-120 | Quiet time before a clean-up rebuild. |

### Every client setting

| Name | Menu label | Default | Range |
|---|---|---|---|
| `Hud.StallWarning` | Stall warning | true | |
| `Hud.Loac` | Loss-of-control warning | true | |
| `Hud.Mach` | Mach in speed readout | false | |
| `Hud.GameStallWarning` | Game's own stall text | false | |
| `Feel.Creaks` | Airframe creaks | true | |
| `Feel.CreakVolume` | Creak volume | 1 | 0-2 |
| `Feel.Shake` | Load shake | true | |
| `Feel.ShakeScale` | Load shake strength | 1 | 0-5 |
| `Feel.CreakFrom` | Creaks start at load | 0.6 | 0.3-1 |
| `Fx.Effects` | Aero visual effects | true | |
| `Fx.FlightField` | Full flight effects | true | (off: the older single nose plasma only) |
| `Fx.Plasma` | Re-entry plasma | true | |
| `Fx.Vapour` | Transonic vapour | true | |
| `Fx.Tips` | Wingtip trails | true | |
| `Fx.SpotLight` | Plasma glow light | true | |
| `Fx.TornSmoke` | Smoke from breaks | true | |
| `Fx.TornSmokeSeconds` | Break smoke duration | 4 s | 0.5-20 |
| `Fx.VapourCone` | Vapour cone (experimental) | false | |
| `Fx.Brightness` | Plasma brightness | 1 | 0-3 |
| `Fx.ScorchVisible` | Show scorch marks | true | (off stops new marks only) |
| `Fx.ThrusterFlamesFollow` | Thruster flames show attitude thrust | true | |
| `Fx.DebrisScale` | Break debris amount | 1 | 0-3 |
| `Debris.Drag` | Debris drag | true | (loose chips slow in the air) |
| `Debris.DragScale` | Debris drag strength | 0.4 | 0-10 |
| `Fx.MaxGrids` | Ships with effects | 4 | 1-32 |
| `Fx.Range` | Effect distance | 4000 m | 100-50000 |
| `Fx.SpawnPerTick` | Effect build-up speed | 48 | 1-200 |
| `QuickLaunch.Key` | Quick launch key | 20 (T) | 0-26 (0 off, 1-26 A-Z) |
| `QuickLaunch.Modifier` | Quick launch modifier | 1 (Ctrl) | 0-3 (none, Ctrl, Shift, Alt) |

### Other notes for admins

- **Multiplayer:** Space Engineers 2 (2.4) runs the server inside the host's game. The mod works in **single player
  and for the host**. Remote clients see the game's normal flight.
- **Performance:** small and medium ships cost little, and parked ships with no air moving past them cost almost
  nothing. Very large ships build their drag table in the background for up to about a minute after loading or a big
  change, then it's cached.
- **Other mods** can read and change settings through the mod's API (`GetSettings`, `SetSetting`). See
  [For Modders](For-Modders).
