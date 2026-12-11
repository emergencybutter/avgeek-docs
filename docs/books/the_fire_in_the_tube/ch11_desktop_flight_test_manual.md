# Chapter 11 (Appendix): The Desktop Flight-Test Manual

This appendix turns the entire book into a structured **10-Flight Home Flight-Test Program**. You can run these labs in **Microsoft Flight Simulator (MSFS 2020/2024)**, **X-Plane 11/12**, **DCS World**, or **FlightGear**.

You don't need expensive hardware—a simple joystick or keyboard works fine. What matters is having clear cockpit gauges showing **`N1`**, **`N2`** (or `N3`), **`EGT`/`ITT`**, **`FF`** (Fuel Flow), **`SAT`/`TAT`**, and **`OIL PRESS/TEMP`**.

## Recommended Test Aircraft (Any Sim)
- **Primary Subsonic Workhorse:** Airbus A320 (FBW A32NX, Fenix, ToLiss) or Boeing 737 (Zibo, PMDG, default 737 MAX) or Citation / Challenger 650.
- **Vintage / Low-Bypass Contrast:** Boeing 727 (FlyJSim/FSS), MD-80 (Leonardo/Rotate), Learjet 35, or F-4 Phantom.
- **Supersonic / Afterburner & Stall Lab:** DCS F-14A/B, F-15C/E, F-16C, F/A-18C, MiG-21, or Concorde (MSFS/X-Plane).

---

## Quick Cockpit Decoder Cheat Sheet

| Gauge | What It Physically Measures | What Story It Tells You |
| :--- | :--- | :--- |
| **`N1`** | Low-Pressure shaft (giant front fan) speed, `% RPM` | Primary thrust indicator on high-bypass turbofans (85% of thrust comes from the fan!). |
| **`N2`** *(or `N3`)* | High-Pressure core compressor/turbine speed, `% RPM` | Core health, compressor stability, accessory gearbox speed, and engine-start backbone. |
| **`EPR`** | Engine Pressure Ratio (`P_exhaust / P_inlet`) | Used mainly by Rolls-Royce and Pratt & Whitney as a direct aerodynamic thrust measure. |
| **`EGT` / `ITT`** | Gas temperature downstream of HPT (`°C`) | How close your single-crystal turbine blades are to melting/creeping! |
| **`FF`** | Fuel Flow (`kg/hr` or `lb/hr`) | Energy going into the fire right now; responds instantaneously to throttle movement. |
| **`SAT` / `OAT`** | Outside Static Air Temperature (`°C`) | True ambient air temperature far from the aircraft. |
| **`TAT`** | Total Air Temperature (`°C`) | Ambient air temperature *plus* free ram compression heating at your flight speed. |

---

## Lab 1 — Idle Life & The Continuous Cycle *(Ch. 1)*
- **Setup:** Sea level, ISA (`15°C`, `29.92 inHg`), lightweight twinjet on runway, engines running at idle.
- **Procedure:** Record idle `N1`, `N2`, `EGT`, `FF`. Release parking brake without adding thrust and note if aircraft rolls. Then smoothly advance to full takeoff power while watching the exact sequence in which `FF`, `EGT`, `N2`, and `N1` respond.
- **Log:**
  - Idle `N1`: `____%` | Idle `N2`: `____%` | Idle `EGT`: `____°C` | Idle `FF`: `____`
  - First gauge to jump on throttle push: `________` | Last to stabilize: `________`
- **What you proved:** Even at idle, the core spins fast (~60% `N2`) to keep the Brayton cycle alive; combustion reacts in milliseconds while heavy spinning rotors lag behind.

---

## Lab 2 — Free Ram Compression (`SAT` vs. `TAT`) *(Ch. 2)*
- **Setup:** Clear sky, standard ISA weather.
- **Procedure:** Record `SAT` and `TAT` at 0 kt (ground), at 250 kt IAS (10,000 ft), and at Mach 0.80 (FL350).
- **Log:**

