# Airbus A300-600R / A300-600RF Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the iniBuilds A300-600R Airliner (MSFS 2020 & MSFS 2024 Premium / Compatible Editions)

Welcome to the left seat of the **Airbus A300-600R** (`A300B4-600R`) and its purpose-built express freighter sibling, the **Airbus A300-600RF** (`A300F4-600R`) — ICAO type designator **`A306`**, Wake Turbulence Category **HEAVY**. Powered by either twin **General Electric CF6-80C2A5 / A5F** high-bypass turbofans (**61,500 lbf / 273.6 kN** each, $N_1$-controlled) or twin **Pratt & Whitney PW4158** turbofans (**58,000 lbf / 258.0 kN** each, **EPR**-controlled), the A300-600R is the missing evolutionary link between classic 1970s mechanical widebodies and the modern digital Airbus fleet.

If you are stepping over from an A320 or A350, forget almost every habit you brought with you. The A300-600R has **no sidestick and no Airbus Normal Law fly-by-wire**. Instead, you grip a **traditional control yoke** connected through **hydro-mechanical** elevators, ailerons, and rudder backed by three independent **3,000 PSI** hydraulic systems (**Green, Yellow, and Blue** plus two Power Transfer Units and a Ram Air Turbine). Its **autothrottle physically moves the thrust levers** rather than locking into fixed detents, taking its thrust limits from a dedicated **Thrust Rating Panel (TRP)** (`TO`, `FLEX`, `MCT`, `CL`, `CRZ`). Up on the **Overhead Panel**, you must physically engage six **Flight Control / Augmentation levers** (**`PITCH TRIM 1 & 2`**, **`YAW DAMPER 1 & 2`**, and **`ATS 1 & 2`**) before the stabilizer trim, yaw damper, or autothrottle will even wake up. Below the **Glare Shield**, an early-generation **two-CRT ECAM** (Upper `E/WD` and Lower `SD`) sits alongside **classic round-dial engine gauges**, while **68,150 liters** of Jet A-1 circulate through inner, outer, center, and an automated **horizontal-stabilizer Trim Tank** that pumps fuel aft above **FL255** to slash cruise trim drag.

The **iniBuilds A300-600R Airliner** for **Microsoft Flight Simulator 2020** and **MSFS 2024** (available as a free **Compatible Edition** and native **MSFS 2024 Premium Edition v1.0.5–v1.0.7+**) models both **Passenger** and **Freighter** airframes across both **GE CF6** and **PW4158** powerplants. Key simulation features include a deep **EFB** (SimBrief OFP import, **Navigraph & LIDO charts**, passenger/ULD cargo loading, ground equipment, engine covers & chocks toggles, realistic **brake/tire/oil/APU wear & maintenance**, and **Top of Descent [TOD] auto-pause**), switchable **Classic Radio Stack** vs. **Modern IDC (Integrated Display Control) / Honeywell FMS** avionics with CPDLC and curved-path LNAV/VNAV/holds, and MSFS 2024 Premium upgrades (**walkable passenger & freighter airstairs**, **dynamic nitrogen-pressure tire deformation**, **openable GE engine cowlings**, enhanced crosswind aerodynamics, and modular LODs).

This tutorial takes you from a completely **Cold & Dark** flight deck through **EFB dispatch, overhead dark-cockpit setup, IRS alignment, MCDU/FMS programming, GE/PW engine start, heavy widebody taxi, FLEX/TOGA takeoff, `PROFILE` / `LVL/CH` climb, Trim-Tank cruise, energy-managed descent, stabilized approach (`15/0` -> `15/15` -> `15/20` -> `30/40`), manual or CAT III `LAND` autoland, rollout, and shutdown**. Every step tells you **exactly which physical panel and switch to operate** and explains **how the real A300-600R works underneath**.

---

## 0. Before You Fly: iniBuilds A300-600R Orientation & Setup

### Critical Avionics, Throttle & Loading Rules

> [!IMPORTANT]
> **Four Non-Negotiable Setup Rules Before Powering the A300-600R:**
> 1. **Mandatory EFB Throttle Calibration (Moving Autothrottle, NOT Fixed Detents):** Unlike the A320/A350/A380, the A300-600R has **no `CL` or `FLX/MCT` physical detents** — its thrust levers move continuously from `IDLE` to full forward under servo control when `ATS` is engaged. Before your first flight, open the **EFB -> Settings -> Throttle Calibration** app. First choose **`REVERSE ON AXIS: YES`** (if your hardware quadrant has a reverse range on the same axis) or **`NO`** (if you trigger reverse via a button/detent switch). Click **`START CALIBRATION`**, position your levers at physical idle and press **`SET IDLE POSITION`**, push full forward and press **`SET TOGA POSITION`**, and confirm the green **`THROTTLE CALIBRATION IS SAVED`** banner. If calibration ever glitches, toggle `REVERSE ON AXIS` between `YES`/`NO` to reset, or delete `ThrottleData.ini` inside the aircraft's `WASM/work` folder.
> 2. **Never Use the Default MSFS Weight & Balance Menu:** Always load passengers, freighter **ULDs** (Unit Load Devices), and fuel exclusively through the **EFB -> Weight & Balance / Payload & Fuel** pages (ideally synced from **SimBrief**). Using the stock MSFS payload sliders bypasses the A300-600R's multi-tank distribution (Outer, Inner, Center, and Tail Trim Tank) and corrupts the live **Center of Gravity (`CG`)** and takeoff stabilizer trim calculations.
> 3. **Know Your Powerplant Before Briefing (`N1` vs. `EPR`):**
>    - **GE CF6-80C2A5 (`A300-605R` / `605RF`):** Primary thrust gauge is **$N_1$ (%)**; takeoff EGT redline is **960°C** (ground start **750°C**); starter cutout at **50% $N_2$**.
>    - **Pratt & Whitney PW4158 (`A300-622R` / `622RF`):** Primary thrust gauge is **EPR** (Engine Pressure Ratio, $P_{t7}/P_{t2}$); takeoff EGT redline is **650°C** (ground start **535°C**); starter cutout at **45% $N_2$**.
> 4. **Verify Units (KG vs. LBS) Across SimBrief, EFB, and Cockpit:** Real-world European/Asian A300-600R fleets operate in **metric kilograms (`kg`)** while U.S. express freighter fleets (FedEx, UPS) operate in **pounds (`lb`)**. Set your preferred unit in **EFB -> Settings** so the EFB, MCDU, and SimBrief OFP agree 100% — and note that the MCDU `INIT B` page accepts weights in **metric tonnes (`1,000 kg`)** or **thousands of pounds (`1,000 lb`)** (e.g., `122,400 kg` = `122.4`).

> [!TIP]
> **iniBuilds A300-600R EFB, Avionics & MSFS 2024 Premium Setup Notes:**
> - **Classic Radio Stack vs. Modern IDC (Integrated Display Control):** In **EFB -> Aircraft Settings**, you can swap the **Center Pedestal** between the original 1980s dual VHF/HF rotary radio stack and the modernized **IDC** panel (modeled on upgraded cargo fleets), which integrates VHF/HF tuning, TCAS/transponder, and **CPDLC** (Hoppie / BeyondATC / SayIntentions compatibility). Choose your layout before starting your cockpit flow.
> - **Curved-Path LNAV & Pause at TOD:** In **EFB -> Settings**, enable **Curved Path** for smooth turn-anticipation arcs on the Navigation Display, and enable **Pause at TOD** (v1.0.7+) if you plan to step away during long-haul cruise — the sim automatically pauses just prior to Top of Descent.
> - **Engine Covers, Chocks & MSFS 2024 Walkaround:** In **MSFS 2024 Premium Edition**, engine covers, pitot covers, and wheel chocks can be toggled directly from the **EFB -> Ground Equipment** page (and v1.0.5+ lets you disable engine covers by default on Cold & Dark spawns). If you enjoy the MSFS 2024 exterior walkaround, you can walk directly up the **passenger or freighter airstairs**, inspect **dynamic weight-sensitive tire deformation**, open the cargo doors, and unlatch the **engine fan cowlings** (openable on the **GE CF6** variant).
> - **Maintenance & Wear Simulation:** The iniBuilds EFB tracks cumulative **brake wear, tire wear, engine oil quantity, hydraulic fluid, and APU wear** across flights. Check the **EFB -> Maintenance** page during preflight — worn brakes overheat faster, and low oil or worn tires can trigger genuine operational faults!
> - **Hardware Yoke, Tiller & Trim Bindings:** Bind a dedicated **Nosewheel Steering / Tiller axis** (or enable rudder-linked steering in the EFB if you lack a tiller), bind **Electric Pitch Trim Up/Down** to your yoke hat switch, and map a convenient **Autopilot Disconnect** and **Autothrottle Disconnect** button (matching the yoke red pushbutton and throttle-lever instinctive disconnect buttons). Note that **Flaps** have **five detents** (`0/0`, `15/0`, `15/15`, `15/20`, `30/40`).

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nBats, GPU/APU, IRS\nOverhead Levers & FMS"] --> B["2. Pushback & Start\nAPU Bleed, Packs Off\nStart #2 then #1"]
    B --> C["3. After Start & Taxi\nFlaps 15/0 or 15/15\nF/CTL Check & Tiller"]
    C --> D["4. Before Takeoff\nT.O Config Test, TRP\nPacks, Lights & Lineup"]
    D --> E["5. Takeoff & Initial\n40% -> TO/FLEX, ATS\nRotate 3 deg/s, Cleanup"]
    E --> F["6. Climb & Cruise\nPROFILE / LVL CH\nM0.80, Trim Tank CG"]
    F --> G["7. Descent & Approach\nTOD, Trim Tank Fwd\n15/0->15/15->15/20->30/40"]
    G --> H["8. Landing & Rollout\nManual or CAT III LAND\nRev Idle 80kt, LO/MED"]
    H --> I["9. Cool-Down & Secure\n3-min Idle, APU/GPU\nCutoff & Cold/Dark"]
