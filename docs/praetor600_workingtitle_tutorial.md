# Embraer Praetor 600 (EMB-550) Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for Working Title Simulations / Microsoft Expert Series 03 (MSFS 2024)

Welcome to the left seat of the **Embraer Praetor 600 (`EMB-550`)** — Brazil's intercontinental, clean-sheet, full fly-by-wire super-midsize business jet, powered by twin **Honeywell HTF7500E (`AS907-3-1E`)** high-bypass turbofans rated at **7,528 lbf (33.49 kN)** each (flat-rated to ISA + 18°C).

With a **4,018 NM** range (4 passengers, NBAA IFR reserves), a **FL450** service ceiling, a class-leading **5,800 ft cabin altitude at FL450** (**9.73 psid** max differential), **$M_{MO}$ 0.83 / $V_{MO}$ 320 KIAS**, **Collins Pro Line Fusion** avionics across four 15.1-inch Adaptive Flight Displays, and **5.5° Steep Approach** capability (London City Airport), the Praetor 600 brings large-cabin technology into a super-midsize airframe.

The **Working Title Simulations / Microsoft Expert Series 03 Embraer Praetor 600** for **MSFS 2024** (released December 8, 2026; systems by Working Title, 3D art by Asobo Studio, audio by Boris Audio Works) pairs that real-world sophistication with an engineering-grade simulation: a **whitepaper-grade stage-by-stage turbine solver** (for both main engines and the Honeywell 36-150(EMB) APU), hundreds of individually modeled electrical circuits and working circuit breakers, three physics-based **3,000 PSI** hydraulic systems with variable-displacement axial-piston pumps and fuel-cooled heat exchangers, bleed-air pressurized ventral auxiliary fuel transfer, **simulated IRS/AHRS drift**, **physical GPS satellite constellation tracking**, and **line-of-sight VHF/VOR terrain transmission loss**.

This tutorial walks you from a completely **Cold & Dark** ramp start through **exterior walkaround, APU/engine start, taxi, takeoff, climb, cruise, descent, normal and 5.5° steep approach, landing, and shutdown**. Every step tells you **what to do at each physical cockpit panel** and explains **how the real aircraft and Working Title's simulation behave** to justify the procedure.

---

## 0. Before You Fly: Working Title Orientation & Setup

### Speed, Fuel & Weight Units

> [!IMPORTANT]
> The Collins Pro Line Fusion flight deck displays airspeed in **Knots Indicated / Calibrated Airspeed (KIAS / KCAS)** and **Mach** above the crossover altitude (**29,833 ft** at $V_{MO}/M_{MO}$). Fuel quantities and weights are displayed in **pounds (lb)** by default (matching US/Embraer dispatch conventions; metric kg equivalents are noted in reference tables). Always verify that your SimBrief / EFB loadsheet units match the **Pro Line Fusion** `PERF / WT & BAL` page before computing takeoff speeds — mixing kilograms and pounds will produce dangerously wrong $V_1$, $V_R$, $V_2$, and trim settings.

> [!TIP]
> **Working Title Expert Series 03 Setup, EFB & Hardware Notes:**
> - **Remove Exterior Covers First!** Working Title's stage-by-stage turbine solver physically blocks intake airflow if engine inlet plugs/covers remain installed during MSFS 2024's walkaround phase. Attempting to start an engine with covers on produces a genuine **FADEC-aborted hot start** — complete the exterior walkaround before powering the starters.
> - **The EFB Systems Inspector & 400+ Failures:** Open the native **MSFS 2024 EFB** to access Working Title's custom Praetor 600 systems app. It lets you inspect live stage-by-stage compressor pressure ratios, combustor temperature rise, turbine spool torque, individual electrical contactors and remote circuit breakers, hydraulic swash-plate pump demand, ECS solar/skin/passenger heat loads, and sensed vs. actual fuel temperatures. It also houses **400+ individually or randomly triggerable failures** (filterable by *Minor*, *Major*, or *Critical*).
> - **Electronic Checklists & Charts:** Nearly **800 pages of real-world Electronic Checklists** (photographed directly from an operational Praetor 600) are built into the Pro Line Fusion `CHKLIST` pane — including abnormal checklists triggered automatically by CAS messages. Charts synchronize automatically with your active flight plan (Navigraph integration supported via plugin).
> - **SimBrief & Payload Entry:** SimBrief flight plans can be imported into the FMS via the EFB, while passenger/baggage payload and fuel are loaded manually via the EFB or the **exterior single-point Refueling/Defueling Panel** on the right fuselage.
> - **HUD & EVS Note:** The left-seat compact waveguide **Head-Up Display (HUD)** projects crisp **Synthetic Vision System (SVS)** terrain, Flight Path Vector (FPV), and Flight Path Angle (FPA) directly from inside the glass combiner. Real-world infrared EVS video is not rendered due to MSFS platform constraints; the exterior EVS sensor fairing is an optional livery/sim-attachment detail.
> - **Hardware Sidestick, Autothrottle & Reversers:**
>   - **Sidestick / Gamepad:** Embraer's closed-loop Normal Mode Fly-By-Wire holds flight path automatically; use a gentle linear response curve with a small center deadzone (`3–5%`) so spring-centering never nudges pitch/roll away from zero.
>   - **Autothrottle & Thrust Levers:** The Praetor 600 has **motorized moving thrust levers** (no Airbus-style fixed cruise detents). When autothrottle (`AT`) is active, leave hardware throttles stationary; on takeoff, advancing levers past roughly **40° TLA** (about halfway) engages autothrottle takeoff thrust (`TO`).
>   - **Thrust Reversers:** Bind `TOGGLE THROTTLE REVERSE THRUST` or a reverse-range axis so you can lift the piggyback reverse levers aft of `IDLE` on touchdown.
>   - **Touch Control Steering (TCS):** Bind a convenient button on your sidestick/joystick to `CWS / TCS` (or use the cockpit sidestick TCS button) to trim out stick forces cleanly in landing configuration.
>   - **Nosewheel Steering:** The real Praetor 600 has **no steering tiller** — rudder pedals command **steer-by-wire** (`±62°` below 10 kt, tapering to `±3°–4°` by 68 kt). Bind your rudder axis normally and verify it is unobstructed.
>   - **Time Compression:** Supported up to **4× sim rate**; exceeding 4× starves the Fly-By-Wire control-law loop of frame data.
>   - **Platform Support:** Runs natively in HTML/JS (no WASM freezes) and supports **MSFS 2024 Career Mode** and **VR**.

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nWalkaround, Batteries\n& APU Start"] --> B["2. FMS & Fuel\nPro Line Fusion, IRS\n& Ventral Fuel Check"]
    B --> C["3. Engine Start\nFADEC Auto-Start\n#2 Right, then #1 Left"]
    C --> D["4. Taxi & Before T/O\nFBW Check, Flaps 1/2\nAutobrake RTO, T/O Config"]
    D --> E["5. Takeoff & Climb\nAT > 40 deg TLA\nV2+15 -> 250/270/M0.74"]
    E --> F["6. Cruise FL410-FL450\nM0.76-M0.82, 5,800 ft Cabin\nAuto Ventral Fuel Xfer"]
    F --> G["7. Descent & Approach\nM0.78 / 280 -> 250 kt\nNormal 3 deg or Steep 5.5 deg"]
    G --> H["8. Landing & Rollout\nAT Idle 30 ft, Auto-Derotate\nSpoilers, Rev & Autobrakes"]
    H --> I["9. Cool-Down & Shutdown\n2-3 min Idle, APU/GPU\nSecuring Cockpit"]