| Condition | Mach / IAS | `SAT` (°C) | `TAT` (°C) | Ram Heating (`TAT - SAT`) |
| :--- | :--- | :--- | :--- | :--- |
| Static Ground | 0 kt | | | `0°C` |
| Climb (10,000 ft) | 250 kt | | | |
| Cruise (FL350) | M 0.80 | | | |

- **Expected result:** At Mach 0.80, ram heating adds roughly **`+27°C` to `+30°C`**—proof that the intake diffuser is doing substantial free compression before the air hits blade #1!
- **Bonus:** In Concorde or an F-15/F-14, accelerate past Mach 1.5 in external view and watch the intake ramps tilt down to park the oblique shock waves.

---

## Lab 3 — The Two-Shaft Split & Spool-Up Lag *(Ch. 3)*
- **Setup:** Level flight at 10,000 ft, clean configuration.
- **Procedure:**
  1. Record `N1` and `N2` at Idle, 50% `N1`, and 90% `N1`.
  2. From stabilized Flight Idle (wait 10 sec), time with a stopwatch how many seconds it takes to accelerate from Idle → 85% `N1`.
  3. Extend full landing flaps and gear; note the higher **Approach Idle** `N1`, and repeat the stopwatch test!
- **Log:**
  - Clean Flight Idle `N1/N2`: `___% / ___%` → Spool time to 85% `N1`: `____ sec`
  - Flaps Full Approach Idle `N1/N2`: `___% / ___%` → Spool time to 85% `N1`: `____ sec`
- **What you proved:** Multi-spool architecture keeps the core (`N2`) narrow and surge-free while letting the fan (`N1`) swing widely; FADEC limits acceleration from low idle to stay below the compressor surge line.

---

## Lab 4 — High-Altitude Flameout & Windmill Relight *(Ch. 4 & Ch. 9)*
- **Setup:** Twinjet cruising at FL360, Mach 0.78.
- **Procedure:** Cut fuel (`CUTOFF`) on **Engine #1 only** (leave Engine #2 at max continuous thrust!). Observe stabilized windmilling `N1`, `N2`, and `EGT`. Attempt an inflight relight at FL360 (if it hangs or fails, cut fuel!), then descend to **FL220**, accelerate to **280–300 kt IAS**, turn Continuous Ignition ON, and relight Engine #1 via windmilling!
- **Log:**
  - Windmill `N1/N2` at FL360: `___% / ___%` | Relight outcome: `________`
  - Windmill `N1/N2` at FL220 / 290 kt: `___% / ___%` | Peak relight `EGT`: `____°C`
- **What you proved:** Dense air and high ram speed spin the compressor fast enough to re-anchor the primary recirculation vortex without needing the starter!

---

## Lab 5 — Saving Single Crystals (`TOGA` vs. `FLEX` Takeoff) *(Ch. 5)*
- **Setup:** Long sea-level runway (`KJFK` 31L or `EGLL` 27R), `15°C`, moderate takeoff weight.
- **Procedure:** Execute a full `TOGA` takeoff and record peak `N1` and peak `EGT` just after liftoff. Reset and program a `FLEX 55°C` (Airbus) or `Assumed Temp 55°C` (Boeing) takeoff and repeat.
- **Log:**
  - Full `TOGA`: `N1 = ____%` | Peak `EGT = ____°C`
  - `FLEX 55°C`: `N1 = ____%` | Peak `EGT = ____°C` | **Turbine Temp Saved:** `____°C`
- **What you proved:** Giving up a few percent of unneeded thrust slashes turbine entry temperature dramatically, multiplying single-crystal hot-section lifespan.

---

## Lab 6 — Thrust Reversers & Supersonic Nozzles *(Ch. 6)*
- **Part A (Airliner):** Land on a **wet** runway with Autobrake OFF and no wheel brakes. Engage **Max Reverse** right after touchdown. Record max reverse `N1`, observe deceleration from `140 → 80 kt` vs. `80 → 40 kt`, and stow reversers by `60 kt`. Inspect cascade vanes / pivot doors in external replay!
- **Part B (Fighter — DCS or MSFS F/A-18/F-16):** External view behind tailpipe, brakes set. Sweep throttle Idle → Military → Afterburner. Watch nozzle petals pinch tightly at Mil Power, then flare open instantly in Afterburner as glowing Mach diamonds appear.