```

---

## Phase 1: Cold & Dark — Electrical Power, EFB Dispatch, Overhead & FMS

The A300-600R introduced Airbus's signature **Forward-Facing Crew Cockpit (FFCC)** and **dark-cockpit philosophy**: on the **Overhead Panel**, an extinguished pushbutton generally means **NORMAL / AUTO**, while a white `OFF` or amber `FAULT` light immediately draws your eye to an abnormal or deselected state. Follow a disciplined flow: **Safety Checks -> Electrical & APU -> EFB Dispatch -> Overhead Scan (Left -> Center -> Right, Bottom -> Top) -> MCDU/FMS -> Glare Shield**.

### Step 1.1: Preliminary Cockpit Safety & Electrical Power-Up
1. **Center Pedestal & Main Instrument Panel Safety Pre-Checks:**
   - **FUEL Control Levers (1 & 2)** (behind the thrust levers on the **Center Pedestal**): Verify **OFF** (aft and latched).
   - **Thrust Levers (1 & 2):** Verify **IDLE**; reverse thrust levers stowed forward.
   - **Parking Brake** (**Center Pedestal**, left side): Verify **ON** (pull and rotate) and confirm `PARK BRK` pressure on the **Main Instrument Panel** triple brake gauge.
   - **Speedbrake Lever:** Verify **RET** (stowed forward and disarmed).
   - **Slats/Flaps Lever:** Verify **`0/0` (UP)** (matching actual surface position).
   - **Landing Gear Lever** (**Main Instrument Panel**, center-right): Verify **DOWN**.
   - **Windshield Wiper Selectors** (**Overhead Panel**, lower center): Verify **OFF**.
   - **Weather Radar** (**Center Pedestal**): Verify **OFF**.
2. **External Ground Preparation via EFB:**
   - Power on the **EFB** (side window mount), open **Ground Equipment**, confirm **Wheel Chocks SET**, remove **Engine & Pitot Covers** (if enabled), and connect **Ground Power Unit (GPU)** (plus optional **Air Conditioning Unit** in hot weather).
3. **Batteries & External Power (Overhead Panel, Center `ELEC PWR` section):**
   - Press **BAT 1**, **BAT 2**, and **BAT 3** pushbuttons to **ON / AUTO** (all three `OFF` lights extinguish; verify voltage ≥ **25.5 V** on the `ELEC IND` panel).
   - Confirm green **`AVAIL`** illuminated on **EXT PWR**, then press **EXT PWR** to **ON** (`AVAIL` extinguishes, blue **`ON`** illuminates).
   - All **six CRT displays** (Captain & First Officer **PFDs**, **NDs**, Upper **ECAM E/WD**, and Lower **ECAM SD**) warm up and complete their self-tests. Adjust flood and panel backlighting on the **Overhead Panel** and **Center Pedestal**.
4. **Fire Detection Tests & APU Start (Overhead Panel):**
   - Verify **APU FIRE**, **ENG 1 FIRE**, and **ENG 2 FIRE** handles are **IN** and guarded.
   - Press **APU FIRE TEST** (and **ENG 1 / ENG 2 FIRE TEST**): confirm Master Warning, chime, red fire handles illuminated, `SQUIB`/`DISCH` lights, and ECAM fire warnings.
   - On the **APU Panel** (lower-center **Overhead Panel**): press **APU MASTER SW** to **ON** (blue `ON` illuminates; `FLAP OPEN` appears on the Lower **ECAM `APU`** page after ~3 seconds).
   - Press **APU START** to **ON**: monitor APU $N$ spooling to **100%** and EGT staying well below the **585°C** continuous limit (brief start peak higher, settling around ~380–450°C). When green **`AVAIL`** illuminates, the **GTCP331-250F APU** is ready to supply both electrical power and bleed air.
   - Verify **APU GEN** is **ON** (dark/auto). You may keep **EXT PWR** powering the aircraft until just before pushback to save APU fuel and thermal load.

> [!NOTE]
> **Why It Matters — Constant-Frequency 400 Hz IDGs & Three-Battery Architecture:**
> Unlike later variable-frequency widebodies, the A300-600R runs a classic **115 V / 400 Hz** three-phase AC electrical network powered by two **90 kVA Integrated Drive Generators (IDGs)** — one on each engine — plus a **90 kVA APU Generator**. Three nickel-cadmium batteries (**BAT 1, BAT 2, BAT 3**) back up the DC essential and APU start buses. During normal preflight, the **ECAM** automatically displays the `APU` page when you press `APU MASTER SW`, giving you instant visibility into flap position, RPM, and EGT without leaving your scan.

### Step 1.2: EFB Dispatch, SimBrief Import, Maintenance & Loading
1. **Check Aircraft Condition (EFB -> Maintenance):**
   - Inspect **Tire Wear**, **Brake Wear**, **Engine Oil Levels**, **Hydraulic Fluid**, and **APU Health**. Refill or service any low/worn items before dispatch.
2. **Import Flight Plan (EFB -> Dashboard / SimBrief):**
   - Generate your Operational Flight Plan in **SimBrief** using the **A300-600R (Pax)** or **A300-600RF (Freighter)** airframe profile matching your chosen engine (**GE CF6-80C2A5** or **PW4158**) and weight units (**KG** or **LBS**).
   - Click **Import from SimBrief** on the EFB to load route data, weather, weights, and block fuel. Open **Navigraph** or **LIDO Charts** in the EFB Charts tab to pull airport diagrams, SIDs, STARs, and approach plates.
3. **Load Payload, ULDs & Fuel (EFB -> Weight & Balance):**
   - **Passenger Variant:** Verify cabin seating zones (Forward, Mid, Aft) and lower-deck **LD3 baggage/cargo containers**, then apply SimBrief payload (instant or real-time boarding).
   - **Freighter Variant (`A300-600RF`):** Load main-deck **96-inch pallets / ULD positions** (up to **21–22 main-deck ULDs**) and lower-deck containers. Watch the real-time **CG indicator** — express cargo weights can easily shift CG toward the aft or forward envelope edge if pallets are unbalanced!
   - **Fuel Loading:** Apply SimBrief **Block Fuel** across the **Outer**, **Inner**, **Center**, and (for long sectors) **Trim Tank** (max **68,150 L** / **54,520 kg** at 0.80 kg/L or **53,505 kg** at standard 0.785 kg/L).
   - Confirm all structural weight limits are respected:
     - **MZFW ≤ 130,000 kg** (`286,601 lb`)
     - **MTOW ≤ 170,500 kg** (`375,888 lb`; high-gross variant **171,700 kg**)
     - **Planned Landing Weight (MLW) ≤ 140,000 kg** (`308,647 lb`; optional **140,600 kg**)
   - Note down your final **ZFW**, **ZFWCG (%)**, **Block Fuel**, **TOW**, **TOW CG (%)**, and required **Takeoff Stabilizer Trim (THS)**.
4. **Calculate Takeoff Performance (EFB -> Performance / Takeoff Calculator):**
   - Enter departure airport, runway, runway surface condition (`DRY`/`WET`), wind, QNH, OAT, **Takeoff Flap Config (`15/0` or `15/15`, occasionally `15/20` for short fields)**, **Packs (`ON`/`OFF`)**, and **Anti-Ice**.
   - Record your computed **$V_1$**, **$V_R$**, **$V_2$**, **FLEX Assumed Temperature** (if reduced-thrust takeoff is permitted), and **Thrust Setting** (`N1%` for GE or `EPR` for PW).

### Step 1.3: Overhead Panel Scan (Left -> Center -> Right, Bottom -> Top)
1. **Left Overhead Column:**
   - **IRU / IRS Mode Selectors (`IR 1`, `IR 2`, `IR 3`)** (upper-left **Overhead Panel**): Rotate all three selectors from `OFF` directly to **`NAV`**! Verify `ON BAT` flashes briefly then extinguishes, and `ALIGN` illuminates. Alignment takes ~7–10 minutes (adjustable to `Fast` or `Instant` in EFB Settings).
   - **OXYGEN:** Verify **`CREW SUPPLY`** **ON** (white `OFF` light out).
   - **HYD PWR Panel:** Verify **GREEN** (Eng 1 & Eng 2 EDPs), **YELLOW** (Eng 2 EDP), and **BLUE** (Eng 1 EDP) engine-driven pump switches are **ON** (guarded/dark); keep electric pumps **OFF** during initial preflight unless needed for cargo doors or hydraulic checks.
   - **SERVO CTL Panel:** Verify all primary flight control servo switches **ON** (dark).
   - **FLT RCDR `GND CTL`:** Press **ON** (records cockpit voice/data prior to engine start).
   - **EXT LIGHTS (Lower Left):** **NAV** **ON**, **LOGO** as required, **STROBE** `OFF` (or `AUTO`), **BEACON** `OFF`, **LANDING / NOSE / RWY TURN OFF** `OFF`.
2. **Center Overhead Column — CRITICAL FLIGHT CONTROL LEVERS:**
   - **Flight Control / Augmentation Levers (Center Overhead — SIX PHYSICAL LEVERS):**
     - **PITCH TRIM 1 & PITCH TRIM 2:** Switch **ON** (up/forward).
     - **YAW DAMPER 1 & YAW DAMPER 2:** Switch **ON**.
     - **ATS 1 & ATS 2 (Auto-Thrust System):** Switch **ON**.
   - **ELEC PWR & ELEC IND Panels:** Verify all generator/bus-tie pushbuttons **AUTO/ON** (dark; `GEN 1` & `GEN 2` amber `FAULT` lights are normal until engines run).
   - **ENG Panel:** Verify **ENG 1 & 2 FADEC/EEC / PMC** switches **ON** (dark) and **IGNITION** selector **OFF** (center).
   - **FUEL Panel:** Verify **TRIM TANK** mode in **`AUTO`** (dark), **X-FEED** closed (`OFF`), and **Outer/Inner/Center** pump switches ready (turn **all tank pumps ON** once refueling completes; keep Center Tank pumps OFF if Center Tank is empty!).
   - **CABIN PRESS Panel:** Verify **`SYS 1` (or `SYS 2`) AUTO** active; verify **`LDG ELEV`** selector in **`AUTO`** (or set manually to destination field elevation if required).
   - **ANTI-ICE / PROBE & WINDOW HEAT:** Switch **WINDOW HEAT (L & R)** **ON** and **PROBE HEAT (1, 2, 3)** **ON** (dark/active). Keep **ENG & WING ANTI-ICE** **OFF** until engines are running in icing conditions.
   - **SIGNS & EMER EXIT LT:** **NO SMOKING** `AUTO`, **SEAT BELTS** `ON` (once refueling finishes; Freighter: `ON` for supernumeraries/crew), **EMER EXIT LT** to **`ARM`**.
3. **Right Overhead Column:**
   - **CARGO SMOKE DET (Fwd, Aft, and Main Deck on Freighter):** Press **TEST** — verify smoke warning chimes, red lights, and ECAM alert clear cleanly.
   - **AIR BLEED Panel:** Verify **ENG 1 & ENG 2 BLEED** **ON** (dark), **X-BLEED** **`AUTO`**, and press **APU BLEED** **ON** once APU is `AVAIL` (check duct pressure ~30–40 PSI on the Lower **ECAM `BLEED`** page).
   - **PACK / COND TEMP Panel:** Verify **PACK 1** and **PACK 2** **ON** (dark) to condition the cabin/flight deck, **PACK FLOW** `NORM`, and Cockpit/Cabin temperature knobs set to `12 o'clock` (~22°C).
   - **VENT Panel:** Verify **AVIONICS VENT** in `AUTO` / dark.

