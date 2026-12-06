# ATR 72-600 Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the DeltaWing Simulations ATR 72-600 (X-Plane 12)

Welcome to the left seat of the **ATR 72-600** (ICAO: `AT76`, certified as the **ATR 72-212A** with the Thales New Avionics Suite)—powered by twin **Pratt & Whitney Canada PW127M** three-shaft free-turbine turboprops rated at **2,475 SHP** normal takeoff (**2,750 SHP** Reserve Takeoff / ATPCS uptrim), driving six-bladed composite **Hamilton Sundstrand 568F** propellers.

Unlike regional jets—and even unlike most other turboprops—the ATR 72-600 is a wonderfully opinionated Franco-Italian machine. It has **no dedicated APU** (instead locking Engine #2's propeller with a hydraulic brake so the gas generator runs in **Hotel Mode**), **no autothrottle**, **100% manually actuated primary flight controls** with a speed-scheduled Rudder Travel Limitation Unit (**TLU**), **wild-frequency ACW generators** bolted straight to the propeller reduction gearboxes, a mechanical **Gust Lock** that physically blocks the Power Levers, and an industry-leading **3-Level Ice Protection & Aircraft Performance Monitoring (APM)** system forged from hard-won winter aviation history.

The **DeltaWing Simulations ATR 72-600** for **X-Plane 12** models this ecosystem system by system: authentic PW127M start, shutdown, and Hotel Mode logic; working **ATPCS** (uptrim and autofeather); Blue and Green 3,000 PSI hydraulic networks with the DC Auxiliary Hydraulic Pump; ACW wild-frequency and static-inverter AC buses; pneumatic de-icing boots that run on real 60-second / 180-second cycles and visibly shed X-Plane 12 ice; full Thales five-LCD glass cockpit plus IESI and dual MCDUs; interactive **Electronic Checklists** and Flight Warning System (FWS); persistent aircraft state; an interactive **EFB tablet** with SimBrief, Navigraph Charts, and interlocked ground ops; a functional **Forward Attendant Panel (FAP)**; editable **yoke notes**; and a hardware **throttle quadrant overlay**.

This tutorial takes you from a completely **Cold & Dark** cockpit all the way through **Hotel Mode, engine start, taxi, takeoff, climb, cruise, icing management, descent, landing, and shutdown**. Every step tells you **what to do in the DeltaWing cockpit** and explains **how the real aircraft works** to justify the procedure.

---

## 0. Before You Fly: DeltaWing Orientation & Setup

### Units & Metric/Imperial Pitfall
> [!IMPORTANT]
> The ATR 72-600 cockpit flies in **Knots (`KIAS` / `KTAS`)**, **Feet**, and **Degrees Celsius (`°C`)**, while standard European ATR Weight & Balance, fuel gauges, and SimBrief profiles default to **Kilograms (`kg`)** (with optional pounds in airline/EFB settings). Always confirm that your **SimBrief OFP**, **DeltaWing EFB Weight & Balance page**, and **MCDU PERF/INIT pages** are using the exact same weight unit (`kg` is used as primary throughout this manual, with `lb` conversions in parentheses). Entering a `lb` zero-fuel weight into a `kg` MCDU will trigger gross overspeed/V-speed errors!

> [!TIP]
> **DeltaWing Simulations XP12 Setup & Hardware Notes:**
> - **Update First with SkunkCrafts:** DeltaWing pushes rapid hotfixes and refinements via the **SkunkCrafts Updater**. Always run SkunkCrafts before launching X-Plane 12 to ensure you are on the latest build.
> - **Throttle Quadrant Overlay:** Enable the built-in **Throttle Quadrant Overlay** in the EFB settings if you use physical throttle levers (Honeycomb Bravo, Thrustmaster TCA, Logitech, etc.). Because the ATR relies heavily on tactile gates (`REV` / `GI` / `FI` / `RAMP` / `NOTCH` / `MAX PWR`), the overlay shows your exact hardware position against each virtual detent without needing to look down during approach or takeoff.
> - **Persistent Aircraft State:** DeltaWing saves your exact switch positions, fuel, brake wear, and panel states between flights—even after an unexpected simulator crash. If you want a fresh Cold & Dark turnaround, select the Cold & Dark state on the EFB before starting Phase 1.
> - **Ground Ops Interlocks:** Refueling, cargo loading, catering, and passenger boarding on the EFB obey real **door and safety interlocks** (e.g., cargo door open for cargo, aft entry door & tail stand deployed for boarding, GPU/chocks cleared before pushback). Use either real-time turnaround, instant loading, or the EFB's one-button turnaround sequencer.
> - **Editable Yoke Notes:** Click the clipboard sheet on either yoke to type or sketch ATIS, squawk, initial altitude, and takeoff V-speeds—they stay right in front of you during hand-flying.
> - **Electronic Checklists:** DeltaWing implements the real ATR 72-600 EWD interactive normal, abnormal, and emergency checklists (operated via the pedestal/MFD checklist controls), so you can cross-check every phase directly inside the cockpit.

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nEFB, Tail Stand, Power"] --> B["2. Hotel Mode & Start\n#2 Prop Brake -> #2 -> #1"]
    B --> C["3. Release Brake & Taxi\nACW Live, Blue/Green 3000 PSI"]
    C --> D["4. Before Takeoff\nTO Config, ATPCS, Gust Lock OFF"]
    D --> E["5. Takeoff & Climb\nPL Notch, TO 90% TQ, 100% NP"]
    E --> F["6. Climb & Cruise\nCLB/CRZ 82% NP, Icing & APM"]
    F --> G["7. Descent & Approach\nVS/VNAV, Flaps 15/30, 100% NP"]
    G --> H["8. Landing & Rollout\nFI -> GI/REV, Beta Braking"]
    H --> I["9. Cool-Down & Shutdown\nHotel Mode or Full Secure"]
```

---

## Phase 1: Cold & Dark — Safety, Walkaround, Loading & Electrical Prep

Before energizing a single bus, an ATR crew verifies mechanical safety, aircraft balance, and ground service configuration.

### Step 1.1: EFB Setup, Tail Stand & Ground Operations
1. **Open the EFB Tablet:** Verify aircraft is in **Cold & Dark** (or inspect persistent state from your last flight).
2. **Import Flight Plan:** Pull your **SimBrief OFP** into the EFB (automatically syncing trip fuel, reserve fuel, payload, and route) and link **Navigraph Charts** if subscribed.
3. **Ground Equipment & Interlocks:**
   - Verify **Wheel Chocks** are **IN**.
   - Connect **External DC GPU** (or AC+DC GPU if available—note DC GPU powers DC buses and static inverters; AC GPU additionally powers ACW buses on the ramp).
   - Deploy the **Tail Stand ("Pogo Stick")** and open the **Aft Left Passenger Door** (integral airstair) and **Forward Left Cargo Door** via the EFB Ground Services page (or **FAP**).
   - Start **Refueling, Cargo, and Passenger Boarding** (confirm max taxi weight **≤ 23,170 kg / 51,081 lb**, MTOW **≤ 23,000 kg / 50,705 lb**, MZFW **≤ 21,000 kg / 46,296 lb**, max fuel **5,000 kg / 11,024 lb**, max wing imbalance **≤ 730 kg / 1,609 lb**).

> [!WARNING]
> **Why It Matters — Rear Boarding & Tail-Tipping CG Physics:**
> On a standard ATR 72-600, cargo loads through the **forward left door** (acting as a sound buffer between the noisy propeller plane and the passenger cabin), while passengers board through the **aft left airstair door**—keeping people safely clear of the engines during rapid Hotel Mode turnarounds. Because the main landing gear sits mid-fuselage right under the wing box, boarding passengers into the rear rows before the front fills (or disembarking front-to-back) shifts the center of gravity aft of the main gear fulcrum and can tip the entire airliner backward onto its tail! Never open the passenger door for boarding/deplaning without the **Tail Stand** installed—and never push back until the Tail Stand is removed and stowed.

### Step 1.2: Preliminary Mechanical Safety Scan
1. **Parking Brake:** **SET** (handle pulled/rotated to `PARK`). Verify Emergency/Parking Brake accumulator gauge reads **≥ 1,600 PSI** (if low, you will top it up with the DC `AUX HYD PUMP` once DC power is on).
2. **Landing Gear Lever:** **DOWN** (3 green triangles once powered).
3. **Gust Lock:** **ENGAGED** (lever pulled back/latched).
   - *Verify:* Power Levers cannot advance past the low ground-idle/taxi range while the Gust Lock is engaged.
4. **Power Levers (PL 1 & 2):** **GI (Ground Idle)**.
5. **Condition Levers (CL 1 & 2):** **FUEL SO** (full aft).
6. **Flap Lever:** Matches actual flap position (**0° / UP**).
7. **Wipers:** **OFF**.
8. **Engine Fire Handles:** **IN** and guarded.

### Step 1.3: Electrical Power-Up & Tests
1. **Battery Master Switch (`BAT`):** **ON** (verify Main & Emergency battery voltage **≥ 24V** on the EWD/ELEC synoptic page).
2. **External Power (`DC EXT PWR` / `AC EXT PWR`):** Confirm `AVAIL` illuminated green, then press **ON** (light extinguishes per ATR's **Dark Cockpit** philosophy—*"lights out = normal continuous operation"*).
3. **DC `AUX HYD PUMP` Check:** Momentarily press the **AUX HYD PUMP** pushbutton on the left side of the pedestal (runs for **30 seconds**). Confirm Blue hydraulic pressure spikes to **~3,000 PSI** and the **Brake Accumulator** tops up to **~3,000 PSI** (minimum **1,600 PSI**).
4. **Fire Detection Tests:** Press **ENG 1 & 2 FIRE TEST** and **SMOKE / AVIONICS TEST**—verify Master Warning, CRC (Continuous Repetitive Chime), red fire handles, and EWD alerts activate cleanly.
5. **Nav Lights:** **ON** (also illuminates the **Ice Evidence Probe** on the left windshield post at dusk/night).
6. **Cabin Lighting & Service Bus *(Cabin FAP or EFB)*:** Set boarding lights via the **Forward Attendant Panel (FAP)** as desired.

> [!NOTE]
> **Why It Matters — The ATR "Dark Cockpit" & Electrical Network:**
> ATR follows the European **Dark Cockpit** philosophy (shared with Airbus): during normal flight, every overhead pushbutton is **dark**; an amber or white light immediately draws your eye to an abnormal or off-normal selection. Electrically, the ATR runs **three distinct networks**:
> - **28V DC:** Supplied by two engine-driven **Starter-Generators** (driven by the HP spool `NH`, coming online at **61.5% NH**), two 24V batteries (Main + Emergency), DC GPU, or the backup **TRU**.
> - **115/200V ACW (Wild Frequency, 3-phase, 20 kVA each):** Supplied by two brushless generators mounted directly on the **Propeller Reduction Gearboxes**. Because there is no heavy Constant Speed Drive (CSD), ACW frequency varies directly with propeller RPM (**341–488 Hz** across **70–100% NP**). ACW powers heavy, frequency-tolerant loads: Blue/Green main hydraulic pumps, windshield/prop/horn anti-ice, and landing/taxi lights.
> - **115V & 26V Constant-Frequency AC (400 Hz, single-phase, 500 VA each):** Generated by two **Static Inverters** fed from DC Bus 1 and DC Bus 2—supplying clean 400 Hz avionics power even when the propellers are stopped!

### Step 1.4: FMS / MCDU Initialization & Performance
1. **MCDU Initialization:**
   - Open `INIT` / `DATA` → verify AIRAC cycle and GPS position.
   - Load route from SimBrief (or enter `FROM/TO`, flight number, cruise altitude—max **FL250**, typical **FL180–FL240**).
   - Program **SID**, enroute airways/waypoints, and expected **STAR / Approach**.
   - Enter **ZFW**, **Block Fuel**, and verify Gross Weight matches the EFB loadsheet.
2. **Takeoff Performance (`PERF` → `T.O.`):**
   - Set **Flaps 15°** (standard ATR 72-600 takeoff flap setting).
   - Confirm computed **$V_1$**, **$V_r$**, **$V_2$**, **White Bug** ($V_{mLB0}$ normal), and **Red Bug** ($V_{mLB0}$ icing). Typical mid-weight (~20,500 kg) values: $V_1$ ~**106–110 KIAS**, $V_r$ ~**109–113 KIAS**, $V_2$ ~**115–118 KIAS**, White Bug ~**126–132 KIAS**, Red Bug ~**142–148 KIAS**.
   - Confirm **V-speeds are sent to the PFD speed tape**.
3. **Jot Clearance on Yoke Notes:** Click the captain's yoke clipboard to record ATIS, QNH, initial cleared altitude, heading/SID, squawk, and $V_1 / V_r / V_2$.
4. **Glareshield / FGCP Setup:**
   - Set **QNH** on Left PFD, Right PFD, and **IESI**.
   - Set **Initial Cleared Altitude** on the Altitude Selector (e.g., `5000` ft) and verify `ALT SEL` armed.
   - Set **Runway Heading** on the Heading Bug.
   - Set **Course** if departing via VOR/LOC radial.
   - **Flight Directors (`FD`):** **ON**.
5. **Overhead Panel Preflight Flow:**
   - **Hydraulics:** `BLUE PUMP` & `GREEN PUMP` **ON** (amber `LO PR` illuminated until ACW comes online), `X FEED` **OFF** (closed).
   - **Fuel:** `FUEL PUMP 1` & `2` **ON** (confirm `RUN` green / pressure normal; electric pumps supply start pressure until the HMU-driven motive-flow **jet pumps** take over), `X FEED` **OFF**.
   - **Pressurization:** Mode **AUTO**, verify Landing Field Elevation (`LDG ELEV`) auto-synced from FMS (or set manually).
   - **Air Conditioning & Bleeds:** `PACK 1` & `2` **ON**, `BLEED 1` & `2` **ON**, `RECIRC FANS` **ON** (note: bleed valves automatically inhibit during engine start!).
   - **Ice Protection:** All Level 2/3 switches **OFF** for now; Level 1 (Probes/Windshields) goes ON after pushback/ACW live (or prior to taxi).
   - **`PWR MGT` Rotary Selector:** **TO**.
   - **`ATPCS` Pushbutton:** **ARMED** (dark / `ARM` on EWD when conditions met).
   - **`EEC 1` & `2` Pushbuttons:** **ON** (normal).
   - **Beacon Light:** **ON** once doors are closed and ready for Hotel Mode / engine start.

---

## Phase 2: Hotel Mode & Engine Start (PW127M Three-Shaft Mastery)

**Start Order: Engine #2 (Right) FIRST (optionally in Hotel Mode), then Engine #1 (Left) during/after pushback.**

> [!NOTE]
> **Why Start Engine #2 First — And What Exactly Is Hotel Mode?**
> 1. **Passenger & Ramp Safety:** The ATR's main passenger entry door and forward cargo door are both on the **left** side of the fuselage. Keeping Engine #1 shut down while Engine #2 runs keeps the boarding side quiet and propeller-free.
> 2. **Hotel Mode (The Zero-APU Trick):** Instead of hauling a heavy tail-cone APU, the ATR locks **Engine #2's propeller shaft** inside its Reduction Gearbox using a **Blue hydraulic Propeller Brake**. Because the PW127M is a **free-turbine** engine, the HP/LP gas generator spins freely at idle (~66–71% `NH`)—driving **DC Generator #2** (powering all DC buses and both 400 Hz static inverters) and feeding **bleed air to Pack 2** for cabin air conditioning—while the right propeller stays completely motionless (`0% NP`)!
> 3. **Crucial Hotel Mode Catch — NO ACW Power:** Because the two **ACW generators** are driven by the *Propeller Reduction Gearboxes* (downstream of the free turbine), a locked #2 propeller means **ACW GEN 2 is spinning at 0 RPM**. In Hotel Mode, you have DC power, constant-frequency AC avionics, and cabin air—but **no ACW Bus 1/2** (so main hydraulic pumps, windshield/prop heat, and landing lights stay offline until the prop brake is released!).

### Step 2.1: Engaging the Propeller Brake for Hotel Mode
*(Skip directly to Step 2.2 if starting Engine #2 unbraked on external GPU after pushback.)*

Before flipping the Propeller Brake switch, verify all **5 mandatory interlocks** for the green **`READY`** light:
1. Aircraft **on the ground** (gear struts compressed).
2. **Gust Lock:** **ENGAGED**.
3. **CL #2:** **FUEL SO** (or **FTR** if already running).
4. **Engine #2 Fire Handle:** **IN** (not pulled).
5. **Blue Hydraulic Pressure > 2,100 PSI:** Press the **DC `AUX HYD PUMP`** button to pressurize the Blue system to 3,000 PSI.
6. **Verify `READY` Light Green:** On the overhead Propeller Brake panel, confirm **`READY`** illuminates green.
7. **Propeller Brake Switch:** Lift the guard and select **ON**.
   - Watch the **amber `UNLK`** light illuminate momentarily while the brake clamps, then extinguish as the **blue `PROP BRK`** light illuminates steady (and `PROP BRK` shows on EWD).

### Step 2.2: Starting Engine #2 (Right Engine — Hotel Mode or Normal)
1. **Verify `FUEL PUMP 2` ON** and **PL #2 at `GI`**.
2. **Engine Start Rotary Selector:** Select **`START A`** (odd flight legs) or **`START B`** (even flight legs) — alternating exciters tests both ignition circuits!
3. **Press `START 2` Pushbutton:** Illuminates `ON`.
   - Watch **Engine #2 `NH`** rise on the EWD.
   - Confirm **Oil Pressure** begins rising positively.
4. **At `NH` ≥ 10% (typically 10–15% `NH`):** Move **CL #2** from **`FUEL SO`** up to **`FTR` (Feather)**.
   - Watch **Fuel Flow (`FF`)** appear (~100–130 kg/hr) and **ITT** light off cleanly within 10 seconds!
5. **Monitor the Start Envelope Closely:**
   - **ITT Limit:** Normal peak ~650–730°C. Max **800°C** unlimited; **800–840°C** max **20 seconds**; **840–950°C** max **5 seconds**. **If ITT approaches or exceeds 950°C (or hangs), IMMEDIATELY snap CL #2 to `FUEL SO` and select `OFF / START ABORT`!**
   - **Starter Cutout:** At **45% `NH`**, the starter disengages automatically (`START 2` light extinguishes).
   - **DC Generator Online:** At **61.5% `NH`**, **DC GEN 2** comes online automatically.
   - **Stabilized Idle:** `NH` stabilizes **≥ 66%** (typically 67–71%), Oil Pressure **≥ 40 PSID** (55–65 PSID above 75% NH), **Hotel Mode ITT ≤ 715°C** (if prop brake engaged, `NP` stays **0%**; if unbraked, `NP` stabilizes feathered around ~20–24%).
6. **Disconnect External GPU:** Once `DC GEN 2` is online and carrying the DC load cleanly, switch `EXT PWR` **OFF** and remove the GPU cart via the EFB.
7. **Complete Boarding & Close Doors:** Finish passenger/cargo loading on the EFB, verify all cabin/cargo doors **CLOSED & LOCKED** (check Doors synoptic page), and **REMOVE THE TAIL STAND & CHOCKS**.

> [!CAUTION]
> **Starter Duty Cycle & Aborted Start Rule:**
> The PW127M starter is limited to **3 starts** with a maximum combined starter running time of **1 minute 30 seconds (90 seconds)**, followed by a mandatory **4-minute cooling period**. If you must abort a hot or hung start, return CL to `FUEL SO`, rotate the Start Selector to `OFF / START ABORT`, wait 30 seconds for fuel to drain, then dry-motor (`CRANK`) for 15–30 seconds below 30% `NH` to clear residual fuel before attempting a restart.

### Step 2.3: Releasing the Propeller Brake (Exiting Hotel Mode)
Once cleared for pushback/start and the right prop area is visually clear:
1. Confirm **Gust Lock ENGAGED** and **CL #2 in `FTR`**.
2. Press **DC `AUX HYD PUMP`** for Blue hydraulic pressure > 2,100 PSI → confirm green **`READY`** light illuminates.
3. **Propeller Brake Switch:** Select **OFF** (close guard).
   - Watch **Engine #2 `NP`** smoothly spin up out of zero as the feathered blades begin turning!
4. **Move CL #2** from **`FTR`** forward to **`AUTO`**.
   - **Engine #2 `NP`** accelerates to ~70–82% (ground idle governing).
   - **ACW GEN 2** immediately comes online! Both **ACW Bus 1 & 2** energize via the automatic Bus Tie Contactor (`BTC`), bringing the **Blue and Green 3,000 PSI hydraulic pumps** to life!
   - Confirm **Blue & Green HYD pressures** read **3,000 PSI** and all amber `LO PR` lights extinguish.

### Step 2.4: Starting Engine #1 (Left Engine)
*(Often performed during pushback or right after pushback tug disconnects—clear left prop!)*
1. Confirm **PL #1 at `GI`** and **CL #1 at `FUEL SO`**.
2. Confirm **`FUEL PUMP 1` ON** and Start Selector at **`START A`** or **`START B`**.
3. Press **`START 1` Pushbutton** (cross-start uses main battery aided by DC GEN 2 from 10% to 45% `NH`).
4. At **`NH` ≥ 10%:** Move **CL #1** to **`FTR`**.
5. Monitor light-off (ITT < 840°C / 20s, < 950°C / 5s), starter cutout at **45% `NH`**, `DC GEN 1` online at **61.5% `NH`**, and stabilized idle (`NH` ≥ 66%, Oil Press ≥ 40 PSID).
6. **Engine Start Rotary Selector:** Return to **`OFF / START ABORT`** (neutral off).
7. **Move CL #1** from **`FTR`** to **`AUTO`**.
   - Confirm **ACW GEN 1** comes online, `BTC` opens cleanly (left and right ACW networks now independent), and both propellers synchronize quietly.

---

## Phase 3: After Start, Systems Prep & Taxi

### Step 3.1: After-Start Flow
1. **Level 1 Ice Protection:** Switch **Probes Heating** (`CAPT`, `F/O`, `STBY` Pitot/Static/TAT/AOA) **ON** and **Windshield Heating (`L` & `R`)** **ON**.
   - *Rule:* Level 1 is **always ON** after pushback/engine start on every ATR flight, summer or winter!
2. **Ground Icing Check:** If **SAT ≤ +5°C** AND visible moisture/wet ramp exists, additionally turn ON **Level 2 Anti-Icing** (**Prop Anti-Ice**, **Engine Air Intake Boots**, **Horns**) and select **`CONT RELIGHT`** ignition.
3. **Flaps:** Set **Flaps 15°** (standard takeoff setting). Verify green `15` on EWD/indicator and symmetrical deployment.
4. **Rudder TLU Check:** Verify Rudder Travel Limitation Unit is in **`AUTO`** and indicates **`LO SPEED`** (full rudder authority below 185 KIAS).
5. **Trims:** Set Pitch Trim inside the **GREEN takeoff band** per EFB/MCDU CG calculation; verify Roll Trim and Yaw Trim at **0 (neutral)**.
6. **Hydraulic & Electrical Scan *(MFD)*:** Verify Blue & Green HYD **3,000 PSI**, DC Bus 1 & 2 **28V**, ACW Bus 1 & 2 **online (115V)**, and zero unexpected amber cautions on the EWD.
7. **Exterior Lights:** **Taxi & Takeoff Lights** **ON** (as cleared to taxi).
8. **Nosewheel Steering (`NWS`) Switch *(Left Sidewall)*:** Verify **ON** (guarded normal).

### Step 3.2: Taxiing the ATR 72-600
1. **Release Parking Brake** (verify green `BRK` / `PARK BRK` clears).
2. **Modulate Taxi Speed in Beta / Ground Idle:**
   - Advance **PL 1 & 2** just slightly forward of `GI` to break away, then pull right back into **`GI` / low beta**.
   - Because two PW127Ms produce generous residual thrust even near `GI`, you rarely need sustained forward throttle during taxi; gently dipping toward `GI` flattens blade pitch to control speed smoothly without riding the wheel brakes.
   - **Never exceed 58% TQ** during static ground prop operation, and avoid lingering in the **41.6–62.5% NP** resonance band.
3. **Steer with the Nosewheel Tiller:** The ATR's **Blue hydraulic** nosewheel steering tiller gives tight ramp turns (up to ~60° each way), while rudder pedals provide limited steering (~4–6°) for runway centerline tracking.
4. **Brake Check:** Test **Normal Brakes** (Green hydraulic system with Anti-Skid) early during taxi—avoid dragging brakes continuously, as DeltaWing models brake heating and **tire bursts** from brake misuse!
5. **Single-Engine Taxi (Optional Airline SOP):** Many ATR operators taxi out on **Engine #2 only** (saving fuel) and start Engine #1 3–4 minutes before the runway—ensure Engine #1's **Oil Temperature reaches ≥ +45°C** before takeoff!

---

## Phase 4: Before Takeoff & Line-Up Checks

Turboprops do not perform piston magneto run-ups, so the ATR's Before Takeoff phase focuses on **configuration protection, Gust Lock release, ATPCS, and Oil Temperature**.

### Step 4.1: Holding Short Checks
1. **Engine Oil Temperature:** Verify **BOTH engines ≥ +45°C**!
   - *Why +45°C?* Hot engine oil circulates through the engine air-intake **splitter lip** for anti-icing. Taking off below 45°C oil temp leaves the intake splitter vulnerable to ice choking and deprives bearings of optimal viscosity.
2. **Gust Lock:** **DISENGAGE / RELEASE** (push forward and confirm fully stowed!).
3. **Flight Controls Check:** Move the yoke **Full Left, Full Right, Full Back, Full Forward** and rudder **Full Left, Full Right**—verify smooth, free movement on the Flight Controls synoptic page (and confirm roll spoilers rise symmetrically on the down-going wing side at larger wheel deflections).
4. **Press `T.O. CONFIG TEST` Pushbutton:**
   - **Must hear NO warning / see `T.O. CONFIG OK`!** This single button verifies all 6 mandatory takeoff conditions:
     1. `PWR MGT` set to **`TO`**
     2. **Flaps at `15°`**
     3. **Pitch Trim** in the **GREEN band**
     4. **Rudder TLU** in **`LO SPEED`**
     5. **No Aileron/Gust Lock** engaged
     6. **Parking Brake RELEASED**
5. **Cabin Crew Advised:** Press `CABIN CALL` / toggle **Seat Belt Signs ON** (FAP/Overhead).
6. **Transponder / TCAS:** **`TA/RA`** (mode ALT/Active).
7. **Weather Radar:** **`ON` / `WX`** (as required).
8. **Exterior Lights:** **Strobes ON**, **Landing Lights ON**, **Wing Inspection Lights** as needed.
9. **Condition Levers:** Confirm both **CL 1 & 2 in `AUTO`**.
10. **`ATPCS`:** Confirm **`ARM`** green on EWD.

---

## Phase 5: Takeoff & Initial Climb

### Step 5.1: Takeoff Roll & Power Setting
1. **Line Up:** Align smoothly on the runway centerline; confirm heading matches runway on PFD.
2. **Stabilize Power:** Hold brakes (or rolling takeoff), smoothly advance **PL 1 & 2** to ~**45–50% TQ** to verify symmetrical spool-up and engine stability.
3. **Set Takeoff Power — Move PL 1 & 2 into the `NOTCH`:**
   - Advance both Power Levers firmly over the **Ramp** and lock them right into the **`NOTCH`** detent (watch the **DeltaWing Throttle Quadrant Overlay** to confirm exact `NOTCH` seating!).
   - With `PWR MGT` in `TO` and `EEC` ON, the electronics automatically regulate **Normal Takeoff Torque (~90% TQ / 2,475 SHP)** at **100% NP (1,200 RPM)** (or +5% **BOOST** if selected for hot-and-high departures).
   - **Verify EWD:** `TO` rating annunciated, **`ATPCS ARM`** active, **TQ ~90%**, **NP 100%**, **ITT ≤ 765°C** (at OAT ≥ 15°C; max 800°C), Oil Press **55–65 PSID**.
   - **Time Limit:** Normal Takeoff power is limited to **5 minutes** (Reserve Takeoff / single-engine **10 minutes**).
4. **Directional Control:** Track centerline with rudder pedals (keep hands off the tiller above ~30–40 kt!). Max demonstrated dry crosswind is **35 kt**; max tire speed **165 kt GS**.

> [!NOTE]
> **Why It Matters — ATPCS (Uptrim & Autofeather) During Takeoff:**
> If an engine fails past $V_1$ (torque dropping below ~18% while the other engine is > ~46% in the `NOTCH`), **ATPCS** acts in milliseconds—far faster than human reflexes:
> 1. **Uptrim:** Instantly commands the surviving engine's EEC from Normal Takeoff (**90% TQ / 2,475 SHP**) to Reserve Takeoff (**100% TQ / 2,750 SHP**).
> 2. **Autofeather:** After a 2.15-second confirmation delay, automatically feathers the failed engine's six-blade propeller to `+78.5°` (preventing massive windmilling drag) while locking out autofeather on the good engine.
> *Caution:* Never pull the wrong lever in an engine failure—confirm dead engine on the EWD (`TQ` / `NP` / `NH` / `ITT`) before touching any Condition Lever!

### Step 5.2: Rotation, Gear Up & Cleanup
1. **At `70 KIAS`:** Crosscheck airspeed alive and matching on both PFDs (*"70 knots, crosscheck"*).
2. **At $V_1$:** Hand off the Power Levers onto the yoke—committed to fly!
3. **At $V_r$ (typically ~109–113 KIAS):** Smoothly rotate nose up at ~2.5–3°/sec to **~8–10° pitch attitude** to fly **$V_2$** (typically ~115–118 KIAS) by 35 ft AGL.
4. **Positive Rate of Climb:**
   - Verify VSI positive and altimeter climbing → **Landing Gear Lever UP** (must retract below **$V_{lo}$ = 160 KIAS**).
   - Engage **Yaw Damper (`YD`)** and **Autopilot (`AP`)** above minimum engagement height (typically ≥ 400–500 ft AGL) if desired, confirming lateral mode (`HDG` or `NAV`) and vertical mode **`IAS`** (initially flying $V_2$ to $V_2 + 5$ kt).
5. **At Acceleration Altitude (typically 1,000–1,500 ft AGL):**
   - Select **`IAS` target** to **170 KIAS** (Normal Climb) or accelerate past the **White Bug** ($V_{mLB0}$ normal, ~126–132 KIAS; or **Red Bug** ~142–148 KIAS if in icing!).
   - **Passing White Bug (or Red Bug in icing):** Retract **Flaps 15° → 0°** (must be below $V_{fe15}$ = 185 KIAS).
   - **Set Climb Power:** Leave Power Levers sitting right in the **`NOTCH`**, and rotate **`PWR MGT`** from **`TO`** to **`CLB`**!
     - *Watch the magic:* The PEC automatically dials both propellers smoothly down from **100% NP (1,200 RPM)** to **82% NP (984 RPM)**—the cockpit instantly hushes—while EEC regulates **Climb Torque** (up to **97% TQ** as altitude permits, ITT ≤ 800°C).
   - **After-Takeoff Check:** Verify Gear UP & locked (no lights), Flaps `0°`, `PWR MGT` `CLB`, **Landing/Taxi Lights OFF** passing 10,000 ft, **Standard Baro (`STD` / 1013 hPa / 29.92 inHg)** passing Transition Altitude.

---

## Phase 6: Climb, Cruise, Icing/APM Management & AFCS

### Step 6.1: Climb & Cruise Profile
1. **Climb Speed Schedule (`IAS` Mode on FGCP):**
   - **Normal Climb:** **170 KIAS** (best balance of climb rate and cooling).
   - **Cruise Climb:** **190 KIAS** (flatter climb for faster block times on short sectors).
   - **Best Gradient / Obstacle / Icing Climb:** **White Bug** (normal) or **Red Bug** (icing); Best Rate = **White Bug + 10** (normal) or **Red Bug + 10** (icing).
   - *Rudder TLU Note:* Passing **185 KIAS**, the Rudder TLU automatically transitions from `LO SPEED` to `HI SPEED` to protect the vertical fin from excessive aerodynamic rudder loads.
2. **Leveling at Cruise Altitude (Max FL250; typical FL180–FL240):**
   - Watch `ALT SEL` capture and transition to green **`ALT`** on the FMA.
   - Let airspeed accelerate to cruise speed (**~190–210 KIAS**, equating to **270–280 KTAS** at FL200–FL240; never exceed **$V_{mo}$ = 250 KIAS** or **$M_{mo}$ = 0.55**).
   - **Set Cruise Power:** Keep Power Levers in the **`NOTCH`** and rotate **`PWR MGT`** from **`CLB`** to **`CRZ`** (**82% NP / 984 RPM**, up to **94.5% TQ**; typical cruise at FL220 is ~72–82% TQ, total fuel burn ~**650–750 kg/hr**).
   - *Manual Speed Control:* Because the ATR has **no autothrottle**, if cruising at lower altitudes (e.g., FL120–FL160) where `CRZ` Notch torque pushes airspeed close to $V_{mo}$ (250 KIAS), simply retard PL 1 & 2 slightly aft of the Notch to hold 220–240 KIAS smoothly.
3. **Cruise Systems Monitoring:**
   - **Pressurization *(Overhead / MFD)*:** Verify Cabin Altitude ~6,000–8,000 ft, Differential Pressure **≤ 6.35 PSI** (normal ~5.8–6.0 PSI).
   - **Fuel Balance:** Monitor Left and Right wing tank quantities. Keep imbalance well below **730 kg (1,609 lb)**; if imbalance grows, open **`FUEL X FEED`** and switch OFF the electric pump on the lighter side (or follow QRH crossfeed procedure).
   - **Oil & ITT:** Oil Temp **45–115°C** (max 20 min between 115–125°C), Oil Press **55–65 PSID**, ITT **≤ 800°C**.

### Step 6.2: Using the Thales AFCS / Autopilot
The ATR 72-600 Flight Guidance Control Panel (FGCP) is clean, tactile, and mode-driven:
- **Lateral Modes:**
  - **`HDG`:** Tracks selected Heading Bug.
  - **`NAV`:** Tracks FMS LNAV route (magenta) or active VOR/LOC (green) selected on the EFIS nav source.
  - **`LO BANK`:** Limits autopilot bank angle to **15°** (otherwise the AFCS automatically schedules **27°** above $V_{mHB}$ and **15°** below $V_{mHB}$).
  - **`CPL`:** Switches active Flight Director coupling between Left (Captain) and Right (F/O) sides. *(Note: switching `CPL` while on VOR/LOC/LNAV reverts to basic roll mode—re-arm lateral mode!)*
- **Vertical Modes:**
  - **`IAS`:** Primary climb mode—pitches nose to hold the cyan/magenta target airspeed while PLs sit in the Notch.
  - **`VS`:** Holds selected vertical speed via the **Pitch Wheel** (great for smooth descents and ATC step-climbs).
  - **`VNAV` / `V-FP`:** Tracks computed FMS vertical descent path (with altitude constraints) down to the selected altitude on the FGCP.
  - **`ALT SEL` / `ALT`:** Always dial your new cleared altitude *before* pressing `IAS`, `VS`, or `VNAV`, and verify white **`ALT SEL`** is armed on the FMA!

### Step 6.3: Mastering ATR Ice Protection & APM
DeltaWing models X-Plane 12's visible structural ice accretion and real boot cycles—treat winter clouds with real ATR discipline:

| Protection Level | When to Activate | Switches ON | Operational Effect & Notes |
|:--- |:--- |:--- |:--- |
| **Level 1 (Basic)** | **Always ON** after pushback / before taxi | **Probes Heating** (Capt/FO/Stby) + **Windshield Heating** (L & R) | Keeps Pitot/Static/AOA/TAT sensors and windshields clear (ACW powered) |
| **Level 2 (Anti-Icing)** | Entering **Icing Conditions**: **TAT ≤ +7°C** + visible moisture in flight (or **SAT ≤ +5°C** wet on ground) | **Prop Anti-Ice** + **Engine Air Intake Boots** + **Flight Control Horns** | Electric prop heaters activate above **63% NP** (60s normal / 90s cold `SAT < -10°C`); heats aileron/elevator/rudder balance horns; keeps engine inlets clear |
| **Level 3 (De-Icing)** | First sign of **Ice Accretion** (amber `ICING` alert at **0.5 mm** on vibrating detector, or visual ice on **IEP** / wipers) | **Airframe De-Icing Boots** (Inner/Outer Wings & Horizontal Stabilizer) | Pneumatic boots inflate on **60s FAST** cycle (`SAT ≥ -20°C`) or **180s SLOW** cycle (`SAT < -20°C`); visibly sheds X-Plane 12 wing ice! |

> [!WARNING]
> **The Roselawn Rules & APM Escalation (`CRUISE SPEED LOW` → `DEGRADED PERF` → `INCREASE SPEED`):**
> 1. **Never Hold with Flaps Extended in Icing:** Holding with **any flap setting > 0°** in icing conditions is **prohibited** (except single-engine ops). Extending flaps lowers nose-up pitch, exposing the unprotected upper wing aft of the boots to **Supercooled Large Droplets (SLD)**—the exact mechanism behind the 1994 Roselawn accident.
> 2. **Respect the Red Bug:** The moment ice is detected (or Level 3 is ON), minimum clean operating speed jumps from the **White Bug** up to the **Red Bug** (~+15–20 kt higher). Keep airspeed **≥ Red Bug + 10 kt**!
> 3. **Heed APM Warnings Immediately:** The **Aircraft Performance Monitoring (APM)** system compares actual drag against the clean aircraft model:
>    - **`CRUISE SPEED LOW`:** Drag is rising—verify Level 2 & 3 boots ON and watch airspeed trend.
>    - **`DEGRADED PERF`:** Significant unbooted ice drag—increase power (select `MCT` if needed), disconnect AP if pitch/roll trim feels abnormal, and request altitude/routing change out of icing.
>    - **`INCREASE SPEED`:** Speed decaying toward Red Bug—immediately pitch down, advance power to **MCT (100% NP / 90.9% TQ)**, and **exit severe icing (SLD)** at once!
> 4. **Exiting Icing:** Keep Level 3 boots ON until the **Ice Evidence Probe (IEP)** and wings are visually completely free of ice, then switch Level 3 OFF, wait for verification, and finally deselect `ICING AOA` / Red Bug only when completely ice-free.

---

## Phase 7: Descent & Approach Planning

### Step 7.1: Top of Descent (TOD) & Energy Management
1. **TOD Planning:** Plan a standard **3° descent path** (~**3 nm per 1,000 ft** to lose, plus ~10–15 nm deceleration buffer). At **220–240 KIAS** (~250–270 KTAS), a 3° path requires **~1,200–1,500 fpm** descent rate.
2. **Arrival Setup:**
   - Check destination METAR/ATIS on EFB/Navigraph.
   - Enter destination QNH, wind, and landing weight in MCDU `PERF APPR` to compute **$V_{ref}$** (typically **105–115 KIAS**) and **$V_{app}$** ($V_{mHB30} + 5$ kt + wind factor: 1/3 headwind or full gust, max +15 kt; typically **110–120 KIAS**).
   - Verify **Landing Elevation** on the Pressurization panel (normal cabin descent rate **-400 fpm**, or **-500 fpm** if `FAST` selected).
3. **Initiating Descent:**
   - Dial lower cleared altitude on FGCP.
   - Engage **`VS`** (typically `-1,200` to `-1,500 fpm`) or **`VNAV`** (`V-FP`).
   - **Modulate Power Levers Manually:** Pull **PL 1 & 2** smoothly back from the Notch to hold **220–240 KIAS** (keeping a comfortable buffer below $V_{mo}$ = 250 KIAS; do **not** slam PLs abruptly to `FI` unless descending steeply, and keep **`PWR MGT` in `CRZ`** at **82% NP** during high-speed descent).
   - *Why the ATR descends easily:* Unlike slippery jets, pulling PW127M Power Levers toward **`FI`** flattens propeller blade pitch into fine aerodynamic braking—you can slow down *and* go down simultaneously without needing speedbrakes!
4. **Passing 10,000 ft:**
   - Set **Landing / Taxi Lights ON**, **Seat Belt Signs ON**, check **Local QNH** passing Transition Level, and confirm airspeed **≤ 250 KIAS** (typically slowing to **180–200 KIAS** entering the terminal area).
   - Confirm **Rudder TLU** returns to **`LO SPEED`** below **185 KIAS**.

### Step 7.2: Approach & Pattern Configuration Schedule

| Approach Phase | Target Airspeed (`KIAS`) | Flaps | Landing Gear | `PWR MGT` / `NP` | Typical Torque (`TQ`) | Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Initial Arrival / Downwind** | **180–190** | `0°` (UP) | UP | `CRZ` (**82% NP**) | ~20–35% | Below 185 kt → Rudder TLU shifts to `LO SPEED` |
| **Base / Prior to LOC Intercept** | **160–170** | **`15°`** (below $V_{fe15}$ = 185) | UP | `CRZ` or `TO` | ~25–35% | Select Flaps 15° once < 185 KIAS; arm `APP` (`LOC`/`GS`) |
| **Glideslope Alive (1 Dot High)** | **145–155** | `15°` | **DOWN** (below $V_{lo}$ = 170) | **`TO` (100% NP)** | ~20–30% | **Advance `CL 1 & 2` verify `AUTO`, set `PWR MGT` → `TO` (or `CL` → `100% OVRD` per SOP)** for 100% NP go-around readiness! |
| **Final Approach Fix (GS Capture)** | **125–135** | **`30°`** (below $V_{fe30}$ = 150) | DOWN (3 Green) | `TO` (**100% NP**) | ~25–35% | Never select Flaps 30° above 150 KIAS; stabilize pitch & power |
| **Stabilized Final (500–1,000 ft AGL)** | **$V_{app}$ (110–120)** | **`30°`** | DOWN (3 Green) | `TO` (**100% NP**) | ~22–32% | Fully stabilized by 1,000 ft IMC / 500 ft VMC; **AP OFF** before minima |
| **Over Threshold (50 ft AGL)** | **$V_{ref}$ (105–115)** | **`30°`** | DOWN | `TO` (**100% NP**) | ~15–20% → **`FI`** | Smooth small flare; never chop power early at 100 ft! |

### Step 7.3: Before Landing Checklist
1. **Landing Gear:** **DOWN — 3 Green Triangles** (confirm Green HYD 3,000 PSI).
2. **Flaps:** **30°** (confirm green `30` on indicator).
3. **Condition Levers:** **`AUTO`** (or **`100% OVRD`** if airline SOP—confirm **100% NP / 1,200 RPM** on EWD!).
   - *Why 100% NP on final?* If you execute a Go-Around, both propellers are already spinning at max takeoff RPM (`1,200 RPM`)—pushing PLs to the Notch delivers instant, lag-free thrust!
4. **`PWR MGT` Selector:** **`TO`** (ready for Go-Around).
5. **Cabin Pressurization:** Confirm Differential Pressure **≤ +0.35 PSI** (cabin depressurized to field elevation).
6. **Airframe De-Icing Boots:** If landing in icing, keep Level 2/3 active and fly **Icing $V_{app}$** (typically +5–10 kt per FCOM/MCDU).
7. **Go-Around Altitude:** Set missed-approach altitude on the FGCP Altitude Selector once glideslope is captured!
8. **Exterior Lights:** All Landing, Taxi, and Strobe lights **ON**.

---

## Phase 8: Landing Technique & Rollout

### Why the ATR 72-600 Lands Differently Than a Jet
1. **Huge Flaps + High Wing + Zero-Delay Prop Drag:** At Flaps 30° and 100% NP, the ATR flies a slightly **nose-down pitch attitude (~0° to -2°)** on a 3° glideslope. If you pull the Power Levers to `FI` too high (say, 50–80 ft AGL), those two 13-foot six-blade discs flatten out and act like giant barn doors—the sink rate spikes immediately and you will plant the main gear hard!
2. **Fly It All the Way to the Flare:** Carry ~15–25% TQ down through 50 ft AGL, initiate a modest, controlled flare at **~20–30 ft AGL** (raising the nose gently only **~3–5°**—never over-flare or you risk a tail strike!), and smoothly close **PL 1 & 2 to `FI` (Flight Idle)** right as the main wheels kiss the tarmac.

### Step 8.1: Touchdown, Idle Gate & Beta/Reverse Rollout
1. **Disconnect Autopilot & Yaw Damper** (pressing the yoke AP disconnect button cleanly disengages both; fly manually through the flare).
2. **Touchdown:** Main wheels touch smoothly on centerline; **DO NOT hold the nose high for aerodynamic braking**—gently lower the nosewheel onto the runway for positive directional tracking.
3. **Idle Gate Retraction & `GI` Selection:**
   - The instant both main landing gear shock struts compress, the mechanical **Idle Gate** retracts rearward, allowing you to pull **PL 1 & 2** aft of `FI` into **`GI` (Ground Idle)**!
   - Just moving from `FI` to `GI` produces crisp, smooth aerodynamic propeller braking—on dry runways longer than ~1,400 m, `GI` plus light wheel braking is often all you need!
4. **Reverse Thrust (`REV`) — When Needed (Short/Wet Runways):**
   - Lift the reverse latches and pull **PL 1 & 2** smoothly aft of `GI` into **`REV`** (`-14°` blade pitch; max reverse torque ~60–75%).
   - **At 70 KIAS:** Smoothly return PL 1 & 2 back to **`GI`** (prevents ingesting runway FOD and exhaust re-ingestion at slow speeds).
5. **Wheel Braking:** Apply smooth, progressive **Normal Brakes** (Green system with Anti-Skid). Avoid slamming brakes at high speed—remember DeltaWing models brake overheat and **tire bursts**!
6. **Vacate Runway:** Slow below 15–20 kt before turning off onto a high-speed/standard taxiway.

---

## Phase 9: After Landing, Single-Engine Taxi, Hotel Mode & Shutdown

### Step 9.1: After Landing Flow (Clear of Runway)
1. **Flaps:** **UP (`0°`)** (keeps flaps safe from ramp debris/vehicles).
2. **Ice Protection:** Level 2 & 3 Anti-/De-Icing **OFF** (keep Level 1 Probes/Windshields OFF once clear of runway or at gate per SOP; never leave pitot heat baking motionless on a hot ramp!).
3. **Weather Radar:** **OFF / STBY** (protects ramp workers from microwave radiation).
4. **Transponder:** **`STBY`** (or `GND` per airport SOP).
5. **Exterior Lights:** **Strobes OFF**, **Landing Lights OFF**, **Taxi Light ON**.
6. **Thermal Cool-Down Timer (2 Minutes):**
   - Run both PW127M engines at **Ground Idle (`GI`)** for at least **2 minutes** of low-power operation before feathering/shutting down (allows turbine disks and bearings to stabilize thermally and prevents coking oil in the hot section).
7. **Optional Single-Engine Taxi-In (Real-World Airline SOP):**
   - After 2 minutes at low thrust (if the taxi route doesn't require tight right turns), move **CL #1** to **`FTR`**, wait ~15 seconds for `NP` to wind down, then move **CL #1** to **`FUEL SO`**—taxiing cleanly to the stand on Engine #2!

### Step 9.2: Parking, Hotel Mode Turnaround or Full Shutdown
1. **Stop on Stand:** Follow marshaller, stop smoothly, and **SET PARKING BRAKE**.
2. **Taxi Lights:** **OFF**.
3. **Gust Lock:** **ENGAGE** (mandatory before engaging Prop Brake or securing!).
4. **Chocks & Tail Stand *(EFB)*:** Place **Wheel Chocks IN** and install the **Tail Stand** before opening the aft passenger door!
5. **Choose Your Turnaround Path:**
   - **Option A — Quick Turnaround in Hotel Mode (No GPU):**
     1. Confirm **Engine #1 shut down** (`CL #1` → `FTR` → `FUEL SO`).
     2. Move **CL #2** to **`FTR`** (propeller feathers and slows).
     3. Verify **Gust Lock ENGAGED**, Blue HYD > 2,100 PSI (pulse `AUX HYD PUMP` if needed), and green **`READY`** light ON.
     4. Flip **Propeller Brake Switch ON** → wait for blue **`PROP BRK`** steady and `NP 2` = **0%**.
     5. Switch **Beacon Light OFF** (both props stopped!), open aft passenger door & cargo door via EFB/FAP, and enjoy air-conditioned, DC-powered turnaround!
   - **Option B — Full Cold & Dark Shutdown:**
     1. Connect **External GPU** via EFB and press `EXT PWR` **ON** (or prepare to shut down directly to batteries).
     2. Ensure **2-minute cool-down** elapsed, move **CL #1 & CL #2** to **`FTR`**, wait ~15 seconds for `NP` to drop, then move **CL #1 & CL #2** to **`FUEL SO`**.
     3. Wait for `NP` = **0%** on both propellers, then switch **Beacon Light OFF** and **Level 1 Probes/Windshields OFF**.
     4. **Fuel Pumps 1 & 2:** **OFF**.
     5. **Packs & Bleeds:** **OFF**; **Hydraulic Pumps (Blue/Green):** **OFF**.
     6. **Open Doors & Deplane** (with Tail Stand installed!) via EFB / FAP.
     7. Once deplaning and servicing finish: close doors, disconnect **External GPU**, switch **Nav Lights OFF**, and switch **Battery Master (`BAT`) OFF**.
     8. *DeltaWing Persistence:* Your aircraft state is automatically saved right where you left it for your next flight!

---

## Quick-Reference Sheet (ATR 72-600 — PW127M / HS 568F)

### 1. Power & Configuration Schedule

| Flight Phase | `PWR MGT` | Power Levers (PL) | Condition Levers (CL) | Target `NP` (RPM) | Target Torque (`TQ`) | Flaps / Gear | Target Airspeed (`KIAS`) |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Hotel Mode (Ground)** | `TO` | `GI` | #2 `FTR` (#1 `FUEL SO`) | **0%** (Braked) | 0% (NH ≥ 66%) | `0°` / Down | 0 kt (Gust Lock ON) |
| **Taxi (Both Engines)** | `TO` | `GI` / Low Beta | `AUTO` | ~70–82% | ≤ 58% (ground max) | `15°` / Down | 10–20 kt GS |
| **Normal Takeoff (5 min)** | **`TO`** | **`NOTCH`** | `AUTO` | **100%** (1,200 RPM) | **90%** (2,475 SHP) | `15°` / Down→Up | $V_r$ ~109–113 / $V_2$ ~115–118 |
| **Reserve TO / Uptrim (OEI)** | **`TO`** | **`NOTCH`** | `AUTO` | **100%** (1,200 RPM) | **100%** (2,750 SHP) | `15°`→`0°` / Up | $V_2$ → White/Red Bug |
| **Max Continuous (MCT)** | **`MCT`** | **`NOTCH`** | `AUTO` | **100%** (1,200 RPM) | **90.9%** (2,500 SHP) | `0°` / Up | White/Red Bug + 10 |
| **Normal Climb** | **`CLB`** | **`NOTCH`** | `AUTO` | **82%** (984 RPM) | Up to **97%** | `0°` / Up | **170 KIAS** (190 cruise climb) |
| **Normal Cruise (FL200–240)** | **`CRZ`** | **`NOTCH`** (or mod.) | `AUTO` | **82%** (984 RPM) | ~72–82% (max 94.5%) | `0°` / Up | **190–210 KIAS** (~275 KTAS) |
| **Descent** | `CRZ` | Modulate (`FI`–50%) | `AUTO` | **82%** (984 RPM) | 15–45% | `0°` / Up | **220–240 KIAS** (< 250) |
| **Initial Approach** | `CRZ`→`TO` | Modulate | `AUTO` | 82% → **100%** | 20–35% | `15°` / Down | **150–170 KIAS** |
| **Final Approach** | **`TO`** | Modulate | `AUTO` (`100% OVRD`) | **100%** (1,200 RPM) | 22–35% | **`30°`** / Down | **$V_{app}$ 110–120 KIAS** |
| **Flare / Touchdown** | `TO` | Smooth to **`FI`** | `AUTO` | **100%** (1,200 RPM) | Idle at touchdown | `30°` / Down | **$V_{ref}$ 105–115 KIAS** |
| **Rollout / Reverse** | `TO` | **`GI`** / **`REV`** | `AUTO` | 82–100% | Up to ~70% REV | `30°`→`0°` / Down | Out of `REV` by **70 KIAS** |

### 2. Airspeed, Weight & Structural Limitations

| Limitation | Value | Operational Notes |
|:--- |:--- |:--- |
| **$V_{mo}$ / $M_{mo}$** | **250 KIAS** / **M 0.55** | Maximum operating speed / Mach |
| **$V_a$** (Design Maneuvering) | **175 KIAS** | Max speed for full roll/yaw deflection |
| **$V_{ra}$** (Rough Air / Turbulence) | **180 KIAS** | Recommended turbulence penetration speed |
| **$V_{fe}$ Flaps 15°** | **185 KIAS** | Maximum speed with Flaps 15° extended |
| **$V_{fe}$ Flaps 30°** | **150 KIAS** | Maximum speed with Flaps 30° extended |
| **$V_{le}$** (Gear Extended) | **185 KIAS** | Maximum speed flying with landing gear down |
| **$V_{lo}$ Extension / Retraction** | **170 KIAS** / **160 KIAS** | Maximum speed while operating gear doors/actuators |
| **$V_{wo}$** (Windshield Wipers) | **160 KIAS** | Maximum wiper operating speed |
| **Max Tire Ground Speed** | **165 kt GS** | Exceeding requires tire replacement (DeltaWing models bursts!) |
| **Rudder TLU Transition** | **185 KIAS** | `LO SPEED` (full travel) below 185 kt; `HI SPEED` above 185 kt |
| **$V_{mcl}$** (Min Control Landing) | **98 KIAS** | Minimum single-engine control speed (Flaps 15°/30°) |
| **Max Demonstrated Crosswind** | **35 kt** (dry) | **20 kt** degraded stopping / RVR ≤ 400 m; **45 kt** cargo door |
| **Max Tailwind (TO / LDG)** | **15 kt** (AFM) | Many airline SOPs restrict to **10 kt** |
| **Load Factor Limits** | **+2.5g / -1.0g** (clean) | **+2.0g / 0.0g** with Flaps or Gear extended |
| **Design Weights (`kg` / `lb`)** | Taxi **23,170 / 51,081** · MTOW **23,000 / 50,705** | MLW **22,350 / 49,272** · MZFW **21,000 / 46,296** · Max Payload **7,250 / 15,982** |
| **Usable Fuel / Max Imbalance** | **5,000 kg (11,024 lb)** total | **2,500 kg (5,510 lb)** per wing · Max imbalance **730 kg (1,609 lb)** |
| **Altitude & Pressurization** | Ceiling **FL250 (25,000 ft)** | TO/LDG alt **-1,000 to 8,500 ft** · Max $\Delta P$ **6.35 PSI** (LDG **+0.35 PSI**, neg **-0.5 PSI**) |

### 3. Engine (PW127M) & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum / Transient Limit |
|:--- |:--- |:--- |:--- |
| **Torque (`TQ`)** | — | TO **90%** (5m) · MCT **90.9%** · CLB **97%** · CRZ **94.5%** | RTO **100%** (5m dual / 10m OEI) · **106.3%** (10m) · **120%** (20s) |
| **Start ITT** | — | 650–730°C peak | **800°C** unlim · **840°C** (20s) · **950°C** (5s, abort!) |
| **Operating ITT** | — | TO ≤ **765°C** (OAT ≥ 15°C) · Hotel ≤ **715°C** | RTO / MCT **800°C** steady · **840°C** (20s transient) |
| **HP Spool (`NH`)** | **66%** (Ground Idle) | 66–101.9% | **103.2%** (34,360 RPM) steady · **106.4%** (20s transient) |
| **LP Spool (`NL`)** | — | 60–101.4% | **104.2%** steady |
| **Propeller (`NP`)** | **82%** in-flight (984 RPM) | **82%** CLB/CRZ · **100%** TO/MCT/LDG (1,200 RPM) | **101%** steady · Overspeed Gov **102.5%** · Avoid ground **41.6–62.5%** |
| **Engine Oil Pressure** | **40 PSID** (< 75% NH) | **55–65 PSID** (≥ 75% NH / above FI) | **100 PSID** (20s cold transient) |
| **Engine Oil Temperature** | **-54°C** start · **+45°C** takeoff | **45–115°C** (Hotel unlimited ≤ **120°C**) | **115–125°C** max **20 min** (Hotel: 120–125°C max 20 min) |
| **Starter Duty Cycle** | — | 1 start (~25–35s) | Max **3 starts / 90 sec** combined, then **4 min OFF** |
| **Hydraulic Pressure (Blue/Green)** | `LO PR` < **1,500 PSI** | **3,000 PSI** (Prop Brake ready > **2,100 PSI**) | Brake Accumulator min **1,600 PSI** (6 apps) · `OVHT` > **121°C** |
| **ACW Wild-Frequency Gen** | `70% NP` (**341 Hz**) | **115/200V**, 3-phase, **20 kVA** | `100% NP` (**488 Hz**) · Offline in Hotel Mode (`0% NP`) |
| **Constant-Freq AC (Inverters)** | 18 VDC input min | **115V / 26V**, **400 Hz**, 500 VA | Active in Hotel Mode from DC Buses |
| **Icing Conditions & Boots** | Ground **SAT ≤ +5°C** · Flight **TAT ≤ +7°C** | Level 1 always · Level 2 in icing · Level 3 on accretion | Boots **60s FAST** (SAT ≥ -20°C) · **180s SLOW** (SAT < -20°C) · No flaps holding in ice! |