---

## Lab 7 — The High-Bypass Revolution Face-Off *(Ch. 7)*
- **Setup:** Compare two aircraft at FL320–FL350 cruise (e.g., A320neo vs. Boeing 727/MD-80, or B787 vs. older low-bypass jet).
- **Procedure:** Stabilize in level cruise; record Total Fuel Flow (`FF_total`) and True Airspeed (`TAS`). Calculate **Fuel Burn per Nautical Mile** (`FF_total / TAS`).
- **Log:**
  - High-Bypass Jet: `FF = _____` | `TAS = ____ kt` | `Fuel/NM = _____`
  - Low-Bypass Jet: `FF = _____` | `TAS = ____ kt` | `Fuel/NM = _____`
- **Bonus Audio Check:** Compare takeoff cabin sound of a direct-drive turbofan (buzz-saw supersonic fan tips above 80% `N1`) vs. a geared turbofan (PW1100G smooth whale-song subsonic tips).

---

## Lab 8 — The Bleed-Air Tax *(Ch. 8)*
- **Setup:** Twinjet sitting at ground idle (or climbing steadily at 15,000 ft).
- **Procedure:** Record baseline `N1`, `N2`, `EGT`, and `FF` with **Packs OFF** and **All Anti-Ice OFF**. Then switch **Packs ON (High)**, **Engine Anti-Ice ON**, and **Wing Anti-Ice ON**. Wait 15 seconds and record the shift.
- **Log:**
  - Bleeds OFF: `N1 = ____%` | `EGT = ____°C` | `FF = ____`
  - Bleeds ON: `N1 = ____%` | `EGT = ____°C` | `FF = ____` | **`EGT` Penalty:** `+____°C`
- **What you proved:** Stealing compressed air out of the compressor forces the turbine to burn hotter to maintain thrust (and prompts the FADEC to raise idle RPM to supply enough anti-ice heat).

---

## Lab 9 — Manual Cold & Dark Start (Sea Level vs. La Paz) *(Ch. 9)*
- **Setup:** Cold & Dark Boeing 737 (manual fuel lever control preferred!) or Airbus A320 / Challenger 650.
- **Procedure:**
  1. Start Engine #2 at Sea Level (`15°C`). Time total start duration from starter valve open → stabilized idle; note `N2` at fuel-on, time to light-off, peak `EGT`, and `N2` at starter cutout.
  2. Repeat at **La Paz, Bolivia (`SLLP`, 13,325 ft)** at **`+20°C`**!
- **Log:**

| Airport | Motoring `N2` | Time to Light-Off | Peak Start `EGT` | Starter Cutout `N2` | Total Start Time |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sea Level (15°C) | | | | | |
| La Paz `SLLP` (+20°C) | | | | | |

- **What you proved:** Thin, warm high-altitude air reduces cooling airflow mass through the core, lengthening start acceleration and pushing `EGT` dangerously closer to the hot-start redline.

---

## Lab 10 — The Stratosphere Dividend *(Ch. 10)*
- **Setup:** Any jet airliner or business jet, moderate weight, standard ISA weather.
- **Procedure:** Measure stabilized cruise fuel burn per nautical mile at **5,000 ft (250 kt IAS)** versus **FL370 (Mach 0.78 / ~250 kt IAS)**.
- **Log:**

| Altitude | `IAS` (kt) | `TAS` (kt) | `SAT` (°C) | `N1` (%) | Total `FF` | Fuel / NM (`FF / TAS`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `5,000 ft` | 250 | | | | | |
| `FL370` | ~250 | | | | | |

- **Takeaway:** Thin air yields high True Airspeed for the same drag, `-56°C` intake air supercharges Brayton thermal efficiency, and the compressor operates near its peak-pressure sweet spot—cutting fuel per mile in half!

---

[← Chapter 10](ch10_thin_air_hot_days_and_the_sky.md) | [Table of Contents](index.md)