> [!WARNING]
> **The #1 Rookie Mistake on the A300-600R — Forgetting the Six Overhead Flight Control Levers:**
> If you skip the center-overhead **PITCH TRIM 1/2**, **YAW DAMPER 1/2**, and **ATS 1/2** levers, nothing stops you from starting engines and taxiing — until you try to trim the stabilizer for takeoff, engage autothrottle on the runway, or turn on Autopilot after liftoff and **none of them will engage**! Treat those six levers as mandatory before every single flight.

### Step 1.4: MCDU / FMS Programming, Radios & Glare Shield Setup
Move to the **Center Pedestal** (dual Honeywell **MCDUs**) and follow the classic Airbus **`DIFRIP`** mnemonic (**Data -> Init A -> Flight Plan -> Radio Nav -> Init B -> Perf**):

1. **`DATA` / `STATUS`:** Verify active AIRAC navigation database date and aircraft/engine type (`A300-600R` GE or PW).
2. **`INIT A` Page:**
   - Click **`INIT REQUEST*`** (or enter `FROM/TO`, e.g., `KMEM/KSDF` or `EDDF/EGLL`, `ALTN`, `FLT NBR`, `COST INDEX`, and **`CRZ FL`** — e.g., `FL350`, ceiling **FL400**).
   - Press **`ALIGN IRS*`** (right line select key) to pass gate GPS/reference coordinates into the three aligning IRUs.
3. **`F-PLN` Page:**
   - Click the origin airport (`1L`) -> **`DEPARTURE`**, select departure runway and **SID**, and **`INSERT*`**.
   - Enter en route airways/waypoints (or verify SimBrief-imported route), then click destination airport -> **`ARRIVAL`**, select expected runway/approach and **STAR**, and **`INSERT*`**.
   - Switch your **EFIS Control Panel** (**Glare Shield**) ND mode to **`PLAN`** and step through every waypoint using the MCDU up/down arrows to verify no unintended `F-PLN DISCONTINUITY` gaps or sharp track reversals remain.
4. **`RAD NAV` Page:**
   - Verify VOR/ADF backup navaids for the departure SID and clear any stale ILS frequency from a previous sector.
5. **`INIT B` Page (Next Page from `INIT A` — available only before engine start!):**
   - Enter **`ZFW`** and **`ZFWCG`** (e.g., `122.4 / 28.5`), **`BLOCK`** fuel (in tonnes or thousands of lb), **`TAXI`** (~`0.5` t), **`RTE RSV`**, **`ALTN`**, and **`FINAL`** reserves.
   - Verify computed **`TOW`** and **`LW`** remain below **170.5 t MTOW** and **140.0 t MLW**.
6. **`TO / APPR` (`PERF`) Page:**
   - Enter **`V1`**, **`VR`**, **`V2`** from the EFB Takeoff Calculator.
   - Enter **`FLAP/SLAT`** (`15/0`, `15/15`, or `15/20`) and **`FLEX TO`** temperature (if performing a reduced-thrust takeoff).
   - Verify **`THR RED`** (Thrust Reduction Altitude, typically **1,500 ft AGL**) and **`ACCEL`** (Acceleration Altitude, typically **1,500–3,000 ft AGL** per NADP1/NADP2).
   - Confirm **`TRANS ALT`** matches your departure airport (e.g., `18,000 ft` in North America, `5,000–6,000 ft` in Europe).
7. **Thrust Rating Panel (TRP) (Main Instrument Panel, upper center above engine gauges):**
   - Press **`TO`** (or press **`FLEX`** and dial/verify your **FLEX** assumed temperature on the TRP knob/window so the yellow thrust bugs on the **$N_1$** [GE] or **EPR** [PW] dials slew to your exact takeoff target!).
8. **Glare Shield (FCU & EFIS) & Pedestal Radios:**
   - **QNH / Baro:** Set local altimeter pressure across Captain, First Officer, and Standby altimeter; verify field elevation matches within ±75 ft.
   - **Flight Directors (`FD 1` & `FD 2`):** Switch **ON** on the **Glare Shield / FCU**.
   - **FCU Speed Window:** Dial **$V_2$** (or preset speed if using speed-preset technique — verify `SPD` window shows your initial climb target, typically **$V_2$**).
   - **FCU Heading Window:** Dial **Runway Magnetic Heading** (press/arm **`NAV`** if departing on an RNAV SID, or leave **`HDG SEL`** ready for radar vectors).
   - **FCU Altitude Window:** Dial **Initial Cleared Altitude** from ATC (verify `100` vs. `1000` ft increment toggle ring).
   - **Radios & Transponder (Center Pedestal — Classic Stack or Modern IDC):** Tune Ground/Tower/ATIS on VHF 1/2, set assigned **Squawk code**, and leave transponder on **`STBY`** (TCAS `STBY`) until pushback/taxi.
   - **Flight Deck Windows & Doors:** Close and lock Captain & FO sliding windows; verify all cabin/cargo doors show green/closed on the Lower **ECAM `DOOR`** page.

---

## Phase 2: Pushback & Engine Start (GE CF6-80C2A5 & PW4158)

The A300-600R does **not** have automated FADEC "flip master switch and walk away" starting like an A320neo. Starting the CF6-80C2A5 or PW4158 is a tactile, manual two-step choreography between the **Overhead Panel** (`ENG START` rotary & `START A/B` valve pushbutton) and the **Center Pedestal** (**FUEL Control Levers**).

### Step 2.1: Before Start Preparation
1. **Verify Fuel Pumps & Doors:**
   - Confirm all **Inner** and **Outer** wing tank pumps **ON** (dark); **Center Tank** pumps **ON** only if Center Tank contains fuel (> 500 kg).
   - Confirm **TRIM TANK** mode is **`AUTO`** (dark).
   - Confirm on Lower **ECAM `DOOR`** that all passenger doors (slides armed) and cargo doors (especially the **Freighter Main-Deck Cargo Door**) are **CLOSED and LOCKED**.
2. **Disconnect Ground Services via EFB:**
   - Verify **APU** is running (`AVAIL`) and **APU GEN** is **ON**; disconnect **EXT PWR** (`OFF` on Overhead), remove **GPU**, **Airstairs / Cargo Loader**, and **Wheel Chocks** via **EFB -> Ground Equipment**.
3. **Exterior Lighting & Transponder:**
   - Switch **BEACON** **ON** (**Overhead Panel**).
   - Set **Transponder** to **`XPDR`** / `ALT RPTG` (TCAS still `STBY` until runway entry).
4. **Call Pushback:**
   - Connect pushback tug (via EFB Pushback / GSX / MSFS ATC), confirm **`NW STRG DISC`** amber memo on Upper **ECAM**, release **Parking Brake**, and begin pushback.
5. **Configure Bleed Air for Start (Overhead Panel):**
   - Verify **APU BLEED** **ON** and **X-BLEED** **`AUTO`** (check ≥ **30 PSI** pneumatic duct pressure on Lower **ECAM `BLEED`**).
   - Switch **PACK 1** and **PACK 2** **OFF** (white `OFF` lights illuminate) so 100% of APU bleed airflow feeds the pneumatic starter turbine.

### Step 2.2: Engine Start Sequence (Start Engine #2 First, Then Engine #1)
Standard A300-600R SOP starts **Engine #2 (Right)** first so the **Yellow** hydraulic system (and **Green** via Eng 2 EDP) pressurizes promptly while keeping the left passenger/freighter door side clear of jet blast during tug hookup.

1. **Select Ignition System (Overhead Panel, Center `ENG` panel):**
   - Rotate the **IGNITION** selector to **`A`** (Captain PF / outbound leg) or **`B`** (First Officer PF / inbound leg) to alternate wear across both igniter exciters. (Use **`A+B`** only for contaminated runways, heavy rain, or in-flight relights.)
