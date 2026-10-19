# Engine balance plots for the wiki - the mod's own curves (ThrustProfiles.cs, InletAngle.cs) and ratings (gen_propulsor_defs.py)
import math, sys, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = sys.argv[1]
def prof(knots, lo=-1, hi=99):
    def f(m):
        if m < lo or m > hi: return 0.0
        if m <= knots[0][0]: return knots[0][1]
        if m >= knots[-1][0]: return knots[-1][1]
        for (m0, s0), (m1, s1) in zip(knots, knots[1:]):
            if m <= m1:
                t = (m - m0) / (m1 - m0); return s0 + (s1 - s0) * 0.5 * (1 - math.cos(math.pi * t))
    return f
SOS = 340.3
V0 = 100   # ThrustProfiles.TurbopropV0 (m/s): constant power from here
def turboprop(m):
    v = m * SOS; f = V0 / v if v > V0 else 1.0
    if m > 0.6: f *= max(0, 1 - (m - 0.6) / 0.15)
    return f
jet = prof([(0,1),(.6,.95),(.85,.85),(1,1.08),(1.1,1.28),(1.2,1.48),(1.3,1.68),(1.45,1.94),(1.6,1.98),(1.7,1.85),(1.8,1.55),(1.9,1.2),(2,.82),(2.2,.45),(2.4,.25),(2.8,0)], hi=2.8)
ramjet = prof([(.5,0),(.8,.15),(1,.35),(1.5,.65),(2,.85),(2.5,1),(3,1.05),(3.5,1),(4,.85),(5,.55),(6,.2)], lo=.5, hi=6)
rotor = prof([(0,1),(.1,1.05),(.2,1.1),(.3,1.05),(.4,.85),(.5,.5),(.55,.2),(.6,0)], hi=.6)
C = {"tp": "#1f77b4", "jet": "#d62728", "ram": "#9467bd", "h2": "#2ca02c", "srm": "#ff7f0e", "rot": "#17becf"}
plt.rcParams.update({"figure.dpi": 110, "font.size": 10, "axes.grid": True, "grid.alpha": .3, "axes.spines.top": False, "axes.spines.right": False})
def save(fig, name): fig.tight_layout(); fig.savefig(f"{OUT}/{name}", facecolor="white"); plt.close(fig)

# 1. fraction of the rating
M = np.linspace(0, 6, 1201)
fig, ax = plt.subplots(figsize=(9, 4.6))
ax.plot(M, [turboprop(m) for m in M], C["tp"], lw=2, label="Turboprop")
ax.plot(M, [rotor(m) for m in M], C["rot"], lw=2, ls="--", label="Helicopter rotor (forward speed)")
ax.plot(M, [jet(m) for m in M], C["jet"], lw=2, label="Vanilla atmospheric (jet)")
ax.plot(M, [ramjet(m) for m in M], C["ram"], lw=2, label="Ramjet")
ax.plot(M, np.ones_like(M), C["h2"], lw=2, label="Hydrogen / ion / solid rocket")
ax.axvline(1, color="#888", lw=1, ls=":"); ax.text(1.02, 2.02, "Mach 1", color="#666", fontsize=9)
ax.set(xlim=(0, 6), ylim=(0, 2.1), xlabel="Mach (sea level)", ylabel="Thrust ÷ rated thrust",
       title="Each engine's thrust by speed, as a share of its rating")
ax.legend(loc="upper right", fontsize=9); save(fig, "engine_curves.png")

# 2. absolute thrust per size class
SIZES = {
 "0.5 m": dict(tp=76e3, jet=40e3, ram=60e3, h2=60e3, srm=120e3),
 "1.5 m": dict(tp=684e3, jet=287.1e3, ram=430e3, h2=359.5e3, srm=719e3),
 "2.5 m": dict(tp=1.9e6, jet=1.516e6, ram=2.27e6, h2=1.896e6, srm=3.79e6),
}
VAN = {"0.5 m": ("AtmosphericThruster100", "HydrogenThruster50"), "1.5 m": ("AtmosphericThruster250", "HydrogenThruster200"),
       "2.5 m": ("AtmosphericThruster500", "HydrogenThruster250")}
