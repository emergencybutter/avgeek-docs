# Boeing 737 MAX 8 Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the iFly 737 MAX8 (MSFS 2020 / 2024)

Welcome to the left seat of the **Boeing 737 MAX 8** (Boeing designation **737-8**, ICAO `B38M`), powered by twin **CFM International LEAP-1B** high-bypass turbofans (rated at **26,786–29,317 lbf** takeoff thrust each, commonly operated in 27K or 28K thrust packages).

Unlike clean-sheet fly-by-wire narrowbodies—or even its older Next Generation (NG) sibling—the 737 MAX 8 is a fascinating engineering hybrid. It preserves a 1967 hydro-mechanical flight-control core (steel cables, hydraulic Power Control Units, and a tactile overhead panel) so crews retain a common 737 type rating, while grafting on 21st-century propulsion and digital systems: **69.4-inch carbon-fiber LEAP-1B fans** with mandatory **Bowed Rotor Motoring (BRM)**, four **15.1-inch Collins Aerospace landscape displays**, a **Honeywell Electronic Bleed Air System (EBAS)**, **Advanced Technology (AT) split-tip winglets**, and **fly-by-wire flight spoilers** driven by dual Spoiler Control Electronics (SCEs).

The **iFly 737 MAX8** for Microsoft Flight Simulator (2020 and 2024) models these real-world behaviors in deep detail: dual-channel EEC bowed-rotor motoring and TCMA/EOS fuel-valve checks, independent Captain and First Officer Boeing-style EFBs with SimBrief integration, optional Collins HUD with CAT III `AIII` mode, toggleable IAN (Integrated Approach Navigation), realistic toe-brake parking-brake latching, full failure and servicing logic, and an interactive Boeing Sky Interior cabin.

This tutorial walks you from a completely **Cold & Dark** flight deck through **EFB dispatch, FMC programming, bowed-rotor engine start, taxi, takeoff, LNAV/VNAV climb and cruise, energy-managed descent, stabilized approach, flare, and shutdown**. Every step tells you **what to click in the iFly cockpit** and explains **how the real 737 MAX 8 works** underneath.

---

## 0. Before You Fly: iFly 737 MAX8 Orientation & Setup

### Units, Plugin & EFB Architecture
> [!IMPORTANT]
> **Two Critical Setup Traps Before Touching the Flight Deck:**
> 1. **External iFly Plugin & Units Check:** The iFly 737 MAX8 runs its flight model and avionics through the companion **iFly Plugin** managed by **iFly Manager**. Verify your weight units (**KG vs. LBS**) match across **SimBrief**, the **iFly EFB (`System Page -> Simulation/Units`)**, and the **FMC**. Confusing kilograms and pounds (a 2.2× factor) will produce catastrophically wrong $V$-speeds and stabilizer trim.
> 2. **Never Use the MSFS Weight & Balance Menu:** Always load fuel and payload exclusively through the **iFly EFB**. Using the default MSFS Fuel & Payload slider corrupts CG calculations and overrides the custom fuel-tank distribution.

> [!TIP]
> **iFly 737 MAX8 Hardware, Clickspot & Cockpit Option Notes:**
> - **Throttle Sync & A/T Override:** Go to **EFB -> System Page -> Autopilot (Page 2)** and set **Hardware Throttle Position** to `Always` or `When Moving`. This draws a **magenta reference arc** on the $N_1$ gauges showing your physical hardware lever position so you can match thrust smoothly before disconnecting Autothrottle on final—preventing sudden thrust surges or drops. Add a **4% extremity dead zone** on throttle axes in MSFS Controls, and bind core axes directly in MSFS (blank profile) rather than via external override scripts.
> - **Parking Brake Mode (`Simple` vs. `Realistic`):** In **EFB -> System Page**, `Realistic` mode mimics the real 737—you **must fully depress and hold both hardware toe brakes** before pulling the Parking Brake lever to latch it, and depress both toe brakes to release. If you do not own rudder pedals with toe brakes, switch the EFB setting to `Simple`.
> - **Nosewheel Tiller vs. Rudder:** The real 737 MAX steering tiller commands **±78°** of nosewheel deflection for tight gate turns, while rudder pedals command only **±7°** for runway alignment. Bind a dedicated Nosewheel Steering Axis if available, or enable rudder-to-tiller steering in the EFB.
> - **Reverse Thrust:** Bind dedicated `Hold Throttle Reverse Thrust` or `Throttle 1/2 Decrease` buttons (or a calibrated reverse detent) so you never accidentally drag thrust levers into reverse while retarding to idle in the flare.
> - **Essential Hidden Clickspots:**
>   - **TO/GA Shortcut:** Click the **lower-left MCP screw** (near the A/T arm / Captain course area) as a convenient alternative to the authentic palm buttons on the thrust levers.
>   - **Hide Yokes:** Click the base of the control column to hide/show the yoke for unobstructed viewing of the lower PFD/ISFD.
>   - **Reposition / Stow EFB:** Click the **mounting screw** on the side window frame to pivot or reposition the EFB closer to the center view.
> - **Airframe Options Worth Checking in EFB:** Toggle **Collins HUD** ON/OFF, toggle **IAN (Integrated Approach Navigation)** OFF if you prefer pure ILS `LOC`/`G/S` capture without accidental `FAC`/`GP` arming, choose **Fail-Operational** vs. **Fail-Passive** CAT III autoland, and configure **Mouse Interaction Style** (`iFly` vs. `MSFS`) inside iFly Manager.

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nBattery, GPU, EFB\nIRS Align & FMC"] --> B["2. Pushback & Start\nAPU Bleed, Packs OFF\nLEAP-1B BRM 30-60s"]
    B --> C["3. After Start & Taxi\nIDGs ON, Flaps 5\nTiller +/-78 deg"]
    C --> D["4. Before Takeoff\nControls, Trim, MCP\nLights & Transponder"]
    D --> E["5. Takeoff & Initial\n40% N1 -> TO/GA\nRotate 2.5-3 deg/s"]
    E --> F["6. Climb & Cruise\nLNAV / VNAV PTH\nM0.78-0.79, FL350-410"]
    F --> G["7. Descent & Approach\nTOD, Speedbrakes, LAM\nFlaps on Schedule"]
    G --> H["8. Landing & Rollout\nFlare 20-30 ft, Idle\nAuto-Spoilers & Rev"]
    H --> I["9. Cool-Down & Secure\n3-min Idle, APU/GPU\nCutoff & Cold/Dark"]