2. **Open Engine #2 Pneumatic Start Valve (Overhead Panel):**
   - Press the **`ENG 2 START`** pushbutton (**blue `ON` illuminates**; `START VALVE OPEN` appears on **ECAM**).
   - Start your cockpit chronograph (**Main Instrument Panel**) to track starter duty cycle (max **5 minutes** continuous cranking; allow cool-down after 2 attempts on CF6 or 3 attempts on PW).
   - Monitor the round-dial **$N_2$** gauge (**Main Instrument Panel**): verify smooth core spool-up, pneumatic duct pressure dip (~25–30 PSI), and positive **Oil Pressure** rise.
3. **Introduce Fuel at Max Motoring (Center Pedestal):**
   - Wait until **$N_2$ reaches 18–20%** (minimum **15–16%** max motoring, ensuring solid airflow through the combustor before fuel enters!).
   - Lift and move **Engine #2 FUEL Control Lever** from **`OFF`** to **`ON`**.
4. **Monitor Light-Off & Cutout (Main Instrument Panel Engine Dials & ECAM):**
   - Within **10–15 seconds**, confirm **Fuel Flow (`FF`)** rises, **EGT** climbs smoothly, and **$N_1$** begins rotating!
   - **Watch Your Exact Engine Redlines Like a Hawk:**
     - **GE CF6-80C2A5:** Ground-start EGT limit is **750°C** (typical peak ~480–580°C). Starter valve automatically closes at **50% $N_2$** (blue `ON` light extinguishes).
     - **PW4158:** Ground-start EGT limit is **535°C** (typical peak ~380–450°C). Starter valve automatically closes at **45% $N_2$** (blue `ON` light extinguishes).
   - **Stabilized Ground Idle Check:**
     - **GE CF6-80C2A5:** $N_1$ ~**20–23%**, EGT ~**380–440°C**, $N_2$ ~**61–64%**, FF ~**450–550 kg/h**, Oil Pressure **15–30 psid** (min **10 psid**).
     - **PW4158:** EPR ~**1.01–1.02**, $N_1$ ~**21–24%**, EGT ~**320–380°C**, $N_2$ ~**60–63%**, FF ~**550–650 kg/h**, Oil Pressure ≥ **70 psid**.
   - Verify **Green** and **Yellow** hydraulic pressures rise to **3,000 PSI** on Lower **ECAM `HYD`** and **`GEN 2`** takes the right AC bus automatically.
5. **Start Engine #1 (Left):**
   - Repeat steps 2–4 using **`ENG 1 START`** and **Engine #1 FUEL Control Lever**.
   - Verify **Blue** hydraulic pressure rises to **3,000 PSI** (all three hydraulic systems — **Green, Yellow, Blue** — now steady at **3,000 PSI**!), and **`GEN 1`** takes the left AC bus.

> [!CAUTION]
> **Aborted Start, Hot Start & Starter Re-Engagement Protection:**
> Because neither the CF6-80C2A5 MEC/PMC nor early PW4158 EEC automatically cuts fuel on a ground hot start, **you are the engine's last line of defense**. Immediately pull the **FUEL Control Lever back to `OFF`** if:
> - **No EGT rise** within **20 seconds** of selecting fuel `ON` (wet start),
> - **EGT rapidly approaches** **750°C (GE CF6)** or **535°C (PW4158)** (hot start),
> - **$N_2$ stagnates** below self-sustaining speed while EGT climbs (hung start), or
> - **No Oil Pressure** indication appears by idle.
> If you abort a start, keep cranking dry for 30 seconds to purge unburned Jet A-1 vapors — and **NEVER re-engage the pneumatic starter above 30% $N_2$** (CF6) or **20–25% $N_2$** (PW), or you will shear the starter drive shaft!

---

## Phase 3: After Start, Warm-Up & Heavy Widebody Taxi

### Step 3.1: After-Start Configuration
1. **Engine Ignition & Bleeds (Overhead Panel):**
   - Rotate **IGNITION** selector back to **`OFF`** (leave on `CONT RELIGHT` only for standing water, heavy rain, or severe icing).
   - Switch **APU BLEED** **OFF**; wait ~5 seconds, then switch **PACK 1** and **PACK 2** **ON** (verify duct pressure switches smoothly to **ENG 1 & 2 BLEED** on Lower **ECAM `BLEED`**).
   - Switch **APU MASTER SW** **OFF** (unless performing a **Packs-Off / APU-Bleed Takeoff** for hot-and-high runway performance; the APU cools down for ~2 minutes automatically before shutting down).
   - **ENG ANTI-ICE:** Switch **ON** only if OAT ≤ **10°C** AND visible moisture/fog/slush is present on the ramp or taxiway.
2. **Flight Controls, Flaps & Trim (Center Pedestal & Main Instrument Panel):**
   - **Slats/Flaps Lever:** Set your briefed takeoff configuration — typically **`15/0`** (long runways / higher climb gradient) or **`15/15`** (standard balanced field; occasionally **`15/20`** for heavy short-field departures). Verify **Slat/Flap Indicator** (**Main Instrument Panel**) moves smoothly and stops symmetrically.
   - **Pitch Trim (THS):** Using your yoke electric trim switches (verifying `PITCH TRIM 1 & 2` levers are active!), trim the horizontal stabilizer to the exact **Green Band** setting matching your EFB **TOW CG** (typically **+1.5° to +4.5° NOSE UP**, cross-checked on the **Center Pedestal** trim wheel scale and Lower **ECAM `F/CTL`**).
   - **Rudder Trim:** Verify **`0.0`** on the **Center Pedestal** rudder trim indicator.
   - **Ground Spoilers:** Pull up on the **Speedbrake Lever** to **`ARM`** (white collar visible) so spoilers auto-deploy on a Rejected Takeoff (RTO).
   - **Autobrake (Main Instrument Panel, center-right):** Press **`MAX`** to arm **RTO (Rejected Takeoff)** maximum braking! (Verify green/blue `MAX` light illuminates and no `DECEL` fault appears.)
3. **Flight Controls Check:**
   - Open Lower **ECAM `F/CTL`** (via the **ECAM Control Panel** on the **Center Pedestal**).
   - Slowly sweep your **Control Yoke** to **Full Up -> Full Down -> Neutral -> Full Left -> Full Right -> Neutral**, confirming full symmetrical elevator, inboard/outboard aileron, and spoiler deflection with **3,000 PSI** across Green, Yellow, and Blue.
   - Sweep **Rudder Pedals** **Full Left -> Full Right -> Neutral** (once clear of the tug and with nosewheel steering neutral/clear).
4. **Release Tug & Clear Ramp:**
   - Confirm tug disconnected, **`NW STRG DISC`** cleared from **ECAM**, and ground crew clear on left/right side.
   - Verify **Minimum Oil Warm-Up:** Allow at least **3 minutes** of idle/taxi warm-up (5 minutes if engines sat cold-soaked) so engine oil warms smoothly before applying takeoff thrust.

### Step 3.2: Taxiing a 54-Meter Widebody
1. **Taxi Lights:** Switch **NOSE** light to **`TAXI`** and **RWY TURN OFF** lights **ON** (**Overhead Panel**).
2. **Release Parking Brake & Brake Check:**
   - Release **Parking Brake**, advance thrust levers smoothly to **~28–32% $N_1$** (GE) or **~1.05 EPR** (PW) just to break inertia — never blast high thrust over ramp equipment or unpaved edges, as the massive **93–94 inch** fan cowls sit low to the pavement and easily ingest FOD!
   - Once rolling past 5–8 kt, tap both toe brakes gently to verify positive braking response and zero pull, and glance at the **Lower ECAM `WHEEL`** page to monitor **Brake Temperatures**.
3. **Nosewheel Steering Geometry:**
   - The **Nosewheel Steering Tiller** commands up to **±65°** of nosewheel deflection; **Rudder Pedals** provide only **±6°** (for high-speed runway tracking).
   - Remember you are sitting **ahead of the nose gear** with **23 meters** of fuselage and main-gear trucks trailing behind you! On 90° taxiway turns, **oversteer slightly past the yellow centerline** before turning the tiller smoothly so the inside main-gear bogie never cuts across the grass.
   - **Taxi Speed Discipline:** **≤ 30 kt** on long straightaways, **≤ 15 kt** on congested aprons, and **≤ 10 kt** into 90° turns. Use **single, firm brake applications** (e.g., slow from 25 kt down to 12 kt, then release to let carbon brakes cool) rather than riding the pedals continuously.

> [!NOTE]
> **Why It Matters — Carbon Brake Temperatures & the 300°C Takeoff Limit:**
> Carbon-composite brakes love being moderately warm (they actually wear *less* per stop when warm than when stone-cold), which is why single firm deceleration pulses beat constant light dragging. However, you must **never attempt takeoff with any brake temperature above 300°C** (or **150°C** if **Brake Fans** are running, since fans cool the sensor faster than the core heat sink!). If a hydraulic line leaks onto a glowing-hot wheel well after gear retraction, hydraulic fluid can ignite inside the enclosed main-gear bay — and iniBuilds faithfully models brake heating and brake wear!

---

## Phase 4: Before Takeoff & Line-Up

Approaching the departure runway hold-short line:

1. **Cabin / Freighter Crew Ready:** Press **`CABIN CALL`** (or verify cabin/freighter deck secure — no loose ULDs or open doors).
2. **Brake Temperature Check:** Check Lower **ECAM `WHEEL`** — confirm all eight main-wheel brake temperatures are **< 300°C** (or **< 150°C** with brake fans ON; turn **BRK FAN OFF** before takeoff!).
3. **Takeoff Configuration Test (`T.O CONFIG`):**
   - Press the **`T.O CONFIG`** test pushbutton on the **ECAM Control Panel** (**Center Pedestal**).
   - Verify the **Upper ECAM `E/WD`** shows **NO red warning and NO amber caution** — and every line of the **Takeoff Memo** reads clean/green:
     - `SLATS/FLAPS` ... **T.O (`15/0` or `15/15`)**
     - `SPLRS` ... **ARMED**
     - `PITCH TRIM` ... **GREEN BAND**
     - `AUTOBRAKE` ... **MAX (RTO)**
     - `PARKING BRAKE` ... **OFF** (once rolling onto runway)
4. **Verify TRP & FCU Final Check:**
   - **TRP (Main Instrument Panel):** Confirm **`TO`** or **`FLEX`** active with target $N_1$/EPR bugs set.
   - **FCU (Glare Shield):** Confirm **`FD 1` & `FD 2` ON**, **`V2`** set in speed window, **Runway Heading** set (or **`NAV`** armed if cleared RNAV SID), and **Initial Cleared Altitude** dialed in.
   - **Autothrottle (`ATS`):** Confirm overhead **`ATS 1 & 2` levers ON**; do **not** engage `A/THR` until standing on the runway ready for takeoff (or let the **`TOGA` / `GO-LEVER`** engage `THR` automatically).
5. **Runway Entry Clearance:**
   - **STROBE Lights:** **ON** (**Overhead Panel**).
   - **LANDING Lights (L & R):** **ON**; **NOSE Light:** **`T.O`**.
   - **Weather Radar:** **ON** (tilt ~`+2° to +5°` up to clear ground clutter) & **Terrain** as required.
   - **Transponder / TCAS:** Set to **`TA/RA`** (mode `ABV` on TCAS range selector for climb).
   - **PACKS:** Leave **ON** for normal takeoffs, or switch **PACK 1 & 2 OFF** (with APU bleed or bleed-off performance) only if your EFB takeoff calculation specified a **Packs-Off** takeoff.
   - **Pitot / Engine Anti-Ice:** Confirm **PROBE/WINDOW HEAT ON**; **ENG ANTI-ICE** as required.

---

## Phase 5: Takeoff & Initial Climb

### Step 5.1: Standing / Rolling Takeoff & Moving Autothrottle Engagement
1. **Align on Runway Centerline:** Release toe brakes smoothly as you roll straight down the centerline and start the **Chronograph**.
2. **Initial Spool-Up (Manual Stabilization):**
   - Advance both thrust levers smoothly to **~40–50% $N_1$** (GE CF6) or **~1.10 EPR** (PW4158) and hold for **2–3 seconds**.
   - Confirm both engines spool symmetrically with stable oil pressure and no abnormal vibration before commanding full takeoff thrust — unequal spool-up from idle on wide-spaced high-bypass twins creates violent yawing torque!
3. **Engage Takeoff Thrust (`TOGA` / `GO-LEVER`):**
   - Press the **`TOGA` / `GO-LEVER` paddle** on the thrust levers (or click the hidden **TOGA clickspot** on the **Glare Shield** / throttle quadrant — check your hardware `TOGA` binding), **OR** manually advance both levers smoothly to match the yellow **TRP target bug** (`TO` or `FLEX`).
   - With **`ATS 1 & 2` ON**, pressing `TOGA` commands the autothrottle servos to **physically drive the thrust levers forward** to the exact `TO` or `FLEX` limit!
   - **Verify FMA (Flight Mode Annunciator, top of PFD):** Confirm **`THR`** (or `TO` / `FLEX` thrust mode), **`SRS`** (Speed Reference System — pitch guidance for $V_2 + 10$ kt), and **`RWY`** (or `HDG` / `NAV` armed).
   - **Cross-Check Thrust by 80 kt:** Confirm actual $N_1$ (GE) or EPR (PW) matches the TRP amber bug before **80 kt** — at **80 kt**, the autothrottle enters **`THR HOLD` / `CLAMP`** mode so an electrical glitch cannot unexpectedly retard an engine during the high-speed roll!

> [!IMPORTANT]
> **Hardware Throttle Sync Tip in `CLAMP` / Moving-Autothrottle Mode:**
> Because the real A300-600R moves its physical thrust levers while your home desktop quadrant sits stationary, advance your physical hardware throttles forward near the takeoff position right after pressing `TOGA` (just as Boeing 737/777 simmers do!). That prevents a sudden thrust drop if you later disconnect `ATS` manually or reject the takeoff.

### Step 5.2: Rotation, Initial Climb & Cleanup
1. **Airspeed Calls:**
   - **80 kt:** *"80 knots, cross-checked"* (check Captain/FO airspeed tapes match; FMA shows `CLAMP`).
   - **$V_1$:** Remove hand from thrust levers — you are now **committed to fly**!
   - **$V_R$ (typically ~135–160 kt depending on weight):** Smoothly pull back on the control yoke at **2.5–3° per second** toward **~14–16° nose-up** (following the **`SRS`** flight director pitch bar!). Do **not** over-rotate: the A300-600's tailstrike pitch attitude with gear compressed is roughly **~12.5–13°** at liftoff, rising as the main gear extends.
2. **Positive Rate & Gear Retraction:**
   - Confirm positive climb on VSI and rising radio altimeter -> raise **Landing Gear Lever** to **`UP`** (must be retracted below **$V_{LO}$ Retraction = 240 KIAS / M 0.53**!).
   - Disarm **Ground Spoilers** (push speedbrake lever down flush into `RET`).
   - Maintain **$V_2 + 10$ kt** (following `SRS`). You may engage **Autopilot (`AP 1` or `AP 2` — `CMD`)** once stabilized above **400 ft AGL** (minimum certified engagement height after takeoff **100 ft AGL**).
3. **Thrust Reduction Altitude (Typically 1,500 ft AGL):**
   - On the **Thrust Rating Panel (TRP)**, press **`CL`** (Climb Thrust) — or verify the FMS/Profile mode automatically transitions the TRP from `TO`/`FLEX` to **`CL`**! Watch the thrust levers physically creep slightly aft as engine power eases to climb rating (respecting the **5-minute all-engine takeoff thrust limit**, or **10 minutes** OEI).
4. **Acceleration & Slat/Flap Retraction Schedule (Typically 1,500–3,000 ft AGL):**
   - Pitch nose down smoothly (or engage **`PROFILE`** / **`LVL/CH`** on the **Glare Shield / FCU**) to accelerate toward **250 KIAS** (below 10,000 ft).
   - **Follow the PFD Speed Tape Bugs (Never Retract Early!):**
     - Passing **`F` (Flap Retraction Speed)** (accelerating cleanly above $V_{LS}$): retract from **`15/20`** or **`15/15`** to **`15/0`** (Flaps UP, Slats still 15°).
     - Passing **`S` (Slat Retraction Speed)** (accelerating cleanly toward Green Dot): retract from **`15/0`** to **`0/0` (CLEAN)**.
   - Confirm **`0/0`** on the **Main Instrument Panel** Slat/Flap Indicator.
5. **After-Takeoff Items:**
   - **PACK 1 & 2:** Verify **ON** (restore one pack at a time if you departed Packs-Off).
   - **NOSE & RWY TURN OFF Lights:** **OFF** (keep **LANDING** lights **ON** until passing **10,000 ft**).
   - **Autobrake:** Confirm **`MAX`** automatically disarms once gear retracts.
   - **APU:** Confirm **OFF** (if still running).

---

## Phase 6: Climb, Cruise, Autopilot Modes & The Horizontal-Stabilizer Trim Tank

### Step 6.1: Mastering the Early Airbus FCU (Glare Shield)
The A300-600R's **Flight Control Unit (FCU)** bridges 1970s tactical autopilots and modern Airbus managed flight. Knowing each mode prevents surprises:

- **`NAV` (Lateral Managed):** Follows the active Honeywell FMS route (including SIDs, STARs, and curved paths if enabled in EFB).
- **`HDG SEL` (Lateral Selected):** Pull/select heading knob to fly the dialed magnetic heading (`HDG` window).
- **`PROFILE` (Vertical Managed — Early Airbus VNAV!):** Climbs or descends along the FMS vertical profile, honoring all **altitude and speed constraints** (`ALT CSTR` / `SPD CSTR`) while **ATS** holds `CL` thrust in climb or `IDLE` / `SPD` in descent. Always dial your ATC-cleared altitude into the **`ALT`** window — **`PROFILE`** will never bust the FCU altitude!
- **`LVL/CH` (Open Climb / Open Descent):** Immediate tactical altitude change ignoring intermediate FMS constraints. The autopilot pitches for the dialed **`SPD / MACH`** window while **ATS** sets **`CL`** thrust (climbing) or **`IDLE`** (descending).
- **`V/S` (Vertical Speed):** Holds your dialed rate of climb/descent (`fpm`) while **ATS** adjusts thrust to hold airspeed. Watch speed closely at high altitude — an excessive climb `V/S` can bleed speed toward buffet!
- **`CWS` (Control Wheel Steering):** Press **`CWS`** (instead of full `CMD`) and the autopilot acts like an attitude-hold damper: fly the yoke to any pitch or bank angle, release the yoke, and the A300-600R holds that exact attitude cleanly. *(Note: Fixed in v1.0.5+ so `CWS` and `CMD` never activate simultaneously.)*

### Step 6.2: Climb Schedule & Transition Altitude
1. **Below 10,000 ft:** Climb at **250 KIAS** (or higher if `V_FTO` / Green Dot exceeds 250 KIAS at heavy weights near 170 t!).
2. **Passing 10,000 ft:**
   - Switch **LANDING Lights** **OFF**; set **SEAT BELTS** as required (weather permitting).
   - Accelerate smoothly to Econ Climb Speed (typically **300–310 KIAS** transitioning to **M 0.78–0.80** around FL270–FL290 — stay safely below **$V_{MO}$ = 335 KIAS** / **$M_{MO}$ = 0.82**!).