```

---

## Phase 1: Cold & Dark — Walkaround, Electrical & APU Start

### Step 1.1: Exterior Walkaround & Fueling/Defueling Panel *(Exterior Interactive Panels)*
Before entering the flight deck, walk around the aircraft using MSFS 2024's exterior mode to inspect and configure external items:

1. **Remove All Covers & Pins:** Remove pitot/smart-probe covers, gear downlock pins, wheel chocks (once parking brake is confirmed set), and **both Honeywell HTF7500E engine inlet/exhaust covers**.
2. **Inspect Nose & Sensors:** Check the four flush **air-data SmartProbes** (measuring pitot, static, and AoA), dual **ice detectors** below the windshield, and the **Ram Air Turbine (RAT)** compartment door on the right forward fuselage.
3. **Inspect Belly Ventral Tank Skid Plate & Service Panels:** Verify the ventral fuel tank skid plate beneath the center fuselage, hydraulic/APU service doors, engine oil panels, and nosewheel steering tow-limit markings.
4. **Refueling / Defueling Panel *(Right Fuselage, Ahead of Wing Root)*:**
   - Open the exterior refueling panel door (push-to-unlock latch), flip the refueling panel power switch on, dial in your desired total fuel load (up to **16,138 lb / 7,320 kg** — **13,051 lb** in the wings plus **3,086 lb** across the forward and aft ventral auxiliary tanks), and allow automatic single-point fueling to complete. Close and latch the door.

> [!WARNING]
> **Why Exterior Covers Matter in Working Title's Solver:**
> Unlike lookup-table jet models that ignore external covers, Working Title's turbine solver calculates physical mass airflow stage by stage from the intake lip to the exhaust mixer. If an engine inlet plug is left in place, the compressor starves for air while fuel is injected at light-off, driving **ITT** vertically into an authentic **hot start** that triggers an automatic FADEC abort.

### Step 1.2: Cockpit Safety & Electrical Power-Up *(Center Pedestal & Overhead Panel)*
1. **Parking Brake *(Center Pedestal, Left)*:** Verify **SET** (pulled/locked; brake accumulator pressure normal).
2. **Thrust Levers *(Center Pedestal)*:** Verify **IDLE** (and reverse levers stowed).
3. **Engine Start/Stop Switches *(Center Pedestal, Aft of Thrust Levers)*:** Verify both `#1` and `#2` are in **STOP** with clear guards closed.
4. **Landing Gear Lever *(Right Instrument Panel)*:** Verify **DOWN**.
5. **Flap Lever & Speedbrake Lever *(Center Pedestal)*:** Verify **Flaps 0 (UP)** and **Speedbrake RET (0)**.
6. **Overhead Electrical Panel *(Overhead Panel, Left)*:**
   - Check **BATT 1** and **BATT 2** voltage (verify `≥ 24.0 V`, nominal `24–26 V` under battery load; `28.0–28.5 V` once generator or GPU is online).
   - Turn **BATT 1** and **BATT 2** to **ON / AUTO** — listen for Boris Audio Works' electrical contactor clunks and avionics cooling fans spooling up according to bus voltage.
   - If a **28V DC Ground Power Unit (GPU)** is connected (via EFB Ground Services), verify `AVAIL` illuminated on **GPU** pushbutton and press **GPU** to connect external power.
7. **External Lights *(Overhead Panel, Lower)*:** Turn **NAV** lights **ON** to indicate a live aircraft on the ramp.
8. **Fire Detection Test *(Overhead Panel, Fire Protection)*:** Press and hold **FIRE TEST** — verify fire warnings, aural alerts, and red handle lights for Engine 1, Engine 2, APU, and Baggage Compartment illuminate, then release.

> [!NOTE]
> **Why It Matters — The 28V DC-Dominant Electrical Architecture:**
> Unlike large airliners built around 115V AC IDGs, the Praetor 600 is a **28V DC-dominant jet**. Power is supplied by **two engine-driven DC starter-generators**, an **APU DC generator**, **two 24V main batteries**, an external 28V DC GPU, and the **Ram Air Turbine (RAT)** in emergencies. In Working Title's model, hundreds of individual DC buses, contactors, and breakers are simulated — and you can literally hear the cockpit avionics cooling fans change pitch as bus voltage steps up from `24 V` battery to `28 V` generator power.

### Step 1.3: APU Start *(Overhead Panel — APU & Fuel)*
If starting without ground air/power (standard Praetor 600 ramp procedure):

1. **Fuel Panel *(Overhead Panel)*:** Verify **AC/DC Fuel Pumps** are set to **AUTO** (check at least one electric boost pump is active for APU fuel feed; the right wing tank feeds the APU).
2. **APU Knob *(Overhead Panel, Center)*:** Rotate from **OFF** → **ON**, pause 2–3 seconds to allow the APU intake door to open and FADEC self-test to finish, then rotate momentarily to **START** and release back to **ON**.
3. **Monitor APU Start *(Pro Line Fusion `STATUS / EICAS` & `APU` Synoptic)*:**
   - Watch **APU RPM** climb to **100%** and **APU EGT** peak and stabilize cleanly.
   - Verify the **APU GEN** comes online automatically (`28.0–28.5 V` on DC buses) and disconnect **GPU** if previously connected.
4. **Bleed Air & ECS *(Overhead Panel, Right)*:**
   - Verify **APU BLEED** is **ON / AUTO**, **XBLEED** is **AUTO**, and **PACK** is **AUTO** (providing cabin conditioning while you program the avionics).
   - Verify **CABIN / COCKPIT TEMP** knobs are set to comfortable temperatures (`~21–22°C / 70–72°F`).

> [!NOTE]
> **Why It Matters — Thermodynamic APU & Cabin Heat Modeling:**
> The **Honeywell 36-150(EMB)** APU in Working Title's Praetor 600 runs the exact same stage-by-stage turbomachinery solver as the main engines — including an RPM-modeled electric starter motor and realistic bleed load drag. Meanwhile, the Environmental Control System (ECS) calculates physical heat gain from **sunlight hitting the fuselage skin**, **avionics rack waste heat**, and **passenger body heat** — turning on the single air-conditioning **PACK** (or Backup PACK) cools the cabin thermodynamically in real time.

---

## Phase 2: Avionics, IRS Alignment & Pro Line Fusion Programming

With all four **15.1-inch Collins Pro Line Fusion Adaptive Flight Displays (AFDs)** alive (Left Outboard PFD, Left Inboard MFD, Right Inboard MFD, Right Outboard PFD — plus the lower Center Pedestal MFD layout), use either pilot's **Cursor Control Panel (CCP)** trackball and **Multifunction Keyboard Panel (MKP)** to initialize the flight.

### Step 2.1: IRS/AHRS Alignment & Nav Source Verification *(Pro Line Fusion AFDs)*
1. **IRS / AHRS Alignment:** Confirm **IRS** alignment has initiated automatically upon electrical power-up (or verify `INIT POS` on the FMS `POS INIT` page). Do **not** push back or move the aircraft until IRS alignment completes.
2. **Confirm Present Position:** On the FMS `IDX` → `POS INIT` page, compare the GNSS (GPS) coordinates with the airport ramp coordinates and load into the IRS position line.
3. **Check Standby Instrument *(Center Instrument Panel, Inboard)*:** Confirm the **Integrated Electronic Standby Instrument (IESI)** is aligned, free of red flags, and matches your local altimeter setting.

> [!NOTE]
> **Why It Matters — Real IRS Drift, Physical Satellites & RF Terrain Shadowing:**
> Working Title models **real inertial drift** in the IRS and AHRS units (which gradually accumulate position/attitude error if uncoupled from GNSS), tracks **actual physical GPS satellite orbits** in the sky to compute dilution of precision (DOP), and simulates **line-of-sight RF terrain blockage** on VHF communication and VOR/ILS navigation radios. If you park inside a steep mountain valley or fly down into a canyon, distant ground navaids will realistically attenuate and drop out behind ridgelines.

### Step 2.2: Flight Plan, Fuel & Performance Setup *(Center Pedestal MFD / FMS)*
1. **Flight Plan Entry (`FPLN`):** Import your route from SimBrief via the MSFS 2024 EFB (or enter Origin, Destination, SID, Enroute Airways/Fixes, STAR, and expected Approach manually using the **MKP** keypad and **CCP** trackball).
   - Check the automatically synchronized **Charts Pane** on your MFD to confirm departure runway, taxi route, SID restrictions, and initial climb altitude.