M = np.linspace(0, 4, 801)
fig, axs = plt.subplots(1, 3, figsize=(13, 4.4), sharex=True)
for ax, (sz, r) in zip(axs, SIZES.items()):
    k = 1e-3
    ax.plot(M, [r["tp"]*turboprop(m)*k for m in M], C["tp"], lw=2, label="Turboprop")
    ax.plot(M, [r["jet"]*jet(m)*k for m in M], C["jet"], lw=2, label=f"Atmospheric ({VAN[sz][0]})")
    ax.plot(M, [r["ram"]*ramjet(m)*k for m in M], C["ram"], lw=2, label="Ramjet")
    ax.plot(M, [r["h2"]*k]*len(M), C["h2"], lw=2, label=f"Hydrogen ({VAN[sz][1]})")
    ax.plot(M, [r["srm"]*k]*len(M), C["srm"], lw=2, ls="--", label="Solid rocket, 1 segment")
    unit = "kN"
    ax.set(title=f"{sz} size class", xlabel="Mach (sea level)", ylabel="Thrust (kN)" if ax is axs[0] else None, xlim=(0, 4))
    ax.axvline(1, color="#888", lw=1, ls=":")
    ax.set_ylim(0, max(r["srm"], r["jet"]*2.0, r["ram"]*1.05) * k * 1.08)
    ax.legend(fontsize=7.5, loc="upper right")
fig.suptitle("Thrust by speed, one block of each kind (sea level, full throttle)", y=1.0)
save(fig, "engine_thrust_by_size.png")

# 3. thrust per power (electric engines)
M = np.linspace(0, 2.2, 881)
fig, ax = plt.subplots(figsize=(9, 4.4))
ax.plot(M, [turboprop(m)/0.32e-3/1e3 for m in M], C["tp"], lw=2.4, label="Turboprop (0.32 kW per kN)")
for name, kw, ls in (("AtmosphericThruster100", 1.88e-3, ":"), ("AtmosphericThruster250", 2.26e-3, "-."),
                     ("AtmosphericThruster500", 1.58e-3, "-"), ("AtmosphericThruster1000", 1.03e-3, "--")):
    ax.plot(M, [jet(m)/kw/1e3 for m in M], C["jet"], lw=1.8, ls=ls, label=f"{name} ({kw*1e3:.2f} kW per kN)")
ax.set(xlim=(0, 2.2), ylim=(0, 3.3), xlabel="Mach (sea level)", ylabel="Thrust per power (kN per kW)",
       title="Thrust per kW of power: turboprops lead up to ~Mach 0.65-0.7, then the jets")
ax.legend(fontsize=8.5); save(fig, "engine_thrust_per_kw.png")

# 4. inlet angle
def smooth(t): t = min(max(t, 0), 1); return t*t*(3-2*t)
def shape(full, stall, resid, fo0, fo1, behind, th):
    if th <= full: return 1
    if th < stall: return 1 - (1-resid)*smooth((th-full)/(stall-full))
    if th <= fo0: return resid
    return resid + (behind-resid)*smooth((th-fo0)/(fo1-fo0))
A = np.linspace(0, 180, 721)
fig, ax = plt.subplots(figsize=(9, 4.2))
ax.plot(A, [1]*len(A), C["tp"], lw=2, label="Turboprop, rotors: don't care")
ax.plot(A, [shape(28, 65, .6, 100, 125, .3, a) for a in A], C["jet"], lw=2, label="Jet (atmospheric): 60 % sideways, 30 % from behind")
ax.plot(A, [1 if a <= 10 else .02 for a in A], C["ram"], lw=2, label="Ramjet: unstarts past 10°, relights 1.5 s after < 6°")
ax.set(xlim=(0, 180), ylim=(0, 1.08), xlabel="Angle between the intake and the airflow (°)", ylabel="Thrust ÷ straight-on thrust",
       title="Air from the side (full effect above 200 m/s; the jet's fades in from 100 m/s)")
ax.set_xticks(range(0, 181, 30)); ax.legend(fontsize=9, loc="center right"); save(fig, "engine_inlet_angle.png")
print("ok")