3. **Transition Altitude:**
   - Pull/press the Captain, First Officer, and Standby barometric knobs to **`STD` (1013 hPa / 29.92 inHg)**.
4. **High-Altitude Anti-Ice Rule:**
   - Engage **ENG ANTI-ICE** if **TAT ≤ +10°C** in visible moisture (clouds, freezing rain, ice crystals) and **SAT > -40°C**. Below **-40°C SAT** in climb/cruise, moisture is frozen dry ice crystals — turn **ENG ANTI-ICE OFF** (unless encountering supercooled convective icing) to avoid unnecessary bleed-air thrust loss and EGT rise.

### Step 6.3: Cruise & Automated Trim Tank CG Management
1. **Level-Off & Cruise Thrust:**
   - At cruise flight level (typically **FL310–FL390** depending on gross weight; certified ceiling **FL400**), the FMA captures **`ALT*` -> `ALT`**, **`PROFILE`** transitions to cruise Mach (**M 0.78–0.80**, ~465–475 kt TAS), and the **TRP** automatically shifts to **`CRZ`** thrust limit.
   - Typical cruise fuel burn: ~**4,800–5,600 kg/hr** total (~2,400–2,800 kg/hr per engine) depending on weight, Mach, and temperature.
2. **Watch the Horizontal-Stabilizer Trim Tank Come Alive (`SD FUEL`):**
   - Open Lower **ECAM `FUEL`** as you climb past **FL255**!
   - When the **Trim Tank** switch on the **Overhead Panel** is in **`AUTO`** and aircraft altitude exceeds **FL255** (with sufficient wing/center fuel), the **Center of Gravity Control Computer (CGCC)** automatically opens the trim transfer valves and pumps up to **4,920 kg (6,150 L)** of Jet A-1 **aft into the horizontal stabilizer**!
   - Watch the live **`CG` readout** on the Lower **ECAM `FUEL`** page drift rearward toward the optimal **aft cruise target CG (~30–33% MAC)**. As fuel burns from the center and inner wing tanks, the CGCC modulates fuel periodically to keep CG parked right at the sweet spot — trimming out aerodynamic drag and saving **1–2% cruise fuel burn** (hundreds of kilograms on transcontinental and transatlantic runs!).
3. **Cruise Monitoring & Step Climbs:**
   - Periodically cycle Lower **ECAM** pages (`FUEL`, `HYD`, `ELEC`, `BLEED`, `COND`, `ENG`) every 30 minutes and cross-check actual vs. planned fuel remaining at waypoints on the MCDU **`PROG`** page.
   - Check **`OPT` / `MAX` Flight Level** on the MCDU `PROG` / `CRZ` page: as the A300 burns off fuel, plan 2,000 ft **step climbs** (e.g., FL330 -> FL350 -> FL370) to stay near optimum specific range.
   - If stepping away during cruise in MSFS 2024 Premium (v1.0.7+), verify **Pause at TOD** is toggled **ON** in the **EFB Settings**.

> [!NOTE]
> **Why It Matters — Why Pumping Fuel Into the Tail Makes a Widebody Faster:**
> For static longitudinal stability, an airliner's Center of Gravity sits forward of its wing's Center of Lift, creating a natural nose-down pitching tendency. To keep the nose level, the horizontal tailplane must push **downward** (negative lift!). That downward tail force creates **two** drag penalties: the tail's own induced drag, *plus* the extra lift the main wing has to generate just to cancel the tail's downward push! By pumping up to **4.9 tonnes of Jet A-1** into the horizontal stabilizer above **FL255**, the A300-600R moves its CG rearward toward the Center of Lift, slashing the downward tail force required — turning dead fuel weight into free aerodynamic efficiency.

---

## Phase 7: Descent Preparation, Descent & Stabilized Approach

### Step 7.1: Descent Preparation (100–80 NM Prior to TOD)
1. **Check Destination Weather & Approach Plate:**
   - Pull destination METAR/ATIS and approach charts (**Navigraph** or **LIDO**) on the **EFB**.
   - Use the **EFB -> Landing Performance Calculator** to verify landing distance, required **Autobrake** (`LO` or `MED`), and target flap configuration (**`30/40`** standard; **`15/20`** only for high-wind / abnormal / performance-limited go-around cases).
2. **Program MCDU Arrival & Approach (`F-PLN`, `DES`, `RAD NAV`, `TO/APPR`):**
   - Confirm active **STAR**, **Runway**, and **Approach** (`ILS`, `RNAV`, `VOR`) on `F-PLN`, clearing any unwanted discontinuities and verifying crossing altitude/speed restrictions.
   - Enter destination **Descent Winds** on `DES FORECAST` (if desired) and **`QNH`**, **`TEMP`**, **`WIND`**, **`MDA/DH`** (Minimums), and **`LANDING CONF` (`30/40`)** on the **`TO/APPR` (Approach)** page.
   - Record your computed **$V_{LS}$** and **$V_{APP}$** (typically **$V_{REF} + 5$ kt** minimum wind additive, up to +15 kt for gusts — around **132–145 KIAS** depending on landing weight).
   - Check **`RAD NAV`**: confirm the **ILS frequency and front course** are auto-tuned (or type them manually into `ILS / CRS` — e.g., `110.30/270` — especially when flying non-standard or manual approaches!).
3. **Verify Trim Tank Forward Transfer:**
   - Keep **TRIM TANK** in **`AUTO`**. As the aircraft descends below **FL245 / FL200** (or earlier if fuel quantity drops low), the CGCC automatically pumps all remaining tailplane fuel **forward** back into the Center/Inner wing tanks, completing transfer well before **FL145 (14,500 ft)** and approach so you land with a crisp, predictable forward CG. Confirm **`TRIM TK 0 kg`** (or decreasing steadily to zero) on Lower **ECAM `FUEL`** during descent!
4. **Set Decision Height / Minimums & Autobrake:**
   - Dial your chart **DH/MDA** into the Captain/FO minimums selector (**Main Instrument Panel** / EFIS).
   - Arm **Autobrake** on the **Main Instrument Panel**: **`LO`** for long dry runways (> 2,500 m / 8,200 ft), **`MED`** for shorter or wet runways. *(Never select `MAX` for a normal landing — `MAX` applies full-skid emergency deceleration reserved for RTOs!)*

### Step 7.2: Top of Descent (TOD) & Energy Management
1. **Plan Your Descent Point:** Cross-check the FMS white **`T/D`** arrow on the ND against the timeless **3:1 Rule of Thumb** ($\text{Distance (NM)} = 3 \times \Delta\text{Altitude (thousands of ft)} + 10\text{ NM deceleration buffer}$). From FL350 to sea level, expect TOD around **115–120 NM** out.
2. **Initiate Descent (3–5 NM Before TOD):**
   - Dial your cleared lower altitude (e.g., initial STAR restriction or `3,000 ft` platform altitude) into the **FCU `ALT`** window.
   - Press **`PROFILE`** (managed VNAV descent honoring all STAR constraints) — or select **`LVL/CH`** (idle open descent at dialed speed) or **`V/S`** (tactical rate, e.g., `-1,000 fpm` early start).
   - Verify **FMA** reads **`IDLE`** (or `THR` / `SPD`) and **`P.DES`** (Profile Descent) or **`LVL/CH`**.
3. **Speedbrake Discipline (Crucial A300-600R Limitation!):**
   - The A300-600R has a clean, slippery wing — if tailwinds push you above the profile, smoothly extend the **Speedbrake Lever** (**Center Pedestal**) to `1/2` or `FULL` while clean or in `15/0` / `15/15`.
   - **HARD FCOM LIMITATION:** **NEVER use Speedbrakes in `15/20` or `30/40` flap configurations!** Retract speedbrakes completely before extending flaps past `15/15` to prevent severe tailplane buffet and excessive sink rates.
4. **Passing Transition Level & 10,000 ft:**
   - Passing **Transition Level**, switch Captain, FO, and Standby baro from **`STD`** to local **QNH** and cross-check altimeters.
   - Passing **10,000 ft**: decelerate to **≤ 250 KIAS**, switch **LANDING Lights ON**, **RWY TURN OFF Lights ON**, **NOSE Light `TAXI`**, **SEAT BELTS ON**, and check **ENG ANTI-ICE** (ON if TAT ≤ +10°C in visible moisture!).

### Step 7.3: Approach & Configuration Schedule (ILS / RNAV)

Use this verified A300-600R deceleration and configuration schedule to arrive fully stabilized by **1,000 ft AGL** (IMC) or **500 ft AGL** (VMC):

| Approach Stage | Distance / Cue | Target Speed | Slat / Flap Config | Gear & Speedbrake | Power / FCU Mode |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Initial Arrival** | 25–15 NM out | **220–250 KIAS** (or Green Dot) | **`0/0` (Clean)** | Gear UP / S/B as req | `PROFILE` or `LVL/CH`, `NAV` / `HDG SEL` |
| **Base / LOC Intercept** | 12–10 NM out (prior to LOC capture) | **195–215 KIAS** (≤ $V_{FE}$ 250) | **`15/0`** (Slats 15°, Flaps 0°) | Gear UP / S/B max 1/2 | Press **`LOC`** (or **`LAND`**) on FCU; press `APP` phase on MCDU |
| **Intermediate Final** | 8–7 NM out (G/S alive, 1 dot above) | **175–185 KIAS** (≤ $V_{FE}$ 215) | **`15/15`** | Gear UP / **S/B RETRACTED** | `LOC*` -> `LOC`, `G/S` armed (`LAND` pressed) |
| **Glideslope Capture** | 6–5 NM out (1/2 dot to G/S capture) | **160–170 KIAS** (≤ $V_{FE}$ 205) | **`15/20`** | **GEAR DOWN** (≤ 270 kt) / **S/B ARMED** | **Arm Spoilers!** Engage **AP1 + AP2** for CAT III autoland |
| **Final Approach** | 4–3 NM out (≥ 1,000 ft AGL IMC) | **$V_{APP}$** (~**135–145 KIAS**, ≤ $V_{FE}$ 175) | **`30/40`** (Full Landing) | Gear DOWN (3 green) / **S/B ARMED** | **Set Missed Approach Alt** on FCU; **NOSE `T.O`**; **Landing Checklist** |