2. **Check Fuel & Ventral Aux Tanks *(Pro Line Fusion `FUEL` Synoptic)*:**
   - Confirm total fuel matches your dispatch plan (max **16,138 lb** = **6,526 lb** Left Wing + **6,526 lb** Right Wing + **1,433 lb** Forward Ventral + **1,653 lb** Aft Ventral).
   - Verify **FUEL XFEED** is **OFF** and **VENTRAL / AUX TRANSFER** mode is **AUTO** on the Overhead Fuel Panel.
3. **Weight & Balance (`PERF` → `WT & BAL`):**
   - Enter passenger count/seating zones and baggage weight.
   - Verify **Zero Fuel Weight ≤ 28,660 lb (13,000 kg)**, **Ramp Weight ≤ 42,990 lb (19,500 kg)**, **Takeoff Weight ≤ 42,858 lb (19,440 kg)**, and **Estimated Landing Weight ≤ 37,479 lb (17,000 kg)**.
   - Confirm Center of Gravity (`% MAC`) sits cleanly inside the displayed envelope graph.
4. **Takeoff Performance & V-Speeds (`PERF` → `TAKEOFF`):**
   - Enter runway surface condition, departure wind, OAT, QNH, anti-ice status, and takeoff flap setting (**Flaps 1** for normal runways ≥ ~4,500 ft; **Flaps 2** for short fields or heavy/hot departures).
   - Review the FMS-computed **$V_1$**, **$V_R$**, **$V_2$**, and **$V_{FS}$** (Final Segment / clean-up speed), plus takeoff field length, and click **`SEND`** to push the bugs directly onto the PFD airspeed tape and HUD.
5. **VNAV Speed & Altitude Profile (`PERF` → `VNAV` / `CLB` / `CRZ` / `DES`):**
   - Preset your standard climb/cruise/descent schedule:
     - **Climb:** `250 KIAS` to 10,000 ft → `270–280 KIAS` → `Mach 0.74–0.76` above ~FL270–FL280.
     - **Cruise:** `Mach 0.80` (normal optimal cruise, ~445–455 KTAS), `Mach 0.82` (high-speed cruise, up to 466 KTAS), or `Mach 0.76` (long-range cruise for 4,018 NM missions).
     - **Descent:** `Mach 0.78` → `280 KIAS` → `250 KIAS` below 10,000 ft along a `3.0°` vertical path angle.
6. **Glareshield / Flight Control Panel (FCP) Setup:**
   - Set **ALT** preselector to your initial cleared ATC altitude.
   - Set **HDG** bug to runway heading and **BARO** to local altimeter (`inHg` or `hPa`) on both PFDs and standby IESI.
   - Set **SPEED** selector collar to **FMS** (magenta) for VNAV/FMS speed guidance, or **MAN** (cyan) if ATC assigns a specific heading/speed.
   - Verify **HUD** combiner is folded down (if desired), SVS terrain is toggled as preferred, and brightness is tuned for ambient light.
7. **Pressurization Verification *(Overhead Panel & `ECS` Synoptic)*:**
   - Verify **PRESSURIZATION MODE** is **AUTO** and **LDG ELEV** automatically reflects your destination airport elevation from the FMS.
8. **Electronic Checklists:** Run the **Before Start** checklist on the Pro Line Fusion `CHKLIST` pane.

---

## Phase 3: Engine Start & Systems Stabilization

### Step 3.1: Pre-Start Configuration *(Overhead Panel & Center Pedestal)*
1. **Main Cabin Door & Baggage Door:** Verify **CLOSED & LOCKED** (check `DOOR` indications clear on `STATUS` synoptic).
2. **Beacon Light *(Overhead Panel)*:** **ON** (signals imminent engine start to ramp crew).
3. **Hydraulic Pumps *(Overhead Panel, Hydraulics)*:** Verify **SYS 1**, **SYS 2**, **SYS 3** electric motor pumps and **PTU** are set to **AUTO** (Systems 1, 2, and 3 will build to **3,000 PSI** nominal once engines/electric pumps run; check `HYD` synoptic).
4. **Thrust Levers *(Center Pedestal)*:** Confirm both at **IDLE**.
5. **Parking Brake *(Center Pedestal)*:** Confirm **SET** (or follow pushback clearance if pushing back before start).
6. **External Area:** Verify clear behind both nacelles.

### Step 3.2: Starting the Honeywell HTF7500E Engines (`#2 Right`, then `#1 Left`)
Standard Praetor 600 flow starts **Engine #2 (Right)** first (away from the left-side cabin entry door and ground crew side), followed by **Engine #1 (Left)**.

1. **Start Engine #2 (Right) *(Center Pedestal, Engine Start Panel)*:**
   - Lift the clear plastic guard on the **ENG 2** rotary switch.
   - Rotate **ENG 2** from **STOP** → **RUN** → momentarily to **START**, then release (spring-returns to **RUN**).
2. **Monitor Engine #2 Start *(Center Display EICAS)*:**
   - **Bleed Air / Starter:** APU bleed air automatically cuts the cabin PACK momentarily to route high-mass pneumatic air to the #2 air turbine starter.
   - **N2 Rotation:** Watch `N2` accelerate smoothly through `10% → 20%`.
   - **Ignition & Fuel Flow:** Dual-channel FADEC automatically energizes igniters and introduces fuel (~18–20% `N2`).
   - **Light-Off & ITT:** Watch **ITT** rise smoothly and peak well below the start limit (typically peaking around `600–750°C`; max start transient limit is **`860°C`** — FADEC automatically aborts on a hot start or hung start).
   - **Oil Pressure:** Verify rising into the normal green band (`≥ 35–40 PSI` at idle) within 10–15 seconds of light-off.
   - **Stabilization:** `N1` stabilizes around `~21–24%`, `N2` stabilizes at **`~58–62%`** (remember: HTF7500E FADEC governs on **`N2` at idle** and switches to **`N1` governing** above idle!), ITT settles around `~430–500°C`, and fuel flow reads `~280–340 pph` per engine.
   - Confirm **GEN 2** automatically comes online and takes load smoothly.
3. **Start Engine #1 (Left) *(Center Pedestal)*:**
   - Repeat the identical sequence for **ENG 1**: lift guard → **STOP** → **RUN** → **START** → release.
   - Monitor `N2`, light-off, `ITT`, oil pressure, `N1` stabilization, and **GEN 1** coming online.

> [!NOTE]
> **Why It Matters — Watching Working Title's Turbine Solver Live:**
> During start and immediately after, open the EFB **Engine** page and watch the stage-by-stage thermodynamics in action:
> - When **GEN 1 / GEN 2** connect or the **hydraulic axial-piston pumps** pressurize the flight controls, the extra mechanical torque on the accessory gearbox forces FADEC to meter slightly more fuel to hold idle `N2`, visibly nudging **ITT** upward by a few degrees.
> - When the **PACK** reconnects after Engine #1 stabilizes, extracting compressor bleed air lowers mass flow through the high-pressure turbine, again raising **ITT** and fuel flow dynamically — nothing is scripted!

