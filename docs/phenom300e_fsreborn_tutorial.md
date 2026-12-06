# Embraer Phenom 300E (EMB-505) Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the FSReborn Phenom 300E (MSFS 2024)

Welcome to the left seat of the **Embraer Phenom 300E (EMB-505)**—the world's best-selling light business jet for over a decade and the fastest single-pilot certified jet in production. Powered by twin rear-mounted **Pratt & Whitney Canada PW535E1** turbofans rated at **3,478 lbf (15.47 kN)** of takeoff thrust each (flat-rated to $\text{ISA} + 15\,^\circ\text{C}$), the Phenom 300E climbs directly to **FL450 (45,000 ft)** in roughly 24 minutes, cruises up to **$M_{MO}$ 0.80 (464 KTAS)**, and operates out of runways barely longer than 3,200 feet—all without thrust reversers.

What makes the Phenom 300E mechanically and operationally distinctive is its blend of airliner-grade automation and sports-car energy management. Dual-channel **FADEC** manages starting, thrust ratings, and **Automatic Thrust Reserve (ATR)** through detented thrust levers; a **3,000 PSI** dual-pump hydraulic system feeds **brake-by-wire** with anti-skid, multi-function **spoilers** that auto-deploy on touchdown, and a hydraulic stick pusher; hot engine bleed air protects the wings, horizontal stabilizer, and engine lips (**WHSAIS**); **trailing-link** main landing gear cushions touchdowns; and the **Prodigy Touch (Garmin G3000)** avionics suite wraps the entire aircraft into a quiet, dark-cockpit, single-pilot workflow.

The **FSReborn Phenom 300E for MSFS 2024** (released May 2026) brings this jet to life with a native MSFS 2024 **Computational Fluid Dynamics (CFD)** flight model, Echo 19 Wwise audio, an interactive MSFS 2024 **external walk-around** (covers, safety pins, chocks, oil check, and belly single-point pressure refueling), a custom **EFB** with SimBrief/Navigraph integration and **temperature-aware Jet-A refueling**, hardware **throttle detent calibration**, a placeable **FBO builder**, persistent **wear and random failures**, and a real-time **passenger satisfaction and cabin-cleaning system**.

This tutorial takes you from a completely **Cold & Dark** ramp walk-around all the way through **engine start, taxi, takeoff, climb to FL450, Mach 0.80 cruise, energy-managed descent, precision landing without thrust reversers, coupled go-around, and post-flight cabin turnaround**. Every step tells you **what to do in the FSReborn cockpit** and explains **how the real Phenom 300E works** to justify the procedure.

---

## 0. Before You Fly: FSReborn Mod Orientation & Setup

### Speed Units, Mach Crossover & Avionics Fidelity

> [!IMPORTANT]
> **Airspeed Units & Crossover:** All cockpit airspeed indications on the Prodigy Touch PFD and Integrated Electronic Standby Instrument (IESI) are in **Knots Indicated Airspeed (KIAS)** and **Mach**. Maximum Operating Speed is **$V_{MO}$ = 320 KIAS** from sea level up to **27,600 ft**, transitioning to **$M_{MO}$ = Mach 0.80** above 27,600 ft (yielding up to **464 KTAS** at FL330). Do not confuse indicated airspeed (KIAS) with true airspeed (KTAS) or tire ground speed (**182 kt** limit on the runway).

> [!NOTE]
> **Real-World 300E Options vs. FSReborn MSFS 2024 Implementation:** Embraer introduced **ROAAS** (Runway Overrun Awareness and Alerting System) with the 2020 Phenom 300E upgrade and offered an optional **Autothrottle** beginning in late 2024. The **FSReborn Phenom 300E** models the widely flown manual-thrust **Prodigy Touch (Working Title G3000)** flight deck with full FADEC thrust detents, FADEC-driven **ATR**, Phenom-specific **synoptic pages** (Status, Fuel, ECS, Electrical), **Vertical Situation Display (VSD)**, **Control Wheel Steering (CWS)**, and clickable yoke switches (implemented through v1.40+). Because the simulated flight deck does **not** include active autothrottle servos or automated ROAAS callouts, **you** are the autothrottle and overrun monitor from brake release to touchdown—which makes understanding the FADEC detents and approach energy schedule essential.

### Mandatory FSReborn Pre-Flight Setup

> [!CAUTION]
> **NEVER Use the Default MSFS Fuel & Weight Panel:** The FSReborn Phenom 300E simulates **Jet-A thermal volume expansion**—on a hot ramp, the same mass of fuel occupies noticeably more wing-tank volume than on a freezing winter morning. The default MSFS fuel UI ignores temperature-density physics and will **corrupt the custom Electronic Fuel Control Unit (EFCU)** and weight-and-balance state. **Always load fuel, passengers, and baggage exclusively through the FSReborn EFB** (either Instant Load or Realistic 30 GPM single-point refueling truck).

> [!TIP]
> **FSReborn Hardware, EFB & Immersion Setup:**
> - **Throttle Detent Calibration (Mandatory First Flight):** Open the **EFB → Settings → Throttle Calibration** before your first flight. Move your physical throttle axis to each position and save the zones for **`IDLE`**, **`CRZ` (top of manual modulation range)**, **`CON/CLB`**, **`TO/GA`**, and **`MAX`**. Properly calibrated detents let you snap into `TO/GA` and `CON/CLB` without hunting for an exact percentage while hand-flying a steep departure.
> - **SimBrief & Navigraph Pipeline:** Enter your SimBrief Pilot ID and link Navigraph in the EFB. Importing an OFP pulls your route, cruising flight level, block fuel, and passenger payload directly into the EFB and pushes the flight plan cleanly into the Prodigy Touch G3000.
> - **Custom FBO Builder:** Via the **EFB → FBO Utility**, you can place, scale, orient, brand (custom logos), and illuminate a private FBO hangar at any airport in MSFS 2024, and use **FBO Park Aircraft** to position your Phenom right on the ramp or inside the hangar.
> - **Yoke Controls & Baro Sync:** Bind MSFS 2024 input events for **AP Disconnect**, **CWS**, and **Chronometer** on the yoke, and enable **Sync Altimeter Baro Pressure** under `GTC → Utilities → Setup → Avionics Settings → System` so both PFDs stay synchronized without tripping a `BARO MISCOMP` caution.
> - **Cabin Cleaning & Wear Persistence:** After a flight, passengers leave trash and clutter in the cabin and tire/brake/battery health degrades based on how hard you taxi and land. Check the **EFB Maintenance & Cabin** pages before dispatching your next leg.

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nWalk-Around, EFB Fuel\nCockpit Safety & Tests"] --> B["2. Engine Start\n#2 Right, then #1 Left\n2-Min Idle Warm-Up"]
    B --> C["3. After Start & Taxi\nELEC EMER >= 23.5V\nStall Test, T/O Config"]
    C --> D["4. Takeoff\nTO/GA Detent, Rotate\n10.5 deg (F1) / 8 deg (F2)"]
    D --> E["5. Climb & Cruise\nCON/CLB, 225 kt / M0.60\nFL450, up to M0.80"]
    E --> F["6. Descent & Approach\n3:1 TOD, Speedbrakes\nFlaps 1->2->3/FULL"]
    F --> G["7. Landing\nIdle 50 ft, Trailing-Link\nAuto-Spoilers + Max Brakes"]
    G --> H["8. Shutdown & Secure\n2-Min Idle Cool-Down\nCabin Clean & Pins"]