> [!WARNING]
> **Before Landing Checklist (Must Be Complete by 1,000 ft AGL):**
> - **Landing Gear:** **DOWN — 3 Green** (Main Panel & `SD WHEEL`)
> - **Slats / Flaps:** **`30/40`** (or briefed `15/20`), verified symmetrical
> - **Ground Spoilers:** **ARMED** (lever pulled up, white collar visible)
> - **Autobrake:** **`LO`** or **`MED`** confirmed armed
> - **Exterior Lights:** **LANDING ON**, **NOSE `T.O`**, **STROBE ON**
> - **Trim Tank:** **0 kg** confirmed on `SD FUEL` (CG within landing envelope)
> - **ECAM Landing Memo (`E/WD`):** **ALL GREEN — NO BLUE ITEMS**
> - **Missed Approach Altitude:** Dialed into **FCU `ALT`** window (after `G/S` capture!)

---

## Phase 8: Landing Technique (Manual Yoke vs. CAT III `LAND` Autoland)

### Why the A300-600R Feels Uniquely Rewarding to Land
Because the A300-600R has **hydro-mechanical flight controls** and **no Airbus auto-trim Normal Law**, hand-flying final approach feels like a classic heavy widebody: you feel genuine control weight through the yoke, you **must trim out pitch forces** as you add flaps and drop the gear, and there is no flight-control computer holding your pitch attitude when you let go! At the same time, its early Airbus **Dual-Channel CAT III `LAND` Autoland** system was among the finest of its era — fully capable of flying the aircraft smoothly down to touchdown, flaring automatically, and tracking the runway centerline during **`ROLLOUT`**.

### Option A: Manual Landing (Standard Clear-Weather Technique)
1. **Disconnect Autopilot Smoothly:** By 1,000–500 ft AGL (or earlier if hand-flying the approach), press the **Yoke Red AP Disconnect pushbutton** once (press a second time to silence the cavalry-charge warning chime). Keep **Flight Directors** as reference or switch both off for raw visual flying.
2. **Autothrottle (`ATS`) Choice:** You may keep **`ATS` ON** in `SPD` mode down to touchdown (retarding automatically at flare, or disconnect `ATS` via the throttle-lever instinctive button at ~500 ft and fly thrust manually — **just remember to match your hardware throttle position before disconnecting!**).
3. **Final Sight Picture & Flare:**
   - Fly stabilized at **$V_{APP}$** with ~**2.5–3° nose-up pitch** and **~700–750 fpm** sink rate on a 3° glideslope.
   - Passing **50 ft RA**: shift your gaze smoothly down to the far end of the runway.
   - Passing **30 ft RA**: begin a smooth, progressive **2–3° nose-up flare** (to ~**5–6° nose-up**) while smoothly **retarding both thrust levers to `IDLE`** by **20 ft RA**.
   - **Do NOT hold it off chasing a zero-fpm "grease" job!** With **140 tonnes** of inertia and a broad widebody wing deep in ground effect, floating eats hundreds of meters of runway. Let the aft-tilted main-gear bogies kiss the touchdown zone firmly and squarely.

### Option B: CAT III Dual-Channel Autoland (`LAND`)
1. **Dual Autopilot Arming:** Once established on ILS `LOC` and `G/S` with **`LAND`** pressed on the **Glare Shield / FCU**, engage **BOTH `AP 1` AND `AP 2`** (`CMD 1` + `CMD 2`) above 1,500 ft AGL.
2. **Verify FMA Progression:**
   - Passing **1,500 ft RA:** FMA displays **`CAT 3 DUAL`** (or `LAND` green) and **`AP 1 + 2`** active.
   - Passing **~400 ft RA:** **`LAND`** locks in (cannot be changed except via `TOGA` Go-Around).
   - Passing **~40–30 ft RA:** FMA flashes **`FLARE`**; autopilot raises the nose smoothly while **ATS** retards the physical thrust levers to **`IDLE`**.
   - **Touchdown:** FMA switches to **`ROLLOUT`** — autopilot tracks the localizer down the runway centerline using rudder and nosewheel steering until you disconnect `AP` to exit onto a taxiway!

### Step 8.2: Touchdown, Reverse Thrust & Rollout
1. **Fly the Nosewheel Down Gently:** After main-gear touchdown, lower the nosewheel smoothly onto the pavement — confirm **`GROUND SPOILERS` DEPLOYED** (Upper/Lower ECAM + speedbrake lever jumps aft) and **`AUTOBRAKE DECEL`** green light illuminates.
2. **Engage Reverse Thrust:**
   - Pull both **Reverse Thrust Levers** smoothly up to **`REV IDLE`** (confirm green **`REV`** opens on both engine gauges / ECAM), then pull smoothly to **Max Reverse** as required for runway length.
   - Maintain crisp centerline tracking with **Rudder Pedals** (keep hands off the tiller until taxi speed!).
3. **Stow Reversers at 80 kt:**
   - Passing **80 knots**, smoothly reduce reversers to **`REV IDLE`**, and stow fully to **`IDLE`** by **60 knots** to prevent hot exhaust re-ingestion and compressor surge (or FOD ingestion into the low-slung intakes!).
4. **Disarm Autobrake & Vacate:**
   - Passing **30–40 knots**, apply gentle manual toe braking (this automatically disarms **`AUTOBRAKE`**), disconnect autopilot (if autolanded), and smoothly vacate onto a high-speed or 90° taxiway at **≤ 15 kt** (≤ 10 kt for sharp turns).

---

## Phase 9: After Landing, Cool-Down & Shutdown

### Step 9.1: After-Landing Flow (Once Clear of the Runway)
1. **Stow Spoilers & Retract Flaps (Center Pedestal):**
   - Push **Speedbrake Lever** down/forward to **`RET`** (disarmed).
   - Retract **Slats/Flaps Lever** to **`0/0` (UP)** (in freezing slush/ice, hold flap retraction until ramp inspection!).
2. **Start APU for Gate Arrival (Overhead Panel):**
   - Press **APU MASTER SW ON** -> wait 3 seconds -> press **APU START ON** so electrical power and bleed air are ready the moment you reach the stand.
3. **Lights, Radar & Transponder:**
   - **LANDING Lights:** **OFF**; **STROBE:** **OFF**; **NOSE Light:** **`TAXI`**; **RWY TURN OFF:** **ON** (at night).
   - **Weather Radar:** **OFF** (never radiate ramp workers!).
   - **Transponder:** **`STBY`** (or `XPDR` on ground if required by airport surface radar; TCAS **`STBY`**).
   - **ENG ANTI-ICE:** **OFF** (unless taxiing in active freezing fog/ice).
4. **Monitor Brake Temperatures & Engine Cool-Down:**
   - Check Lower **ECAM `WHEEL`**: if any brake exceeds **300°C**, press **`BRK FAN` ON** (**Main Instrument Panel**) to cool the carbon stacks before parking.
   - **Mandatory 3-Minute Thermal Cool-Down:** Run both the **GE CF6-80C2A5** and **PW4158** at idle (taxi time counts!) for **at least 3 minutes** after high-power reverse thrust before cutting fuel, letting the high-pressure turbine disks and casing shrink evenly without rotor bow or rub.

### Step 9.2: Parking, Engine Shutdown & Securing to Cold & Dark
1. **Arrive at Gate / Cargo Ramp:**
   - Turn **NOSE** and **RWY TURN OFF** lights **OFF** just before turning into the marshaller/VDGS lead-in line so you do not blind ground crew.
   - Stop smoothly on your mark and set **Parking Brake ON** (confirm triple-gauge pressure).
2. **Transfer Electrical Power:**
   - Confirm **APU `AVAIL`** (or connect **GPU** via **EFB -> Ground Equipment** and verify green `AVAIL`, then press **EXT PWR ON**).
   - Connect **Wheel Chocks** via **EFB -> Ground Equipment** (once chocks are set, you may release Parking Brake if brakes are hot > 250°C to prevent brake-pad welding!).
3. **Engine Shutdown (Center Pedestal):**
   - Verify 3-minute cool-down complete and thrust levers at **IDLE**.
   - Move **Engine #1** and **Engine #2 FUEL Control Levers** to **`OFF`**.
   - Watch $N_1$, $N_2$, and EGT spool down cleanly. Once $N_1$ drops below ~10% and fans wind down, switch **BEACON Light OFF** (**Overhead Panel**).
4. **Open Doors & Offload:**
   - Switch **SEAT BELTS OFF** (**Overhead Panel**).
   - Disarm cabin slides and open passenger doors / airstairs (or Freighter **Main-Deck Cargo Door** + ULD loaders) via **EFB -> Doors / Ground Equipment**.