### Step 3.3: After-Start Configuration & APU Shutdown *(Overhead Panel & Pedestal)*
1. **Generators & Electrical (`ELEC` Synoptic):** Verify **GEN 1** and **GEN 2** are online, sharing load evenly at `28.0–28.5 V`, and both batteries show charging/normal.
2. **Hydraulics (`HYD` Synoptic):** Verify **SYS 1**, **SYS 2**, and **SYS 3** pressures are all in the green (**~3,000 PSI** nominal; normal operating band **2,800–3,200 PSI**), fluid quantities normal, and temperatures rising smoothly.
3. **Bleed Air & ECS (`ECS` Synoptic):** Verify **ENG 1 BLEED** and **ENG 2 BLEED** are supplying the manifold, **PACK** is operating normally, and **APU BLEED** is **OFF** (or automatic transfer complete).
4. **APU Shutdown *(Overhead Panel)*:** Once main engines are stabilized and no ground cooling/bleed backup is needed, rotate **APU** to **OFF** (the APU enters an automatic cool-down cycle before shutting down and closing its inlet door).
5. **Anti-Ice Check *(Overhead Panel, Ice Protection)*:** Verify **WINDSHIELD HEAT** (`L` and `R`) **ON / AUTO**, **ADS / PROBE HEAT** **AUTO**, and **ENG / WING / STAB ANTI-ICE** in **AUTO** (the dual ice detectors automatically command bleed-air anti-ice in icing conditions, or select **ON** manually if taxiing in visible moisture at `OAT ≤ 10°C`).
6. **Flight Controls Check *(Sidesticks, Rudder Pedals & `FLT CTRL` Synoptic)*:**
   - Open the **`FLT CTRL`** synoptic on an inboard MFD.
   - Deflect the sidestick smoothly full left, right, forward, and aft, and press full left and right rudder pedals. Confirm smooth, full, and correct deflection of **ailerons**, **multifunction spoilers**, **elevators**, and **rudder**, and verify **FBW Mode = NORMAL** with zero amber cautions.
   - Note: The passive sidesticks feel consistently light across their entire travel. If both sticks are moved simultaneously in opposing directions, both vibrate and announce `"DUAL INPUT"`; pressing the red **Priority / AP DISC** button claims sole authority (`"PRIORITY LEFT"` / `"PRIORITY RIGHT"`).

---

## Phase 4: Taxi & Before Takeoff

### Step 4.1: Brake Release & Steer-By-Wire Taxi
1. **Taxi & Navigation Lights *(Overhead Panel)*:** **TAXI** light **ON**; **NAV** and **BEACON** confirmed **ON**.
2. **Flaps *(Center Pedestal)*:** Set takeoff flaps — **Flaps 1 (~7°)** for normal runways, or **Flaps 2 (~21°)** for short-field / obstacle-limited departures. Confirm green flap indicator matches the FMS `TAKEOFF` page.
3. **Trim Check:** In Normal Mode FBW, pitch/roll/yaw trim is handled automatically by the flight control computers using the FMS CG data; verify pitch trim (`STAB`) sits inside the green takeoff band on the EICAS display.
4. **Release Parking Brake *(Center Pedestal)*:** Release parking brake and apply a brief nudge of thrust (`~28–32% N1`) to break rolling inertia, then pull back to **IDLE** — the HTF7500Es have generous residual idle thrust at light-to-medium weights.
5. **Brake Check & Nosewheel Steering:**
   - Immediately test toe brakes to verify smooth **brake-by-wire** deceleration and symmetry.
   - Steer smoothly with the **rudder pedals** — there is **no tiller** in the Praetor 600. Below **10 kt**, steer-by-wire gives **`±62°`** nosewheel deflection for tight ramp turns; steering authority tapers smoothly down to **`±3°–4°`** by **68 kt** for crisp runway tracking.
   - Keep taxi speed **`≤ 20 kt`** on straightaways and **`≤ 10 kt`** into turns to protect tires and avoid excessive carbon-brake heating.

> [!TIP]
> **Brake-By-Wire & Emergency Brake Nuance:**
> Because carbon brakes wear based on the *number of brake applications* rather than light steady pressure, avoid riding the brakes continuously during taxi. Let speed rise to ~18–20 kt, make one smooth, deliberate brake application down to ~8–10 kt, and release. Also note that in Working Title's simulation, the **Parking / Emergency Brake handle** can be modulated progressively in steps if normal wheel braking fails!

### Step 4.2: Before Takeoff — Hold Short Checklist
1. **Autobrakes *(Main Instrument Panel / Gear Area)*:** Select **RTO** (Rejected Takeoff — automatically commands maximum anti-skid braking if thrust levers are retarded to idle above rejected-takeoff threshold speed).
2. **Speedbrakes *(Center Pedestal)*:** Verify **RET (0)** (ground spoilers arm automatically for RTO / landing).
3. **Takeoff Configuration Test *(Center Pedestal)*:** Press the **`T/O CONFIG`** pushbutton — listen for the crisp synthetic voice **`"TAKEOFF OK"`** and verify zero red/amber CAS messages.
   - *If you hear `"NO TAKEOFF..."`*, check parking brake released, flaps matching FMS, speedbrakes retracted, trim in green band, and rudder/aileron trim centered.
4. **Flight Guidance & Autothrottle Setup *(Glareshield / FCP)*:**
   - Press **`TO/GA`** (button on left thrust lever) — verify Flight Director commands `TO / TO` (`~10°–12°` pitch cue) and lateral mode armed (`LNV` or `HDG` as cleared).
   - Verify **`AT`** (Autothrottle) is **ARMED** (or ready to engage automatically as thrust levers pass ~40° TLA).
   - Confirm **VNAV** armed (if flying a SID with altitude constraints) and **ALT** preselector set to initial cleared altitude.
5. **Exterior Lights & Transponder *(Overhead Panel & MFD)*:**
   - **STROBE**, **LANDING** (`L` and `R`), and **LOGO/WING** (as required): **ON**.
   - **Transponder / TCAS:** **TA/RA** (active).
   - **Weather Radar *(MFD)*:** Set to **WX / MultiScan** (`ON`) if convective weather is present; verify **ADS-B In (CDTI)** traffic overlay active.
6. **Engine Oil Temperature:** Confirm oil temp is in the green operating band (**`≥ 40°C`** before applying high takeoff thrust).

---

## Phase 5: Takeoff & Initial Climb

### Step 5.1: Line-Up, Autothrottle Engagement & Takeoff Roll
1. **Align on Centerline:** Taxi onto the runway centerline, bring nosewheel straight, and confirm runway heading matches the compass rose and HUD heading tape.
2. **Apply Takeoff Power:**
   - Hold brakes briefly if performing a static short-field takeoff, or roll smoothly.
   - Advance both thrust levers smoothly forward past **`~40°` thrust lever angle (about halfway)** — wait a heartbeat as the **autothrottles (`AT`)** engage automatically (`TO` annunciated on the FMA) and drive the levers cleanly to the FADEC-computed **Takeoff `N1` target** (up to **7,528 lbf** per engine, **5-minute normal limit**, extendable to **10 minutes** OEI).
   - *Manual Takeoff Option:* If flying without `AT`, advance levers directly to the `TO` cyan bug on the `N1` gauge — FADEC protects against overboosting and over-temping.
3. **80 Knots Crosscheck:** At **`80 KIAS`**, verify airspeed indicators agree (Pilot PFD, Copilot PFD, Standby IESI), `HOLD` / thrust set normally, and all engine parameters (`N1`, `N2`, `ITT`, oil pressure) are green.
4. **Directional Control:** Track the centerline smoothly with rudder pedals as steer-by-wire authority tapers off to `±3°–4°` above **68 kt** and aerodynamic rudder authority takes over.

### Step 5.2: Rotation, Initial Climb & Cleanup
1. **At $V_1$:** Hands off the thrust levers (continue takeoff unless a catastrophic inability to fly occurs).
   - *Representative weights:* At mid-weight (`~32,300 lb`, Flaps 1), expect $V_1 \approx 111$ KIAS, $V_R \approx 117$ KIAS, $V_2 \approx 125$ KIAS, $V_{FS} \approx 144$ KIAS. At MTOW (`42,858 lb`), speeds scale up into the `~125–138 KIAS` range.
2. **At $V_R$ — Smooth Rotation:** Pull back smoothly on the sidestick (~2.5°–3°/sec) to place the Flight Path Vector / aircraft symbol neatly into the Flight Director V-bars (~10°–12° pitch nose-up) to capture **$V_2 + 15$ KIAS**.
   - **FBW Handling Note:** Because Normal Mode is **flight-path-stable**, set the climb pitch angle and relax stick pressure back to neutral — the Praetor 600 holds the trajectory cleanly with **zero manual trimming required**.
