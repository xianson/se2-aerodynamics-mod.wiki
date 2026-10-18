# For Modders

Other mods can read the Aerodynamics Mod's data, and add to it, through one public class: **`AeroMod.AeroApi`**.

**The full reference is [`docs/API.md`](https://github.com/xianson/se2-aerodynamics-mod/blob/master/docs/API.md)** in
the repo. This page is a short orientation.

## How to call it

Space Engineers 2 compiles each mod on its own, so your mod can't reference this one directly. Call it **by
reflection**:

1. Find the type `AeroMod.AeroApi` in `AppDomain.CurrentDomain.GetAssemblies()`. If it's missing, the mod isn't
   installed.
2. Read its `Version` constant (`FieldInfo.GetRawConstantValue()`); it's **8** today. Check it's at least the version
   that added the members you use.
3. Look up each member by **name and parameter types** and cache it. For calls made often, bind a typed delegate once.

```csharp
foreach (var a in AppDomain.CurrentDomain.GetAssemblies())
{
    var t = a.GetType("AeroMod.AeroApi");
    if (t == null) continue;
    if ((int)t.GetField("Version").GetRawConstantValue() < 2) break;
    var f = typeof(float).MakeByRefType();
    _tryGetFlight = t.GetMethod("TryGetFlight",
        new[] { typeof(Entity), typeof(Vector3).MakeByRefType(), f, f, f, f });
    break;
}
```

Signatures use only .NET and engine types. Members are **only ever added**: none is renamed, changed or overloaded.

## What you can do

| You want | Members (see docs/API.md) |
|---|---|
| A grid's airspeed, Mach, density | `TryGetFlight`, `TryGetAtmosphere`, `TryGetAtmosphereAt` |
| The aerodynamic force and torque | `TryGetForces`, `TryGetLift`, `PredictHullForces` |
| Wings | `GetWingCount`, `TryGetWing`, `TryGetWingState`, `GetWingTips` |
| Stall and loss-of-control state (for your HUD) | `TryGetStall`, `TryGetLoac` |
| Structure load and hull heat | `TryGetStructure`; v7 per-block `GetStructureBlocks` / `GetStructureBlockState` / `GetStructureBlockLoads`, failure events `ReadStructureEvents` |
| A per-tick flight-state record | v7 `WatchGrid`, `GetFlightState` (+ names / index) |
| Design figures (build hints) | `TryDesign`, `GetTopSpeed`, `GetTopSpeedAt`, `GetThrustAlong`, `GetMass`, `GetControlRatio` |
| Thrusters, control surfaces, aero blocks | `GetThrusters`, `GetThrusterForces`, `GetControlSurfaces`, `GetAeroBlocks`, `GetAeroBlockState` |
| **Add drag** from your own blocks or effects | `SetDrag`, `SetPlateDrag`, `ClearDrag`, `TryGetDrag` |
| Supply re-entry airflow and glow | `RegisterEntrySource` |
| Drive the hull's temperatures from your own heat model | `SetBlockTemperatures`, `ClearBlockTemperatures`, `GetHeatFaces` |
| Read or change settings, build a settings screen | `GetSettings`, `TryGetSettingInfo`, `TryGetSettingUi`, `TryGetSetting`, `SetSetting`, `IsSettingForced`, `CanEditWorldSettings` |

## Rules of the road

- **Where it answers:** on the machine that runs the simulation (single player, the host). A remote client gets
  `false`.
- **Threads:** any. Each answer is one consistent snapshot.
- **Never call it while holding a lock of your own.**
- **It's polled, not pushed.** There are no callbacks. Some version-7 records only start publishing when you first read
  them, so the first read can answer 0 / `false`.

## Adding your own section to the Mods settings tab

Any mod can add a section to the shared **Mods** tab, with no code shared: find the `TabItem` tagged
`"ModSettings/v1"` in the game's options screen (or create it), then add an `Expander` tagged
`"ModSettings/v1/<YourModId>"`. Details: docs/API.md, *Settings*.

## Blocks

The mod's block definition GUIDs are stable. A mod that used to depend on "Aerodynamics Mod Blocks" now only needs the
Aerodynamics Mod.

## More developer docs

- [`docs/ARCHITECTURE.md`](https://github.com/xianson/se2-aerodynamics-mod/blob/master/docs/ARCHITECTURE.md): how
  the mod fits together.
- [`docs/PROPULSOR_SPECS.md`](https://github.com/xianson/se2-aerodynamics-mod/blob/master/docs/PROPULSOR_SPECS.md):
  every engine's design and numbers.
- [`docs/REFLECTION_AND_WHITELIST.md`](https://github.com/xianson/se2-aerodynamics-mod/blob/master/docs/REFLECTION_AND_WHITELIST.md):
  every place the mod uses reflection.