```

---

## Phase 1: Cold & Dark — Electrical Power, EFB Dispatch, Overhead & FMC

A modern 737 MAX crew follows a disciplined flow: **establish safe electrical power**, **start inertial alignment**, **load the airplane via EFB**, **configure the overhead top-to-bottom / left-to-right**, and **program the FMC**.

### Step 1.1: Preliminary Safety & Electrical Power-Up
1. **Gear Lever:** Verify **DOWN** (three green lights once powered).
2. **Parking Brake:** Verify **SET** (red light illuminated; in iFly `Realistic` mode, hold both toe brakes while setting).
3. **Engine Start Levers:** Verify both **CUTOFF** (down).
4. **Flap & Speedbrake Levers:** Flap lever matches flap indicator (**UP**); Speedbrake lever **DOWN** (stowed).
5. **Battery Switch:** Lift guard, switch **ON**, close guard (closing the guard ensures the switch locks ON).
6. **Standby Power Switch:** Verify guard closed (**AUTO**).
7. **Connect Ground Power via EFB:**
   - Open **EFB -> System Page -> Ground Support**.
   - Verify **Chocks** are **SET**, then click **GPU (Ground Power Unit) -> CONNECT** and **SET** (optionally connect Air Conditioning Unit if hot/cold).
8. **Ground Power Switch:** Confirm blue `GRD POWER AVAILABLE` light illuminates, then press **GRD PWR** to **ON**.
   - The four **15.1-inch Collins Aerospace displays**, CDUs, and overhead lighting will boot up (expect a realistic ~30-second display self-test).
9. **IRS Alignment *(Aft Overhead)*:**
   - Rotate **IRS Left** and **IRS Right** selectors directly from `OFF` to **`NAV`** (skip pausing in `ALIGN`).
   - Verify white `ON DC` lights illuminate briefly, then extinguish and steady **`ALIGN`** lights illuminate.
   - *(Note: Real-world alignment takes ~7–10 minutes depending on latitude; you can select Fast/Instant alignment in iFly EFB options if desired, though standard alignment finishes comfortably while you complete preflight.)*
10. **Navigation & Logo Lights:** **POSITION** to `STEADY`, **LOGO** ON if night/dusk, **WHEEL WELL** ON for walkaround.
11. **Fire Protection Test *(Aft Pedestal)*:** Hold **OVHT/FIRE TEST** switch to `FAULT/INOP` (verify lights), then `OVHT/FIRE` (verify bell, Master Fire Warning, and fire handle lights illuminate), then press `BELL CUTOUT`.

> [!NOTE]
> **Why It Matters — Dual-Bus AC Architecture & IRS Self-Test:**
> The 737 MAX runs on a split **115V AC / 400 Hz** electrical architecture powered by two **90 kVA Integrated Drive Generators (IDGs)** in flight, a **90 kVA APU generator**, or external GPU. Ground power feeds both AC Transfer Buses simultaneously so you can run all four 15.1-inch displays, dual FCCs, and fuel/hydraulic pumps without draining the 28V DC main/auxiliary batteries. Meanwhile, starting the **Honeywell ADIRUs (Air Data Inertial Reference Units)** early lets their ring-laser gyroscopes sense Earth's rotation (`15°/hr`) to locate True North while you load passengers and program the route.

### Step 1.2: EFB SimBrief Import, Loading & Doors
1. **Generate your OFP in SimBrief** using the `B38M` (737 MAX 8) airframe profile (matching your iFly EFB units: KG or LBS).
2. **Retrieve OFP in iFly EFB:**
   - Enter your **numeric SimBrief Pilot ID** in the EFB Settings/Account tab (first-time setup).
   - Open the **SimBrief / Dispatch** tab and click **Retrieve / Download OFP**. Verify origin, destination, block fuel, and ZFW.
3. **Load Fuel & Payload:**
   - Open **EFB -> System Page -> Fuel & Payload** and apply the SimBrief figures (remember: retrieving the OFP and physically loading the aircraft are separate steps!).
   - Verify fuel distribution obeys Boeing limits: **Main Tanks 1 & 2 must be full (3,869 kg / 8,530 lb each) before carrying more than 453 kg (1,000 lb) in the Center Tank**, and lateral imbalance must be **≤ 453 kg (1,000 lb)**.
4. **Doors & Cabin:**
   - Open `1L` (Fwd Entry) and Cargo doors via **EFB -> System Page -> Doors** for boarding if using GSX or realistic turnaround.
   - For the **Boeing Sky Interior** cabin lighting, make sure **`CAB/UTIL`** and **`IFE/PASS SEAT`** are switched **ON** on the Forward Overhead, then adjust boarding/cruise/night LED themes from the Forward Flight Attendant Panel (FAP) or EFB.

### Step 1.3: Forward & Aft Overhead Panel Scan
Work cleanly column-by-column from **left to right, top to bottom**:

1. **Aft Overhead:**
   - **PSEU / MAINT** light: Extinguished.
   - **EEC Switches (1 & 2):** Guarded **ON** (Normal).
   - **PASS OXYGEN:** Guarded **NORMAL**.
   - **IRS L & R:** Confirm in **`NAV`**.
2. **Column 1 — Flight Controls, Nav & Displays:**
   - **FLT CONTROL A & B:** Guarded **ON**.
   - **ALT FLAPS:** Guarded **OFF**.
   - **SPOILER A & B:** Guarded **ON** (these isolate hydraulic pressure to the fly-by-wire spoiler PCUs; verify amber `SPOILERS` light is OUT).
   - **ELEVATOR JAM LANDING ASSIST:** Guarded **OFF** (Normal; amber `ASSIST ON` extinguished).
   - **YAW DAMPER:** Switch **ON** (will stay ON once IRS aligns and Hydraulic System B is pressurized).
   - **VHF NAV / IRS / FMC / DISPLAYS Source Selectors:** All **NORMAL / AUTO**.
3. **Column 2 — Fuel & Electrical:**
   - **Fuel Crossfeed Valve:** **OFF** (vertical).
   - **Fuel Pumps:** Verify all **OFF** for now (we will turn Main Tank 1 Aft pump ON just before APU start, or verify APU DC boost pump).
   - **CAB/UTIL & IFE/PASS SEAT:** **ON**.
   - **BUS TRANS:** Guarded **AUTO**.
   - **APU Start (when ~10–15 min from pushback):**
     - Turn **Left Aft Fuel Pump** **ON** (supplies positive pressure to APU; prevents suction-feed wear).
     - Move **APU Switch** to **START** (momentary), release to **ON**.
     - Wait ~45–60 seconds until the blue **`APU GEN OFF BUS`** light illuminates (indicates stable 115V AC / 400 Hz power at 100% APU RPM).
     - Press both **APU GEN** switches **ON** to transfer AC Transfer Buses 1 & 2 from GPU to APU.
     - Verify `SOURCE OFF` lights extinguish, then disconnect GPU via **EFB -> Ground Support -> GPU DISCONNECT -> SET**.
4. **Column 3 — Window Heat, Probes, Anti-Ice & Hydraulics:**
   - **EMER EXIT LIGHTS:** Lift guard, **ARM**, close guard.
   - **FASTEN BELTS / NO SMOKING (CHIME):** **ON** (or `AUTO`).
   - **WINDOW HEAT (4 switches):** **ON** (4 green `ON` lights—heats cockpit windshields for structural bird-strike elasticity as well as anti-fog!).
   - **PROBE HEAT (A & B):** **OFF** at the gate (turn ON right before taxi so ground crew aren't burned and probes don't overheat on the ramp).
   - **WING & ENGINE ANTI-ICE:** **OFF**.
   - **HYDRAULIC PUMPS:**
     - **ENG 1 & ENG 2** switches: **ON** (leave ON permanently—only switched off for fire/QRH).
     - **ELEC 1 (System B)** & **ELEC 2 (System A):** **OFF** at the gate (we will turn **ELEC 1** ON before pushback, keeping **ELEC 2 / System A** OFF until clear of the pushback tug!).
5. **Column 4 — EBAS Pneumatics, Packs & Pressurization:**
   - **TRIM AIR:** **ON**.
   - **RECIRC FANS (L & R):** **AUTO**.
   - **L PACK & R PACK:** **AUTO** (once APU bleed is ON for cabin cooling at the gate; will be turned **OFF** for engine start).
   - **ISOLATION VALVE:** **OPEN** (or `AUTO`—will be `OPEN` for engine start).
   - **ENG 1 & ENG 2 BLEED:** **ON**.
   - **APU BLEED:** **ON** (once APU is stabilized for 1 minute; verify Duct Pressure rises to **~30–40 PSI**).
   - **PRESSURIZATION Panel:**
     - **FLT ALT:** Set your planned **Cruise Altitude** (e.g., `37000`).
     - **LAND ALT:** Set your **Destination Airport Elevation** (rounded to nearest 50 ft).
     - **Mode Selector:** **AUTO**.

> [!WARNING]
> **Critical Ramp Safety — Hydraulic System A (`ELEC 2`) During Pushback:**
> On the 737 MAX, **Hydraulic System A** powers **Nosewheel Steering**. Never pressurize System A (`ELEC 2` ON) until the nose-gear steering bypass pin is confirmed inserted or pushback is complete—otherwise hydraulic steering forces can snap the towbar or injure the tug driver. Keeping **ELEC 1 (System B)** ON and **ELEC 2 (System A)** OFF during pushback gives full main braking (System B normal brakes) while keeping nosewheel steering safely depressurized.

### Step 1.4: FMC Programming & EFB Performance Calculation
1. **POS INIT:** Press `INIT REF` -> `POS INIT`. Copy the GPS Left (`GPS L`) coordinates from Page 2 into the `SET IRS POS` boxes on Page 1.
2. **RTE (Route):**
   - Enter `ORIGIN`, `DEST`, `FLT NO`, and departure runway—or use the **iFly EFB SimBrief -> Send to FMC** function and press `ROUTE REQUEST` / `LOAD` on `RTE` Page 1.
   - Open `DEP ARR` to select your active **Departure Runway & SID** and (if known) **Arrival STAR & Approach**.
   - Inspect `LEGS` page thoroughly: step through waypoints in `PLAN` mode on the ND, verify altitude/speed constraints, clear unintended `ROUTE DISCONTINUITY` entries (keep intentional `VECTORS` legs!), and press **`ACTIVATE` -> `EXEC`**.
3. **PERF INIT:**
   - Click the LSK next to `ZFW` twice (auto-populates current loaded ZFW from iFly) and verify it matches your EFB/SimBrief load sheet.
   - Enter **RESERVES** (planned final reserve + alternate fuel—*not* total block fuel!), **COST INDEX** (typical airline CI: `15–40`), **CRZ ALT** (e.g., `FL370`), **CRZ WIND**, and **ISA DEV** / **T/C OAT**.
   - Verify **TRANS ALT** (e.g., `18000` in North America, or local chart value in Europe/Asia). Press **`EXEC`**.
4. **N1 LIMIT & EFB Takeoff Performance:**
   - Open **EFB -> Performance -> Takeoff**. Import current airport weather/runway and loaded takeoff weight.
   - Calculate optimum **Flaps** (standard **Flaps 5**; Flaps 1 or 15 for climb-limited/short runways), **Derate** (`TO-1` 24K / `TO-2` 22K / `TO` 27K–28K), **Assumed Temperature (`SEL TEMP`)**, **CG%**, **Stabilizer Trim** (typical **4.5–6.0 units**), and **$V_1 / V_R / V_2$**.
   - Enter the calculated `SEL TEMP` and derate on `N1 LIMIT`, then open `TAKEOFF REF`:
     - Enter **FLAPS** (`5`), click LSK next to `CG` to auto-populate CG% and confirm **Trim** value.
     - Confirm or click the right LSKs to accept **$V_1$**, **$V_R$**, and **$V_2$** (verify speeds appear on the PFD speed tape!).
     - Page 2 of `TAKEOFF REF`: verify Thrust Reduction height (typically `1,500 ft` AGL) and Acceleration height (`1,500–3,000 ft` AGL per NADP 1/2).

### Step 1.5: MCP, EFIS & Flight Deck Final Setup
1. **Flight Directors (`F/D`):** Captain **ON** (Master `MA` green light illuminates), First Officer **ON**.
2. **Autothrottle (`A/T ARM`):** **ARM** (verify green light).
3. **MCP Windows:**
   - **IAS/MACH:** Set **$V_2$** (exact $V_2$—*not* $V_2+15$; the flight director automatically commands $V_2+15$ to $V_2+20$ after liftoff!).
   - **HEADING:** Set **Runway Heading** (or initial assigned heading).
   - **ALTITUDE:** Set initial **ATC Cleared Altitude** (or SID top altitude / cruise altitude if unrestricted).
   - **LNAV / VNAV:** You may **arm `LNAV` and `VNAV` on the ground** if your SID meets arming criteria (first waypoint within 5° of runway heading for LNAV; valid PERF INIT for VNAV).
4. **EFIS Panel:** Set local **QNH / Baro** (`IN` or `HPA`), verify **FPV** (Flight Path Vector) / **MTRS** as desired, set ND to `MAP` at `10 NM` range, toggle `TFC` ON.
5. **Autobrake:** Select **`RTO`** (Rejected Takeoff—verify `AUTO BRAKE DISARM` flashes briefly then extinguishes).
6. **Stabilizer Trim:** Set physical trim wheel to the FMC calculated takeoff trim (e.g., **5.2 units**, inside the green takeoff band). Verify `STAB TRIM` cutout switches (**`PRI`** and **`B/U`**) are guarded **NORMAL**.
7. **Transponder:** Enter assigned squawk code, leave mode in **`STBY`** until taxi/runway.

---

## Phase 2: Pushback & Engine Start (LEAP-1B Bowed Rotor Motoring Mastery)

**Standard Start Order: Engine #2 (Right) FIRST, then Engine #1 (Left).**

> [!NOTE]
> **Why Start Engine #2 First — And Why the LEAP-1B Takes So Much Longer Than an NG:**
> 1. **Ramp & Systems Order:** Starting Engine #2 first keeps jet intake suction and exhaust blast away from the left-side boarding door (`1L`) and nosewheel pushback/intercom connection, and brings **Hydraulic System B** online immediately.
> 2. **Bowed Rotor Motoring (BRM):** The LEAP-1B operates at a **41:1 overall pressure ratio** with sub-millimeter compressor and turbine tip clearances. After a previous flight shuts down, trapped hot air rises to the top of the engine core, making the top of the high-pressure rotor shaft slightly hotter—and longer—than the bottom. Within **30 minutes** (peaking around **2 hours** after shutdown), the shaft literally bows slightly like a banana! If you threw fuel and fire into a bowed core immediately, blade tips would rub the casing. Therefore, when you select `GRD`, the dual-channel **EEC** automatically holds $N_2$ in a slow **`MOTORING`** dwell between **18% and 24% $N_2$** for **6 to 90 seconds** (typically **30–60 seconds** on a warm turnaround, plus extra cooling if EGT > 120 °C) to equalize metal temperatures and straighten the shaft before allowing acceleration to 25% $N_2$.
> 3. **TCMA / EOS Fuel Valve Self-Test:** When you raise the Engine Start Lever to `IDLE` at **25% $N_2$**, do *not* panic when Fuel Flow stays at `0.0` for a few seconds and the overhead **`ENG VALVE CLOSED`** light blinks bright blue! The EEC is performing an automated test of the **Thrust Control Malfunction Accommodation (TCMA)** and **Electronic Overspeed System (EOS)** shutoff valves before opening fuel flow for ignition.

### Step 2.1: Before Start Preparation
1. **Doors & Ground Equipment:** Verify all doors **CLOSED** (no amber door warnings on overhead), **Chocks REMOVED**, GPU/Air Cart **DISCONNECTED**.
2. **Fuel Pumps:**
   - **Main Tank 1 (Fwd & Aft) and Main Tank 2 (Fwd & Aft):** All **4 ON** (`LOW PRESSURE` lights extinguish).
   - **Center Tank Pumps (L & R):** Turn **ON** *only* if Center Tank contains **> 453 kg (1,000 lb)** (typically > 500–1,000 kg for takeoff); otherwise leave **OFF**.
3. **Hydraulics:**
   - **ELEC 1 (System B):** **ON** (verify ~3,000 PSI on `SYS` page).
   - **ELEC 2 (System A):** **OFF** during pushback (unless bypass pin confirmed).
4. **Anti-Collision Light (Beacon):** **ON** (signals ramp crew that pushback and engine start are imminent).
5. **Pneumatics for Start:**
   - **L PACK & R PACK:** **OFF** (diverts all APU bleed air to the pneumatic starter manifold).
   - **ISOLATION VALVE:** **OPEN**.
   - **APU BLEED:** Verify **ON**; confirm Duct Pressure **≥ 30 PSI** (typically 35–42 PSI).
6. **Initiate Pushback:** Release Parking Brake (depress both toe brakes in `Realistic` mode) and push back via **iFly EFB Pushback** (or GSX / Toolbar Pushback).

### Step 2.2: Starting Engine #2 (Right)
1. **Display Engine Secondary Indications:** Press **`ENG`** on the Display Select Panel if secondary parameters ($N_2$, Fuel Flow, Oil Pressure/Temp/Qty) are not already visible on the Inboard DU.
2. **Ignition Selector:** Verify `IGN L` or `IGN R` (alternating by flight leg; both igniters fire automatically on in-flight starts).
3. **Engine #2 Start Switch:** Rotate from **`AUTO`** to **`GRD`**.
   - Confirm **`START VALVE OPEN`** amber alert illuminates on the EIS.
   - Watch $N_2$ rise into **18–24%** and the magenta/white **`MOTORING`** cue appear on the $N_2$ dial.
   - **Be patient!** Wait **6 to 90 seconds** while the EEC completes Bowed Rotor Motoring. Do *not* touch the Start Lever while `MOTORING` is displayed!
4. **Verify $N_1$ Rotation & Introduce Fuel:**
   - Once `MOTORING` clears and $N_2$ accelerates to **25% $N_2$** (or max motoring ≥ **20% $N_2$** where acceleration is < 1% in 5 s), confirm positive **$N_1$ rotation** and **Oil Pressure rising**.
   - Lift and move **Engine #2 Start Lever** from **`CUTOFF`** to **`IDLE`**.
5. **Monitor Light-Off & Stabilization:**
   - Observe the brief **TCMA / EOS** fuel-valve blink (`ENG VALVE CLOSED` bright blue, FF `0.0`), followed by positive Fuel Flow (~300–450 kg/hr) and EGT rise within **10 seconds**.
   - Verify EGT stays well below the **753 °C** ground-start redline (normal peak ~550–640 °C).
   - At **~56% $N_2$**, the Start Switch snaps back automatically from `GRD` to **`AUTO`** and `START VALVE OPEN` extinguishes.
   - Verify stabilized idle: **$N_1$ ~19–21%**, **$N_2$ ~62–66%**, **EGT ~400–480 °C**, **Oil Pressure ≥ 13 PSI** (normal 40–65 PSI at idle).

> [!CAUTION]
> **LEAP-1B Aborted Start Criteria & Starter Duty Cycle:**
> Immediately move the Engine Start Lever back to **`CUTOFF`** if any of the following occur:
> - No $N_1$ rotation before raising the start lever to `IDLE`
> - No EGT rise within **10 seconds** after fuel flow begins
> - EGT rapidly approaching or exceeding **753 °C** (hot start)
> - No or stagnant $N_2$ acceleration after light-off (hung start)
> - No Oil Pressure indication by the time idle stabilizes
>
> **Starter Duty Limit:** Max **3 minutes** continuous starter engagement per attempt (minimum **10 seconds** between attempts). Extended dry motoring is limited to **5 minutes** (5 min cool-down after 1st and 2nd cycles; 10 min after 3rd+).

### Step 2.3: Starting Engine #1 (Left)
1. Repeat Step 2.2 verbatim for **Engine #1**:
   - **Engine #1 Start Switch** to **`GRD`** -> wait through **`MOTORING`** (18–24% $N_2$) -> confirm $N_1$ rotation and **25% $N_2$** -> **Engine #1 Start Lever** to **`IDLE`** -> verify light-off, starter cutout at ~56% $N_2$, and stabilized idle.

---

## Phase 3: After Start, Warm-Up & Taxi

### Step 3.1: After Start Overhead & Pedestal Flow
1. **Generators:** Press **GEN 1** and **GEN 2** switches **ON** (verify both blue `GEN OFF BUS` lights extinguish; both 90 kVA IDGs now power the aircraft).
2. **Probe Heat:** **PROBE HEAT A & B -> ON** (all amber probe/pitot heat lights extinguish).
3. **Engine & Wing Anti-Ice:** **OFF** unless OAT ≤ 10 °C **and** visible moisture (rain, fog, snow, standing water/slush on taxiways) is present. *(Remember the FAA AD 2023-17197 5-minute dry-air limit on MAX Engine Anti-Ice!)*
4. **Hydraulics:** Once pushback tug is disconnected and ground crew show the bypass pin clear, switch **ELEC 2 (System A)** **ON** (both Systems A & B now show **~3,000 PSI**).
5. **Pneumatics & Packs:**
   - **APU BLEED:** **OFF**.
   - **ISOLATION VALVE:** **AUTO**.
   - **L PACK & R PACK:** **AUTO** (cabin airflow resumes).
6. **APU Shutdown:** Move **APU** switch to **OFF** (the Honeywell 131-9B runs a 60-second automatic unloaded cool-down cycle before shutting down; unless you need an **APU Bleeds-Off Takeoff** for high-altitude/short-runway performance).
7. **Engine Start Switches:** Leave in **`AUTO`** for normal dry operations! *(Unlike the 737 NG, which required `CONT` ignition for takeoff and landing, the LEAP-1B is certified for `AUTO`—use `CONT` only for heavy rain, standing water, severe turbulence, or icing conditions.)*
8. **Flaps:** Set **Takeoff Flaps** (standard **Flaps 5**; verify Flap Gauge reads `5` and amber `LE FLAPS TRANSIT` extinguishes while green `LE FLAPS EXT` illuminates).
9. **Flight Controls Check:** Press **`SYS`** on the Display Select Panel to bring up the Flight Control synoptic. Move yoke full left/right, full forward/aft, and rudder pedals full left/right—confirm full, free, correct deflection of ailerons, elevators, rudder, and **fly-by-wire flight spoilers**.
10. **Recall & Trim Check:** Press the **Master Caution / Six-Pack Recall** annunciator—confirm all lights illuminate during press and extinguish on release. Verify **Stabilizer Trim** matches FMC takeoff trim.

### Step 3.2: Taxi Technique & Engine Warm-Up
1. **Taxi Lights:** **TAXI** light ON, **RWY TURNOFF** lights ON (at night/low vis).
2. **Release Parking Brake & Breakaway Thrust:**
   - Release parking brake (depress both toe brakes in iFly `Realistic` mode).
   - Advance thrust gently to **~25–30% $N_1$** to start rolling, then reduce back near idle—the high-bypass LEAP-1B produces strong idle thrust at light weights!
3. **Ground Speed & Braking:**
   - Straight taxiways: **20–25 kt GS** max; 90° turns: **≤ 10 kt GS**.
   - **Carbon Brakes Rule:** The 737 MAX 8 is fitted with **carbon brakes**, whose wear depends primarily on the **number of brake applications** rather than brake pressure. Use **one smooth, firm application** from ~20 kt down to ~10 kt and release—never "ride" or repeatedly tap the brakes.
4. **Steering Authority:** Use the **Tiller** (**±78°** nosewheel turn) for ramp and taxiway turns; switch to **Rudder Pedals** (**±7°**) once lined up on the runway.
5. **Cold-Engine Warm-Up Target:** Allow at least **3 minutes** of idle/taxi operation after a cold first-flight start so **Engine Oil Temperature reaches ≥ 31 °C** before applying high takeoff thrust (prevents excessive EGT spikes and thermal shock on tight LEAP-1B clearances).

---

## Phase 4: Before Takeoff & Line-Up

Perform the **Before Takeoff** checklist while approaching the runway holding point:

1. **Cabin Ready:** Ring **ATTEND** chime twice (or check Cabin Ready on EFB) to signal flight attendants to be seated.
2. **Transponder:** Switch from `STBY` to **`TA/RA`** (activates TCAS and ADS-B Mode S).
3. **Weather Radar / Terrain:** Enable `WXR` (on Pilot side) and `TERR` (on FO side) as appropriate for weather/terrain.
4. **Exterior Lights:**
   - **STROBE (Position):** **`STROBE & STEADY`**.
   - **FIXED & RETRACTABLE LANDING LIGHTS:** **ON** (when cleared onto the runway / cleared for takeoff).
   - **WING / LOGO:** As required.
5. **MCP Final Verification:**
   - `F/D` ON (both sides), `A/T` **ARMED**.
   - `IAS/MACH` = **$V_2$**, `HDG` = runway heading, `ALT` = initial clearance.
   - `LNAV` / `VNAV` armed (white on FMA) if applicable.
6. **Takeoff Configuration Warning Check:** Briefly verify Flaps = **5** (matches FMC), Speedbrake = **DOWN (stowed — NOT armed!)**, Parking Brake = **OFF**, Stab Trim = **Green Band**.
   - *(Tip: On Boeing jets, **never arm the speedbrake for takeoff**! The RTO autobrake automatically deploys all flight and ground spoilers if you abort above 60 kt; arming the lever on takeoff triggers the Takeoff Config Warning horn!)*
7. **Clock / Chrono:** Start **ET** (Elapsed Time) as you line up.

---

## Phase 5: Takeoff & Initial Climb

### Step 5.1: Takeoff Roll & Rotation
1. **Stabilize at 40% $N_1$:** Smoothly advance both thrust levers to **~40% $N_1$** and hold **2–3 seconds** until both engines spool symmetrically (critical on high-bypass LEAP-1B fans so one side never lags and yaws you off the centerline!).
2. **Engage TO/GA:** Press the **TO/GA** button (palm switches on the thrust levers or the iFly **lower-left MCP screw** clickspot).
   - Verify FMA announces **`N1`** (thrust) | **`LNAV`** or blank (roll) | **`TO/GA`** (pitch).
   - Confirm engines accelerate smoothly to the magenta FMC takeoff $N_1$ bug (typically **88–96% $N_1$** depending on derate/assumed temperature; never exceed **104.3% $N_1$** or **1,038 °C** EGT).
   - *(iFly Hardware Tip: Advance your physical hardware throttles forward near the takeoff setting before 80 kt so they don't fight the sim if your axis has jitter!)*
3. **80 Knots Check:** Verify airspeed tapes agree and FMA changes from `N1` to **`THR HLD`** (Thrust Hold—autothrottle servos disconnect from the levers so an inadvertent A/T fault cannot retard power during a critical high-speed abort). Call *"80 knots — Thrust Hold."*
4. **$V_1$ (Decision Speed):** Hands off thrust levers onto the control yoke (commitment to fly).
5. **$V_R$ (Rotation):** At $V_R$, smoothly pull back to pitch nose up at **2.5° to 3° per second** toward **~15° pitch** (follow the Flight Director command bars).
   - **Tailstrike Guard:** The 737 MAX 8 is a long fuselage (**39.47 m**); its tail-skid contact angle is **~11°** with main-gear oleos compressed. Do not yank past 10° abruptly before the main wheels leave the asphalt! Smoothly rotate at 2.5–3°/sec and lift off cleanly at **~8–10°**, then continue up to ~15° once airborne.
6. **Positive Rate & Gear Up:** Once both the altimeter and VSI confirm a steady climb, move the **Landing Gear Lever** to **UP**.
   - At **400 ft AGL**, verify roll mode engages (`LNAV` or select `HDG SEL`).
   - At **800 ft AGL**, FMA changes from `THR HLD` to **`ARM`** (autothrottle re-awakens).

### Step 5.2: Thrust Reduction, Acceleration & Flap Retraction
1. **Thrust Reduction Height (typically 1,500 ft AGL):**
   - If `VNAV` was armed, FMA automatically transitions to **`N1` | `LNAV` | `VNAV SPD`** and reduces thrust from `TO` to **`CLB`** (or `CLB-1`/`CLB-2`).
   - If not using `VNAV`, press **`N1`** on the MCP (or verify CLB thrust set) and select **`LVL CHG`**, then bug up speed to **Flaps UP maneuvering speed** (~210–225 KIAS).
2. **Flap Retraction Schedule (Accelerating through Flap Bugs):**
   - Passing **`5` bug** (or accelerating past $V_2+15$ with positive acceleration trend): Select **Flaps 1**.
   - Passing **`1` bug**: Select **Flaps UP** (`0`).
   - Verify `LE FLAPS EXT` extinguishes and all flaps indicate `0`.
3. **After Takeoff Flow:**
   - **Landing Gear Lever:** Move from `UP` to **`OFF`** (center position—depressurizes the gear hydraulic lines once all gear doors/uplocks are secured).
   - **Autobrake:** Switch from `RTO` to **`OFF`**.
   - **Engine Start Switches:** Confirm **`AUTO`** (or `OFF` from `CONT` if used).
   - **Autopilot Engagement:** Once trimmed, on flight director bars, and above **400 ft AGL** (typically 1,000–3,000 ft), press **`CMD A`** (or `CMD B`).

> [!NOTE]
> **Why Move the Gear Lever to `OFF` After Takeoff?**
> Unlike aircraft with electric gear locks that automatically vent hydraulic pressure, the 737's landing gear lever in `UP` keeps **3,000 PSI** of System A hydraulic pressure continuously applied to the gear retract actuators. Clicking the lever to the middle **`OFF`** detent isolates the gear circuit from System A, eliminating unnecessary thermal load, line stress, and leak risk during a 4-hour cruise.

---

## Phase 6: Climb, Cruise, Fuel Management & Autopilot Modes

### Step 6.1: Climb Flow & Passing 10,000 ft / Transition Altitude
1. **Below 10,000 ft:** Obey the **250 KIAS** speed limit (VNAV automatically schedules `250/` below 10,000 ft unless modified).
2. **Passing 10,000 ft MSL:**
   - **Landing Lights & Runway Turnoff Lights:** **OFF** (reduces aerodynamic drag on retractable housings and bulb wear).
   - **Fasten Seatbelts:** `AUTO` or `OFF` if smooth air.
   - VNAV accelerates to climb speed (typically **280–300 KIAS / Mach 0.78** depending on Cost Index).
   - Pressurization check: Verify Cabin Altitude climbing smoothly, Differential Pressure rising toward **~7.8–8.35 PSI** (max normal 8.35 PSI up to FL370; 8.65 PSI above FL370).
3. **Passing Transition Altitude (e.g., 18,000 ft US / local TA in Europe):**
   - Press **`STD`** on the EFIS Baro knob to set **`29.92 inHg` / `1013 hPa`**.
4. **Anti-Ice in Climb/Cruise:**
   - Use **Engine Anti-Ice** ONLY when **TAT ≤ 10 °C AND visible moisture is present** (except in climb/cruise below **−40 °C SAT** where ice crystals are dry and don't adhere).
   - **MANDATORY MAX LIMIT (FAA AD 2023-17197):** Switch **Engine Anti-Ice OFF immediately** upon exiting clouds/visible moisture—**never exceed 5 minutes in dry air**, or hot EBAS bleed air can overheat and delaminate the LEAP-1B's composite engine inlet inner barrel!

### Step 6.2: Understanding the 737 MAX AFDS / MCP Autopilot Modes

| MCP Mode | FMA Annunciation | What the Aircraft Actually Does | Best Used When |
|:--- |:--- |:--- |:--- |
| **`LNAV`** | `LNAV` | Tracks lateral FMC `LEGS` path (including RF curved legs in iFly!) | Standard SID, enroute, STAR, and RNAV tracking |
| **`HDG SEL`** | `HDG SEL` | Flies selected MCP heading (bank-angle selector collar sets 10°–30° max bank) | ATC radar vectors and manual downwind/base turns |
| **`VNAV`** | `VNAV SPD` / `VNAV PTH` / `VNAV ALT` | Full vertical profile: `VNAV SPD` climbs/descends at FMC speed with fixed thrust; `VNAV PTH` tracks geometric descent path and altitude constraints; `VNAV ALT` holds an MCP altitude stop | Normal climb, cruise, and structured STAR descents |
| **`LVL CHG`** | `N1` or `RETARD`/`ARM` + `MCP SPD` | Climbs at full CLB $N_1$ or descends at flight idle while pitching strictly for the MCP speed window | Quick ATC altitude changes, rapid descent, or overriding VNAV |
| **`V/S`** | `MCP SPD` + `V/S` | Pitch holds selected vertical speed (fpm); A/T holds MCP airspeed (**no stall/overspeed protection if thrust runs out!**) | Gentle 500–1,000 fpm step climbs or smooth final-approach glideslope tweaks |
| **`VOR LOC`** | `VOR/LOC` | Captures and tracks tuned VHF localizer or VOR course | Arming localizer intercept prior to glideslope |
| **`APP`** | `VOR/LOC` + `G/S` (or `FAC`+`G/P` if IAN ON) | Captures both lateral localizer and vertical glideslope; allows dual-channel **`CMD A + CMD B`** CAT III Autoland | Precision ILS approaches (and GLS/IAN if equipped) |

> [!TIP]
> **The Golden Boeing Rule — "Always Read the FMA!":**
> Never assume what the autopilot is doing by looking at the lit green buttons on the MCP! Those buttons only show which modes can be *deselected*, not which mode is active. Your sole source of truth is the **Flight Mode Annunciator (FMA)** bar across the top of the PFD: **`[Autothrottle] | [Roll] | [Pitch]`** (active modes in **green**, armed modes in **white** below).

### Step 6.3: Cruise Management & Fuel Logic
1. **Optimal Cruise:** Typical 737 MAX 8 cruise is **FL350–FL410** at **Mach 0.78–0.79** (~445–455 KTAS), burning roughly **1,950–2,250 kg/hr (4,300–4,950 lb/hr)** total—roughly 15% less than a 737-800 NG!
2. **Center Tank Fuel Management:**
   - The MAX burns the **Center Tank** first (higher-pressure center boost pumps override the wing main pumps) to relieve wing-root bending moment by keeping fuel mass out in the wings.
   - When **both** Center Tank `LOW PRESSURE` amber lights illuminate (center quantity near zero, typically ~200–400 kg remaining), turn **both Center Tank Fuel Pumps OFF** immediately! Do *not* let them run dry. An automatic **scavenge jet pump** transfers the last residual center-tank fuel into Main Tank 1.
3. **Lateral Fuel Balance:** Monitor Main 1 vs. Main 2 on the EIS. If imbalance approaches **453 kg (1,000 lb)**, open **Fuel Crossfeed Valve** and turn OFF the two pumps on the *lower*-quantity wing tank until balanced, then restore pumps ON and Crossfeed OFF.
4. **Cruise Checks:** Check `FMC -> PROG` page for arrival fuel estimate, monitor **Fuel Temperature** (stay above **−43 °C** / 3 °C above freeze point), and confirm EBAS cabin differential pressure stays within limits.

---

## Phase 7: Descent Planning, Energy Management & Approach

The Boeing 737 MAX 8 is **notoriously slippery**—its clean wing, **Advanced Technology (AT) winglets**, reshaped tailcone, and high-bypass LEAP-1B idle thrust mean it does **not** like going down and slowing down at the same time. Treat energy management with respect!

### Step 7.1: Pre-Descent Preparation (80–100 NM Before TOD)
1. **Check Destination Weather (ATIS/METAR):** Obtain wind, QNH/altimeter, temperature, runway in use, and braking action.
2. **EFB Landing Performance:**
   - Open **EFB -> Performance -> Landing** to calculate required landing distance, **Autobrake** setting (`1` for long dry runways, `2` normal, `3` wet/short, `MAX` emergency/very short), and recommended landing flaps (**Flaps 30** standard; **Flaps 40** for short/wet runways or steep approaches).
3. **FMC Arrival & Approach Setup:**
   - Press `DEP ARR` -> select Arrival Runway, STAR, Transition, and Approach (e.g., `ILS 27R`). Check `LEGS` for discontinuities and altitude constraints -> **`EXEC`**.
   - Press `INIT REF` -> **`APPROACH REF`**: select **Flaps 30** (or **40**) $V_{REF}$ and copy into `FLAP/SPD`. Enter wind additive if desired (standard minimum **$V_{APP} = V_{REF} + 5$ kt**; in headwinds/gusts add ½ steady headwind + full gust up to **+15 kt max**, keeping at least +5 kt).
   - Open `DES -> FORECAST`: enter Transition Level, descent winds at 3 altitudes, destination QNH, and TAI (Thermal Anti-Ice) ON/OFF altitudes so VNAV computes an accurate Top of Descent (**T/D**).
4. **Nav Radios, Courses & Minimums:**
   - Tune **ILS Frequency** into both **NAV 1 & NAV 2** on the pedestal (both required for dual-channel autoland!).
   - Set **Final Approach Course** in both **Captain & FO MCP `COURSE`** windows.
   - Set **Minimums (`MINS`)** on EFIS: **`BARO`** for CAT I ILS / RNAV DA, or **`RADIO`** for CAT II/III DH.
5. **Autobrake:** Select planned setting (**`1`**, **`2`**, or **`3`**).
6. **Reset MCP Altitude:** 5–10 NM before the green `T/D` donut on the ND, dial the **MCP ALTITUDE** down to your cleared descent altitude (or lowest STAR constraint / FAF altitude). **VNAV will NEVER descend below the MCP altitude window.**

### Step 7.2: Descent Execution & Speedbrake / LAM Physics
1. **Crossing `T/D`:** FMA announces **`RETARD`** -> **`ARM`** | **`LNAV`** | **`VNAV PTH`**. Engines drop to flight idle (~32–36% $N_1$) and the aircraft pitches smoothly onto the geometric path.
2. **Managing Excess Energy:**
   - Watch the magenta **VNAV Deviation Scale** on the right edge of the ND. If tailwinds or ATC shortcuts put you high (> 200 ft above path) or fast (> 10 kt above target), smoothly pull the **Speedbrake Lever** up to the **`FLIGHT DETENT`** (never beyond `FLIGHT DETENT` in the air!).
   - *FCOM Speedbrake Caution:* Do **not** use speedbrakes with flaps extended past **Flaps 10** (and stow them by Flaps 15 / 1,000 ft AGL) to avoid tail buffet and sudden sink-rate spikes.
   - **MAX Fly-by-Wire Bonus — Landing Attitude Modifier (LAM):** Remember that when you reach **Flaps 15–30** with thrust near idle, the MAX's **Spoiler Control Electronics (SCE)** automatically crack the flight spoilers symmetrically to add drag and help you slow down on the slippery wing—you don't need to touch the speedbrake lever for that!
3. **Passing Transition Level & 10,000 ft:**
   - At Transition Level, press **`STD`** off on EFIS Baro and dial local **QNH**. Cross-check Captain, FO, and Standby ISFD altimeters.
   - At **10,000 ft**: **Landing Lights ON**, **Fasten Seatbelts ON**, verify decelerating to **≤ 250 KIAS** (VNAV automatically schedules a level-ish decel segment before 10,000 ft).

### Step 7.3: Approach & Configuration Schedule (737 MAX 8)

Plan to be **clean at 210–220 KIAS** ~15–20 NM out, begin configuring on the downwind/base leg, and meet stabilized approach criteria by **1,000 ft AGL (IMC)** or **500 ft AGL (VMC)**:

| Approach Segment | Target Airspeed | Flap Setting | Landing Gear | Max Speed Limit ($V_{FE} / V_{LO}$) | Automation / Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **Initial / Base (15–20 NM)** | 210–220 KIAS ("UP" bug) | **UP (`0`)** | UP | 250 KIAS (< 10k ft) | `LNAV` / `HDG SEL` + `VNAV PTH` or `LVL CHG` |
| **Intercept Heading (12–15 NM)** | 180–190 KIAS ("1" bug) | **Flaps 1** | UP | **250 KIAS** | Arm **`VOR LOC`**; begin slowing early |
| **Localizer Capture (10–12 NM)** | 170–180 KIAS ("5" bug) | **Flaps 5** | UP | **250 KIAS** | Verify `VOR/LOC` green; arm **`APP`** once G/S alive |
| **Glideslope Alive (~7–8 NM / 1.5 dots below)** | 160 KIAS ("15" bug) | **Flaps 15** | **DOWN** (3 Green) | **200 KIAS** (Gear: **270 KIAS**) | **Gear Down, Flaps 15** creates strong drag; arm **Speedbrake (`ARMED`)** |
| **Glideslope Capture (~5–6 NM / FAF)** | **$V_{APP}$** ($V_{REF}+5$ to $+15$ kt) | **Flaps 30** *(or 40)* | DOWN | **175 KIAS** (F30) / **162 KIAS** (F40) | Set **Missed Approach Altitude** on MCP once G/S captured! |
| **Stabilized Gate (1,000 ft IMC / 500 ft VMC)** | **$V_{APP}$** (within −5/+10 kt) | **Landing Flaps** | DOWN | 175 / 162 KIAS | On loc/G/S, engines spooled (**~50–60% $N_1$**), sink rate ≤ 1,000 fpm, Before Landing Checklist complete |

### Step 7.4: Before Landing Checklist
1. **Engine Start Switches:** **`AUTO`** (`CONT` if rain, wet/contaminated runway, or icing).
2. **Speedbrake Lever:** **`ARMED`** (verify green **`SPEED BRAKE ARMED`** annunciator on center panel).
3. **Landing Gear:** **DOWN**, **3 GREEN** lights illuminated.
4. **Flaps:** **30** (or **40**), green **`LE FLAPS EXT`** illuminated, `LE FLAPS TRANSIT` extinguished.
5. **Autobrake:** Confirmed set (`1`, `2`, or `3`).
6. **Missed Approach Altitude:** Set in MCP `ALTITUDE` window (once captured on glideslope!).
7. **Dual-Channel Autoland Option (CAT II/III):** If flying an autoland, press **`CMD B`** after `APP` is armed (below 1,500 ft RA, FMA switches from `SINGLE CH` to **`LAND 3`** [Fail-Operational] or **`LAND 2`** [Fail-Passive], with **`FLARE`** and **`ROLLOUT`** armed in white).

---

## Phase 8: Landing Technique, Flare & Rollout

### Why the 737 MAX 8 Lands the Way It Does
Two MAX-specific traits define the last 50 feet:
1. **8-Inch Longer Nose Gear & LAM:** Because the MAX nose gear was extended 8 inches to clear the 69.4-inch LEAP-1B fans, the **Landing Attitude Modifier (LAM)** slightly cracks the flight spoilers at Flaps 30/40 to keep the nose pitched up (~2–3° on a 3° glideslope) so the nosewheel never strikes first.
2. **Manual Disconnect & Throttle Sync (iFly Essential!):** For a normal manual landing, disconnect Autopilot (`A/P Disengage` button on yoke—press twice to silence the wailer) and Autothrottle (`A/T Disengage` button on thrust levers) by **500–1,000 ft AGL**.
   - **iFly Hardware Tip:** Before pressing A/T Disengage, align the **magenta hardware throttle arc** on the $N_1$ gauge with the current engine $N_1$ needles so thrust stays rock-steady at the moment of handover!

### Step 8.1: Flare, Touchdown & Rollout
1. **50 ft RA (Crossing the Threshold):** Shift your gaze down to the **far end of the runway** for peripheral depth perception; hold $V_{APP}$ steady on the 3° glidepath.
2. **30 ft → 20 ft RA (Begin Flare & Retard Thrust):**
   - Smoothly pitch nose up **+2° to +3°** (targeting **~4–6° pitch** at touchdown; never exceed **9–10°** to guarantee tailstrike margin).
   - Smoothly retard both thrust levers to **IDLE** starting around **20 ft RA** (timed so levers hit the idle stops right as the main wheels kiss the runway).
   - *Do NOT float!* Trying to "grease" a 737 MAX wastes thousands of feet of runway and increases tailstrike risk. Aim for a firm, positive touchdown inside the 1,000–1,500 ft touchdown zone.
3. **Touchdown (Main Wheels Contact):**
   - **Auto-Speedbrakes:** Verify the Speedbrake lever snaps smoothly to **`UP`** (all flight and ground spoilers deploy automatically upon main-gear wheel spin-up / strut compression, dumping lift and planting weight onto the carbon brakes).
   - **Lower Nose Gear Gently:** Fly the nosewheel smoothly onto the centerline—do *not* hold the nose high aerodynamically.
   - **Reverse Thrust:** Once the nose is coming down and thrust levers are confirmed at idle, pull **Reverse Thrust Levers** to **Reverse Idle**, verify green **`REV`** illuminates above both $N_1$ dials, then apply smooth reverse thrust (up to ~70–80% $N_1$ as needed; idle reverse is often sufficient on long dry runways).
   - **Autobrake Monitoring:** Keep feet clear of toe brakes while Autobrake decelerates smoothly (tapping toe brakes disarms Autobrake and hands you manual braking).
4. **60 Knots Callout:** Smoothly stow **Reverse Thrust** back to **Reverse Idle** approaching **60 kt**, and fully stowed by taxi speed (prevents foreign object debris ingestion and re-ingestion of hot exhaust gas into the low-slung LEAP-1B intakes!).
5. **Vacating the Runway:** Disarm Autobrake smoothly with gentle manual toe braking around **25–30 kt**, exit onto a high-speed or standard taxiway at ≤ 15 kt, and switch from rudder pedals back to the **Tiller**.

---

## Phase 9: After Landing, Cool-Down & Shutdown

### Step 9.1: After Landing Flow
Perform once clear of the runway hold-short line:
1. **Speedbrake Lever:** **DOWN** (stowed).
2. **Flaps:** **UP** (`0`).
3. **Exterior Lights:** **Landing Lights OFF**, **Strobe OFF** (`STEADY` only), **Taxi Light ON** (and Runway Turnoff as needed).
4. **Probe Heat & Anti-Ice:** **PROBE HEAT A & B -> OFF**; **Engine/Wing Anti-Ice -> OFF** (unless taxiing in freezing fog/icing conditions).
5. **Autobrake:** **OFF**.
6. **Weather Radar & Transponder:** `WXR` **OFF**; Transponder to **`STBY`** (or `XPNDR` / `ALT RPTG OFF` at airports using ground surface radar).
7. **Start APU:** Start the **APU** on taxi-in so electrical power and air conditioning are ready at the gate (remember ~45–60 s spin-up time).

### Step 9.2: 3-Minute Thermal Cool-Down & Engine Shutdown
> [!NOTE]
> **Why Respect the 3-Minute Idle Cool-Down Before Shutdown?**
> After reverse thrust and landing, the LEAP-1B's high-pressure turbine and compressor cases are intensely hot. Operating at idle for at least **3 minutes** (counting from the end of high reverse thrust during taxi-in) lets cooling bypass and core airflow stabilize hot-section temperatures evenly—reducing oil coking in the #3/#4/#5 bearing sumps and minimizing the severity of **bowed rotor** distortion for the next crew!

1. **Park at Gate & Set Parking Brake:** Stop on the marshaller's mark; set **Parking Brake** (hold both toe brakes in iFly `Realistic` mode, confirm red light).
2. **Transfer Electrical Power:**
   - Verify blue **`APU GEN OFF BUS`** light illuminated -> press both **APU GEN** switches **ON** (or connect **GPU** via EFB and press `GRD PWR` ON).
   - Verify **APU BLEED** **ON** (if using APU for cabin air).
3. **Engine Shutdown:** Move **Engine #1** and **Engine #2 Start Levers** to **`CUTOFF`**.
4. **Beacon Light:** Wait until both **$N_1$ fans slow below ~5–10%**, then switch **Anti-Collision (Beacon) Light OFF** (signals ground crew it is safe to approach and place chocks/cones).
5. **Chocks & Doors:** Open **EFB -> System Page -> Ground Support** -> set **Chocks** (and connect GPU/Jetway if shutting down APU) -> open **`1L` Entry Door** and Cargo doors for deboarding.
6. **Securing Overhead Flow:**
   - **Fasten Seatbelts:** **OFF**.
   - **Fuel Pumps (All):** **OFF** (leave Left Aft pump ON only while APU is running).
   - **Window Heat (4 switches):** **OFF**.
   - **Electric Hydraulic Pumps (`ELEC 1` & `ELEC 2`):** **OFF** (leave `ENG 1` & `ENG 2` ON).
   - **Packs & Bleeds:** If securing to Cold & Dark: **L/R PACKS OFF**, **APU BLEED OFF**, **APU Switch OFF** (wait for 60 s cool-down cycle to finish before killing Battery!).
   - **Aft Overhead:** Rotate **IRS L & R** to **`OFF`** (only after flight is complete and ground power/APU is about to come off!).
   - **Flight Directors & MCP:** Both `F/D` **OFF**, `A/T` **OFF**.
   - **Emergency Exit Lights:** **OFF**.
   - **Exterior Lights:** **ALL OFF**.
   - **Ground Power & Battery:** Disconnect GPU (or wait for APU shutdown), turn **Standby Power** (leave guarded AUTO for normal turnaround or OFF for full storage) and **Battery Switch OFF**.

Congratulations—you have safely piloted the **Boeing 737 MAX 8** from Cold & Dark to a secure gate shutdown!

---

## Quick-Reference Sheet (Boeing 737 MAX 8 / iFly MAX8)

### 1. Power, Thrust & Configuration Schedule

| Flight Phase | Thrust / $N_1$ Target | Flaps | Gear | Bleeds / Packs / Aux | Target Airspeed / Mach |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **Engine Start (BRM)** | Motoring: **18–24% $N_2$** (6–90 s); Fuel at **25% $N_2$** | UP | DOWN | APU Bleed ON, Packs **OFF**, Isol **OPEN**, Hyd A (`ELEC 2`) **OFF** | 0 kt |
| **Ground Idle / Taxi** | Idle **~19–21% $N_1$** (**~62–66% $N_2$**); Breakaway 25–30% $N_1$ | **5** (Takeoff) | DOWN | IDGs ON, APU OFF, Packs **AUTO**, Hyd A & B **ON** | ≤ 20–25 kt straight / ≤ 10 kt turns |
| **Takeoff Roll** | Stabilize **40% $N_1$** -> **TO/GA** (**88–96% $N_1$** per derate) | **5** (or 1 / 15) | DOWN | Engine Start **`AUTO`** (`CONT` in rain/ice); Speedbrake **DOWN** | $V_1$ / $V_R$ / $V_2$ (FMC) |
| **Initial Climb** | Takeoff $N_1$ -> **CLB $N_1$** at 1,500 ft AGL | Retract 5 -> 1 -> UP | **UP** -> **`OFF`** | Autobrake **OFF**; Gear lever **`OFF`** | $V_2+15$ to $V_2+20$ -> 250 KIAS (< 10k ft) |
| **Enroute Climb** | **CLB / CLB-1 / CLB-2** (~85–95% $N_1$) | UP | OFF | Landing lights OFF @ 10k ft; `STD` baro @ TA | 280–300 KIAS / **M 0.78** |
| **Normal Cruise** | **~78–86% $N_1$** (~1,950–2,250 kg/hr total) | UP | OFF | Center pumps **OFF** when empty; EAI **max 5 min dry air** | **M 0.78–0.79** (FL350–FL410) |
| **Descent** | Flight Idle **~32–36% $N_1$** (`RETARD` -> `ARM`) | UP | OFF | Speedbrake up to `FLIGHT DETENT` as needed (≤ Flaps 10) | M 0.78 / 280–300 -> 250 KIAS (< 10k ft) |
| **Approach & Final** | **~50–60% $N_1$** stabilized on 3° glideslope | 1 -> 5 -> 15 -> **30 / 40** | **DOWN** (at F15) | Speedbrake **`ARMED`**; Autobrake 1/2/3; LAM active | $V_{APP} = V_{REF} + 5$ to $+15$ kt |
| **Flare & Rollout** | **IDLE** @ ~20 ft RA -> **Reverse** (stow by 60 kt) | **30 / 40** | DOWN | Auto-Spoilers **UP**; Carbon brakes via Autobrake | Touchdown ~$V_{REF}$; Vacate ≤ 15 kt |
| **Cool-Down & Shutdown** | **3 min** idle cool-down -> Start Levers **`CUTOFF`** | UP | DOWN | APU / GPU on bus; Beacon OFF < 10% $N_1$ | 0 kt |

### 2. Airspeed & Structural Limitations (737 MAX 8 FCOM)

| Limitation | Value | Operational Notes |
|:--- |:--- |:--- |
| **$V_{MO} / M_{MO}$** (Max Operating) | **340 KIAS / Mach 0.82** | Never exceed; clacker activates on overspeed |
| **$V_B$** (Turbulence Penetration) | **280 KIAS / Mach 0.76** | 250 KIAS below 10,000 ft MSL |
| **$V_{LO}$ Extend** (Landing Gear Extension) | **270 KIAS / Mach 0.82** | Max speed to move gear lever DOWN |
| **$V_{LO}$ Retract** (Landing Gear Retraction) | **235 KIAS** | Max speed to retract landing gear |
| **$V_{LE}$** (Landing Gear Extended) | **320 KIAS / Mach 0.82** | Max speed to fly with gear already down & locked |
| **$V_{FE}$ Flaps 1 / 2 / 5** | **250 KIAS** | Standard departure / initial approach flaps |
| **$V_{FE}$ Flaps 10** | **210 KIAS** | Max flap setting for routine in-flight speedbrake use |
| **$V_{FE}$ Flaps 15** | **200 KIAS** | Standard gear-extension & single-engine go-around flap |
| **$V_{FE}$ Flaps 25** | **190 KIAS** | Intermediate approach configuration |
| **$V_{FE}$ Flaps 30** | **175 KIAS** | Standard normal landing flap setting |
| **$V_{FE}$ Flaps 40** | **162 KIAS** | Short/wet runway landing flap setting |
| **Max Flap Extension Altitude** | **20,000 ft** | Do not extend flaps above FL200 |
| **Max Tire Ground Speed** | **195 kt (225 mph)** | Watch high-altitude / hot-day tailwind groundspeeds |
| **Ground Wind Limits** | **43 kt X-wind / 58 kt total** | > 43 kt X-wind: taxi thrust max; > 58 kt: idle only (except T/O roll) |
| **Max Takeoff / Taxi Weight** | **82,190 kg (181,200 lb)** / **82,417 kg (181,700 lb)** | High-gross option up to 82,644 kg (182,200 lb) MTOW |
| **Max Landing / Zero Fuel Weight** | **69,308 kg (152,800 lb)** / **65,952 kg (145,400 lb)** | Certified ceiling: **FL410 (41,000 ft)** |

### 3. Engine (CFM LEAP-1B) & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **$N_1$ (Fan Speed)** | ~19% (ground idle) | 19%–96% | **104.3%** (100% = 4,397 RPM) |
| **$N_2$ (Core Speed)** | ~62% (ground idle) | 62%–108% | **117.5%** |
| **EGT — Ground Start ($T_{48}$)** | — | 520–650 °C peak | **753 °C** (883 °C in-flight start) |
| **EGT — Max Continuous (MCT)** | — | 650–920 °C | **1,013 °C** (Amber band) |
| **EGT — Takeoff (5 min / 10 min OEI)** | — | 850–980 °C | **1,038 °C** (+10 °C transient ≤ 30 s) |
| **Engine Oil Temperature** | **−19 °C** start (**≥ 31 °C** cold T/O) | 60–130 °C | **155 °C** cont. / **165 °C** transient (15 min) |
| **Engine Oil Pressure** | **13 PSI** (redline at idle) | 40–90 PSI | **130 PSI** |
| **Starter Duty Cycle** | 10 s pause between starts | 30–90 s (incl. BRM) | **3 min** start / **5 min** extended motoring |
| **Fuel Capacity (Main 1 + Ctr + Main 2)** | — | 3,869 + 12,990 + 3,869 kg | **20,729 kg (45,700 lb)** total |
| **Fuel Lateral Imbalance / Temp** | **−43 °C** (Jet A-1) | Balanced within 200 kg | **453 kg (1,000 lb)** / **+49 °C** |
| **Hydraulic Pressure (Sys A / B / Stby)** | **2,800 PSI** | **3,000 PSI** | **3,500 PSI** (Brake accum. pre-charge: 1,000 PSI) |
| **Electrical Power (IDG 1 / IDG 2 / APU)** | 110V AC / 390 Hz | **115V AC / 400 Hz** | **90 kVA** each |
| **Cabin Differential Pressure (EBAS)** | −0.125 PSI | 7.45–8.35 PSI | **8.35 PSI** (≤ FL370) / **8.65 PSI** (> FL370) / **9.1 PSI** relief |
| **Engine Anti-Ice (Dry Air — FAA AD)** | — | Visible moisture only (TAT ≤ 10 °C) | **5 minutes max in dry air** (composite inlet limit) |
| **APU Operating Envelope (131-9B)** | — | Ground & low-altitude ops | **41,000 ft** elec / **17,000 ft** bleed / **10,000 ft** both |