3. **Positive Rate → Gear Up:** Once VSI and altimeter both confirm a positive climb, select **Landing Gear UP** (well below **$V_{LO}$ 250 KIAS**).
4. **Autopilot Engagement:** Per Embraer SOP, you may engage **`AP`** above **`400 ft AGL`** (and verify **FMS / VNAV** speed mode active on the FCP), or continue hand-flying smoothly via the HUD/PFD Flight Director.
5. **Acceleration & Flap Retraction (1,000–1,500 ft AGL):**
   - Passing acceleration height, pitch lowers toward `200–250 KIAS` and FADEC/AT transitions from **`TO`** to **`CLB`** thrust.
   - Accelerating past **$V_{FS}$** (and safely above minimum flap retraction speed):
     - If departing with **Flaps 2**, retract **Flaps 2 → Flaps 1** above `V2 + 10`, then **Flaps 1 → Flaps 0 (UP)** passing **$V_{FS}$** (keeping below **$V_{FE}$ 1 210 KIAS**).
     - If departing with **Flaps 1**, retract **Flaps 1 → Flaps 0 (UP)** passing **$V_{FS}$**.
6. **After Takeoff Checklist:** Verify Gear UP & locked, Flaps 0, Autobrakes **OFF**, **TAXI / LANDING** lights **OFF** passing `10,000 ft`, and cabin pressurization climbing smoothly on the `ECS` synoptic.

> [!NOTE]
> **Why It Matters — OEI Engine Failure & FBW Rudder Assist:**
> If an engine fails after $V_1$, the Praetor 600's Flight Control Computers automatically inject most of the corrective rudder and aileron needed to keep the wings level and arrest yaw — deliberately leaving a **small residual sideslip** as a tactile/visual cue so the pilot immediately recognizes which engine failed and applies gentle finishing rudder to zero the slip indicator!

---

## Phase 6: Climb, Cruise, Fuel Transfer & Automation Management

### Step 6.1: Climb Profile & Transition Altitude
1. **Standard Climb Schedule:**
   - **Below 10,000 ft:** `250 KIAS` (respecting airspace/SID limits).
   - **10,000 ft to Crossover (~FL270–FL280):** `270–280 KIAS` (FMS `FLC` or `VNAV` mode with `AT` holding `CLB` thrust).
   - **Crossover to Cruise (FL410–FL450):** `Mach 0.74–0.76`.
   - At typical weights, the Praetor 600 climbs cleanly from sea level to **FL300 in ~10 minutes** and directly to **FL410–FL430 in ~17–22 minutes** (stepping to **FL450** once weight drops below ~38,000–39,000 lb on heavy long-range missions).
2. **Transition Altitude (`18,000 ft` US / local TA elsewhere):** Press **`STD`** on both PFD baro knobs and the standby IESI (`29.92 inHg / 1013 hPa`).
3. **Anti-Ice Monitoring:** In visible moisture with `TAT ≤ +10°C` (and `SAT > -40°C` in climb/cruise), confirm **ENG / WING / STAB ANTI-ICE** activates automatically in `AUTO` (or select `ON`). Watch Working Title's engine display — opening wing/stab anti-ice bleeds immediately elevates **ITT** and slightly lowers max available `N1` thrust!

### Step 6.2: Cruise Management, Ventral Fuel Transfer & Cabin Pressurization
1. **Cruise Speed Selection (`PERF` → `CRZ` or FCP Speed Knob):**
   - **High-Speed Cruise (HSC):** `Mach 0.82` (~466 KTAS at FL430, burning `~1,800–1,950 pph` total).
   - **Normal / Optimal Cruise:** `Mach 0.80` (~445–455 KTAS at FL450, burning `~1,560–1,750 pph` total, giving **3,719 NM** range).
   - **Long-Range Cruise (LRC):** `Mach 0.76` (~433 KTAS at FL450, unlocking the full **4,018 NM** intercontinental range with 4 pax & NBAA IFR reserves).
   - Never exceed **$M_{MO}$ 0.83** (or **$V_{MO}$ 320 KIAS** below 29,833 ft).
2. **Pressurization Check (`ECS` Synoptic):**
   - Verify cabin differential holds smoothly up to **`9.73 psid`** (displayed ~`9.7 PSI`), maintaining a **`5,800 ft`** cabin altitude at **FL450** (and ~`4,800 ft` at FL410).
   - Remember: if the main **PACK** ever fails, **BACKUP PACK** mode still sustains full pressurization all the way to **FL450** (with temperature regulated to ~75°F / 24°C).