5. **Securing to Cold & Dark (End of Duty Day):**
   - **Overhead Fuel Pumps:** Switch all **Outer, Inner, and Center** fuel pumps **OFF**.
   - **Overhead Flight Control Levers:** Switch **PITCH TRIM 1/2**, **YAW DAMPER 1/2**, and **ATS 1/2** **OFF** (or leave per operator turnaround SOP).
   - **IRUs (`IR 1`, `IR 2`, `IR 3`):** Rotate from `NAV` to **`OFF`**.
   - **Anti-Ice / Window & Probe Heat:** Switch **OFF**; **EMER EXIT LT** to **`OFF`**; **NAV / LOGO** lights **OFF**; **OXYGEN CREW SUPPLY** **OFF**; **FLT RCDR `GND CTL`** **OFF**.
   - **APU & Bleed:** Switch **APU BLEED OFF**, **PACK 1 & 2 OFF**, **APU MASTER SW OFF** (wait for APU shutdown flap to close).
   - **Electrical Disconnect:** Disconnect **EXT PWR OFF** (and remove GPU via EFB), then switch **BAT 1, BAT 2, BAT 3 OFF**.
   - Re-install **Engine & Pitot Covers** via EFB (optional) and inspect **EFB -> Maintenance** to log post-flight tire and brake wear!

---

## Quick-Reference Sheet

### 1. Power, Thrust & Configuration Schedule

| Flight Phase | TRP / Thrust Mode | GE CF6-80C2A5 (`N1`) | PW4158 (`EPR`) | Slats / Flaps | Bleed / Packs / Aux | Target Airspeed / Mach |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Ground Idle** | Manual Idle | 20–23% $N_1$ | 1.01–1.02 EPR | `0/0` | Engine Bleeds ON, Packs ON | 0 kt (Warm-up ≥ 3 min) |
| **Taxi** | Manual | 22–32% $N_1$ breakaway | 1.02–1.06 EPR | `15/0` or `15/15` | Spoilers ARMED, A/B `MAX` (RTO) | ≤ 30 kt straight / ≤ 10 kt turns |
| **Takeoff** | `TO` or `FLEX` (`ATS`) | 95–108% $N_1$ (TRP bug) | 1.40–1.55 EPR (TRP bug) | `15/0`, `15/15`, or `15/20` | Packs ON (or OFF per EFB), 5-min limit | Rotate $V_R$ -> Climb $V_2 + 10$ kt |
| **Initial Climb** | `CL` (`PROFILE`/`LVL/CH`) | ~92–98% $N_1$ | ~1.35–1.45 EPR | Clean up at `F` -> `S` -> `0/0` | Gear UP (≤ 240 kt), Spoilers disarmed | 250 KIAS (< 10,000 ft) |
| **En Route Climb** | `CL` (`PROFILE`) | ~92–99% $N_1$ | ~1.38–1.48 EPR | `0/0` (Clean) | Trim Tank aft transfer > FL255 (`AUTO`) | 300–310 KIAS -> M 0.78–0.80 |
| **Cruise** | `CRZ` (`ALT` / `SPD`) | ~82–88% $N_1$ | ~1.25–1.35 EPR | `0/0` (Clean) | Trim Tank CG ~30–33% MAC (`AUTO`) | M 0.78–0.80 (~465–475 kt TAS) |
| **Descent** | `IDLE` (`PROFILE`/`LVL/CH`) | Flight Idle (~30–40%) | Flight Idle (~1.00–1.05) | `0/0` (Clean) | Trim Tank fwd transfer < FL245; S/B OK | M 0.78 -> 290–300 KIAS -> 250 (< 10k) |
| **Initial Approach** | `SPD` (`ATS`) | ~45–55% $N_1$ | ~1.05–1.12 EPR | `15/0` -> `15/15` | S/B max 1/2 (`15/0`–`15/15` only!) | 210 -> 180 KIAS |
| **Final Approach** | `SPD` (`ATS` / `LAND`) | ~55–65% $N_1$ | ~1.12–1.22 EPR | `15/20` -> `30/40` | Gear DOWN, **S/B PROHIBITED** (ARMED), A/B `LO`/`MED` | $V_{APP}$ (~135–145 KIAS) |
| **Rollout / Cool-Down** | `REV` -> Idle | Max Rev -> Idle by 60 kt | Max Rev -> Idle by 60 kt | Retract `0/0` clear | Spoilers deployed; **≥ 3 min idle cool-down** | Rev Idle 80 kt / Stow 60 kt |

### 2. Airspeed, Altitude & Structural Weight Limitations (FCOM / AFM)

| Parameter | Limit (Primary) | Secondary / Mach / Notes |
| :--- | :--- | :--- |
| **$V_{MO}$ / $M_{MO}$** | **335 KIAS** | **M 0.82** (aural overspeed warning at $V_{MO}+6$ / $M_{MO}+0.01$) |
| **Service Ceiling** | **40,000 ft (FL400)** | Certified ETOPS-180 (both GE CF6 & PW4158) |
| **$V_{FE}$ Slats `15` / Flaps `0` (`15/0`)** | **250 KIAS** | **M 0.55** (Takeoff & Initial Approach) |
| **$V_{FE}$ Slats `15` / Flaps `15` (`15/15`)** | **215 KIAS** | Takeoff & Intermediate Approach |
| **$V_{FE}$ Slats `15` / Flaps `20` (`15/20`)** | **205 KIAS** | Takeoff / Approach / Landing (**Speedbrakes PROHIBITED**) |
| **$V_{FE}$ Slats `30` / Flaps `40` (`30/40`)** | **175 KIAS** | Full Landing (**Speedbrakes PROHIBITED**) |
| **Max Slats/Flaps Extension Altitude** | **20,000 ft** | Do not deploy high-lift devices above FL200 |
| **$V_{LO}$ (Gear Extension)** | **270 KIAS** | **M 0.59** |
| **$V_{LO}$ (Gear Retraction)** | **240 KIAS** | **M 0.53** |
| **$V_{LE}$ (Gear Locked Down)** | **270 KIAS** | **M 0.65** |
| **Max Tire Ground Speed** | **195 kt** | **225 mph** (Main 49×17 / Nose 40×14 tires) |
| **Green Dot ($V_{FTO}$ Best $L/D$)** | **205 KIAS @ 120 t** | `+1 kt` per tonne above 120 t; `+3 kt` per 1,000 ft above 20,000 ft |
| **Stick Shaker Speed** | **1.128 $V_S$** (Clean) | **1.11 $V_S$** (Configured); $V_{LS}$ = 0.3 g buffet margin > FL250 |
| **Max Takeoff Weight (MTOW)** | **170,500 kg** (`375,888 lb`) | High-gross -600R/-600RF weight option: **171,700 kg** (`378,534 lb`) |
| **Max Landing Weight (MLW)** | **140,000 kg** (`308,647 lb`) | Optional certified variant: **140,600 kg** (`309,970 lb`) |
| **Max Zero Fuel Weight (MZFW)** | **130,000 kg** (`286,601 lb`) | OEW ~90,060–90,115 kg (Pax) / ~81,900 kg (Freighter) |
| **Total Usable Fuel Capacity** | **68,150 L** | **54,520 kg** (@ 0.80 kg/L) / **53,505 kg** (@ 0.785 kg/L): Inner **28,112 kg**, Outer **7,408 kg**, Center **14,080 kg**, Trim Tank **4,920 kg** |

### 3. Engine & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Limit |
| :--- | :--- | :--- | :--- |
| **GE CF6-80C2A5 — Rated Thrust** | — | $N_1$-controlled (MEC/PMC/TCC) | **61,500 lbf (273.6 kN)** (5 min TO / 10 min OEI) |
| **GE CF6-80C2A5 — EGT** | — | 380–440°C idle / 720–880°C cruise | **750°C** Start / **925°C** MCT / **960°C** TO (5 min) / **965°C** Transient (20 s) |
| **GE CF6-80C2A5 — Rotor Speeds** | — | Idle ~20–23% $N_1$ / ~61–64% $N_2$ | **117.5% $N_1$** / **112.5% $N_2$** (Starter cutout 50% $N_2$; no re-engage > 30%) |
| **GE CF6-80C2A5 — Oil Pressure** | **10 psid** (Idle) | 15–30 psid (Idle) / 30–80 psid (Flight) | — |
| **GE CF6-80C2A5 — Oil Scavenge Temp** | — | 65–160°C | **160°C** Continuous / **175°C** Transient (15 min) |
| **PW4158 — Rated Thrust** | — | EPR-controlled (EEC/TCC) | **58,000 lbf (258.0 kN)** (5 min TO / 10 min OEI) |
| **PW4158 — EGT** | — | 320–380°C idle / 480–560°C cruise | **535°C** Ground Start / **625°C** MCT (610°C early) / **650°C** TO (5 min) & Air Start |
| **PW4158 — Rotor Speeds** | — | Idle ~21–24% $N_1$ / ~60–63% $N_2$ | **104.0% $N_1$** / **105.0% $N_2$** (Starter cutout 45% $N_2$) |
| **PW4158 — Oil Pressure** | **70 psid** (Diff) | 70–240 psid | No upper TCDS limit |
| **PW4158 — Oil Outlet Temp** | — | 65–160°C | **163°C** Continuous / **177°C** Transient (15 min) |
| **APU (GTCP331-250F) — EGT** | — | 380–450°C | **585°C** Max Continuous |
| **Hydraulic Pressure (Green / Yellow / Blue)** | — | **3,000 PSI** (PTU backup: **2,500 PSI**) | 3,300 PSI relief |
| **Brake Temperature (Before Takeoff)** | — | < 200°C | **300°C** (Fans OFF) / **150°C** (Fans ON) |
| **Brake Accumulator (Yellow Alternate)** | — | 3,000 PSI charged | **7 full applications** (no hydraulic pumps) |
| **Nosewheel Steering Limits** | — | Pedals **±6°** / Tiller **±65°** | Max Tow Angle **±95°** |
| **Engine Start Bleed Duct Pressure** | **30 PSI** recommended | 30–45 PSI (APU Bleed, Packs OFF) | — |
| **Trim Tank Automatic Transfer** | — | Aft > **FL255** (CG ~30–33% MAC) | Forward complete prior to **FL145 (14,500 ft)** / Approach |
