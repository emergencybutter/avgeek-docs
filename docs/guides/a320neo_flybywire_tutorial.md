# Airbus A320-251N (A320neo) Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the FlyByWire Simulations A32NX (MSFS 2020 / 2024)

Welcome to the left seat of the **Airbus A320-251N** (ICAO `A20N`, Approach Category **C**, Wake Turbulence Category **Medium**), powered by two **CFM International LEAP-1A26** dual-shaft high-bypass turbofans—each delivering **120.64 kN (27,120 lbf)** of static takeoff thrust at an **11:1 bypass ratio** and **~40:1 overall pressure ratio**.

Building on the clean-sheet **A320** that introduced commercial aviation to digital **fly-by-wire**, sidesticks, **ECAM**, and the dark-cockpit philosophy in 1988, the **A320neo ("New Engine Option")** mates **2.4-meter Sharklets** and massive **78-inch (1.98 m)** 18-blade **3D-woven carbon-fiber composite** fans to a **79.0-tonne** narrowbody airframe—cutting fuel burn by **15–20%** and halving the takeoff noise footprint compared to the A320ceo. Inside its **3.95-meter** wide fuselage, seven flight control computers (**2 ELACs, 3 SECs, 2 FACs**) enforce Airbus **Normal Law** envelope protection, three **3,000 PSI** hydraulic circuits (**Green, Blue, Yellow**) share power via the famously audible **Power Transfer Unit (PTU)**, and two **90 kVA** constant-frequency IDGs plus a **Pratt & Whitney APS3200** APU keep the six-LCD flight deck running seamlessly.

The free, open-source **FlyByWire Simulations A32NX** for Microsoft Flight Simulator (2020 and 2024—installed as a standalone aircraft via the **FlyByWire Installer**, separate from the stock Asobo A320neo and the iniBuilds A320neo v2) brings this modern workhorse to study-level life: custom **cFMS v2** flight management with **SimBrief**, **Navigraph**, and **Hoppie CPDLC** support, custom **Normal/Alternate/Direct Law** fly-by-wire and autoland, **LEAP-1A** FADEC and bowed-rotor start behavior, realistic **carbon-brake thermal physics**, **flyPadOS 3** dispatch and **GSX Pro** sync, and **SimBridge** integration for **Terrain on ND** and a remote **Web MCDU**.

This tutorial takes you from a completely **Cold & Dark** flight deck through **flyPadOS 3 setup, MCDU programming, LEAP-1A26 engine start, PTU self-test, taxi, FLEX/TOGA takeoff, managed climb and cruise, energy-managed descent, stabilized ILS/RNAV approach, Flare Law landing, and shutdown**. Every step tells you **what to click in the FlyByWire A32NX cockpit** and explains **how the real A320-251N works** underneath.

---

## 0. Before You Fly: FlyByWire A32NX Orientation & Setup

### Mandatory Calibration, Loading & Hardware Rules

> [!IMPORTANT]
> **Three Non-Negotiable Setup Rules Before Powering the A32NX:**
> 1. **Mandatory flyPad Throttle Detent Calibration:** Airbus thrust levers stay locked in discrete detents (`REV FULL`, `REV IDLE`, `IDLE`, `CL`, `FLX/MCT`, `TOGA`). Before your first flight, set your MSFS throttle axes to **purely linear (0% sensitivity curve distortion)**, then open **flyPadOS 3 -> Settings -> Sim Options -> Calibrate** to save each detent for your hardware (supports 1 or 2 levers, with or without reverse-on-axis). Never skip this step—miscalibrated detents prevent **Autothrust (`A/THR`)** from engaging cleanly in `CL`!
> 2. **Never Use the Default MSFS Weight & Balance Menu (and Watch Tonnes vs. KG!):** Always load passengers, cargo, and fuel exclusively through **flyPadOS 3 -> Ground / Payload & Fuel** (or synced from **SimBrief** / **GSX Pro**). The stock MSFS slider breaks the A32NX's 5-tank fuel logic and 4-zone CG calculation. Also watch units carefully: **SimBrief and flyPad display weights in kilograms (`58,500 kg`)**, while the **MCDU `INIT B` page expects metric tonnes (`58.5`)**—always divide by 1,000!
> 3. **Standalone Install & First-Load WASM Compile:** Install the **A32NX** (Stable or Development branch) via the **FlyByWire Installer**—and confirm you select **"FlyByWire Simulations A320neo (LEAP)"** in the simulator aircraft menu (not the stock Asobo or iniBuilds A320neo). On your very first launch after installation or an update, MSFS compiles custom WASM modules, which can pause loading for **10–20+ minutes**; let it finish once and subsequent loads will be fast.

> [!TIP]
> **FlyByWire A32NX Hardware, Binding & Simulator Quirks:**
> - **Thrustmaster TCA Quadrant Fuel-Valve Fix:** If engines refuse to start on a Thrustmaster TCA Officer Pack, open MSFS Controls and **remove** the default **`Toggle Engine 1 Fuel Valve`** (Button 3) and **`Toggle Engine 2 Fuel Valve`** (Button 4) bindings, keeping only **`Set Engine 1/2 Fuel Valve`**—and change **`Set Engine NORM Mode`** action type to **`ON RELEASE`**. Also note that MSFS's **`Ctrl + E`** auto-start shortcut is intentionally unsupported.
> - **FCU Push vs. Pull in MSFS:** Clicking the **upper half / UP arrow** of an FCU knob **pushes** it (*Managed Mode* — computer flies the MCDU profile, dashed `---` with white dot). Clicking the **lower half / DOWN arrow** **pulls** it (*Selected Mode* — tactical pilot override with explicit dialed numbers).
> - **Simulating "Cabin Ready":** To turn the blue `CABIN READY` memo green before takeoff or landing, press the **`CALLS -> ALL`** pushbutton on the left side of the overhead panel!
> - **SimBridge Terrain Radar & Remote MCDU:** Launch the companion **FlyByWire SimBridge** utility before flying to enable live **Terrain on ND (`TERR ON ND`)**, view local PDF charts on flyPad, and operate the **Web MCDU** on a physical tablet or second monitor.
> - **Separate Tiller Steering (`PEDAL DISC`):** If you bind a dedicated nosewheel steering tiller axis, enable **"Separate Tiller from Rudder Inputs"** in **flyPad -> Settings -> Sim Options**. During the Flight Controls check, click and hold the **`PEDAL DISC`** button on the captain's tiller while sweeping the rudder pedals so the nosewheel doesn't twist against the concrete.

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nBats, EXT PWR, APU\nADIRS, flyPad & MCDU"] --> B["2. Pushback & Start\nAPU Bleed, IGN START\nLEAP-1A: ENG 2 then 1"]
    B --> C["3. After Start & Taxi\nFlaps 1+F, PTU Check\nF/CTL Check & Taxi"]
    C --> D["4. Before Takeoff\nT.O CONFIG, AUTO BRK MAX\nNo Blue Memo, Lineup"]
    D --> E["5. Takeoff & Initial\n50% N1 -> FLX/TOGA\nRotate 3 deg/s, CL"]
    E --> F["6. Climb & Cruise\nManaged CLB / NAV\nM0.78-0.80, FL350-390"]
    F --> G["7. Descent & Approach\nTOD, DES, APPR PERF\nFlap Schedule & ILS"]
    G --> H["8. Landing & Rollout\nFlare 30 ft, RETARD\nSpoilers, Rev & Brakes"]
    H --> I["9. Cool-Down & Secure\n3-min Idle, APU/GPU\nCutoff & Cold/Dark"]