3. **Automatic Pressurized Ventral Fuel Transfer (`FUEL` Synoptic):**
   - On flights carrying more than `13,051 lb` of fuel, monitor the **Forward (1,433 lb)** and **Aft (1,653 lb)** ventral belly tanks.
   - As the wing tanks burn down, **engine bleed air automatically pressurizes the ventral tanks**, transferring fuel from the **Aft Ventral → Forward Ventral → Left & Right Wing Tanks** with zero manual intervention required.
   - Watch the **FUEL** synoptic (and Working Title's EFB Fuel page) to verify wing balance stays within normal limits (`≤ 300–400 lb` imbalance; if an imbalance develops, use **FUEL XFEED** per Electronic Checklist).
   - Monitor **actual vs. sensed fuel temperature** at high-altitude cruise (`Jet-A` minimum bulk fuel temperature **`-40°C`**; if approaching limit in extreme polar air masses, descend or increase Mach to raise ram air total temperature).

### Step 6.3: Pro Line Fusion Autopilot & FBW Envelope Architecture
The Praetor 600 features **two independent Flight Guidance Channels** and **two independent Flight Control Computers (FCCs)**, providing full redundancy and dual-lane precision approach guidance:

- **Lateral Modes *(Glareshield / FCP)*:**
  - **`NAV` (LNV / LOC):** Tracks active FMS flight plan (including offsets, holds, and RNP legs) or captures VOR/LOC courses.
  - **`HDG`:** Follows selected cyan heading bug (press knob center to sync to current heading).
  - **`BANK` (1/2 Bank):** Automatically limits bank angle at high altitudes (typically above ~FL250–FL270) to preserve buffet margin.
- **Vertical Modes *(Glareshield / FCP)*:**
  - **`FLC`:** Pitch-for-speed climb/descent (pair with `FMS` magenta speed or `MAN` cyan speed).
  - **`VNAV`:** Armed alongside `FLC` / `VPATH` to obey all SID/STAR altitude and speed constraints automatically.
  - **`VS`:** Vertical Speed hold via thumbwheel (ideal for smooth ATC-assigned step climbs/descents).
  - **`ALT`:** Holds current altitude; **`ALT SEL`** captures preselected altitude automatically.
- **Fly-By-Wire Envelope Protections *(Normal Mode vs. Direct Mode)*:**
  - **Active Turbulence Reduction:** Samples inertial/air-data sensors ~100 times/second to damp vertical gust accelerations while remaining strictly within RVSM altitude tolerances.
  - **Active Load Alleviation:** Above `2.0g`, both ailerons symmetrically deflect upward to shed outboard lift and reduce wing-root bending stress.
  - **Soft Limits (Return on Release):** `33°` bank angle; `+30°` pitch up / `-15°` pitch down.
  - **Hard Limits (Non-Overridable in Normal Mode):** Load factor `+2.5g / -1.0g` clean (`+2.0g / 0.0g` flaps extended); Low-Speed / High-AoA protection (autothrottle wakes at `1.13 V_S`, FBW caps AoA at `V_AOA` / `1.03 V_S` so the jet cannot be stalled even with full aft stick); Overspeed protection (above `320 KIAS / M 0.83`, AT retards and FBW raises the nose while keeping full roll authority).
  - **Direct Mode Reversion:** Triggered automatically if 3 of 4 SmartProbes fail or both Hydraulic Systems 1 & 2 are lost (or selectable manually via the Overhead `FBW` panel for training). In Direct Mode, all protections and auto-trim drop off — hand-fly and trim conventionally!

> [!CAUTION]
> **Sim Rate & FBW Stability:**
> Never exceed **4× sim rate** in MSFS 2024. Above 4×, the simulator's physics tick rate can no longer feed Working Title's 100 Hz closed-loop FBW and Active Turbulence Reduction solver reliably, which can induce pitch oscillations.

---

## Phase 7: Descent & Approach (Normal 3.0° & Steep 5.5°)

### Step 7.1: Top of Descent (TOD) Planning & Descent Execution
1. **Arrival & Landing Setup (`PERF` → `LANDING` & `ARRIVAL`):**
   - Roughly **80–100 NM** before Top of Descent, pull destination ATIS/METAR and program the STAR, runway, and approach (ILS, RNAV/LPV, or 5.5° Steep Approach) in the FMS.
   - Enter landing airport wind, OAT, QNH, runway surface condition, and landing flap configuration (**Flaps FULL** standard; **Flaps 3** for high-gust/abnormal or reduced-flap landings).
   - Review FMS-computed **$V_{REF}$** (typically **`108–116 KIAS`** at normal landing weights `29,000–34,000 lb`), **$V_{APP}$** ($V_{REF} + 5$ kt minimum, up to $+15$ kt for half steady headwind + full gust factor), and unfactored landing distance — click **`SEND`** to bug the PFD and HUD.
   - Confirm **Estimated Landing Weight ≤ 37,479 lb (17,000 kg)**.
   - Check the synchronized **Approach Chart** on the MFD and brief minimums (`DA / BARO` or `RA` for SA CAT I SVGS down to `150 ft RA`).
2. **Initiate Descent (TOD):**
   - A `3.0°` idle-thrust descent from FL450 requires roughly **`135–145 NM`** (`3 × altitude in thousands + 10 NM` deceleration buffer).
   - Dial **ALT** preselector down to your cleared lower altitude (or bottom of STAR) **before** reaching `TOD`.
   - With **`VNAV`** active and `SPEED` in **`FMS`**, the Praetor 600 automatically pitches onto **`VPATH`** at `TOD` and retards autothrottles toward idle (`Mach 0.78` → `280 KIAS` → `250 KIAS` below `10,000 ft`).
3. **Speedbrakes (Multifunction Spoilers):**
   - If high on profile or slowed by tailwinds, smoothly deploy the **Speedbrake Lever *(Center Pedestal)*** to increase descent rate without exceeding $V_{MO}/M_{MO}$.
   - **Auto-Stow Logic:** Speedbrakes automatically stow below **`160 KIAS`**, at high thrust settings, or near high-AoA limits — triggering a `"SPEEDBRAKE LEVER DISAGREE"` CAS caution until you physically move the lever back to `RET (0)`.
4. **Transition Level (`FL180` US / local TL):** Press **BARO** knob to exit `STD` and set local destination QNH on both PFDs and the standby IESI.
5. **Passing 10,000 ft:** Verify airspeed **`≤ 250 KIAS`**, **LANDING** lights **ON**, **FASTEN SEATBELTS** sign **ON**, and verify **Ventral Fuel Tanks empty** (all remaining fuel in wings).

### Step 7.2: Approach & Pattern Configuration Schedule

| Approach Segment | Target Airspeed | Flap Setting | Gear / Spoilers | Autothrottle / Power & Guidance |
| :--- | :--- | :--- | :--- | :--- |
| **Terminal Arrival (< 10,000 ft)** | `250 KIAS` → `210 KIAS` | `Flaps 0` (UP) | Gear UP / Spoilers as needed | `VNAV` / `FLC` (`AT` active); decelerate cleanly |
| **Downwind / Base / Initial Vector (~15–18 NM)** | `180–200 KIAS` | **`Flaps 1`** ($V_{FE}$ 210) | Gear UP / Spoilers RET | `HDG` or `LNV`, `ALT` / `VPATH`; arm `APPR` when cleared |
| **LOC / Final Course Intercept (~8–10 NM)** | `160–170 KIAS` | **`Flaps 2`** ($V_{FE}$ 185) | Gear UP | Capture `LOC` / `LPV`; verify dual-lane guidance on ILS |
| **1–2 Dots Before GS / FAF (~5–6 NM)** | `140–150 KIAS` | **`Flaps 3`** ($V_{FE}$ 185) | **Gear DOWN** ($V_{LO}$ 250) | Confirm 3 green; **Autobrake `LO` / `MED` / `HI`** set |
| **Final Approach (Stabilized by 1,000 ft IMC / 500 ft VMC)** | **$V_{APP}$** ($V_{REF} + 5$ kt, typ. `113–121 KIAS`) | **`Flaps FULL`** ($V_{FE}$ 170) | Gear DOWN / Spoilers RET *(or STEEP APPR active)* | `GS` / `GP` captured; `AT` holding $V_{APP}$ (`~42–50% N1`) |
| **Threshold / Flare (`50 ft → 30 ft AGL`)** | **$V_{REF}$** (typ. `108–116 KIAS`) | **`Flaps FULL`** | Gear DOWN | `AT` retards to **IDLE at 30 ft**; gentle flare & touchdown |

### Step 7.3: Steep Approach Procedure (5.5° — e.g., London City `EGLC`)
To fly a certified **5.5° Steep Approach** (such as London City Airport's `1,508 m` / `1,199 m` usable Docklands runway):

1. **Configure Early:** Be completely configured — **Gear DOWN**, **Flaps FULL**, and stabilized at **$V_{REF}$** — **before** the Final Approach Fix (typically 1–2 NM prior to glideslope intercept). Steep approaches leave zero time to shed excess speed once pitched down `-5.5°`.
2. **Engage Steep Approach Mode *(Overhead / Pedestal / FMS as equipped)*:**
   - Selecting **Steep Approach** allows the Flight Control Computers to **automatically modulate the multifunction wing spoilers symmetrically** during final descent.
   - This adds controlled aerodynamic drag so the Honeywell HTF7500E cores stay spooled above ground idle (~50%+ `N1`), guaranteeing instant spool-up response in the event of a go-around while keeping sink rate (`~1,050–1,150 fpm` at `110–115 kt` groundspeed) tightly controlled.
3. **Select Autobrakes `HI` (or `MED`)** and brief a **firm, no-float touchdown** in the touchdown zone — do not bleed energy trying to grease a steep approach onto a short runway.
4. **Flare Earlier & Crisp:** Because sink rate on a `5.5°` path is nearly double a `3.0°` glideslope, begin arresting descent rate smoothly around **`40–50 ft AGL`** to avoid a hard landing, then fly the mains onto the runway without floating.

### Step 7.4: Before Landing Checklist
1. **Landing Gear:** **DOWN — 3 GREEN** (`GEAR` status verified).
2. **Flaps:** **`FULL`** (or `3` if briefed for reduced-flap landing), green indicator matches FMS `LANDING` page.
3. **Speedbrakes:** **RET (0)** (ground spoilers auto-armed; or Steep Approach spoiler modulation active).
4. **Autobrakes:** Set **`LO`** (`6 ft/s²`, long dry runways), **`MED`** (`10 ft/s²`, standard runways), or **`HI`** (short/wet runways or London City steep approach).
5. **Anti-Ice:** As required for icing conditions.
6. **Missed Approach Altitude:** Dialed into the FCP **ALT** preselector once established on glideslope/glidepath!
7. **Electronic Checklist:** Verify **Before Landing** checklist complete on `CHKLIST` pane.

---

## Phase 8: Landing Technique, Derotation & Rollout

### Step 8.1: Flying the Final Approach — HUD & TCS Trim
1. **Autopilot Disconnect:** Disengage **`AP`** via the red pushbutton on the sidestick (`"AUTOPILOT"` chime) once visual and stabilized (typically 500–1,000 ft AGL, or down to `150 ft RA` on SA CAT I SVGS approaches). Leave **`AT`** engaged down to touchdown — Embraer's autothrottle is certified all the way into the flare!
2. **Flying the HUD / PFD Flight Path Vector ("Jelly in the Doughnut"):**
   - Place the circular **Flight Path Vector (FPV)** directly over the dashed **`-3.0°` Flight Path Angle (FPA)** reference line (or `-5.5°` on steep approaches) aimed at the runway aiming point markers, and keep the magenta Flight Director cue centered inside the FPV circle.
3. **Touch Control Steering (TCS) Trim:**
   - With gear and flaps down and autopilot off, Normal Mode FBW introduces subtle speed-stability feel so you sense speed deviations through the stick. If you feel any residual pitch stick force on final, press and release the **TCS** button on the sidestick — the FBW immediately trims out the stick force to match your current approach speed.
4. **Crosswind Technique Below 20 ft AGL:**
   - Above 20 ft, FBW coordinates turns automatically. Passing **`20 ft AGL`**, the flight control computers automatically **suppress yaw/roll coupling**, allowing you to kick out the crab with conventional rudder and dip the upwind wing smoothly onto centerline!

### Step 8.2: Flare, Touchdown, Auto-Derotation & Rollout
1. **30-Foot Callout & Autothrottle Retard:**
   - Listen to the radar altimeter countdown: **`"100"` ... `"50"` ... `"30"`**.
   - At **`30 ft AGL`**, the autothrottles automatically retard to **IDLE** (if flying manual thrust, smoothly pull levers to **IDLE** at `30–20 ft`).
   - Apply a gentle, modest aft nudge on the sidestick (`~2°–3°` pitch increase) to arrest the sink rate — **do not over-flare**; the Praetor 600's swept wing sits close to the pavement in ground effect and settles cleanly onto the main gear.
2. **Touchdown & Automatic Derotation:**
   - The moment the main wheels compress the weight-on-wheels (WOW) switches, three things happen in concert:
     - **Ground Spoilers** deploy automatically across all three multifunction panels per wing, dumping residual lift and planting weight onto the carbon brakes.
     - **FBW Automatic Derotation** smoothly lowers the nosewheel onto the runway at **`2°/second`** (avoid slamming forward stick; let the jet fly the nose onto the centerline).
     - **Autobrakes (`LO / MED / HI`)** engage automatically with anti-skid modulation — **keep your feet off the brake pedals** until ready to disarm autobrakes, because manual pedal pressure immediately disengages autobraking!
3. **Thrust Reversers:**
   - Once the main wheels are firmly planted (and nosewheel lowering), lift the piggyback reverse levers on the Center Pedestal and pull aft into **MAX REVERSE** (confirm green **`REV`** annunciations on EICAS).
   - At **`60 KIAS`**, smoothly stow thrust reversers back to **IDLE** to prevent hot-gas re-ingestion and FOD intake damage.
4. **Vacate Runway:** Take manual braking smoothly around `30–40 KIAS` (disarming autobrakes), steer onto the high-speed or standard turnoff with the rudder pedals (remember: full `±62°` steer-by-wire authority returns below `10 kt`), and pause clear of the hold-short line.

### Step 8.3: Go-Around Procedure (If Unstabilized or Missed Approach)
1. Press the **`TO/GA`** pushbutton on the left thrust lever (if `AT` is off, push thrust levers to `TO` immediately).
2. Rotate smoothly into the `TO/GA` pitch bar (`~10°–12°` nose up).
3. Retract **Flaps** one notch (e.g., `FULL` → `2` or `1`, confirming speed above $V_{REF}$).
4. **Positive Rate → Landing Gear UP.**
5. At acceleration altitude, clean up remaining flaps passing $V_{FS}$, engage `AP` (`> 400 ft AGL`), and track the published missed approach procedure.

---

## Phase 9: After Landing, Cool-Down & Shutdown

### Step 9.1: After-Landing Flow *(Clear of Runway)*
1. **Flaps *(Center Pedestal)*:** Retract to **Flaps 0 (UP)**.
2. **Speedbrakes *(Center Pedestal)*:** Verify **RET (0)** (ground spoilers stow automatically).
3. **Autobrakes:** Turn **OFF**.
4. **Exterior Lights *(Overhead Panel)*:** **STROBE** and **LANDING** lights **OFF**; **TAXI** light **ON**; **NAV** and **BEACON** remain **ON**.
5. **Anti-Ice & Weather Radar:** Turn **ENG / WING / STAB ANTI-ICE** back to **AUTO / OFF** as required; set **Weather Radar** to **STBY**; set **Transponder** to **STBY / GND** (per airport ADS-B ground rules).
6. **APU Start (Optional for Ramp Power):** If no GPU will be connected at the FBO, start the **APU** during taxi-in (`OFF` → `ON` → pause → `START`) so electrical power and cabin air are seamless upon engine shutdown.

### Step 9.2: Thermal Stabilization & Engine Shutdown *(At Parking Stand)*
1. **Parking Brake *(Center Pedestal)*:** Stop on the marshal's mark and set **PARKING BRAKE** (`SET`).
2. **Thermal Cool-Down (`2–3 Minutes` at Idle):**
   - Allow both **Honeywell HTF7500E** engines to run at **ground idle** for **`2–3 minutes`** after thrust reverser use (taxi-in time counts toward this cool-down).
   - *Why it matters:* After reverse thrust and landing loads, the 2-stage HPT rotor and turbine case sit at very different thermal masses. Rushing shutdown causes uneven thermal contraction ("bowed rotor" and tip-rub risk) and cokes oil inside hot turbine bearings. Watch **ITT** stabilize cleanly below ~`480–500°C`.
3. **Transfer Electrical & Bleed Power:** Verify **APU GEN** (or connected **28V DC GPU**) is online before securing engines.
4. **Shutdown Engines (`#1` and `#2`) *(Center Pedestal)*:**
   - Lift the clear guards and rotate **ENG 1** and **ENG 2** rotary switches from **RUN** to **STOP**.
   - Verify fuel flow drops immediately to `0 pph`, `N1`/`N2` spool down smoothly, and `ITT` falls cleanly.
5. **Beacon Light *(Overhead Panel)*:** Turn **BEACON** **OFF** once both fans have spooled down safely.
6. **Passenger Signs & Cabin Door:** Turn **FASTEN SEATBELTS** **OFF**; verify cabin differential pressure reads **`0.0 psid`** before opening the main airstair door!

### Step 9.3: Securing the Aircraft *(Cold & Dark)*
1. **Hydraulics & Fuel Pumps *(Overhead Panel)*:** Verify electric hydraulic pumps and fuel pumps **OFF / AUTO** (as per Securing Checklist).
2. **External & Cockpit Lights *(Overhead Panel)*:** Turn **TAXI**, **NAV**, and panel/cabin lights **OFF** (once passengers have deplaned).
3. **APU & Bleed Air *(Overhead Panel)*:** Turn **PACK** and **APU BLEED** **OFF**; rotate **APU** to **OFF** (allow automatic cool-down cycle to complete before removing battery power!).
4. **GPU & Batteries *(Overhead Panel)*:** Disconnect **GPU** (if used), then turn **BATT 1** and **BATT 2** to **OFF** once the APU has completely spooled down (`0% RPM`, intake door closed).
5. **Exterior Walkaround *(Optional)*:** Reinstall wheel chocks and engine/probe covers if parking overnight.

---

## Quick-Reference Sheet

### Power & Configuration Schedule

| Flight Phase | Thrust / FADEC Mode | Target `N1` / `N2` | Flaps | Gear / Spoilers | Autobrakes / Aux | Target Airspeed |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Ground Idle / Taxi** | `IDLE` (`N2` governed) | `~21–24% N1` / `58–62% N2` | `0` → `1` or `2` | Gear DOWN / RET | `OFF` → `RTO` | `≤ 20 kt` straight / `≤ 10 kt` turns |
| **Takeoff (5 min; 10 min OEI)** | `TO` (`AT > 40° TLA`) | FADEC `TO` (`7,528 lbf` ea) | `1` (~7°) or `2` (~21°) | Gear DOWN → UP | `RTO` armed | Rotate $V_R$ → $V_2 + 15$ KIAS |
| **Initial Climb / Cleanup** | `CLB` (`AT` / `FLC`) | FADEC `CLB` | `0` above $V_{FS}$ | Gear UP / RET | `OFF` | `200` → `250 KIAS` (< 10,000 ft) |
| **Enroute Climb** | `CLB` (`VNAV` / `FLC`) | FADEC `CLB` | `0` (UP) | Gear UP / RET | Ventral Xfer `AUTO` | `270–280 KIAS` → `M 0.74–0.76` |
| **Long-Range Cruise (4,018 NM)** | `CRZ` (`AT` `VNAV`) | `~82–86% N1` (FL450) | `0` (UP) | Gear UP / RET | Cabin `5,800 ft` (`9.73 psid`) | `M 0.76` (~433 KTAS) |
| **Normal / Optimal Cruise** | `CRZ` (`AT` `VNAV`) | `~86–90% N1` (FL430–450) | `0` (UP) | Gear UP / RET | Ventral Xfer `AUTO` | `M 0.80` (~445–455 KTAS) |
| **High-Speed Cruise** | `CRZ` (`AT` `VNAV`) | `~90–93% N1` (FL410–430) | `0` (UP) | Gear UP / RET | Ventral Xfer `AUTO` | `M 0.82` (up to `466 KTAS`) |
| **Enroute Descent** | `IDLE` (`VPATH` / `FLC`) | Flight Idle | `0` (UP) | Spoilers as needed (`> 160 kt`) | Anti-Ice `AUTO` | `M 0.78` → `280` → `250 KIAS` |
| **Initial / Intermediate Approach** | `AT` Speed Hold | `~45–55% N1` | `1` → `2` → `3` | Gear DOWN by FAF | `LO` / `MED` / `HI` | `180` → `160` → `140 KIAS` |
| **Final Approach (3.0° / 5.5°)** | `AT` Speed Hold | `~42–55% N1` | **`FULL`** *(or `3`)* | Gear DOWN *(5.5°: Auto-Spoilers)* | `MED` (`HI` for 5.5°/short) | $V_{APP}$ ($V_{REF} + 5$, typ. `113–121 KIAS`) |
| **Flare & Rollout** | `AT` `IDLE` (30 ft) → `REV` | `MAX REV` → `IDLE` by 60 kt | **`FULL`** | Auto Ground Spoilers | Auto-Derotate (`2°/s`) | $V_{REF}$ (`108–116 KIAS`) → `60 kt` stow rev |
| **Cool-Down & Shutdown** | `IDLE` (2–3 min) → `STOP` | `~58–62% N2` → `0%` | `0` (UP) | Gear DOWN / RET | `PARKING BRAKE SET` | `0 kt` (APU/GPU online) |

### Airspeed & Structural Limitations

| Limitation | Value | Notes |
| :--- | :--- | :--- |
| **$V_{MO}$ (Max Operating Speed)** | **`320 KIAS`** | Sea level to `29,833 ft`; Normal Mode FBW overspeed protection active |
| **$M_{MO}$ (Max Operating Mach)** | **`Mach 0.83`** | At and above `29,833 ft` (High-Speed Cruise: `466 KTAS` / `M 0.82`) |
| **$V_{FE}$ — Flaps 1 (~7°)** | **`210 KIAS`** | Standard takeoff / initial terminal configuration |
| **$V_{FE}$ — Flaps 2 (~21°)** | **`185 KIAS`** | Short-field takeoff / intermediate approach |
| **$V_{FE}$ — Flaps 3** | **`185 KIAS`** | Pre-final / reduced-flap landing configuration |
| **$V_{FE}$ — Flaps FULL** | **`170 KIAS`** | Normal & 5.5° steep-approach landing configuration (4th extended detent) |
| **$V_{LO}$ (Max Gear Operating)** | **`250 KIAS`** | Extension and retraction |
| **$V_{LE}$ (Max Gear Extended)** | **`250 KIAS`** | Flying with gear down and locked |
| **$V_A$ (Design Maneuvering)** | **`205 KIAS`** | Up to `20,000 ft` |
| **RAT Minimum Airspeed** | **`135 KIAS`** | No altitude restriction above `135 KIAS` |
| **Speedbrake Auto-Stow** | **`160 KIAS`** | Auto-retracts below 160 KIAS or at high thrust/AoA |
| **$V_{MCG}$ / $V_{MCA}$ (Approx.)** | **`98 / 103 KIAS`** | Minimum control speeds (ground / air), OEI |
| **Max Demonstrated Crosswind** | **`25 kt`** | Yaw/roll coupling suppressed below `20 ft AGL` |
| **FBW Load Factor (Normal Mode)** | **`+2.5g / -1.0g`** clean | **`+2.0g / 0.0g`** flaps extended; Active Load Alleviation above `2.0g` |
| **FBW Soft Envelope Limits** | **`33°` bank / `+30° / -15°` pitch** | Returns to limit when sidestick released (Normal Mode) |

### Weights, Fuel & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Limit |
| :--- | :--- | :--- | :--- |
| **Ramp / Takeoff Weight** | — | BOW `~25,300 lb` | MRW **`42,990 lb`** (`19,500 kg`) / MTOW **`42,858 lb`** (`19,440 kg`) |
| **Landing / Zero Fuel Weight** | — | — | MLW **`37,479 lb`** (`17,000 kg`) / MZFW **`28,660 lb`** (`13,000 kg`) |
| **Usable Fuel Capacity** | — | Wing `13,051 lb` + Ventral `3,086 lb` | **`16,138 lb`** (`7,320 kg`) total (`6,526×2` wing, `1,433` fwd, `1,653` aft) |
| **Fuel Bulk Temperature** | **`-40°C`** (Jet-A) | `-20°C` to `+40°C` | `+50°C` |
| **Engine Thrust (HTF7500E)** | — | MCT `~30.5–32 kN` | **`7,528 lbf`** (`33.49 kN`) each, flat-rated `ISA + 18°C` (5 min / 10 min OEI) |
| **Engine `N1` / `N2` Reference** | Idle `~21% N1` / `~58% N2` | `100% N1` = `10,156 RPM` | `100% N2` = `28,100 RPM` (FADEC-protected overspeed limits) |
| **Engine `ITT`** | — | `430–880°C` (idle to climb/cruise) | **`860°C`** start transient / FADEC-protected takeoff & MCT limits |
| **Engine Oil Temp / Pressure** | **`40°C`** for takeoff / `≥ 35 PSI` idle | `60–115°C` / `45–85 PSI` | `135°C` max oil temp (FADEC/CAS monitored) |
| **Hydraulic Pressure (Sys 1/2/3)** | `2,500 PSI` | **`3,000 PSI`** (`2,800–3,200 PSI`) | `3,500 PSI` relief (axial-piston pumps + PTU + accumulators) |
| **Electrical System (28V DC)** | `24.0 V` (batteries) | **`28.0–28.5 V`** (Engine/APU Gens) | Dual Engine Gens + APU Gen + 2 Batteries + Automatic/Manual RAT |
| **Pressurization / Ceiling** | `0.0 psid` (door open) | **`5,800 ft` cabin at FL450** | **`9.73 psid`** max differential / **`FL450`** (`45,000 ft`) ceiling |
| **Nosewheel Steering (SBW)** | — | `±62°` (`≤ 10 kt`) → `±3°–4°` (`≥ 68 kt`) | Rudder-pedal steer-by-wire (no cockpit tiller) |
| **Autobrake Deceleration** | `LO`: `6 ft/s²` | `MED`: `10 ft/s²` | `HI` / `RTO`: Max anti-skid carbon braking |