```

---

## Phase 1: Cold & Dark — Preflight Planning, Walk-Around & Cockpit Power-Up

The Phenom 300E follows Embraer's **Dark and Quiet Cockpit** philosophy: when every switch is in its normal automated position (`AUTO` or pushed out/dark), no annunciator lights are lit and no amber/red CAS messages appear. Your preflight begins outside on the ramp.

### Step 1.1: Pre-Flight Planning & EFB Loading
1. **Weather, NOTAMs & SimBrief OFP:** Review METAR/TAF, tropopause winds aloft (ceiling **45,000 ft**), and icing layers. Import your SimBrief OFP via the **EFB**.
2. **Verify Certified Weight Limits (PW535E1):**
   - **Maximum Ramp Weight (MRW):** **18,617 lb (8,444 kg)**
   - **Maximum Takeoff Weight (MTOW):** **18,551 lb (8,414 kg)**
   - **Maximum Landing Weight (MLW):** **17,272 lb (7,834 kg)**
   - **Maximum Zero Fuel Weight (MZFW):** **14,263 lb (6,469 kg)**
   - **Maximum Usable Fuel:** **5,353 lb (2,428 kg)** across two integral wing tanks (**2,676.5 lb** per wing; 25 lb unusable per side).
3. **Load Payload & Fuel (EFB Only):** Set passengers, baggage, and block fuel in the EFB. Choose either **Instant Load** or **Realistic Loading** (which dispatches the fuel truck at **30 GPM** and lets you run the belly single-point refueling panel manually during your walk-around).
4. **Check Maintenance & Cabin State:** Inspect tire wear, brake wear, battery health, and ensure the cabin is **cleaned and stocked** (coffee/snacks) if running the passenger experience system.

### Step 1.2: Cockpit / Cabin Safety Inspection
Before turning on main power, confirm all switches and mechanical pins are in safe positions:
1. **Emergency Door Locking Pin:** **REMOVE** and stow; verify overwing emergency exit is **SECURED AND LOCKED**.
2. **Oxygen Bottle Valve Handle:** **PUSH TO RESTORE** (supply open). Set `SUPPLY CONTROL` knob to **`PAX AUTO`** and verify Crew Oxygen Mask Regulator is at **`100%`**.
3. **Left Side Panel (LSP) — Dark & Quiet Check:**
   - `ELECTRICAL` Panel: `BATT 1` & `BATT 2` **OFF**, `GEN 1` & `GEN 2` **AUTO**, `BUS TIE` **AUTO**, `ELEC EMER` **PUSHED OUT**.
   - `BLEED 1` & `BLEED 2` Switches: **AUTO**; `XBLEED` Knob: **AUTO**.
   - `TEST` Panel Rotary Knob: **OFF**.
   - `FUEL PUMP 1` & `FUEL PUMP 2` Switches: **AUTO**; `XFEED` Knob: **OFF**.
   - `HYD PUMP SOV 1` & `HYD PUMP SOV 2` Switches: **OPEN** (guarded).
   - `HEATING` & `ICE PROTECTION` Panels: `WSHLD 1/2` **OFF**, `ADS PROBES` **AUTO**, `ENG 1/2` **OFF**, `WINGSTAB` **OFF**.
4. **Center Pedestal & Flight Controls:**
   - `ELT` Switch: **ARMED**; `PUSHER CUTOUT` Button: **PUSHED OUT** (pusher active).
   - **Gust Lock Pin & Rudder Pedal Lock:** **REMOVE / UNLOCK**.
   - `LDG GEAR` Lever: **DN**; `Flap` Lever: **0**; `SPEED BRAKE` Switch: **CLOSE**.
   - `Start / Stop` Knobs: **STOP**; **Thrust Levers:** **IDLE**.
   - **Emergency / Parking Brake T-Handle:** **SET** (pulled and turned).
   - `PRESSURIZATION` Panel: `MODE` **AUTO**, `DUMP` **PUSHED OUT** (guarded); `ENG FIRE EXTINGUISHER` Panel: guards closed, bottles armed.

### Step 1.3: External Walk-Around & Single-Point Refueling *(Walk-Around Mode, `Shift + C`)*
Exit the aircraft into MSFS 2024 Walk-Around Mode and inspect the airframe clockwise:
1. **Nose & Forward Fuselage:** Remove **IASP 1 & 2 (Integrated Air Data and Stall Protection Smart Probe)** covers and **Standby Pitot** cover; verify **Oxygen Discharge Indicator** green disk is intact; inspect radome, external lights, and verify **Forward LH/RH Baggage Doors** latched.
2. **Nose Landing Gear (NLG):** Inspect tire condition/wear, remove **NLG Safety Pin** and wheel chocks, and confirm **NLG Torque Link** is connected and secured *(missing the torque link on the real jet produces the infamous "walk of shame" when the nosewheel fails to steer!)*.
3. **Right Wing & Belly Single-Point Refueling Panel:**
   - If using **Realistic Refueling**: Crouch beneath the right wing root, open the **Single-Point Refueling Panel**, flip the panel `POWER` switch to **`BATT`** (if no GPU is attached), run the **Lamp Test**, preselect your target fuel load, open the refuel valve, run the **Shut-Off Test** (confirming `LH TANK` and `RH TANK` lights illuminate and `FAIL` stays off), let the truck fill at 30 GPM until auto-shutoff, disconnect the hose, and **close and latch the panel**.
   - Inspect right wing leading edge (clean of frost/ice — bleed-air piccolo tubes live inside!), check fuel drains, verify overwing **Fuel Cap** closed/locked, inspect **MLG safety pin removed**, tires/brakes, winglet, aileron, multi-function spoilers, and Fowler flap.
4. **Tail, Engines & Left Side:**
   - Remove **PW535E1 Engine Intake & Exhaust Covers** on both sides; verify starter-generator cooling inlets are clear; check engine fan blades and **Engine Oil Level**; verify **Aft Baggage Compartment Door** and external lavatory service ports are closed and latched.
   - Inspect T-tail vertical stabilizer, rudder, **Ventral Rudder (VCS)**, horizontal stabilizer leading edge (bleed-air heated), and elevator.
   - Walk down the left wing: remove left **MLG Safety Pin** and chocks, inspect brakes/tires, leading edge, fuel cap, winglet, flap, spoilers, and aileron. Re-enter via the airstair door.

> [!NOTE]
> **Why It Matters — Single-Point Refueling & Smart Probes:**
> - **Single-Point Pressure Refueling:** Borrowed from Embraer's commercial E-Jets, the Phenom 300E can take a full **5,353 lb** fuel load from empty in **under 12 minutes at 50 psig** through a single belly nozzle managed by the **Electronic Fuel Control Unit (EFCU)**—while still retaining overwing gravity caps for remote FBOs.
> - **Integrated Air Data and Stall Protection (IASP) Probes:** Unlike legacy jets with separate pitot tubes, static ports, and angle-of-attack vanes, the Phenom 300E uses two multi-function **Smart Probes** on the nose (plus one standby pitot-static tube) that feed airspeed, altitude, Mach, and AOA simultaneously to the G3000 and Stall Warning Protection System (SWPS). Forgetting a probe cover in FSReborn will give you zero airspeed on the takeoff roll!

### Step 1.4: Electrical Power-Up & Pre-Start System Tests
1. **Batteries:** Set **`BATT 1`** and **`BATT 2`** switches to **ON**. Verify both lead-acid batteries indicate at least **24.0 V** (minimum voltage for battery start; minimum battery temp $-10\,^\circ\text{C}$).
2. **GPU (Recommended if Available):** Connect GPU via the EFB; when **`GPU AVAIL`** illuminates white (confirming **26–29 V DC** supplied; 27 V minimum for charging), press **`GPU`** pushbutton **IN**.
3. **Avionics Boot & Sync:** Wait for the three 14.1-inch Prodigy Touch displays and twin GTCs to initialize. Verify **CVDR** test (hold `TEST` 5 sec) and check **Transponder / TCAS II** in `STBY` via the GTC Transponder page.
4. **Test Panel Rotary Check:** Rotate the `TEST` knob sequentially and press `START` to verify aural/CAS alerts for:
   - **`FIRE`** (Engine 1 & 2 fire bells, red fire shutoff lights, CAS warnings)
   - **`SMOKE DET`** (Lavatory/baggage smoke alert)
   - **`ANNUNCIATORS`** (All cockpit switch lamps illuminate)
   - Return `TEST` knob to **OFF**. *(Hold off on the Stall Protection `SWPS` test until hydraulic pressure is up after engine start!)*
5. **Fuel & Oxygen Verification *(MFD Status & Fuel Synoptics)*:**
   - Verify fuel quantity matches your SimBrief OFP and lateral imbalance is well under **220 lb** (`FUEL IMBALANCE` CAS threshold). Confirm `XFEED` is **OFF**.
   - Verify Oxygen pressure is in the green dispatch band (above **600 PSI**; below 600 PSI triggers `OXY LO PRES`).
6. **Cabin Signs, Lights & Doors:**
   - `SIGNS / OUTLET` Switch: **`BELTS / ON`** (fasten seat belts ON, cabin power outlets ON).
   - `EMER LT` Switch: **`ARM`**; `NAV` Lights: **ON**; **`BEACON` (Red Anti-Collision):** **ON** prior to engine start.
   - Confirm all passengers are boarded in the EFB and verify **Main Airstair Door**, **Emergency Exit**, and **Baggage Doors** show closed/green on the MFD Status page.
7. **FMS / Flight Plan Setup *(GTC)*:** Push your SimBrief route from the EFB into the G3000, verify SID, enroute airways, cruising altitude (up to FL450), STAR/approach, and confirm **Taxi Fuel** (capped at 66 lb / 30 kg per latest G3000 logic) and **Weight & Balance** on the GTC `PERF` pages.

> [!NOTE]
> **Why It Matters — The 28V DC Electrical Architecture & Quiet Start Contactor:**
> The Phenom 300E runs an all-DC **28V electrical system** fed by two 24V lead-acid batteries (**Batt 1** in the nose, **Batt 2** behind the right wing root) and two engine-mounted **28V / 400 A starter-generators** (rated to **330 A** on the ground and **390 A** in flight). During a battery start, **Batt 2** supplies the heavy cranking current while a **Quiet Start Contactor** isolates the sensitive Garmin G3000 avionics on **Batt 1** so your glass flight deck never flickers or reboots from starter voltage sag.

---

## Phase 2: Engine Start (Dual-Channel FADEC)

The PW535E1 uses **dual-channel Full Authority Digital Electronic Control (FADEC)** for fully automated, protected starts. You always start **Engine #2 (Right)** first—keeping the left airstair side quiet and safe if ground crew or late-arriving ramp personnel are still nearby, and enabling **Ground Power Mode (GPM)** if you want cabin air conditioning before starting Engine #1.

### Step 2.1: Start Sequence — Engine #2 (Right), then Engine #1 (Left)
1. **Pre-Start Final Verification:**
   - `ENG IGNITION 1 & 2` Switches: **AUTO** (FADEC energizes 1 igniter above $0\,^\circ\text{C}$ $T_{T0}$ and both igniters at or below $0\,^\circ\text{C}$ or in flight).
   - **Thrust Levers:** Confirmed in **`IDLE`**.
   - **Parking Brake:** Confirmed **SET**.
   - **Clearance:** Confirm ramp area behind both nacelles is clear and red **Beacon** is ON.
2. **Start Engine #2 (Right):**
   - Rotate the **Engine #2 `START / STOP`** knob clockwise past `RUN` to **`START`** (momentary spring-loaded position), hold briefly until cranking initiates, then release to **`RUN`**.
   - **Monitor MFD EIS:**
     - **Electric Fuel Pump #2** automatically engages (`AUTO` logic).
     - **$N_2$** rises through ~10–12%; FADEC introduces fuel and fires the igniter(s).
     - **ITT** rises smoothly — verify it stays well below the **765 °C** starting limit (5-second max; normal starts peak around 550–650 °C).
     - **$N_1$** rotation confirms free fan spin before ground idle (~25% $N_1$, ~50–55% $N_2$).
     - **Oil Pressure** rises into the green (**25 PSI** minimum at ground idle; **45–160 PSI** normal operating).
     - Starter automatically cuts out around 45–50% $N_2$; **Hydraulic Pressure** rises to **3,000 PSI** as EDP #2 comes online.
     - *(Optional **Ground Power Mode — GPM**):* If waiting on a hot ramp without a GPU, you may leave Engine #2 idling with `ECS` ON to power the **vapor-cycle air conditioner** and cool the cabin for your FSReborn passengers before starting Engine #1.
3. **Start Engine #1 (Left):**
   - Once Engine #2 is stabilized at idle, rotate the **Engine #1 `START / STOP`** knob to **`START`**, then release to **`RUN`**.
   - Monitor $N_2$, ITT (max **765 °C** for 5 s), $N_1$, and Oil Pressure (min **25 PSI** ground idle) until stabilized.
4. **Mandatory 2-Minute Ground Idle Warm-Up:**
   - Start your chronometer! Allow a **minimum of 2 minutes at or near `IDLE`** on each engine before selecting higher thrust settings (and wait for **Oil Temperature $\ge 10\,^\circ\text{C}$** before takeoff; in extreme cold, you may run up to 70% $N_2$ after oil pressure stabilizes to warm the oil to $10\,^\circ\text{C}$).

> [!WARNING]
> **PW535E1 Thermal Limits & Aborted Starts:**
> Although the dual-channel FADEC provides automated **hot-start, hung-start, and no-light protection** on the ground (and limits $N_2$ acceleration to protect the accessory gearbox), **you are still the commander**. If ITT approaches **765 °C**, if there is no ITT rise within 10 seconds of fuel introduction, or if $N_1$ fails to rotate by stabilized idle, immediately rotate the affected **`START / STOP`** knob to **`STOP`** (Memory Item: *Engine Abnormal Start*). Remember that once running, each FADEC switches to its own engine-driven **Permanent Magnet Alternator (PMA)** for independent power, backed up by 28V DC airframe power.

---

## Phase 3: After Start, Systems Checks & Taxi

With both PW535E1s idling smoothly and hydraulic pressure at **3,000 PSI**, perform the After Start flow to verify emergency electrical transfer, hydraulic stick-pusher authority, takeoff data, and flight controls.

### Step 3.1: Electrical Transfer & Stall Protection Checks
1. **Disconnect GPU:** If using a GPU, press the **`GPU`** pushbutton **OUT** (disconnect from Central Bus) and remove the GPU cart via the EFB. Confirm on the **MFD Electrical Synoptic** that **GEN 1** and **GEN 2** automatically pick up the DC buses at **28V DC** (generators stay offline until the GPU disconnects!).
2. **Electrical Emergency Battery Check (`ELEC EMER` Test):**
   - Push **`ELEC EMER`** button **IN**.
   - Check the MFD Electrical Synoptic: verify **`BATT 1`** and **`BATT 2`** each indicate **$\ge 23.5\text{ V}$** (opening the isolation relays verifies real battery state under load while generators keep main buses alive).
   - Push **`ELEC EMER`** button **OUT** (normal dark position).
3. **Stall Warning Protection System (`SWPS`) / Stick Pusher Test:**
   - With hydraulic pressure at **3,000 PSI** and hands clear of the yoke, rotate the `TEST` panel knob to **`STALL`** and press `START`.
   - Verify the stick shaker/aural **"STALL, STALL"** warning sounds and the **hydraulic stick pusher** physically drives the yoke forward, then releases. Return `TEST` knob to **OFF**.
4. **ECS / Cabin Climate:** Verify `BLEED 1/2` **AUTO**, `XBLEED` **AUTO**, `ECS` **BOTH**, and adjust **Cockpit** and **Cabin** temperature knobs to a comfortable **21–22 °C (70–72 °F)**—FSReborn passengers rapidly lose satisfaction if left baking on a 40 °C ramp or freezing in winter!

### Step 3.2: Avionics, Takeoff Data & Flight Control Setup
1. **AFCS Pre-Selects:** Set initial assigned **Altitude** (`ALT` knob), **Heading** (`HDG` aligned to runway centerline), and verify **Flight Director** (`FD`) and **NAV/HDG** lateral modes ready.
2. **Engine Takeoff Data (`OAT` / `ATR`) & Landing Field Elevation (`LFE`):**
   - On the **GTC → `PERF` → Takeoff Data**, verify outside air temperature (`OAT`) and confirm **`ATR` (Automatic Thrust Reserve)** is set to **ON** (white `ATR` label appears at top of EIS; it turns **green** once both thrust levers reach `TO/GA`).
   - Verify **Destination Landing Field Elevation (`LFE`)** is automatically populated from your flight plan on the MFD Pressurization readout (auto-scheduled for **9.4 psid** max differential).
3. **Set Takeoff V-Speeds (`V1`, `VR`, `V2`, `VFS`):** Calculate via the EFB / GTC `PERF` TOLD page for your current weight, runway, temperature, and chosen flap setting (**Flap 1** for normal runways, **Flap 2** for short/obstacle-limited fields). Confirm speeds appear on the PFD airspeed tape.
4. **Altimeters & Transponder:** Set local QNH / altimeter on **Pilot PFD, Copilot PFD, and IESI** and cross-check within ±75 ft. Set squawk code and transponder to `ALT` / `TA/RA` (or `GND` per local SOP).
5. **Flight Controls, Trims & Takeoff Flaps:**
   - Check full, free, and correct movement of ailerons, elevator, and rudder on the flight controls.
   - Check **Roll**, **Yaw**, and **Pitch Trim** (both **Normal** via FCE 2 and **Backup** via FCE 1) and set **Pitch Trim** squarely inside the **green takeoff band** on the MFD EIS.
   - Select **Takeoff Flaps**: **`FLAP 1`** (8°, $V_{FE}$ **180 KIAS**) for standard departures, or **`FLAP 2`** (26°, $V_{FE}$ **170 KIAS**) for short fields.
6. **External Lights & Ice Protection:**
   - Turn **`TAXI`** light **ON**.
   - **Ground Icing Rule *(Critical)*:** If static air temperature (**SAT**) is **5 to 10 °C** with visible moisture, set **`ENG 1` & `ENG 2`** anti-ice **ON** (`WINGSTAB` and `WSHLD` OFF). If **SAT is below 5 °C** with visible moisture, set **`ENG 1/2`**, **`WINGSTAB`**, and **`WSHLD 1/2`** **ON**, and verify `ADS PROBES` is **AUTO**.

> [!CAUTION]
> **Never Take Off with `A-I WINGSTB INHB` in Icing Conditions:** On the ground, the Air Management System Controller (AMSC) inhibits hot wing/stabilizer bleed air outside its safe thermal envelope. If icing conditions exist and the amber **`A-I WINGSTB INHB`** CAS message is illuminated, **do not take off** until de-icing is complete and the system status is resolved. Remember also that turning `WINGSTAB` ON immediately shifts the Stall Warning Protection System (SWPS) to elevated **`ICE SPEED`** margins!

### Step 3.3: Taxi & Brake-by-Wire Handling
1. **Release Parking Brake:** Push and rotate the **Emergency / Parking Brake T-Handle** fully in. Verify `PARK BRAKE` extinguishes.
2. **Taxi Power & Speed:** A brief nudge above idle gets the Phenom 300E rolling; at light weights, idle thrust alone will accelerate the jet on flat pavement. Keep straight-line taxi speed around **15–20 kt** and slow to **8–10 kt** before tight turns.
3. **Nosewheel Steering & Brake Check:** Test toe brakes immediately upon rolling. Rudder pedals command up to **20°** of nosewheel steering, with an additional **23°** available (43° total) through gentle differential braking and asymmetric thrust. **Below 10 kt**, anti-skid automatically deactivates so you can pivot tightly on a main wheel—but avoid riding the brakes or whipping high-speed turns, as FSReborn models realistic **tire and brake wear**!

> [!NOTE]
> **Why It Matters — The 3,000 PSI Dual-Pump Hydraulic System & Electric Flaps:**
> Unlike the Phenom 100's electrically driven on-demand hydraulics, the Phenom 300E runs a full-time **3,000 PSI** synthetic-hydrocarbon hydraulic system pressurized by **two engine-driven pumps (EDPs)**—one mounted on each PW535E1 accessory gearbox with a sacrificial shaft shear neck and an electric **Fire Shutoff Valve (FSOV)**. Both pumps feed a **1.3-gallon spring-biased bootstrap reservoir/manifold** (50 PSI reservoir charge) and power five critical users (remembered as **LBPRSS**): **L**anding Gear, **B**rakes (brake-by-wire via the BCU), Stick **P**usher, **R**udder spring actuator, and **S**poilers/**S**peed brakes.
> - **Priority Valve:** If you actuate the landing gear simultaneously with spoilers, brakes, or the stick pusher, a **Priority Valve** restricts flow to the landing gear so flight controls and stopping systems always keep full 3,000 PSI authority.
> - **Emergency / Parking Brake Accumulator:** Pulling the center-console T-handle ports pressure from a hermetically sealed, helium-charged accumulator directly to the wheel brakes—providing up to **6 full brake applications** without engine hydraulics (with **no anti-skid**).
> - **Electric Flaps (Not Hydraulic!):** The four-panel Fowler flaps are driven mechanically by jackscrews via a **DC electric Power Drive Unit (PDU)** and six flexible shafts controlled by **FCE 1** (while **FCE 2** runs normal pitch trim and spoilers)—so a total hydraulic failure still leaves you with full flap authority!

---

## Phase 4: Before Takeoff & Line-Up

At the runway hold-short line, verify that the airplane is configured, quiet, and armed for high-energy departure.

### Step 4.1: Before Takeoff Checklist
1. **Takeoff Configuration Check (`T/O CONFIG` Button — Center Pedestal):**
   - Press **`T/O CONFIG`**. Listen for the crisp aural callout: **`"TAKEOFF OK"`**.
   - This single button checks five critical items simultaneously: **Flaps** in `1` or `2` (never `0`, `3`, or `FULL`), **Pitch Trim** in the green band, **Parking Brake** released, **Speed Brakes / Spoilers** closed, and **No Takeoff-Inhibiting CAS Messages**.
2. **CAS Messages:** Confirm **zero** warning (red) or caution (amber) messages. Verify **`ATR`** is visible (white) on the EIS.
3. **`SIGNS / OUTLET` Switch:** Move to **`PED-BELTS / OFF`** (fasten belts ON, passenger portable electronic device outlets OFF for takeoff/landing).
4. **Yaw Damper:** Verify **`YD` is OFF** for takeoff (above 60 KIAS, the Phenom's automatic **Ventral Rudder Control System — VCS** damps yaw without fighting your rudder inputs during an engine failure!).
5. **Passengers & Cabin:** Advise passengers / run Cabin Briefing in the EFB.
6. **External Lights & Transponder (Cleared for Takeoff):**
   - `LDG` Lights: **ON**; `STROBE` Lights: **ON**; `TAXI` Light: **OFF** (or per SOP).
   - Transponder: **`ALT` / `TA/RA`** active.
   - `WSHLD 1/2` Heat: verify as required for conditions; **`XFEED` Knob:** confirmed **OFF** (crossfeed is strictly prohibited for takeoff and landing!).

> [!NOTE]
> **Why It Matters — The Ventral Rudder (VCS) & Rudder Pedal Authority:**
> Look under the Phenom 300E's tailcone and you will spot a small auxiliary control surface beneath the main rudder: the **Ventral Rudder Control System (VCS)**. Activated automatically by air-data inputs once airspeed passes **60 KIAS**, this servo-driven mini-rudder damps Dutch roll whenever the main **Yaw Damper** is off—and locks neatly in trail once you engage `YD` in climb. Because the Phenom 300E has **no automatic rudder-bias system**, an engine failure at $V_1$ demands firm leg pressure (around 80 lb on the real jet) plus immediate rudder trim until you stabilize above $V_{MC}$ (**99 KIAS**).

---

## Phase 5: Takeoff & Initial Climb ("The Pocket Rocket")

New Phenom 300E pilots—especially those transitioning from heavier airliners—are almost universally startled by how fiercely this jet accelerates. With **6,956 lbf** of combined thrust pushing an aircraft that often weighs only 14,500–17,500 lb on a regional leg, your thrust-to-weight ratio approaches **0.40–0.48**. If you hesitate to pitch up or delay pulling back to `CON/CLB`, you will blow past $V_{FE}$ (**180 KIAS** for Flap 1) before passing 1,000 ft AGL!

### Step 5.1: Takeoff Roll & Rotation
1. **Align & Hold Brakes (if short field):** Line up cleanly on centerline.
2. **Set Takeoff Thrust:** Advance both thrust levers smoothly forward into the **`TO/GA`** detent.
   - Verify FADEC locks onto takeoff $N_1$ symmetrically, **`TO`** annunciates on the EIS, and **`ATR`** turns **GREEN** (armed).
   - Monitor ITT: **700 °C** normal 5-minute takeoff limit (**725 °C** max takeoff / `TO-RSV` if ATR triggers on an engine failure).
   - Maintain directional control with rudder pedals (avoid touching toe brakes above 60 kt unless executing a Rejected Takeoff!).
3. **Airspeed Alive & Cross-Check:** Confirm airspeed alive on both PFDs and IESI; cross-check **80 KIAS**.
4. **$V_1$ (Decision Speed):** Take hand off thrust levers (or commit to fly above $V_1$).
   - *Rejected Takeoff (at or below $V_1$):* **Thrust Levers `IDLE`**, **Brakes `APPLY MAXIMUM`** (anti-skid active > 30 kt; ground spoilers auto-deploy to 35° in ~1.2 s), maintain centerline.
5. **Rotate at $V_R$:** Smoothly pitch nose up to the exact flap-specific target attitude:
   - **Flap 1 Takeoff:** Rotate to **$10.5^\circ$ nose-up**
   - **Flap 2 Takeoff:** Rotate to **$8^\circ$ nose-up**
   - *(Note: Once airborne at light weight, you will rapidly pitch toward **15°–20° nose-up** to follow the Flight Director and keep speed from racing past $V_{FE}$!)*
6. **Positive Rate — Gear Up:** Confirm positive climb on altimeter and VSI, then command **`LDG GEAR` → `UP`** (well below $V_{LO}$ = **250 KIAS**). Gear Retract Braking automatically stops the spinning main wheels before they fold into the wells.
7. **Initial Climb Speed:** Maintain **$V_2 + 10\text{ KIAS}$ minimum** until acceleration altitude (typically 1,000–1,500 ft AGL).

### Step 5.2: Cleanup & Climb Transition
1. **At Acceleration Altitude (400–1,500 ft AGL):**
   - Lower the nose smoothly to accelerate while staying below flap limits.
   - **Retract Flaps on Schedule:** Passing $V_2 + 10$ (and safely above maneuvering speed, well below $V_{FE}$ **180 KIAS** for Flap 1 / **170 KIAS** for Flap 2), retract **`Flap` → `0`** (if Flap 2 takeoff, step `2 → 1 → 0`).
   - Confirm **`LDG GEAR` UP** (all indications extinguished) and **`Flap 0`** on MFD.
2. **Reduce to Climb Power:** Pull both thrust levers back one detent from **`TO/GA`** to **`CON/CLB`** (Max Continuous / Climb; max ITT **680 °C**).
3. **Engage Autopilot & Yaw Damper:**
   - Engage **`YD` (Yaw Damper)** — **ON** (locks VCS in trail).
   - Select **`FLC`** (Flight Level Change) at **225 KIAS** (or **250 KIAS** below 10,000 ft once clean), select lateral mode (`NAV` or `HDG`), and press **`AP`** ON.
4. **Passing Transition Altitude (e.g., 18,000 ft US / local TA):** Set **`STD` (29.92 inHg / 1013 hPa)** on Pilot PFD (auto-synced to Copilot if enabled) and **IESI**.
5. **Passing 10,000 ft MSL:**
   - Turn **`LDG` Lights** **OFF**.
   - Set **`SIGNS / OUTLET`** switch to **`OFF / ON`** (seat belts OFF if smooth, passenger outlets ON) — happy FSReborn passengers appreciate being freed from seat belts and served refreshments!
   - Enable **Weather Radar** if convective weather is ahead.

> [!TIP]
> **Taming the Phenom's 5,000+ FPM Rocket Climb:** At lighter weights in the FSReborn Phenom 300E, leaving the thrust levers in `CON/CLB` right after liftoff while holding 225 KIAS will produce initial climb rates exceeding **4,000–5,500 fpm** and pitch attitudes near **18°–20°**. That is faithful to the real airplane! If ATC gives you a low level-off (e.g., 3,000–5,000 ft), smoothly pull thrust back out of `CON/CLB` into the manual `CRZ` modulation band 1,500–2,000 ft early so you don't overshoot your assigned altitude or trip the overspeed clacker.

---

## Phase 6: Climb, Cruise, Systems Management & Prodigy Touch Autopilot

The Phenom 300E shines brightest above the weather and airline congestion—cruising effortlessly between **FL390 and FL450**.

### Step 6.1: Climb Profile to FL450
1. **Standard Climb Schedule:** Leave thrust levers in the **`CON/CLB`** detent and fly **`FLC`** at **225–250 KIAS** until intercepting **Mach 0.60–0.65** (typically around FL260–FL290), then press the `SPD` knob to toggle KIAS → **Mach** and climb at **Mach 0.60–0.65** all the way to cruise altitude (typically **FL410–FL450**; direct climb to FL450 takes ~24 minutes at MTOW).
2. **Watch the Barber Pole & Turbulence Speed:**
   - Never exceed **$V_{MO}$ = 320 KIAS** (below 27,600 ft) or **$M_{MO}$ = Mach 0.80** (above 27,600 ft).
   - In moderate-to-severe turbulence, slow to **$V_B$ = 232 KIAS** (at or below 32,000 ft) or **232 KIAS / Mach 0.65** (above 32,000 ft). Operating maneuvering speed is **$V_O$ = 205 KIAS**.
3. **Pressurization Check *(MFD ECS Synoptic)*:** Confirm differential pressure climbs smoothly up to **9.4 psid** max, holding cabin altitude at a remarkably comfortable **6,600 ft at FL450** (no fatigue for single-pilot ops, and maximum comfort for your FSReborn passengers).

### Step 6.2: Cruise Power, Speed Modes & Fuel Balancing
1. **Level-Off Acceleration:** As `ALT` captures your cruise flight level, **remember there is no autothrottle in FSReborn**! Leaving the thrust levers in `CON/CLB` at FL330–FL410 will eventually accelerate the sleek Phenom straight into the Mach 0.80 barber pole (triggering automatic overspeed pitch-up protection if AP is engaged).
2. **Set Cruise Thrust (`CRZ` Band):** Pull thrust levers smoothly aft out of `CON/CLB` into the **`CRZ`** modulation band to hold your target profile:
   - **High-Speed Cruise (FL330–FL370):** Up to **Mach 0.78–0.80 (450–464 KTAS)** (~1,200–1,500 lb/hr total).
   - **Normal Cruise (FL410–FL430):** **Mach 0.75–0.77 (430–445 KTAS)** (~950–1,050 lb/hr total).
   - **Long-Range Cruise (FL430–FL450):** **Mach 0.68–0.72 (375–400 KTAS)** (~720–800 lb/hr total, achieving up to **2,010 nm** NBAA IFR range).
3. **Using `CSC` (Cruise Speed Control):** Once stabilized in level cruise (`ALT` active), you can press **`CSC`** on the glareshield AFCS panel. `CSC` commands the FADECs to make fine **±15% $N_1$** trim adjustments automatically to hold your captured Mach/IAS through temperature shifts—without moving the physical thrust levers!
4. **Fuel Management & Crossfeed (`XFEED`):**
   - Normally, motive-flow **ejector pumps** (plus scavenge jet pumps feeding each collector tank) supply each engine from its own integral wing tank with zero electric pumps running.
   - Monitor left/right wing tank quantities on the MFD Fuel Synoptic. Lateral imbalance limit is **220 lb** (`FUEL IMBALANCE` CAS).
   - **How to Crossfeed:** Rotate the **`XFEED`** knob toward the **LOW tank** (`LO 1` or `LO 2`). This opens the crossfeed valve and automatically energizes the electric DC boost pump in the **HEAVIER** tank so both engines burn from the fuller wing. When tanks match, **`FUEL EQUAL`** annunciates—immediately return **`XFEED` → `OFF`**.
   - Monitor fuel temperature (**$-37\,^\circ\text{C}$ min** to **$80\,^\circ\text{C}$ max in flight**). If static air temperature drops below **$-54\,^\circ\text{C}$**, maintain at least **Mach 0.55** (or **Mach 0.67** below $-65\,^\circ\text{C}$) for ram-air kinetic heating of the wing tanks.
5. **In-Flight Ice Protection:**
   - **TAT $5\,^\circ\text{C}$ to $10\,^\circ\text{C}$ with visible moisture:** Set **`ENG 1` & `ENG 2`** anti-ice **ON** (bleed air heats engine lips and vents over starter-generator cooling inlets; `TT0` probes heat automatically).
   - **TAT below $5\,^\circ\text{C}$ with visible moisture or ice accretion:** Set **`ENG 1/2`**, **`WINGSTAB`**, and **`WSHLD 1/2`** **ON**. Note: `WINGSTAB` automatically inhibits above 30,000 ft (`A-I WINGSTB ARM`/`INHB`) and engages the elevated `ICE SPEED` stall schedule.
   - **Exiting Icing:** Turn `ENG 1/2`, `WINGSTAB`, and `WSHLD 1/2` **OFF** *only* after visually confirming all ice has shed from the wings and windshield, then press **`ICE SPEED RESET`** to restore normal stall-speed bands.
6. **FSReborn Passenger Service *(EFB)*:** Periodically check cabin temperature and offer **coffee/refreshments** through the EFB Passenger tab during smooth cruise to maximize passenger satisfaction ratings.

### Step 6.3: Prodigy Touch (G3000) Autopilot & `CWS` Reference
- **Lateral Modes:** `NAV` (FMS/GPS magenta or VOR/LOC green), `HDG` (Heading Select), `APR` (ILS/LPV lateral + vertical capture), `BC` (Back Course).
- **Vertical Modes:** `FLC` (climbs/descends holding selected KIAS/Mach via pitch—always adjust thrust first!), `VS` (Vertical Speed, clamped at **±4,000 fpm** to match the real Phenom 300E), `VNV` (VNAV coupled path following altitude constraints down to TOD/FAF), `ALT` (Altitude Hold).
- **Control Wheel Steering (`CWS`):** Hold the yoke `CWS` button to temporarily release autopilot servos, hand-fly a smooth pitch/bank adjustment, and release to let the autopilot hold the new attitude without disconnecting `AP`.

> [!NOTE]
> **Why It Matters — 9.4 PSID Pressurization, Vapor-Cycle Cooling & Emergency Descent Mode (EDM):**
> Unlike airliners that cool cabin air with noisy bleed-driven air-cycle packs, the Phenom 300E splits environmental control cleanly: **engine bleed air** provides cabin heating, pressurization, and **WHSAIS** wing/stabilizer anti-ice, while an electric **vapor-cycle machine** (like a high-performance residential heat pump) handles cabin cooling—which is why **Ground Power Mode (GPM)** on Engine #2 cools the cabin so quietly on hot ramps.
> - **9.4 PSID Differential:** Holding a **6,600 ft** cabin altitude at **FL450** reduces crew fatigue dramatically during single-pilot operations and keeps passengers sharp.
> - **Emergency Descent Mode (EDM):** If cabin altitude exceeds safe thresholds at high altitude while the autopilot is engaged and the single pilot becomes incapacitated by hypoxia, the Prodigy Touch G3000 automatically arms and engages **EDM**—turning 90° left off the airway and descending rapidly toward **15,000 ft** without pilot input. *(For manual Emergency Descent: `SIGNS/OUTLET` `PED-BELTS`, Altitude 10,000 ft/MEA, Thrust Levers `IDLE`, `SPEED BRAKE` OPEN, Airspeed 250 KIAS / $M_{MO}$, `XPDR 7700`.)*

---

## Phase 7: Descent, Energy Management & Approach

The Phenom 300E is famously **slippery**—clean wing, high aspect ratio, winglets, and residual idle thrust. **You cannot go down and slow down at the same time without a plan.** Start planning your descent 50 miles before Top of Descent (TOD).

### Step 7.1: Top of Descent (TOD) Planning & Descent Checklist
1. **Calculate TOD (3:1 Rule + Deceleration Buffer):**
   $$\text{TOD Distance (nm)} = \frac{\Delta\text{Altitude (ft)}}{1{,}000} \times 3 + 10\text{ nm deceleration buffer}$$
   *Example:* Descending from FL430 to sea level requires roughly $(43 \times 3) + 10 \approx 139\text{ nm}$ (add ~10 nm per 30 kt tailwind). Use the G3000 **VNAV** (`VNV`) TOD marker and **VSD (Vertical Situation Display)** on the MFD to monitor your vertical path continuously.
2. **Pre-Descent Setup *(Before TOD)*:**
   - **`WSHLD 1 & 2` Heating:** **ON** (prevents windshield fogging/cracking when plunging from $-55\,^\circ\text{C}$ cruise air into warm, humid low-altitude air!).
   - **Pressurization:** Cross-check **Destination `LFE`** on the MFD ECS Synoptic so the cabin lands softly at $\le 0.2\text{ psid}$.
   - **Landing Speeds (`VREF`, `VAC`, `VFS`):** Compute in EFB / GTC `PERF` Landing page for your expected landing weight (must be **$\le$ MLW 17,272 lb**) and chosen landing flap (**Flap 3** for normal/gusty landings, **Flap FULL** for short fields).
   - **Icing Conditions:** Verify destination/descent cloud tops and TAT; arm anti-ice proactively before entering freezing moisture.
3. **Initiating Descent:**
   - Dial your cleared altitude into `ALT` preselect.
   - Arm **`VNV`** (or engage **`FLC`** at **Mach 0.72–0.76** transitioning to **270–290 KIAS**).
   - Smoothly pull thrust levers aft toward **`IDLE`** (or 45–55% $N_1$ if anti-ice is ON to maintain bleed pressure).
4. **Using Speed Brakes Correctly:**
   - The Phenom's multi-function spoilers provide powerful aerodynamic braking in **`FLAP 0` ONLY**.
   - **Automatic Retraction Rules:** Speed brakes **cannot extend** with flaps $> 0^\circ$, and if open they will **automatically retract** if you command flaps down, slow below **110 KIAS**, or advance the thrust levers! Always get your speed back to **200–210 KIAS** and close the speed brakes *before* selecting Flap 1.
5. **Passing Transition Level & 10,000 ft MSL:**
   - Set local **QNH** on Pilot PFD, Copilot PFD, and **IESI** and cross-check.
   - Slow to **$\le 250\text{ KIAS}$** before 10,000 ft MSL.
   - Turn **`LDG` Lights** **ON** and set **`SIGNS / OUTLET`** to **`PED-BELTS / OFF`**.
   - Confirm **`XFEED` Knob** is **OFF** and brief your passengers.

### Step 7.2: Approach & Pattern Configuration Schedule

Follow this stabilized configuration ladder so you cross the Final Approach Fix (FAF) on speed, on glidepath, and never fighting residual energy:

| Approach Segment | Distance / Cue | Configuration | Speed Limit | Target Airspeed | Typical Power ($N_1$ / Thrust) |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **Terminal / Downwind** | 25–15 nm out | Clean (`Flap 0`), Gear UP | 250 KIAS (<10k ft) | **200–210 KIAS** | ~45–50% $N_1$ (Speedbrakes as req., Flap 0 only) |
| **Base / Initial Intercept** | 12–10 nm out | **`Flap 1`** (8°), Gear UP | $V_{FE}$ **180 KIAS** | **160–170 KIAS** | ~45% $N_1$ level |
| **Intermediate / Glideslope Alive** | 7–5 nm (1–2 dots below GS) | **`Flap 2`** (26°), **`Gear DOWN`** | $V_{FE}$ **170 KIAS** / $V_{LO}$ **250 KIAS** | **140–150 KIAS** | ~45–48% $N_1$ |
| **Final Approach Fix (FAF)** | 5 nm / GS Capture | **`Flap 3`** (Normal) or **`Flap FULL`** (Short Field) | $V_{FE}$ **170 KIAS** (F3) / **160 KIAS** (FULL) | **$V_{REF} + 5\text{ to }10\text{ KIAS}$** | ~42–46% $N_1$ on $3^\circ$ slope |
| **Short Final / Threshold** | 500 ft AGL → 50 ft AGL | Landing Config, `YD` OFF | Max Tire **182 kt GS** | **$V_{REF}$** (117–122 KIAS typical) | ~42% $N_1$ → **`IDLE` at 50 ft AGL** |

> [!IMPORTANT]
> **Landing Flap Choice & Reference Speeds (FSReborn QRH):**
> - **At MLW (~17,042–17,272 lb), Approach Flap 1 / Landing Flap 3:** $V_{REF}$ = **118 KIAS**, $V_{AC}$ = **121 KIAS**, $V_{FS}$ = **134 KIAS**.
> - **At MLW, Approach Flap 2 / Landing Flap FULL:** $V_{REF}$ = **117 KIAS**, $V_{AC}$ = **117 KIAS**, $V_{FS}$ = **134 KIAS**.
> - **At Heavy / Emergency MTOW Return (18,387–18,551 lb), Landing Flap 3:** $V_{REF}$ = **122 KIAS**, $V_{AC}$ = **125 KIAS**, $V_{FS}$ = **138 KIAS**.
> - **In Icing (`SWPS ICE SPEED` active), MLW, Landing Flap 3:** $V_{REF}$ = **127 KIAS**, $V_{FS}$ = **149 KIAS**.
> - **Pro Tip:** **Flap 3** is the preferred everyday landing setting in gusty winds or crosswinds—it gives crisper roll authority (with multi-function roll spoilers assisting above 30° yoke deflection) and far less floating tendency than Flap FULL!

### Step 7.3: Before Landing Checklist *(Complete by 1,000 ft AGL)*
1. **Landing Gear:** **DOWN — 3 GREEN** (and gear warning silent; note that selecting Flap 3 or FULL with gear up triggers an **unsilenceable** landing gear horn!).
2. **Flaps:** Set **`FLAP 3`** or **`FLAP FULL`** and verified on MFD (max altitude for flaps extended is **18,000 ft**).
3. **Speed Brakes:** Verified **CLOSED** (ground spoilers auto-arm automatically—no separate arming lever required!).
4. **Yaw Damper & Autopilot:** Disconnect **`AP`** and **`YD`** prior to flare (minimum AP disconnect per approach minima; keep `YD` OFF for landing so your rudder inputs aren't damped in crosswinds).
5. **Stabilized Approach Gate (1,000 ft IMC / 500 ft VMC):** On centerline, on glideslope, landing config set, airspeed between **$V_{REF}$ and $V_{REF} + 10\text{ KIAS}$**, sink rate $\le 1{,}000\text{ fpm}$. If unstable—**go around immediately**.

---

## Phase 8: Landing Technique & Coupled Go-Around

### Step 8.1: Touchdown & Rollout Without Thrust Reversers
Landing the Phenom 300E well is all about **speed discipline and trusting the trailing-link gear**:
1. **Cross the Threshold Exactly at $V_{REF}$:** Do not carry extra "granny knots." Because of the low wing and high-aspect-ratio aerodynamics, arriving just **5–10 knots fast in Flap FULL** creates huge ground-effect float that eats up 1,000+ feet of runway—dangerous in a jet with **no thrust reversers**!
2. **Power to `IDLE` at 50 ft AGL:** Smoothly close both thrust levers to **`IDLE`** as you pass 50 ft radio altitude.
3. **Modest Flare (2°–3° Pitch-Up):** Do *not* hold the Phenom off hunting for an airline "grease job." Check your sink rate gently at 20–30 ft AGL and fly the **trailing-link main landing gear** positively onto the touchdown zone—the trailing-link suspension pivots aft on contact to turn a firm touchdown into a silky rollout.
4. **Touchdown — Auto-Spoilers & Brake-by-Wire:**
   - The instant Weight-on-Wheels (WOW) triggers with thrust levers at `IDLE`, the **Ground Spoilers automatically snap open to 35° in ~1.2 seconds**, dumping wing lift and transferring the airplane's weight solidly onto the main tires.
   - Smoothly lower the nosewheel onto the runway (maximum demonstrated landing crosswind: **28 kt**; max tire ground speed: **182 kt**).
   - **Apply Smooth, Firm Toe Brakes** (or maximum braking on short fields). The **Brake Control Unit (BCU)** provides full **Anti-Skid** (active > 30 kt) and **Locked-Wheel Protection**, plus **Touchdown Protection** (even if your feet accidentally rested on the pedals during flare, the BCU holds off braking until wheel spin-up to prevent blowing a tire!).
   - Hold steady centerline with rudder pedals; avoid jabbing the brakes unevenly as you decelerate below 60 kt (and watch for subtle lateral tire scrub in MSFS 2024 ground physics).

> [!WARNING]
> **Why Speed Discipline Replaces Thrust Reversers:**
> Because the Phenom 300E has **no thrust reversers**, 100% of your runway stopping energy ($\frac{1}{2}mv^2$) must be absorbed by aerodynamic drag (the 35° ground spoilers) and friction in the main wheel brakes. Notice the **$v^2$** term: touching down just **15% too fast** increases your kinetic energy by **32%**, delays ground-spoiler deployment while you float down the runway, and dramatically raises the risk of a runway overrun—which is the exact physics that motivated Embraer to invent **ROAAS** for the 2020 Phenom 300E!

### Step 8.2: Coupled Go-Around Procedure *(If Balked or Unstable)*
The Phenom 300E features a crisp **Coupled Go-Around** mode built into the Prodigy Touch G3000:
1. **Press `TO/GA` Button** (located on the left thrust lever) — Flight Director commands go-around pitch (**8°** from Flap 3, **6°** from Flap FULL) and wings level (`GA` / `GA`) while maintaining autopilot coupling if engaged, or giving immediate FD guidance if hand-flying.
2. **Thrust Levers → `TO/GA` Detent:** Advancing thrust levers above 24° automatically stows ground spoilers (if you touched down on a balked landing) and arms **`ATR`** (green).
3. **Rotate & Retract One Flap Stage:** Pitch cleanly to **8° (Flap 3)** or **6° (Flap FULL)** and move Flaps **`3 → 1`** or **`FULL → 2`**.
4. **Positive Rate → `LDG GEAR` UP:** Confirm positive climb and retract gear.
5. **Climb at Minimum $V_{AC}$:** Hold at least **$V_{AC}$** (117–121 KIAS typical) until Acceleration Altitude, then retract flaps to `0`, pull thrust levers to **`CON/CLB`**, engage `YD` + `FLC`, and fly the published missed approach.

---

## Phase 9: After Landing, Cool-Down, Shutdown & Cabin Turnaround

### Step 9.1: After Landing Flow *(Clear of the Runway)*
1. **Flaps:** Retract to **`FLAP 0`** (note: Ground Spoilers automatically stow as you clear/taxi).
2. **External Lights:** **`LDG` Lights OFF**, **`STROBE` Lights OFF**, **`TAXI` Light ON**.
3. **Ice Protection & Heating:** Turn `ENG 1/2`, `WINGSTAB`, and `WSHLD 1/2` **OFF** (unless active ground icing requires engine anti-ice for taxi); verify `ADS PROBES` **AUTO**.
4. **Transponder:** Set per airport ground control requirements (`GND` / `STBY` as directed).
5. **Start 2-Minute Engine Cool-Down Clock:** The PW535E1 requires a **minimum of 2 minutes at `IDLE`** prior to shutdown to stabilize hot-section turbine disk and bearing temperatures. Usually your taxi from runway exit to the FBO ramp covers most of this—check your chronometer before pulling the stops!

### Step 9.2: Parking & Engine Shutdown
1. **Park & Set Brakes:** Taxi smoothly to your parking spot (or your custom **FSReborn FBO ramp**). Bring the jet to a gentle stop, confirm thrust levers at **`IDLE`**, and pull/lock the **Emergency / Parking Brake T-Handle** (`PARK BRAKE` illuminated).
2. **Verify 2-Minute Idle Cool-Down Elapsed:** Confirm at least **2 minutes** at idle since last high thrust.
3. **Heating & Ice Protection Final Check:** Confirm `WSHLD 1/2` **OFF**, `ADS PROBES` **AUTO**, and all `ICE PROTECTION` switches **OFF**.
4. **Shut Down Engines:**
   - Rotate **Engine #1** and **Engine #2 `START / STOP`** knobs to **`STOP`**. *(Note: As a safety interlock, FADEC will ignore `STOP` if the thrust lever is not in `IDLE`!)*
   - Watch $N_1$, $N_2$, and ITT spool down smoothly; once $N_1$ approaches zero, switch **`BEACON`** light **OFF** and turn **`TAXI` / `NAV`** lights **OFF**.
5. **Check MFD Status Pages:** Review oil levels, fuel remaining, and any maintenance advisories.
6. **Release Passengers:** Set `SIGNS / OUTLET` to **`OFF / ON`**, open the **Main Airstair Door** via the EFB/door handle, and disembark passengers (check your **FSReborn Passenger Satisfaction Score** and trip feedback!).

### Step 9.3: Leaving the Airplane & Post-Flight Turnaround *(Walk-Around)*
1. **Oxygen Supply:** **PULL** Oxygen Bottle Valve Handle to **CUTOUT**.
2. **Emergency Lights & Batteries:** Set `EMER LT` to **OFF** (prevents draining emergency battery packs overnight!), turn all remaining interior/exterior lights **OFF**, and switch **`BATT 1`** and **`BATT 2`** to **OFF**.
3. **Flight Control Locks:** Install **Gust Lock Pin** and **Lock Rudder Pedals**; install **Emergency Exit Locking Pin** if securing long-term.
4. **FSReborn Cabin Cleaning & Walk-Around Securing:**
   - Walk back through the cabin (or use the EFB Cabin page) to **clean up passenger trash and restock refreshments** so your Phenom 300E is spotless for the next charter.
   - Step outside (`Shift + C`) to place **wheel chocks**, insert **NLG/MLG safety pins**, and install **IASP/Pitot covers** and **engine plugs**—or press **FBO Park Aircraft** to tuck your jet safely inside your custom FBO hangar.

---

## Quick-Reference Sheet

### Power & Configuration Schedule (PW535E1 / Prodigy Touch G3000)

| Flight Phase | Thrust Lever / Detent | Target $N_1$ / ITT | Flaps | Gear & Spoilers | Target Airspeed |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **Ground Idle / Warm-Up** | `IDLE` (min 2 min) | ~25% $N_1$ / < 650 °C | `0` | Gear DN, SpdBrk CLOSED | Taxi 15–20 kt (8–10 kt turns) |
| **Takeoff** | `TO/GA` (`ATR` Green) | FADEC TO / Max **700 °C** (5 min) / **725 °C** (`TO-RSV`) | `1` (8°) or `2` (26°) | Gear DN → UP on pos. rate | Rotate $V_R$: **10.5°** (F1) / **8°** (F2); Climb $\ge V_2 + 10$ |
| **Climb** | `CON/CLB` | FADEC CLB / Max **680 °C** | `0` (clean) | Gear UP, `YD` ON | **225–250 KIAS** → **Mach 0.60–0.65** |
| **High-Speed Cruise** | `CRZ` band (`CSC` opt.) | Max **680 °C** | `0` | Gear UP, `YD` ON | Up to **$M_{MO}$ 0.80 (464 KTAS @ FL330)** |
| **Normal / Long-Range Cruise** | `CRZ` band (`CSC` opt.) | Max **680 °C** | `0` | Gear UP, `YD` ON | **M0.75–0.77 (435 KTAS)** / **M0.68–0.72 (375–400 KTAS)** |
| **Descent** | `IDLE` (or ~45–55% A-I) | Low ITT | `0` | Speedbrakes as req. (`Flap 0` only) | **M0.72–0.76** → **270–290 KIAS** → **$\le 250$ KIAS** < 10k ft |
| **Intermediate Approach** | Manual mod. (~45% $N_1$) | Green | `1` → `2` | Gear DN at 5–7 nm | **160–170 KIAS** (F1) → **140–150 KIAS** (F2) |
| **Final Approach** | Manual mod. (~42–46% $N_1$) | Green | `3` (Norm) or `FULL` | Gear DN (3 Green), `YD` OFF | **$V_{REF}$** (**117–122 KIAS** typical) |
| **Touchdown & Rollout** | **`IDLE` at 50 ft AGL** | Idle | `3` or `FULL` | Auto Ground Spoilers (35°) + Max Brakes | Touchdown $\le V_{REF}$; Max Tire **182 kt GS** |
| **Go-Around** | `TO/GA` btn + `TO/GA` detent | FADEC GA (`ATR` Green) | `3→1` or `FULL→2` | Gear UP on pos. rate | Rotate **8°** (F3) / **6°** (FULL); Climb $\ge V_{AC}$ |
| **Shutdown Cool-Down** | `IDLE` (min 2 min) | Stabilized idle | `0` | Parking Brake SET | 0 kt |

### Airspeed Limitations ($V$-Speeds)

| Speed Designation | Limit Value | Notes / Operating Condition |
|:--- |:--- |:--- |
| **$V_{MO}$** (Max Operating Speed) | **320 KIAS** | Sea level to **27,600 ft** (per AFM chart) |
| **$M_{MO}$** (Max Operating Mach) | **Mach 0.80** | Above **27,600 ft** (464 KTAS max cruise at FL330) |
| **$V_O$** (Operating Maneuvering) | **205 KIAS** | Maximum speed for full, abrupt single-axis control deflection |
| **$V_B$** (Turbulent Air Penetration) | **232 KIAS** / **Mach 0.65** | **232 KIAS** at or below 32,000 ft; **232 KIAS / M0.65** above 32,000 ft |
| **$V_{LO}$ / $V_{LE}$** (Landing Gear) | **250 KIAS** | Max landing gear operating (extend/retract) and extended speed |
| **$V_{FE}$ — Flap 1** (8°) | **180 KIAS** | Takeoff / initial approach; max flap altitude **18,000 ft** |
| **$V_{FE}$ — Flap 2** (26°) | **170 KIAS** | Short-field takeoff / approach for Flap FULL landing |
| **$V_{FE}$ — Flap 3** | **170 KIAS** | Standard landing flap (recommended for normal/gusty conditions) |
| **$V_{FE}$ — Flap FULL** | **160 KIAS** | Short-field landing flap |
| **$V_{MC}$** (Minimum Control Speed) | **99 KIAS** | Takeoff and Landing (both icing and non-icing conditions, PW535E1) |
| **$V_{REF}$** (MLW, Flap 3 / Flap FULL) | **118 KIAS** / **117 KIAS** | Reference at 17,042 lb ($V_{AC}$ 121 / 117; $V_{FS}$ 134 KIAS); **127 KIAS** in icing (Flap 3, $V_{FS}$ 149) |
| **Max Tire Ground Speed** | **182 kt** | Ground speed limit on takeoff and landing |

### Engine, Weight & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **PW535E1 Thrust (Static, SL, ISA+15 °C)** | — | Dual-channel FADEC | **3,478 lbf (15.47 kN)** per engine |
| **ITT — Starting / Transient** | — | 550–650 °C start peak | **765 °C** (5 sec start / 20 sec transient) |
| **ITT — Takeoff / Continuous** | — | $\le 680\,^\circ\text{C}$ climb/cruise | **725 °C** (Max TO) / **700 °C** (5 min TO) / **680 °C** (Cont.) |
| **Engine Oil Pressure** | **25 PSI** (Ground Idle) | **45–160 PSI** | **160 PSI** |
| **Engine Oil Temperature** | **10 °C** (for TO/normal op) | 40–115 °C | **132 °C** |
| **Ground Idle Warm-Up / Cool-Down** | **2 minutes** | At or near `IDLE` | Required before high thrust & before shutdown |
| **Certified Weights (MRW / MTOW / MLW / MZFW)** | — | — | **18,617 / 18,551 / 17,272 / 14,263 lb** |
| **Usable Fuel / Lateral Imbalance / Low Level** | **310 lb/tank** (`FUEL LO LEVEL`) | **5,353 lb (2,428 kg)** total | **220 lb** max lateral imbalance (`FUEL IMBALANCE`) |
| **Fuel Temperature** | **$-37\,^\circ\text{C}$** | — | **$52\,^\circ\text{C}$** (Ground) / **$80\,^\circ\text{C}$** (Flight) |
| **Electrical (28V DC, 2x 400 A Starter-Gens)** | **24.0 V** start / **23.5 V** `ELEC EMER` | **28.0 V DC** | **330 A** (Ground) / **390 A** (Flight); **45 min** max battery endurance |
| **Hydraulic System (Dual EDPs, 1.3 gal Res.)** | — | **3,000 PSI** nominal | **6 applications** on Emergency/Parking Brake accumulator |
| **Cabin Pressurization Differential** | **$-0.3\text{ psid}$** | **9.4 psid** (6,600 ft @ FL450) | **9.6 psid** relief / **0.2 psid** max TO & LDG |
| **Service Ceiling / Max Flap Altitude** | — | FL390–FL450 | **45,000 ft** / **18,000 ft** flaps extended |
| **Structural Load Factor Limits** | **$-1.00g$** (F0) / **$0.00g$** (Flaps) | $+1.0g$ | **$+3.00g$** (Flaps 0) / **$+2.00g$** (Flaps Down) |
| **Demonstrated Crosswind / Minimum Crew** | **1 Pilot** (single-pilot certified) | — | **25 kt** Takeoff / **28 kt** Landing |