```

---

## Phase 1: Cold & Dark — Electrical Power, flyPadOS Dispatch, Overhead & MCDU

Airbus flight decks obey the **dark-cockpit philosophy** ("lights out = normal"): **verify safety switches**, **apply electrical power**, **align all three ADIRS**, **load the airplane via flyPadOS 3**, **sweep the overhead left-to-right / bottom-to-top**, and **program the MCDU using the classic `DIFRIP` flow**.

### Step 1.1: Preliminary Safety & Initial Power-Up
1. **Pedestal & Gear Safety Pre-Checks:**
   - **ENG MASTER 1 & 2:** Verify **OFF**.
   - **ENG MODE Selector:** Verify **NORM**.
   - **Thrust Levers (1 & 2):** Verify **IDLE** (reverse levers stowed).
   - **Parking Brake:** Verify **ON** (check triple indicator on main panel: `ACCU PRESS` in green band; if low, run **YELLOW ELEC PUMP** briefly to recharge).
   - **Speedbrake Lever:** Verify **RETRACTED** and **DISARMED** (flush down).
   - **Flaps Lever:** Verify **`0` (UP)**.
   - **Landing Gear Lever:** Verify **DOWN**.
   - **Weather Radar (`SYS`):** Verify **OFF**.
   - **Wipers (Captain & FO):** Verify **OFF**.
2. **Batteries & External Power:**
   - On the overhead **ELEC Panel**, press **BAT 1** and **BAT 2** to **ON** (confirm both white `OFF` lights extinguish and voltage reads **> 25.5 V**).
   - Confirm green **`AVAIL`** illuminates on **EXT PWR** (or connect GPU via **flyPad -> Ground Services -> External Power**), then press **EXT PWR** to **ON** (turns blue `ON`).
   - All **six LCDs** (PFDs, NDs, Upper ECAM E/WD, Lower ECAM SD) and the dual MCDUs power up and run their self-tests. Rotate the lighting knobs on the lower pedestal/main panel (`PFD`, `ND`, `UPPER ECAM`, `LOWER ECAM`, `INTEG LT`, `FLOOD LT`) to comfortable brightness.
3. **Fire Detection Tests & APS3200 APU Start:**
   - On the upper overhead **FIRE Panel**, confirm **ENG 1 FIRE**, **APU FIRE**, and **ENG 2 FIRE** pushbuttons are **IN and GUARDED**.
   - Press and hold **APU FIRE TEST**: verify repetitive chime, Master Warning, ECAM `APU FIRE` alert, red APU fire button, and `SQUIB`/`DISCH` agent lights.
   - Repeat with **ENG 1 TEST** and **ENG 2 TEST** (verify red `FIRE` lights on the pedestal Engine Master panel as well).
   - **Start the APU:** Confirm **PACK 1 & PACK 2** are **OFF** (or set per SOP after APU stabilizes). Press **APU MASTER SW** to **ON**, then immediately press **APU START** to **ON** *(on the FlyByWire A32NX's **Pratt & Whitney APS3200** APU, the controller queues the start command during its self-test—no 3-second wait needed!)*.
   - Monitor the **Lower ECAM `APU` page**: watch $N$ climb to **100%**, EGT peak cleanly well below start limits, and **`AVAIL`** illuminate green on the pushbutton and E/WD memo.
   - Wait ~1 minute for thermal stabilization, then press **APU BLEED** to **ON** (if no ground air-conditioning cart is connected) and ensure **PACK 1 & PACK 2** are **ON** for cabin comfort.

> [!NOTE]
> **Why It Matters — Constant-Frequency 400 Hz Power & the APS3200 APU:**
> Each LEAP-1A26 drives a **90 kVA Integrated Drive Generator (IDG)** containing a hydro-mechanical constant-speed transmission that converts wildly varying engine core RPM into rock-steady **115V / 400 Hz** three-phase AC power (`AC BUS 1` and `AC BUS 2`). Two **200 A Transformer Rectifiers (`TR 1 & 2`)** step AC down to 28V DC for avionics and battery charging. On the ground, either **EXT PWR** or the **90 kVA APS3200 APU** generator feeds the entire electrical network seamlessly, while APU bleed air pressurizes the pneumatic duct for cabin air conditioning and main engine starting.

### Step 1.2: flyPadOS 3 SimBrief Dispatch, Payload & Fuel
1. **Generate an OFP in SimBrief** using the official **`A20N` (FlyByWire A32NX)** airframe profile (in **KG**).
2. **Import OFP into flyPadOS 3:**
   - First time only: enter your **SimBrief Username/Pilot ID** in **flyPad -> Settings -> ATSU / AOC** (and link **Navigraph** / **Hoppie CPDLC** if desired).
   - On the **flyPad Dashboard**, click **From SimBrief** to load route, weather, passenger count, cargo, and block fuel.
3. **Load Payload & Verify CG:**
   - Open **flyPad -> Ground -> Payload** (4 cabin economy zones totaling **174 seats** at 84 kg/pax + 20 kg bag, plus 4 cargo holds up to **9,435 kg**).
   - Click **Load from SimBrief** (or enable **GSX Pro Sync** for animated jetway, catering, baggage, and passenger boarding).
   - Verify the live CG envelope diagram: acceptable takeoff CG is **16%–40% MAC** (< 25% FWD, > 25% AFT). Note your final **`ZFW`**, **`ZFWCG`**, **`Block Fuel`**, and **`TOW CG`**.
4. **Load Fuel:**
   - Open **flyPad -> Ground -> Fuel**, verify Block Fuel (max capacity **19,046 kg / 41,989 lb** across 5 tanks: 2× Outer 693 kg, 2× Inner 5,519 kg, 1× Center 6,622 kg), select refueling speed (`Instant`, `Fast`, or `Real`), and start refueling.
   - Verify **Lower ECAM `FUEL`** confirms symmetrical wing fuel distribution.

### Step 1.3: Overhead Panel, Main Panel & Pedestal Scan
Sweep the overhead cleanly **Left -> Center -> Right**, **bottom to top**:

1. **Overhead Left Column:**
   - **ADIRS (`IR 1`, `IR 2`, `IR 3`):** Rotate all three selectors from `OFF` to **`NAV`** immediately so the three ring-laser gyroscopes align (~7–10 minutes realistic, or configurable to `Fast`/`Instant` in flyPad -> Settings -> Sim Options).
   - **FLT CTL (`ELAC 1`, `SEC 1`, `FAC 1`):** Verify all **ON** (dark).
   - **EVAC / EMER ELEC PWR / GPWS / RCDR / OXYGEN:** Confirm guards closed, **CREW SUPPLY** **ON** (white `OFF` light extinguished—verify green `OXY` pressure on `SD DOOR`).
2. **Overhead Center Column:**
   - **Exterior Lights:** **STROBE** `AUTO`, **BEACON** `OFF`, **WING** `OFF`, **NAV & LOGO** `1` (or `2`), **RWY TURN OFF** `OFF`, **LAND** `RETRACT`, **NOSE** `OFF`.
   - **Signs:** **SEAT BELTS** `ON` *(wait until refueling is complete!)*, **NO SMOKING** `AUTO`, **EMER EXIT LT** **`ARM`**.
   - **CABIN PRESS / AIR COND:** Verify **MODE SEL** `AUTO`, **LDG ELEV** `AUTO`, **PACK FLOW** `NORM` (use `HI` in very hot climates or full cabin), **PACK 1 & 2** `ON`, **ENG 1 & 2 BLEED** `ON` (dark), **X BLEED** `AUTO`, **HOT AIR** `ON`, zone temps mid-range.
   - **ANTI-ICE / PROBE HEAT:** **WING**, **ENG 1**, **ENG 2** `OFF`; **PROBE/WINDOW HEAT** `AUTO` (dark).
   - **ELEC Panel:** All `FAULT` and `OFF` lights dark (except `GEN 1`/`GEN 2` `FAULT` until engines start).
   - **FUEL Panel:** Press all six pump pushbuttons **ON** (**L TK PUMPS 1 & 2**, **CTR TK PUMP 1 & 2** [or `MODE SEL AUTO`], **R TK PUMPS 1 & 2**) so all white `OFF` lights extinguish; verify **X FEED** `OFF` (closed).
   - **HYD Panel:** Verify **ENG 1 PUMP**, **ENG 2 PUMP**, **BLUE ELEC PUMP** `AUTO`, **PTU** `AUTO` (all dark), and **YELLOW ELEC PUMP** `OFF`.
3. **Overhead Right Column:**
   - **FLT CTL (`ELAC 2`, `SEC 2`, `SEC 3`, `FAC 2`):** Verify all **ON** (dark).
   - **CARGO HEAT / VENTILATION / ENG MAN START / WIPER:** All normal / dark / `OFF`.
4. **Main Panel & Pedestal:**
   - **SWITCHING Panel:** `ATT HDG`, `AIR DATA`, `EIS DMC`, `ECAM/ND XFR` all **`NORM`**.
   - **ISIS (Integrated Standby Instrument System):** Confirm horizon erect and barometric QNH synced.
   - **ANTI-SKID & N/W STRG:** Verify **ON**.
   - **RMP 1 & 2:** Verify **ON**, tune ATIS & Clearance Delivery on VHF 1.
   - **ATC / TCAS Panel:** Set mode selector **`STBY`** (or `AUTO`), **ALT RPTG `ON`**, **TCAS `STBY`** (switch to `TA/RA` before entering runway), and dial your ATC squawk code.

### Step 1.4: Programming the MCDU (`DIFRIP` Flow)
Work through the Captain **MCDU** cleanly using the classic Airbus mnemonic **`D-I-F-R-I-P`** (*Data, Init A, Flight Plan, Rad Nav, Init B, Perf*):

1. **`DATA` -> `A/C STATUS`:** Verify aircraft type (`A320-251N`), **LEAP-1A26** engine rating, and active AIRAC navigation database dates.
2. **`MCDU MENU` -> `ATSU` -> `AOC MENU` -> `INIT/PRES`:** Click **`INIT DATA REQ*`** to pull your SimBrief OFP directly into the AOC system (also lets you request ATIS/METAR via `WX REQUEST`).
3. **`INIT` (Page A):**
   - Click **`INIT REQUEST*`** (orange) to import your SimBrief route, **`FROM/TO`**, **`ALTN`**, **`FLT NBR`**, **`COST INDEX`** (e.g., `15`–`45`), and **`CRZ FL / TEMP`** (e.g., `370` for FL370).
   - Press **`ALIGN IRS*`** (if prompted) to confirm GPS-verified gate coordinates.
   - Press **`WIND*`** -> **`WIND REQUEST*`** to uplink SimBrief en route winds aloft for accurate fuel and TOD predictions.
4. **`F-PLN` (Departure, Airways, Arrival):**
   - Click the top departure ICAO (`LSK 1L`) -> **`DEPARTURE`** -> select **Runway**, **SID**, and **Transition** -> **`INSERT*`**.
   - If entering airways manually, click the last SID waypoint -> **`AIRWAYS`** -> enter `VIA` and `TO` legs -> **`INSERT*`**.
   - Click the destination ICAO -> **`ARRIVAL`** -> select expected **Approach** (e.g., `ILS`), **STAR**, and **VIA/Transition** -> **`INSERT*`**.
   - Switch the EFIS ND selector to **`PLAN`** mode and step through every waypoint using the MCDU `UP/DOWN` arrow keys. Clear unwanted **`F-PLN DISCONTINUITY`** lines using **`CLR`** (leave discontinuities immediately after `MANUAL` radar-vector legs intact!).
5. **`RAD NAV`:** Verify the departure runway ILS (if available) or SID VORs are auto-tuned; manually enter a departure VOR/DME if required by the SID.
6. **`INIT` -> Right Arrow (`INIT B` — Fuel & Weights, Engines OFF only!):**
   - Remember: **MCDU uses METRIC TONNES** (`kg / 1,000`, 1 decimal place)!
   - Click **`ZFW / ZFWCG`** (`LSK 1R`) twice (or type `ZFW/ZFWCG`, e.g., `58.5/28.4`, from flyPad Payload) to populate.
   - Enter **`BLOCK`** fuel in tonnes (e.g., `6.8` for 6,800 kg) at `LSK 2R` (verify `TAXI` ~`0.2` t and `FINAL` 30-min reserve).
   - Confirm **`TOW` ≤ 79.0 t (MTOW)** and predicted **`LW` ≤ 67.4 t (MLW)**.
7. **`PERF` (Takeoff Performance):**
   - Open **flyPad -> Performance -> Takeoff** (or SimBrief Takeoff Performance Calculator) and compute **`V1`**, **`VR`**, **`V2`**, **`FLAPS/THS`**, and **`FLEX TO TEMP`** for your departure runway, wind, QNH, OAT, and weight.
   - On MCDU **`PERF TAKE OFF`**:
     - Enter **`V1`**, **`VR`**, **`V2`** (`LSK 1L–3L`).
     - Verify **`TRANS ALT`** (`LSK 4L`) and **`THR RED / ACC`** (`LSK 5L`, typically 1,500 ft AGL above field elevation).
     - Enter **`FLAPS/THS`** (`LSK 3R`), e.g., **`1/UP0.4`** or **`1/DN0.2`** (standard takeoff is **`CONF 1+F`**; use `CONF 2` or `3` for short/obstacle-limited runways).
     - Enter **`FLX TO TEMP`** (`LSK 4R`, e.g., `55` for +55°C assumed temperature; leave blank for full **`TOGA`** on short/contaminated runways).
8. **Glareshield & FCU Setup:**
   - Set local **QNH** on Captain EFIS, FO EFIS, and ISIS.
   - Verify **FD** is **ON** (`1FD2` on PFD) and **`LS`** is **OFF** (unless departing on an ILS-equipped runway where you want `RWY` centerline guidance—note `RWY` guidance works automatically via the MCDU-tuned ILS without pressing `LS`).
   - Confirm **SPD**, **HDG**, and **V/S** windows show managed dashes (**`---`** with white dots), and dial your **Initial Cleared Altitude** into the **`ALT`** window (do not push or pull yet).
   - Verify **cockpit sliding windows** are **CLOSED and LOCKED**, and complete your Takeoff Briefing.

---

## Phase 2: Pushback & Twin CFM LEAP-1A26 Engine Start

Starting a **LEAP-1A26** is unmistakably slower than starting an older CFM56—and for a brilliant thermodynamic reason. Because the LEAP's ultra-high **40:1 overall pressure ratio** demands razor-thin rotor-tip clearances, the FADEC automatically inserts a **pre-start dry-motoring `COOLING` cycle** whenever thermal stratification could bow the HP shaft!

### Step 2.1: Before Pushback & Start
1. **Verify Doors, Ground Equipment & Power:**
   - Confirm refueling and boarding are finished in **flyPad -> Ground**.
   - Check **Lower ECAM `DOOR`**: verify all passenger and cargo doors are **CLOSED** (green) and slides **ARMED**.
   - Confirm **APU `AVAIL`** and **APU BLEED `ON`**.
   - Deselect **EXT PWR** on the overhead, then disconnect GPU, jetway, catering, and chocks via **flyPad -> Ground Services** (or GSX Pro).
   - Switch **BEACON** light **ON** and **SEAT BELTS `ON`**.
2. **Pushback:**
   - Obtain ATC pushback and start clearance.
   - Open **flyPad -> Ground -> Pushback**, click **Call Tug** (or start GSX Pro pushback).
   - Once the tug locks onto the nose gear (**`NW STRG DISC`** amber/green memo appears on E/WD), release **Parking Brake** (`OFF`) and push back onto the taxiway.

### Step 2.2: Engine Start Sequence (Engine 2 First, Then Engine 1)
1. **Engage Ignition & Start Mode:**
   - Rotate **ENG MODE** selector on the pedestal from `NORM` to **`IGN/START`**.
   - The **Lower ECAM `ENG` page** automatically displays oil pressure, oil quantity, vibration, bleed pressure, and starter air valve status. Note **PACK 1 & 2** automatically close their flow valves to dedicate full APU bleed pressure (**~35–40 PSI**) to the pneumatic starter.
2. **Start Engine 2 First (Right Engine):**
   - Announce *"Starting Engine 2"* and flip **ENG MASTER 2** to **ON**.
   - *Why Engine 2 first?* Engine 2 drives the **Yellow hydraulic system**, which immediately pressurizes the **Parking Brake and Alternate Braking** system during pushback without running the electric pump!
   - Watch **Starter Air Valve** open inline and **$N_2$** begin climbing:
     - **Bowed-Rotor Motoring (`COOLING`):** On warm turnarounds (and modeled in the A32NX), the FADEC holds fuel and ignition off while dry-motoring the core (`COOLING` pulsing green on E/WD) to equalize rotor temperatures across the casing—do **not** abort the start! Wait patiently.
     - Once motoring finishes (around **20–25% $N_2$**), fuel flow introduces (~100–300 kg/h), igniter `A` or `B` fires, **EGT** rises cleanly well below the **750°C ground-start limit**, oil pressure rises past **17.4 PSI**, and the starter valve closes around **50% $N_2$**.
   - Confirm **`AVAIL`** illuminates green on Engine 2 and stabilized ISA sea-level ground idle parameters settle near:
     - **$N_1$**: **~19%** | **$N_2$**: **~68%** | **EGT**: **~520°C** | **Fuel Flow**: **~290 kg/h**.
3. **Start Engine 1 (Left Engine) & Listen for the PTU Self-Test:**
   - Announce *"Starting Engine 1"* and flip **ENG MASTER 1** to **ON**.
   - As Engine 1's starter valve opens and Engine 1 begins spinning up, listen closely beneath the cabin floor: **bark-bark-bark-bark!** That iconic sound is the **Hydraulic Power Transfer Unit (PTU)** running its automatic self-test as Green and Yellow hydraulic pressures equalize!
   - Monitor $N_2$, fuel flow, **EGT (< 750°C)**, oil pressure, and $N_1$ until Engine 1 reports green **`AVAIL`** and matches Engine 2's idle numbers.

> [!WARNING]
> **LEAP-1A26 Starter Duty Cycle & Thermal Rules:**
> - **Starter Duty Cycle:** If a start must be aborted, allow a **60-second pause** between successive start attempts; after **3 failed cycles**, observe a mandatory **15-minute starter cooling period**. Never re-engage the starter above **20% $N_2$**.
> - **Engine Warm-Up:** Allow at least **2–3 minutes at idle** after starting cold engines before applying takeoff thrust so the HP compressor blisks and bearing sumps stabilize thermally and oil temperature rises safely.
> - **Auto-Start Abort Protection:** On the ground, the LEAP-1A dual-channel FADEC automatically aborts hot starts (approaching **750°C**), hung starts, or no-light-ups—still keep your hand near the Engine Master switches until both engines show `AVAIL`.

---

## Phase 3: After Start, Flight Controls Check & Taxi

With both **90 kVA IDGs** online, **Green, Blue, and Yellow hydraulics** all pressurized to **3,000 PSI**, and packs back online, clean up the APU, set your takeoff configuration, verify every control surface, and taxi smoothly.

### Step 3.1: After Start Flow
1. **ENG MODE Selector:** Rotate back to **`NORM`** (packs reopen automatically and resume cabin airflow).
2. **APU Bleed & APU Shutdown:**
   - Switch **APU BLEED** **OFF** *(engines take over bleed air—leaving APU Bleed ON during takeoff risks tripping bleed faults or altering performance!)*.
   - Switch **ENG ANTI-ICE (1 & 2)** **ON** if OAT ≤ **10°C** with visible moisture, fog, rain, snow, or standing water/slush on the ramp (wait until immediately before takeoff for **WING ANTI-ICE** if required).
   - Switch **APU MASTER SW** **OFF** *(the APS3200 automatically runs its cool-down cycle before shutting down and closing its flap)*.
3. **Configuration:**
   - **GROUND SPOILERS:** Pull up to **ARM** (white band visible).
   - **RUDDER TRIM:** Press **`RESET`** on pedestal (`0.0`).
   - **FLAPS:** Move Flap Lever to your planned takeoff setting (**`1`** -> displays **`1+F`** on E/WD: Slats 18°, Flaps 10°; or `2` / `3` if required).
   - **PITCH TRIM WHEEL:** Manually roll the black-and-white **Pitch Trim Wheel** on the center pedestal to match the `THS` value on `PERF TAKE OFF` (e.g., `UP 0.4` or `DN 0.2`) inside the green takeoff band.
4. **ECAM Status & Disconnect Tug:**
   - Press **`STS`** on the ECAM Control Panel (ECP) and verify **`NORMAL`**.
   - Disconnect the pushback tug in **flyPad -> Ground** (or GSX) and confirm **`NW STRG DISC`** disappears from the E/WD.

### Step 3.2: Flight Controls Check & Taxi
1. **Flight Controls Check (`SD F/CTL`):**
   - Deflect the sidestick smoothly and hold briefly at each extreme while watching `SD F/CTL`: **Full Up**, **Full Down**, **Neutral**, **Full Left**, **Full Right**, **Neutral**—confirm all elevators, ailerons, and roll spoilers move symmetrically and smoothly with no amber faults.
   - Click and hold **`PEDAL DISC`** on the captain's nosewheel steering tiller (left sidewall) and sweep **Full Left Rudder**, **Full Right Rudder**, **Neutral**—verify rudder reaches full travel cleanly.
2. **Taxi Clearance & Breakaway:**
   - Switch **NOSE** light to **`TAXI`** and **RWY TURN OFF** lights **ON**.
   - Release **Parking Brake** (`OFF`).
   - *Idle-Thrust Taxi Habit:* On the A320neo, the giant **78-inch** LEAP-1A fans generate substantial idle thrust—at light-to-medium weights, the A32NX rolls smoothly on **pure IDLE thrust** (if heavy, nudge briefly to **~25–30% $N_1$** to break inertia, then return promptly to **IDLE**; never blast > 40% $N_1$ near terminals).
   - Perform an immediate **Brake Check** by tapping the toe brakes once while rolling—verify symmetrical deceleration and confirm **`BRAKE PRESS`** on the triple indicator drops to zero (confirming Green normal brakes have taken over from Yellow alternate brakes!).
3. **Taxi Speed, Steering & Carbon Brake Care:**
   - Use the **vertical grey post between your PFD and ND** to track the painted yellow taxi centerline; slightly **over-steer** sharp 90° corners so the main gear stays on the concrete.
   - **Taxi Speed Limits:** Maximum **30 kt** on straight taxiways (**20 kt** max in turns above 76,000 kg; **8–10 kt** in tight 90° turns).
   - **Carbon Brake Technique:** Carbon-carbon brakes wear primarily by the **number of brake applications**, not force—and dragging brakes builds heat rapidly. Let taxi speed drift up toward **25–30 kt**, make **one firm, smooth brake application down to ~10 kt**, and release completely! Monitor **Lower ECAM `WHEEL`**: if any brake temperature approaches **300°C** (or shows a green/amber arc), turn **BRAKE FAN `ON`** (center main panel).

> [!NOTE]
> **Why It Matters — Nosewheel Tiller Geometry & Carbon Brake Wear:**
> The captain's and FO's steering handwheels (tillers) command up to **±75°** of nosewheel deflection at slow taxi speeds (gradually tapering to 0° by 40–70 kt depending on speed law), while rudder pedals command only **±6°** at low speed (tapering smoothly to 0° by **130 kt** during takeoff roll). And unlike steel car brakes, aircraft carbon-carbon discs actually grip better warm and suffer maximum abrasive wear during repeated light low-temperature "riding"—one decisive deceleration beats ten gentle taps every time.

---

## Phase 4: Before Takeoff & Line-Up

Approach the runway holding point with every checklist item verified so your takeoff roll is calm and automatic.

### Step 4.1: Holding Point Checks
1. **Takeoff Configuration & Autobrake:**
   - Arm **`AUTO BRK MAX`** on the center main panel (arms automatic maximum braking if you abort takeoff above **72 kt**!).
   - Verify **Flaps** on E/WD match MCDU `PERF TAKE OFF` (`1+F`, `2`, or `3`) and **Pitch Trim** sits inside the green band.
   - Verify **Brake Temperatures** on `SD WHEEL` are all **< 300°C** (turn `BRAKE FAN OFF` before takeoff so debris isn't ingested into the wheels during rotation).
   - Verify **Flight Controls**, **FCU Initial Altitude**, **`V1 / VR / V2`**, **`FLEX TEMP`**, and **`FD ON`** (`1FD2`).
   - Trigger **Cabin Ready**: press **`CALLS -> ALL`** on the overhead panel so `CABIN READY` turns green on the E/WD.
   - Press **`T.O CONFIG`** on the ECP and inspect the **E/WD `T.O MEMO`**—verify **ALL GREEN, NO BLUE**:
     - `AUTO BRK MAX`
     - `SIGNS ON`
     - `CABIN READY`
     - `SPLRS ARM`
     - `FLAPS T.O`
     - `T.O CONFIG NORMAL`

### Step 4.2: Line-Up Clearance
1. **Weather Radar & TCAS:**
   - Pedestal Radar Panel: **SYS** to **`1`**, **PWS (Predictive Windshear)** to **`AUTO`**.
   - ATC / TCAS Panel: **TCAS** to **`TA/RA`** (mode **`ABV`** to scan traffic climbing above you) and **XPDR** to **`AUTO` / `ON`**.
2. **Exterior Lights & Packs:**
   - **STROBE:** **`ON`** (or `AUTO`).
   - **LANDING Lights (L & R):** **`ON`**.
   - **NOSE Light:** **`T.O`**.
   - **RWY TURN OFF:** **`ON`**.
   - **PACKS:** Keep `ON` for normal ops (or `OFF` / APU-bleed supplied if performance-limited per your Takeoff Calculator).
3. **ND Setup:** Set ND mode to **`ARC`**, range **10–20 NM**, enable **`CSTR`** (altitude/speed constraints) and **`TERR ON ND`** (via SimBridge if departing near high terrain).
4. **Line Up:** Check final approach visually and on TCAS, taxi smoothly onto the runway centerline, and align straight down the white stripes.

---

## Phase 5: Takeoff & Initial Climb

Remember the fundamental Airbus mindset before advancing the levers: **on an Airbus, you do not "chase thrust" with the levers**—you set a detent, let FADEC compute exact $N_1$, and verify every mode change aloud on the **Flight Mode Annunciator (FMA)** across the top of the PFD!

### Step 5.1: Takeoff Roll & Rotation
1. **Chrono & Engine Stabilization:**
   - Start the **Chronometer (`CHR`)** on the glareshield.
   - Release the brakes (or hold toe brakes briefly for a static takeoff), push the **sidestick half-forward** to keep firm nosewheel authority, and smoothly advance both thrust levers to **~50% $N_1$**.
   - Pause ~2 seconds to confirm both LEAP-1A26s spool up symmetrically with matched $N_1$ and EGT.
2. **Set Takeoff Thrust (`FLX/MCT` or `TOGA`):**
   - Advance both thrust levers cleanly into the **`FLX/MCT`** detent (for a FLEX assumed-temperature takeoff) or all the way forward into **`TOGA`** (for max performance / short or contaminated runway).
   - **Verify FMA Immediately (Left -> Right):**
     - `MAN FLX +XX` *(or `MAN TOGA`)* | `SRS` (green) / `CLB` (blue) | `RWY` (green, if ILS tuned) / `NAV` (blue) | `A/THR` (blue armed) | `1FD2`
   - Monitor **EGT** well below the **1,060°C (5-min TO/GA)** limit and **$N_1$ ≤ 101.0%** / **$N_2$ ≤ 116.5%**.
3. **Track Centerline, 80–100 kt & $V_1$:**
   - Steer strictly with **rudder pedals** (hands off the tiller!).
   - At **80 kt**, smoothly begin releasing forward sidestick pressure so the stick is completely **neutral by 100 kt** (*"One hundred knots — Checked"*).
   - Keep your hand on the thrust levers until **`V1`** (cyan `1` on speed tape). At **`V1`**, **remove your hand from the thrust levers**—past $V_1$, you are committed to fly!
4. **Rotation at $V_R$:**
   - At **`VR`** (cyan circle `o`, typically **125–155 KIAS**), apply smooth, continuous aft sidestick to pitch up at **~3° per second** (count *"one-one-thousand... five-one-thousand"*) to **~15°–18° nose-up**, then smoothly track the green **SRS (Speed Reference System)** horizontal Flight Director bar (targets **$V_2 + 10$ kt** with both engines running, or $V_2$ if an engine fails!).
   - Avoid aggressive over-rotation (> 3°/s) to protect against a tailstrike (tailstrike pitch limit is **13.5°** with main gear compressed / **11.7°** compressed strut margin on takeoff).
5. **Positive Climb & Gear Up:**
   - Confirm vertical speed positive and radio altitude climbing (*"Positive climb — Gear up"*), then raise the **Landing Gear Lever to `UP`** (well below **$V_{LO}$ retraction 220 KIAS**).

> [!CAUTION]
> **Rejected Takeoff (RTO) Rules:**
> - **Below 100 kt:** Reject for any significant malfunction, ECAM caution/warning, or directional control issue.
> - **Between 100 kt and $V_1$:** Reject **only** for engine fire/failure, thrust reverser unlock, sudden thrust loss, red ECAM warning, or if the aircraft is clearly unsafe/unable to fly.
> - **RTO Action:** Snap thrust levers immediately to **`IDLE`**, pull **`MAX REVERSE`**, confirm **`AUTO BRK MAX`** engages (> 72 kt; if below 72 kt or no decel, apply max manual toe brakes) and ground spoilers deploy automatically!

### Step 5.2: Thrust Reduction, `CL` Detent & Flap Cleanup
1. **Thrust Reduction Altitude (typically 1,500 ft AGL):**
   - Watch the FMA flash **`LVR CLB`** in white.
   - Pull both thrust levers back one detent into **`CL`**.
   - **Verify FMA:** `THR CLB` (green) | `CLB` (or `OP CLB`) | `NAV` | **`A/THR`** (solid white = **ACTIVE**!).
   - **Hands off the thrust levers for the rest of the flight** until the `RETARD` callout at 20 feet over your destination runway!
2. **Autopilot Engagement:**
   - Once cleanly tracking the Flight Director above **100 ft AGL** (standard SOP: 400–1,000 ft AGL), press **`AP1`** (or `AP2`) on the FCU.
3. **Acceleration Altitude & Flap Retraction Schedule:**
   - Passing Acceleration Altitude, the nose lowers smoothly as `SRS` transitions to `CLB` and target speed accelerates toward **250 KIAS** (or SID constraint).
   - Retract flaps strictly on the **PFD speed tape**—never early:
     - If you took off in **`CONF 2`** or **`CONF 3`**: passing green **`F`** speed (accelerating) -> select **FLAPS `1`** (`CONF 1+F`).
     - Passing green **`S`** speed (accelerating, typically ~180–195 KIAS) -> select **FLAPS `0`** (clean wing). *(Safety net: if you forget to retract from `1+F`, Airbus auto-retracts the flaps to slats-only `CONF 1` at **210 KIAS**—well before the 215 kt $V_{FE}$ redline!)*
4. **After Takeoff Cleanup:**
   - Push **GROUND SPOILERS** down to **DISARM**.
   - Switch **NOSE** light **`OFF`** and **RWY TURN OFF** **`OFF`**.
   - Verify **PACK 1 & 2** are **`ON`** (if turned off for takeoff) and **APU** is **`OFF`**.

---

## Phase 6: Climb, Cruise, Fuel Logic & Airbus Autoflight

### Step 6.1: Climb & Passing 10,000 ft / Transition Altitude
1. **Managed vs. Selected Climb on the FCU:**
   - **Managed Climb (`CLB` — Push `ALT` UP):** Follows all MCDU SID altitude and speed constraints automatically (magenta numbers on PFD).
   - **Open Climb (`OP CLB` — Pull `ALT` DOWN):** Ignores all intermediate MCDU constraints and climbs directly at `THR CLB` + pitch-for-speed to the FCU altitude!
   - **Expedite (`EXPED` button):** Commands maximum climb rate at **Green Dot** speed (best $L/D$ ratio) or max descent rate near 340 KIAS.
   - *Never climb at high altitude in `V/S` mode*—if you dial an unreachable vertical speed, the A320 can bleed airspeed down toward stall margin!
2. **Transition Altitude (`STD` Baro):**
   - Passing local Transition Altitude (18,000 ft in North America; 3,000–10,000 ft in Europe), the QNH readout flashes on the PFD. **Pull** the Baro knob (`DOWN`) to set **`STD` (1013 hPa / 29.92 inHg)** and match ISIS.
3. **Passing 10,000 ft MSL:**
   - Switch **LANDING Lights** **`RETRACT` (OFF)** (eliminates drag and noise from extended wing-root lamps!).
   - Switch **SEAT BELTS** **`OFF`** (in smooth air).
   - Verify managed climb accelerates smoothly from 250 KIAS to **~290–300 KIAS / Mach 0.78** (safely inside **$V_{MO}$ 350 KIAS / $M_{MO}$ 0.82**).
   - Check **`EFIS`** / **`SD BLEED`** & **`CAB PRESS`**: cabin pressurization climbs smoothly on schedule toward ~6,000–7,400 ft cabin altitude (safety relief limit **+8.6 PSI**).
   - **Anti-Ice in Climb/Cruise:** Switch **ENG ANTI-ICE (1 & 2) `ON`** whenever **TAT ≤ +10°C** and **SAT > −40°C** with visible moisture (clouds, fog, precipitation). Add **WING ANTI-ICE `ON`** if ice accretion is detected on the windshield wiper bolts or visual ice indicator probe.

### Step 6.2: Normal Cruise & 5-Tank Fuel Management
1. **Cruise Profile:**
   - Typical cruise altitude: **FL340–FL390** (certified ceiling **FL398 / 39,800 ft**; check MCDU **`PROG`** page for **`OPT`** and **`REC MAX`** flight levels).
   - Typical cruise Mach: **Mach 0.78** (~445–455 KTAS; high-speed **Mach 0.80**), burning **~2,100–2,350 kg/h** combined across both LEAP-1A26s—roughly **15–20% less** than an A320ceo!
   - Verify FMA shows **`MACH`** (or `SPEED`) | **`ALT CRZ`** | **`NAV`** | `AP1` | `1FD2` | `A/THR`.
2. **Understanding the A320neo 5-Tank Automatic Fuel Sequence (`SD FUEL`):**
   - Open **Lower ECAM `FUEL`** periodically to verify symmetrical burn and confirm fuel temperature stays above **−47°C** (Jet A-1) / **−40°C** (Jet A):
     1. **Center Tank Burns FIRST (6,622 kg):** With `MODE SEL` in `AUTO`, the A320neo transfers Center Tank fuel into the Inner Wing Tanks (keeping the heavy wing fuel intact for **wing-root bending relief** as long as possible!). *(Note: Center-tank transfer pauses automatically while slats are extended on takeoff to preserve wing-tank feed security.)*
     2. **Inner Wing Tanks Burn SECOND (2 × 5,519 kg):** Feed Engine 1 and Engine 2 directly.
     3. **Outer Wing Tanks Burn LAST (2 × 693 kg):** The moment **either** Inner Tank drops down to **750 kg**, **all four fuel transfer valves** latch open automatically, gravity-draining both Outer Wing Tanks into the Inner Tanks so wingtip mass relieves wing bending until the very end of the cruise!

> [!NOTE]
> **Why It Matters — Normal Law Flight Envelope Protection:**
> Unlike a mechanical yoke aircraft, your A320neo sidestick never physically moves the elevators or ailerons—it sends electrical demands to **2 ELACs** and **3 SECs** running **Normal Law**:
> - **Pitch (C\* Load-Factor Demand):** Neutral stick commands **1.0g** (holding your current flight path rock-steady with permanent **Autotrim** regardless of speed or flap changes!). Full aft/forward stick is bounded to **−1.0g to +2.5g** clean (**0g to +2.0g** with flaps), and pitch angle is capped at **+30° nose-up / −15° nose-down**.
> - **Roll (Roll-Rate Demand):** Stick deflection commands roll rate; releasing the stick locks your bank angle up to **±33°** (hands-free constant-bank turns!). Beyond 33°, you must hold stick pressure up to a hard wall at **±67°**.
> - **Alpha Protection & Alpha Floor (`A.FLOOR`):** Pull full aft stick at slow speed and the A320 refuses to stall—it holds maximum angle of attack ($\alpha_{\text{MAX}}$) safely while **Alpha Floor** automatically triggers **`TOGA LK`** full thrust regardless of where the thrust levers sit!
> - **High-Speed Protection:** Dive past $V_{MO}/M_{MO}$ and the computers smoothly pitch the nose up to prevent an overspeed breakup.

---

## Phase 7: Descent Planning, Energy Management & Stabilized Approach

The A320neo's clean supercritical wing and **2.4-meter Sharklets** make it remarkably slippery—and high-bypass **LEAP-1A26** engines produce noticeably higher flight-idle residual thrust than older engines. Plan your arrival **100–120 NM before destination** so you never arrive high and hot!

### Step 7.1: Descent Preparation (10–15 Minutes Before TOD)
1. **Destination Weather & Approach Briefing:**
   - Pull destination ATIS/METAR via **flyPad -> Dashboard / Weather** or MCDU **`ATSU -> AOC MENU -> WX REQUEST`**.
   - Check landing weight **≤ 67.4 t (MLW)** and runway winds within limits (**≤ 38 kt** max demonstrated crosswind dry; **≤ 10 kt** tailwind; for **CAT II/III Autoland**: **≤ 30 kt headwind / ≤ 20 kt crosswind / ≤ 10 kt tailwind**).
2. **Verify Arrival & `RAD NAV`:**
   - On MCDU **`F-PLN`**, confirm active destination **Runway, Approach (e.g., ILS or RNAV/RNP), VIA, and STAR**; clear any non-`MANUAL` discontinuities.
   - Check **`RAD NAV`**: confirm the arrival **ILS Frequency and Course** auto-populated cleanly under `LS` (or enter manually if absent).
3. **Program MCDU `PERF -> APPR`:**
   - Enter destination **`QNH`**, **`TEMP`**, **`MAG WIND`** (e.g., `270/12`), **`TRANS FL`**, and chart minimums:
     - **`BARO`** (DA/MDA for ILS CAT I, RNAV/LNAV-VNAV, VOR/LOC approaches), **or**
     - **`RADIO`** (DH for CAT II/III ILS Autoland).
   - Select Landing Configuration: **`CONF FULL`** (standard — Slats 27°, Flaps 40°; shortest stopping distance) or **`CONF 3`** (gusty crosswinds, windshear, or single-engine approach; if landing `CONF 3`, also press **`GPWS -> LDG FLAP 3`** on the overhead so GPWS doesn't shout *"TOO LOW FLAPS"*!).
   - Note your computed **`VAPP`** (typically **128–142 KIAS**) and **`VLS`** (Lowest Selectable Speed).
4. **Autobrake Selection:**
   - Normal dry runway (> 2,400 m): **`AUTO BRK LO`** (gentle 1.7 m/s² deceleration after a 4-second delay, minimizing brake wear).
   - Short, wet, or high-speed turnoff runway: **`AUTO BRK MED`** (3.0 m/s² deceleration after a 2-second delay).
   - *(Never select `MAX` for landing—`MAX` is for Rejected Takeoff only!)*

### Step 7.2: Top of Descent (TOD) & Managed Descent
1. **Rule-of-Thumb Cross-Check:** Always verify the MCDU white hockey-stick **`(T/D)`** symbol on the ND against the classic 3-to-1 rule:
   $$\text{Descent Distance (NM)} \approx \frac{\text{Altitude to Lose (ft)}}{1{,}000} \times 3 + 10\text{ NM (deceleration buffer)}$$
2. **Initiate Descent (3–5 NM Before TOD):**
   - Dial your cleared lower altitude (or Final Approach Fix altitude if unrestricted) into the **FCU `ALT`** window.
   - **Push `ALT` UP** for **Managed Descent (`DES`)**—verify FMA reads **`THR IDLE`** | **`DES`** | **`NAV`**, and monitor the green **Vertical Deviation dot ("yo-yo")** on the right side of the PFD altitude tape (and **`VDEV`** on `MCDU PROG`).
   - If ATC requires an immediate unrestricted descent ignoring STAR constraints, **Pull `ALT` DOWN** for **Open Descent (`OP DES`)**—remember `OP DES` will blow straight through intermediate altitude restrictions!
3. **Managing High Energy (Speedbrakes):**
   - If tailwinds or shortcut vectors push you above profile (green dot below center, **`MORE DRAG`** on PFD), smoothly extend **Speedbrakes up to ½ (`HALF`)**—note that with Autopilot engaged, maximum spoiler deflection is automatically limited to half!
   - *A320neo Pro Tip:* Avoid deploying Speedbrakes below **1,000 ft AGL** or in **`CONF FULL`** (speedbrakes are automatically inhibited in `CONF FULL` anyway!).
4. **Passing Transition Level & 10,000 ft:**
   - Passing **Transition Level**, push the Baro knob (`UP`) from `STD` back to local **QNH** (match Captain, FO, and ISIS).
   - Passing **10,000 ft MSL**: **LANDING Lights `ON`**, **SEAT BELTS `ON`**, press **`LS`** pushbutton on the EFIS panel to display magenta **ILS Localizer and Glideslope diamonds** on the PFD, verify managed speed decelerates to **250 KIAS** (below 10,000 ft), and set **TCAS** to **`BLW`**.

### Step 7.3: Approach Phase & Flap Extension Schedule
1. **Activate Approach Phase:**
   - Passing the magenta circled **`(D)` (Decel Point)** on the ND (~15–20 NM from touchdown), the FMGC automatically activates **`APPR PHASE`** and commands deceleration toward **Green Dot** speed (best clean $L/D$, ~205–215 KIAS). If being vectored off-route by ATC, manually activate via **MCDU `PERF` -> `ACTIVATE APPR PHASE*` -> `CONFIRM APPR PHASE*`**.
2. **Configure Smoothly Using the Airbus Stabilized Approach Schedule:**

| Approach Gate / Distance | Target Speed | Flap / Slat Selection | Gear / Spoilers / Notes |
|:--- |:--- |:--- |:--- |
| **~15–20 NM (`(D)` Point)** | **Green Dot** (~205–215 KIAS) | `CONF 0` (Clean) | Verify `APPR PHASE` active; **`LS` ON**; arm **`LOC`** when cleared onto localizer |
| **~10–12 NM (Intercepting LOC)** | **Decel toward `S` Speed** (~185–195 KIAS) | **FLAPS `1`** (`CONF 1`: Slats 18°, Flaps 0°; max **230 kt**) | Press **`APPR`** on FCU once cleared for approach (`G/S` & `LOC` blue armed, or `FINAL` for RNAV/RNP) |
| **~7–8 NM (1 dot below G/S)** | **Decel toward `F` Speed** (~145–155 KIAS) | **FLAPS `2`** (Slats 22°, Flaps 15°; max **200 kt**) | Notice `G/S*` -> `G/S` green capture; engage **`AP1 + AP2`** if flying CAT II/III Autoland! |
| **~5–6 NM (2,000–2,500 ft AGL)** | **≤ 180 KIAS** (approaching `F`) | **GEAR DOWN** (max **250 kt** ext) | Arm **GROUND SPOILERS**; **NOSE `T.O`** + **RWY TURN OFF `ON`**; press **`CALLS -> ALL`** for `CABIN READY` |
| **~4–5 NM (~1,800 ft AGL)** | **Decel toward $V_{APP}$** | **FLAPS `3`** (Slats 22°, Flaps 20°; max **185 kt**) | Pause briefly if landing `CONF 3`, or continue immediately to `CONF FULL` |
| **≥ 1,000 ft AGL (IMC) / 500 ft (VMC)** | **$V_{APP}$** (~128–142 KIAS) | **FLAPS `FULL`** (Slats 27°, Flaps 40°; max **177 kt**) | **Fully Stabilized!** Set **Missed Approach Altitude** on FCU `ALT` once captured on G/S |

3. **Before Landing Check (E/WD `LDG MEMO` — All Green, No Blue):**
   - `LDG GEAR DN` (3 green triangles)
   - `SIGNS ON`
   - `CABIN READY`
   - `SPLRS ARM`
   - `FLAPS FULL` *(or `FLAPS 3` with `LDG FLAP 3` selected)*

> [!TIP]
> **Flying RNAV / RNP Approaches (`FINAL APP`) in the FlyByWire A32NX:**
> For non-ILS **RNAV (GNSS) / RNP** approaches, leave the **`LS`** pushbutton **OFF** and press **`APPR`** on the FCU prior to the Final Approach Fix. The FMA displays **`FINAL`** (blue) and **`APP NAV`** (blue), capturing into **`FINAL APP`** (green) at the FAF to fly a smooth managed 3° vertical path straight down to your **`BARO`** minimums—disconnect Autopilot before Minimums and land manually!

---

## Phase 8: Landing Technique — Flare Law, `RETARD` & Rollout

### Step 8.1: Why the A320neo Feels Different Below 50 Feet (Flare Law)
Above 50 feet Radio Altitude, **Normal Law** autotrims continuously so the aircraft holds whatever flight path you point it at. At **50 feet RA**, the flight control computers switch silently into **Flare Law**:
1. The computers **freeze pitch trim** and memorize your exact approach pitch attitude (~2.5°–3° nose-up).
2. Passing **30 feet RA**, the computers deliberately inject a gentle **−2° nose-down pitch bias** over 8 seconds.
3. Why? So that to arrest your sink rate and hold the nose up over the runway, **you naturally pull back on the sidestick**—restoring the familiar, tactile pitch-flare feel of a conventional airplane right when you need it most!

### Step 8.2: Manual Landing & Rollout
1. **Disconnect Autopilot:**
   - Press your bound **Autopilot Disconnect** button (red sidestick pushbutton) once at **500–1,000 ft AGL** (press a second time to silence the cavalry-charge chime; **leave `A/THR` engaged** in `CL` so **Ground Speed Mini** automatically protects your airspeed in gusts!).
2. **Aim Point & Flare (30 ft -> 20 ft RA):**
   - Track the runway centerline smoothly using crisp, small sidestick inputs (remember: under Normal/Flare Law, the A320 does not need continuous twitchy corrections—make a small input, let the nose settle, neutralize).
   - Passing **30 feet RA**, shift your gaze to the far end of the runway and smoothly pull back slightly on the sidestick to raise the nose **~3°–4°** (total pitch **~5°–7°**; never exceed **9.5°** pitch on landing to avoid a tailstrike!).
   - At **20 feet RA**, the cockpit calls **"RETARD! RETARD!"**—smoothly pull both thrust levers all the way back to **`IDLE`**! *(Remember: `RETARD` is a reminder—not a command to slam levers prematurely at 50 ft, nor an insult! Pulling to `IDLE` at 20 ft disengages `A/THR` cleanly as the wheels kiss the asphalt.)*
3. **Touchdown, Ground Spoilers & Reverse Thrust:**
   - The moment main wheels compress (and thrust levers are at `IDLE`), **Ground Spoilers** snap up automatically, dumping wing lift onto the tires so **Autobrake (`LO` or `MED`)** grips cleanly!
   - Smoothly lower the nosewheel onto the centerline (do not hold the nose high—aerodynamic braking is far less effective than four carbon brakes on concrete!), and pull thrust levers aft into **`REV IDLE`** -> **`REV MAX`** (confirm green **`REV`** on E/WD).
   - Track centerline with rudder pedals only.
4. **Stow Reversers & Vacate:**
   - Approaching **70 kt**, smoothly bring reverse levers back to **`REV IDLE`** (and full **`IDLE`** by **60 kt** to prevent FOD ingestion or hot exhaust re-ingestion into the giant 78-inch LEAP fans!).
   - Apply smooth manual toe brakes to disconnect **Autobrake** (`DECEL` light out), decelerate to **≤ 15 kt** (≤ 10 kt for 90° exits), and turn cleanly off the active runway.

### Step 8.3: CAT III Dual-Autopilot Autoland (When Visibility Requires)
- Requirements: Certified ILS, **`AP1 + AP2`** both engaged (`CAT 3 DUAL` on FMA), **`LS` ON**, winds within **30 kt HW / 20 kt XW / 10 kt TW**, and **`AUTO BRK MED`** (or `LO`).
- Watch the FMA progress automatically: **`LAND`** (below 400 ft RA) -> **`FLARE`** (around 40 ft RA) -> **`RETARD`** callout at **10 ft RA** (pull both thrust levers smoothly to **`IDLE`**!) -> **`ROLL OUT`** (autopilot tracks the localizer down the centerline until you disconnect AP and take manual braking/steering to vacate).

---

## Phase 9: After Landing, Cool-Down & Securing (Cold & Dark)

### Step 9.1: Runway Vacated (After Landing Flow)
Once completely clear of the runway hold-short bars:
1. **Clean Up Configuration & Lights:**
   - **GROUND SPOILERS:** Push down to **DISARM** (retracts spoilers).
   - **FLAPS:** Retract to **`0` (UP)**.
   - **EXTERIOR LIGHTS:** **STROBE** to `AUTO`, **LANDING** lights `RETRACT` (OFF), **NOSE** light to **`TAXI`**, keep **RWY TURN OFF** `ON` at night.
   - **WEATHER RADAR & PWS:** **`SYS OFF`** and **`PWS OFF`** (never irradiate ground crews!).
   - **TCAS:** Switch to **`STBY`** (leave XPDR on `AUTO` until parked).
   - **ANTI-ICE:** **OFF** unless taxiing in freezing precipitation.
2. **Start APU & Monitor Brake Temperatures:**
   - Press **APU MASTER SW `ON`** and **APU START `ON`** so the **APS3200** is online before reaching the gate.
   - Check **Lower ECAM `WHEEL`**: monitor all four **Brake Temperatures**. If any brake exceeds **300°C** (amber arc), press **BRAKE FAN `ON`** (remember **not** to set the Parking Brake if any brake is **> 500°C** once chocks are in place!).
   - **Cool-Down Clock:** Note landing/reverse-stow time—both **CFM LEAP-1A26** engines require **at least 3 minutes at idle** (or low taxi power) prior to shutdown so hot-section turbine casings cool evenly and minimize subsequent bowed-rotor distortion!

### Step 9.2: Gate Parking & Engine Shutdown
1. **Approaching the Stand:**
   - Extinguish **NOSE** and **RWY TURN OFF** lights before turning into the gate so you don't blind the marshaller or VDGS optical sensors.
   - Stop gently on the `A320` stop line, set **PARKING BRAKE `ON`**, and place **Chocks** via **flyPad -> Ground Services** (release Parking Brake once Chocks are set if brakes are hot!).
2. **Transfer Electrical & Bleed Air:**
   - Confirm **APU `AVAIL`** (or connect **EXT PWR** via flyPad and press overhead **EXT PWR `ON`**).
   - Switch **APU BLEED `ON`** (if using APU for cabin air).
3. **Shut Down Engines:**
   - Confirm the **3-minute cool-down** has elapsed and thrust levers are at **IDLE**.
   - Flip **ENG MASTER 1** and **ENG MASTER 2** to **OFF** (watch $N_1$, $N_2$, and EGT decay smoothly on `SD ENG`).
   - Once $N_1$ drops below ~10%, switch **BEACON** light **`OFF`** (signals ground crew it is safe to approach the nacelles!).
4. **Disembarkation:**
   - Switch **SEAT BELTS `OFF`**.
   - Switch all six **FUEL PUMPS `OFF`** (leave APU feeding via its dedicated fuel pump).
   - Connect jetway/airstairs and open doors via **flyPad -> Ground Services** (or GSX Pro).
   - Turn **BRAKE FAN `OFF`** once brake temps fall comfortably below 150°C, and verify remaining fuel on `SD FUEL`.

### Step 9.3: Securing the Aircraft (Cold & Dark)
If this is the last leg of the day:
1. **Overhead Left Column:**
   - Rotate **ADIRS `IR 1`, `IR 2`, `IR 3`** to **`OFF`**.
   - Press **CREW SUPPLY (OXYGEN)** to **`OFF`**.
2. **Overhead Center Column:**
   - **EMER EXIT LT:** **`OFF`**.
   - **NO SMOKING:** **`OFF`**.
   - **NAV & LOGO Lights:** **`OFF`**.
   - **EXTERIOR Lights:** All **`OFF`**.
   - **APU BLEED:** **`OFF`**.
   - **APU MASTER SW:** **`OFF`** *(wait ~2 minutes for the APS3200 to complete its cool-down and close its intake flap before killing batteries!)*.
3. **Electrical Power-Down:**
   - Deselect **EXT PWR** (if connected) and disconnect GPU in **flyPad -> Ground Services**.
   - Once the APU intake flap closes (`SD APU` flap closed / `AVAIL` extinguished), press **BAT 1** and **BAT 2** to **`OFF`**.
   - All six LCDs fade to black. Your A320-251N is dark and secured.

---

## Family Context: Significant Differences in the A319neo & A321neo (LR / XLR)

All three NEO siblings share the same **Common Type Rating**, **35.80-meter** Sharklet wingspan, **3.95-meter** fuselage width, and **LEAP-1A / PW1100G** cockpit layout—yet stepping from the A320neo into the shorter **A319neo** or stretched **A321neo / LR / XLR** introduces major mechanical, aerodynamic, and procedural differences:

| Feature / Parameter | A319neo (`A19N`) | A320neo (`A20N`) | A321neo / LR / XLR (`A21N`) |
|:--- |:--- |:--- |:--- |
| **Fuselage Length** | **33.84 m** (−3.73 m vs. A320) | **37.57 m** (baseline) | **44.51 m** (+6.94 m: +4.27 m fwd, +2.67 m aft) |
| **Typical Seating / Max** | 120–160 pax (1 overwing exit/side; 2 high-density) | 150–186 pax (2 overwing exits/side) | 180–244 pax (**Airbus Cabin Flex** doors/exits) |
| **MTOW / Range** | **75.5 t** · up to **3,700 NM** | **79.0 t** · up to **3,400 NM** | **93.5 t** (std) · **97.0 t** (LR, 4,000 NM) · **101.0 t** (XLR, **4,700 NM**) |
| **LEAP-1A Thrust Rating** | `LEAP-1A23`/`1A24` (~24,000 lbf) | `LEAP-1A26` (**27,120 lbf**) | `LEAP-1A30`/`1A32`/`1A33`/`1A35A` (**32,000–35,000 lbf**) |
| **Flap Architecture & $V_{FE}$** | Single-slotted (`230 / 215 / 200 / 185 / 177 kt`) | Single-slotted (`230 / 215 / 200 / 185 / 177 kt`) | **Double-slotted** (128 m² wing; `243 / 225 / 215 / 195 / 186 kt` A321neo) |
| **Fuel System Architecture** | **5 integral tanks** (Ctr + 2 Inner + 2 Outer; 750 kg gravity transfer) | **5 integral tanks** (Ctr + 2 Inner + 2 Outer; 750 kg gravity transfer) | **3 integral tanks (NO Outer Tanks!)** + Ctr Jet-Pump Transfer + up to **3 ACTs** (LR) or **12,900 L permanent Rear Center Tank [RCT]** (XLR) |
| **Tailstrike Pitch (Comp / Ext)** | **13.9°** / **15.5°** *(most forgiving)* | **11.7°** / **13.5°** | **9.7°** / **11.2°** *(critical—shallow 4.5°–5.5° touchdown!)* |
| **Min Turning Radius** | **20.5 m** *(wingtip-limited)* | **~22.0 m** *(wingtip-limited)* | **27.5 m** *(tail-swing-limited!)* |

> [!NOTE]
> **Key Operational Takeaways Across the NEO Family:**
> - **A319neo ("Hot-and-High Climber"):** Pairing the full **122.6 m²** wing and 5-tank fuel capacity with a 3.73-meter shorter fuselage yields low wing loading, fierce climb performance, lower approach speeds (~122–135 KIAS), and generous tailstrike clearance—making it ideal for high-elevation or short-runway fields.
> - **A321neo / LR / XLR ("Narrowbody Widebody"):** Its **double-slotted Fowler flaps** (achieving massive lift at just 25° `CONF FULL` deflection, revised further on the 101-tonne XLR) enable higher $V_{FE}$ limits for heavier **140–155 KIAS** approaches, while its **3-tank + ACT/RCT** fuel system eliminates outer wing tanks completely and transfers belly/rear-fuselage fuel into the center tank and onward via Venturi jet pumps. On the ground, expect **tail swing beyond the wingtips**; on takeoff and landing, rotate gently (**2°–2.5°/s**) and fly a shallow flare to stay well clear of the **9.7° compressed tailstrike limit**.

---

## Quick-Reference Sheet — Airbus A320-251N (CFM LEAP-1A26)

### 1. Power, Thrust Detent & Configuration Schedule

| Flight Phase | Thrust Lever Detent | Typical $N_1$ / $N_2$ | EGT Target | Flap / Slat Config | Gear / Spoilers | Target Airspeed / Mach |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Ground Idle / Warm-Up** | `IDLE` | ~19% $N_1$ / ~68% $N_2$ | ~520°C (< 750°C start) | `CONF 0` | DOWN / Disarmed | 0 kt (2–3 min warm-up if cold) |
| **Taxi (Straight / Turn)** | `IDLE` (≤ 30% breakaway) | ~19–30% $N_1$ | ~520–580°C | `CONF 1+F` (set after start) | DOWN / ARMED | ≤ 30 kt straight / 8–10 kt turns |
| **Takeoff Roll** | `FLX/MCT` or `TOGA` | 85–101% $N_1$ | ≤ 1,060°C (5-min limit) | `CONF 1+F` (or `2`/`3`) | DOWN / ARMED (`MAX`) | $V_1$ / $V_R$ (~125–155 KIAS) -> $V_2 + 10$ |
| **Initial Climb (> THR RED)** | `CL` (`A/THR` Active) | `THR CLB` (~82–92% $N_1$) | ≤ 950°C | Retract at `F` -> `1`, `S` -> `0` | UP / Disarmed | 250 KIAS (< 10,000 ft) |
| **En Route Climb** | `CL` (`A/THR` Active) | `THR CLB` | ≤ 950°C | `CONF 0` (Clean) | UP / Disarmed | 290–300 KIAS / M0.78 |
| **Normal Cruise (FL340–398)** | `CL` (`A/THR` Active) | `MACH` (~78–86% $N_1$) | ~720–860°C | `CONF 0` (Clean) | UP / Disarmed | **M0.78** (~445–455 KTAS) |
| **Descent (TOD -> 10,000 ft)** | `CL` (`A/THR` Active) | `THR IDLE` (~22–32% $N_1$) | ~480–580°C | `CONF 0` (Spdbrk ≤ ½) | UP / Retracted | M0.78 -> 280–300 KIAS -> 250 KIAS |
| **Intermediate Approach** | `CL` (`A/THR` Active) | `SPEED` (~30–50% $N_1$) | ~520–650°C | `CONF 1` -> `CONF 2` | UP -> DOWN (2,000–2,500 ft) | Green Dot -> `S` -> `F` Speed |
| **Final Approach (Stabilized)** | `CL` (`A/THR` Active) | `SPEED` (~40–55% $N_1$) | ~560–700°C | `CONF FULL` (or `CONF 3`) | DOWN / ARMED (`LO`/`MED`) | **$V_{APP}$ (~128–142 KIAS)** |
| **Flare & Rollout** | `IDLE` (at 20 ft) -> `REV` | Idle -> Reverse | ≤ 950°C | `CONF FULL` | Auto-Spoilers + Autobrk | Stow Rev by 60–70 kt; vacate ≤ 15 kt |
| **Gate Cool-Down & Cutoff** | `IDLE` -> `MASTER OFF` | ~19% $N_1$ / ~68% $N_2$ | ~520°C | `CONF 0` | Chocks / Park Brk | Min **3 min** idle before cutoff |

---

### 2. Airspeed, Flap, Wind & Structural Limitations

| Limitation / Parameter | Primary Limit (KIAS / Mach) | Operational / Engineering Notes |
|:--- |:--- |:--- |
| **$V_{MO}$ / $M_{MO}$** (Max Operating Speed) | **350 KIAS / Mach 0.82** | Clean configuration; crossover near FL245 ISA |
| **$V_{FE}$ — CONF 1** (Slats 18°, Flaps 0°) | **230 KIAS** | Holding & initial approach slats-only configuration |
| **$V_{FE}$ — CONF 1+F** (Slats 18°, Flaps 10°) | **215 KIAS** | Standard takeoff config; flaps auto-retract to `CONF 1` at **210 KIAS** |
| **$V_{FE}$ — CONF 2** (Slats 22°, Flaps 15°) | **200 KIAS** | Takeoff & glideslope-intercept approach configuration |
| **$V_{FE}$ — CONF 3** (Slats 22°, Flaps 20°) | **185 KIAS** | Takeoff, intermediate approach, or alternate landing config |
| **$V_{FE}$ — CONF FULL** (Slats 27°, Flaps 40°) | **177 KIAS** | Standard landing configuration (speedbrakes inhibited) |
| **$V_{LO}$** (Max Gear Extension) | **250 KIAS / Mach 0.60** | Normal Green hydraulic extension limit |
| **$V_{LO}$** (Max Gear Retraction) | **220 KIAS / Mach 0.54** | Lower than extension due to gear-door airloads |
| **$V_{LE}$ / $M_{LE}$** (Max Gear Extended) | **280 KIAS / Mach 0.67** | Maximum flight speed with gear locked down |
| **Max Tire Ground Speed** | **195 kt** | Nose and main landing gear tire centrifugal limit |
| **Max Windshield Wiper / Window Speed** | **230 KIAS** (Wipers) / **200 KIAS** (Window) | Structural wiper & sliding cockpit window limits |
| **Max Operating Altitude** | **FL398 (39,800 ft)** clean / **FL200 (20,000 ft)** flaps | Ceiling ensures cabin altitude stays ≤ 8,000 ft |
| **Flight Maneuvering Load Factor** | **−1.0g to +2.5g** (Clean) / **0g to +2.0g** (Flaps) | Enforced automatically by Airbus Normal Law |
| **Max Crosswind (Dry, incl. Gusts)** | **38 kt** demonstrated landing (**35 kt** TO) | Autoland limits: **30 kt HW / 20 kt XW / 10 kt TW** |
| **Max Tailwind (Takeoff / Landing)** | **10 kt** landing (**10–15 kt** takeoff per airline ops) | Observe 10 kt standard unless 15 kt TO option authorized |
| **Nosewheel Steering / Taxi Speed** | **±75°** Tiller (**±6°** Pedals) / **30 kt** straight | Max **20 kt** in turns > 76 t (**8–10 kt** tight 90° turns) |

---

### 3. Weights, Fuel, Engine & Systems Operating Limits

| System / Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **Max Ramp / Taxi Weight (MRW)** | — | Per OFP | **79,400 kg (79.4 t / 175,047 lb)** |
| **Max Takeoff Weight (MTOW — FBW A32NX)** | — | Per OFP | **79,000 kg (79.0 t / 174,165 lb)** |
| **Max Landing Weight (MLW — FBW A32NX)** | — | Per OFP | **67,400 kg (67.4 t / 148,591 lb)** |
| **Max Zero Fuel Weight (MZFW — FBW A32NX)** | — | Per OFP (OEW **42,500 kg**) | **64,300 kg (64.3 t / 141,757 lb)** |
| **Takeoff Center of Gravity (CG)** | **16% MAC** | 25%–33% MAC (Aft = lower drag) | **40% MAC** |
| **Total Usable Fuel (5 Tanks — FBW A32NX)** | Final Res (30 min) | 2× Outer (693) + 2× Inner (5,519) + Ctr (6,622) | **19,046 kg (41,989 lb / ~23,724 L)** |
| **Fuel Temperature (Jet A-1 / Jet A)** | **−47°C** (Jet A-1) / **−40°C** (Jet A) | −35°C to +35°C | **+54°C** |
| **LEAP-1A26 Static Thrust** | ~19% $N_1$ (Idle) | `CL` / `FLX` / MCT | **120.64 kN (27,120 lbf)** (5-min TO/GA; 10-min OEI) |
| **Rotor Speeds ($N_1$ / $N_2$)** | ~19% $N_1$ / ~68% $N_2$ (Idle) | 100% Ref: 3,856 RPM ($N_1$) / 16,645 RPM ($N_2$) | **101.0% $N_1$ (3,894 RPM) / 116.5% $N_2$ (19,391 RPM)** |
| **EGT (Exhaust Gas Temperature)** | ~520°C (Idle) | 520°C – 1,025°C (**1,025°C** MCT max) | **750°C** Grd Start / **875°C** Air Start / **1,060°C** TO/GA *(1,065°C 30s)* |
| **Engine Oil Pressure** | **17.4 PSI** (Idle) / **29 PSI** (MCT) | **35 – 90 PSI** | Regulated by FADEC / lubrication unit |
| **Engine Oil Temperature & Quantity** | **10.6 qt** dispatch floor (8.9 + 0.45/hr) | **50°C – 130°C** | **140°C** continuous / **155°C** transient (15 min) |
| **Hydraulic Pressure (GREEN / BLUE / YELLOW)** | Low-press caution < 1,450 PSI | **3,000 PSI (±200 PSI)** | **3,200 PSI** max; PTU triggers at **> 500 PSI** ΔP |
| **Electrical Power (2× IDG / APS3200 APU / RAT)** | 25.5 V DC min (`BAT 1 & 2`) | **2× 90 kVA** IDGs (115V / 400 Hz) | **90 kVA** APU Gen / **200 A** per TR / **5 kVA** RAT |
| **Cabin Pressurization Differential** | **−1.0 PSI** (Max Negative) | ~6,000–7,400 ft cabin at FL370–390 | **+8.6 PSI** Safety Relief Valve (+8.06 PSI normal max) |
| **Carbon Brake Temperature (4 Main Brakes)** | Ambient | < 300°C before takeoff | **300°C** Takeoff Limit (no park brk > **500°C** w/ chocks) |
