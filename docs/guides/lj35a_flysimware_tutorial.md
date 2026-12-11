# Gates Learjet 35A (LJ35A) Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the Flysimware Learjet 35A (MSFS 2020 & Native MSFS 2024 v0.4.1 TrueSim)

Welcome to the left seat of the **Gates Learjet 35A (LJ35A)**—the iconic *"civilian fighter jet"* that married a Swiss ground-attack fighter wing to twin geared turbofans and became the best-selling Learjet in history. Powered by two aft-fuselage-mounted **Garrett / Honeywell TFE731-2-2B** geared turbofans rated at **3,500 lbf (15.57 kN)** of takeoff thrust each (flat-rated to **72 °F / 22 °C**), the Learjet 35A climbs at **4,340–4,525 fpm** at sea level (and easily exceeds **6,000 fpm** light), cruises up to **$M_{MO}$ = Mach 0.81** (**451–471 KTAS**), and climbs straight over weather to **FL450 (45,000 ft)** inside a **9.4 psid** pressurized cabin.

What makes the Learjet 35A mechanically and operationally distinctive is its unvarnished, hands-on analog jet engineering. Five fuel tanks—signature **wingtip pods**, **integral wing cells**, and an **aft fuselage bladder tank** holding **6,238 lb (931 US gal)**—demand active pilot fuel management via motive-flow **jet pumps**, **standby pumps**, **crossflow**, and **fuselage-to-wing transfer** to protect center-of-gravity (CG) limits and wing-spar bending loads. Its **Century III / Softflite** wing uses **manual cable-driven primary flight controls** backed by **spoilerons** for roll augmentation, **Mach Trim** against high-speed tuck, **Dual Yaw Dampers** to tame swept-wing and tip-tank Dutch roll above **FL250**, and a **Stick Shaker / Stick Pusher** stall-barrier system. A **1,500 PSI** hydraulic system with an accumulator drives landing gear, flaps (`0° / 8° / 20° / 40°`), speedbrakes, wheel brakes with anti-skid, and **Dee Howard TR-4000** clamshell thrust reversers (supplemented on equipped airframes by an emergency tail **drag chute**), while the **Jet FC-200 / FC-530** autopilot handles three-axis cruise and coupled approaches with classic steam-gauge precision.

The **Flysimware Learjet 35A**—for both **MSFS 2020** and the ground-up **Native MSFS 2024 (v0.4.1 TrueSim)** rebuild—captures this jet at study-level fidelity. The Native MSFS 2024 TrueSim architecture introduces MSFS 2024's **Modern Hydraulic System V2** (including hydraulic-valve and accumulator logic for brakes, parking brake, and Dee Howard TR-4000 thrust reversers), **Modern Electrical System** backed by **179 working circuit breakers**, **Modern Fuel System**, a custom **Pneumatic System**, **EA1 Design Activation & Computational Fluid Dynamics (CFD)** aerodynamics, a **Boris Audio Works** Wwise engine soundset with headset audio filtering, six physical airframe variants (**Corporate Passenger, Cargo, and Medevac**, each in **Standard Tip Tanks** or **Long-Range Tip Tanks + Ventral Fin**), interactive walk-around covers/chocks, **Sim Update 7 (SU7) thrust reverser failures** and Free Flight wear/failures, and a rebuilt **EFB Tablet** integrated into the MSFS 2024 tablet with hot-swappable avionics (**dual PMS50 GTN 750-650**, **TDS GTN 750Xi-650Xi**, or **Working Title GNS 530-430**), live Fuel & Pneumatics schematics, and integrated Takeoff & Approach performance calculators.

This manual walks you from a completely **Cold & Dark** ramp inspection all the way through **engine start, taxi, before-takeoff systems tests, fighter-like takeoff, climb to FL450, Mach 0.81 cruise and five-tank fuel transfer, energy-managed descent, precision landing with Dee Howard reversers, and shutdown**. Every step tells you **where the control lives in the cockpit** and **how the real Learjet 35A works** to justify the procedure.

---

## 0. Before You Fly: Flysimware Orientation, Variants & Hardware Setup

### Airspeed Units, Dual-Tier $V_{MO}$ & Instrument Quirks

> [!IMPORTANT]
> **Airspeed Units & Two-Step Barber Pole:** All cockpit airspeed indicators read in **Knots Indicated Airspeed (KIAS)** and **Mach**. Unlike most light jets with a single $V_{MO}$, the Learjet 35A uses a **two-step Maximum Operating Speed ($V_{MO}$)** schedule: **300 KIAS** from sea level up to **8,000 ft**, jumping to **350 KIAS** above **8,000 ft**, and transitioning to **$M_{MO}$ = Mach 0.81** at the Mach crossover (~**FL240–FL250**). If additional fuselage fuel above MZFW cannot be transferred into the wings, $V_{MO}$ is restricted to **325 KIAS**. Never confuse indicated airspeed (KIAS) with true airspeed (KTAS) or the **182 kt ground speed** main-tire spin limit.

> [!NOTE]
> **Autopilot Pedigree (`FC-200` / `FC-530`) & Oil Pressure AC Power Quirk:** Classic Learjet 35As ship with the **Jet Electronics FC-200** autopilot/flight director (`ENG`, `HDG`, `NAV`, `BLC` / back-course, `GS`, `SPD`, `MACH`, `VS`, `ALT HLD`, `ALT SEL`, `LVL`, `½ BNK`, `SOFT RIDE`), while late serial numbers and Flysimware's flight deck pair those core FC-200 modes with **FC-530** panel logic (`LRN` GPS capture light, `FNL` final-approach gain scheduling below 1,000 ft AGL, and integrated altitude preselector). Also note a famous real-world Learjet 35A quirk faithfully modeled by Flysimware: the **Engine Oil Pressure gauges require 115V AC power**—if both Static Inverters are `OFF`, oil pressure reads **zero** even on a healthy running engine!

### Flysimware TrueSim EFB & Hardware Configuration

> [!TIP]
> **Flysimware MSFS 2020 & Native MSFS 2024 (v0.4.1 TrueSim) Setup Notes:**
> - **Rebuilt EFB Tablet & Hot-Swappable Avionics:** Open the **EFB Tablet** (integrated into the native MSFS 2024 tablet or cockpit tablet mount) to swap live—without restarting the flight in v0.4.1+—between **Working Title GNS 530 + GNS 430** (included), **PMS50 GTN 750 + GTN 650** (freeware/payware), or **TDS GTN 750Xi + GTN 650Xi** (payware). The EFB also hosts your **Live Fuel** diagram (with realistic wingtip refueling), **Live Pneumatics** diagram, **Takeoff & Approach Speed Calculators**, **Free Flight Failures & Wear** (including SU7 thrust reverser faults), **Payload/Variants**, and **Ground Services** (GPU, chocks, covers, fuel truck, and aircraft wash).
> - **Throttle & Dee Howard TR-4000 Reverser Hardware Lockout:** Beginning with TrueSim WASM throttle logic (v0.3.3–v0.4.1), the **Dee Howard TR-4000** thrust reversers enforce real-world **hydraulic pressure, electrical arming, and mechanical throttle-lever lockout** for *both* mouse and hardware throttle quadrants. You can no longer command reverse thrust with hardware levers unless `T/R ARM` switches are **ON**, hydraulic pressure is available, and weight-on-wheels (squat switch) is active. Use Flysimware's **EFB Hardware Binding Manager** to map your physical throttle idle/cutoff stops and reverse detent cleanly.
> - **Nosewheel Steering (`STEER LOCK`) & Rudder Sensitivity:** The Learjet 35A steers through the **rudder pedals** when `STEER LOCK` is engaged (active up to **45 kt GS**). It is brisk and sensitive on narrow taxiways; dial in mild rudder-axis curvature/sensitivity if you find yourself weaving on the centerline, and **disengage `STEER LOCK`** above 45 kt or rely on aerodynamic rudder authority during the takeoff roll.
> - **Boris Audio Works & Headset Filter:** Toggle the **Headset Audio Filter** (via the cockpit headset clickspot or EFB audio option) to attenuate high-frequency TFE731 geared-fan whine and cabin airflow noise during long cruise legs at FL450, or remove the headset to hear the full roar of the twin geared turbofans and cockpit switches.
> - **Save State & Persistent Wear:** Toggle state saving and failure wear rates in the EFB. If you use **MSFS 2024 Career Mode** (Marketplace edition) or Free Flight persistence, inspect brake wear, hydraulic status, and popped circuit breakers before every departure.

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nWalk-Around, 5-Tank Fuel\n179 CBs & Power-Up"] --> B["2. Engine Start\nR #2 then L #1\n15% N2 Fuel, <= 860 C ITT"]
    B --> C["3. After Start & Taxi\nInverters, Aux Hyd OFF\nSTEER LOCK <= 45 kt"]
    C --> D["4. Run-Up & Tests\nStall Shaker/Pusher\nMach Trim, Spoilers, Flaps 8"]
    D --> E["5. Takeoff\nT/O N1, Rotate VR\nGear Up, Flaps 0, 250 KIAS"]
    E --> F["6. Climb & Cruise\n250 KIAS / M0.74 to FL450\nTip Burn -> Fuselage Transfer"]
    F --> G["7. Descent & Approach\n3:1 TOD, Spoilers as Req\nFlaps 8->20->40, VREF"]
    G --> H["8. Landing\nYD OFF in Flare, Idle\nSpoilers + TR-4000 to 60 kt"]
    H --> I["9. Shutdown & Secure\n2-Min Idle Cool-Down\nCutoff, Batteries, Covers"]
```

---

## Phase 1: Cold & Dark — Preflight Planning, Walk-Around & Cockpit Power-Up

The Learjet 35A cockpit is a classic 1970s/1980s analog flight deck organized cleanly by function: **Main Instrument Panel** (dual flight instruments, center engine stack, warning annunciators), **Glareshield** (Master Warning/Caution, Stall lights, Fire T-Handles, Autopilot annunciators), **Pilot & Copilot Lower Switch Panels** (electrical, hydraulic, anti-ice, lighting, pressurization, air conditioning), **Center Pedestal** (Thrust Levers, `T/R` levers, **Jet FC-200 / FC-530 Autopilot Console**, **Fuel Control Panel**, trim switches, flap & spoiler levers, parking brake), and **Left/Right Sidewall Circuit Breaker Panels** (all **179 working breakers** in MSFS 2024 TrueSim).

### Step 1.1: Pre-Flight Planning, Variants & Five-Tank Fuel Loading
1. **Select Airframe Variant & Loadout:** Choose among Flysimware's six configurations (**Corporate Passenger**, **Cargo**, or **Medevac**, paired with **Standard Tip Tanks** or **Long-Range Tip Tanks + Ventral Fin**).
2. **Verify Certified Weight & Fuel Envelope (Standard LJ35A):**
   - **Maximum Ramp Weight (MRW):** **18,500 lb (8,391 kg)**
   - **Maximum Takeoff Weight (MTOW):** **18,300 lb (8,301 kg)**
   - **Maximum Landing Weight (MLW):** **15,300 lb (6,940 kg)**
   - **Maximum Zero Fuel Weight (MZFW):** **13,500 lb (6,124 kg)** standard *(up to **14,000 lb** Zero Wing & Tip Fuel Weight when carrying up to 500 lb of fuselage fuel per AFM supplement)*
   - **Maximum Usable Fuel:** **6,238 lb (931 US gal / 3,524 L)** across **5 tanks** (at 6.7 lb/gal):
     - **Left & Right Wingtip Tanks:** ~**175 US gal (~1,173 lb)** each (~**2,345 lb** combined)
     - **Left & Right Integral Wing Tanks:** ~**190.5 US gal (~1,276 lb)** each (~**2,553 lb** combined)
     - **Aft Fuselage Bladder Tank:** ~**200 US gal (~1,340 lb)**
3. **Load Fuel & Payload via EFB Live Fuel Page:** Set passengers/cargo and target block fuel in the **EFB Tablet**. Remember Learjet loading order: **fill Wing & Tip tanks first**, and only add **Fuselage Tank** fuel when the mission requires more than ~4,900 lb of fuel. Ensure Left and Right wing/tip loads are symmetrical within **200 lb** (ideally within **50 lb** on the ramp) and verify your planned **landing tip-tank fuel** will be at or below **925 lb total (~138 US gal combined)**.

> [!WARNING]
> **Wingtip Refueling Asymmetry & Tip-Strike Physics:** On the real Learjet 35A, all fuel enters from ground level through caps atop the **wingtip tanks** and flows inboard by gravity into the wings. Refueling one tip tank completely while the opposite side is empty can generate enough rolling moment to drop the heavy wingtip onto the asphalt! Always refuel symmetrically through the **EFB Live Fuel** interface, and never plan to land with more than **925 lb total** remaining in the tip tanks or touchdown loads will overstress the outer wing spars.

### Step 1.2: External Walk-Around *(MSFS 2024 Walk-Around Mode / EFB Ground Objects)*
Before energizing the aircraft, walk clockwise around the jet (or manage ground equipment via the EFB):
1. **Nose & Avionics Bay:** Remove **Pitot Tube covers** (left/right) and verify static ports and dual **Angle-of-Attack (AOA) vanes** are unobstructed and move freely. Confirm **Nose Landing Gear (NLG)** tire condition, chine clearance (minimum **0.75 in / 19 mm** above ground on the real jet to deflect standing water away from aft engine intakes), and remove **NLG chocks**.
2. **Right Wing & Tip Tank:** Inspect the **Century III** cambered leading edge, **Softflite** boundary-layer energizers (vortex generators), stall fence, and stall strip—confirm completely free of frost, snow, or ice. Verify the **Right Tip Tank** fuel cap is latched, nav/strobe lens clear, aileron + trim tab free, **single-slotted Fowler flap** and **spoileron** clean, and right **Main Landing Gear (MLG)** chocks removed with tires/brakes in good wear condition.
3. **Aft Nacelles, Engines & T-Tail:** Remove **Engine Intake Covers** and exhaust plugs from both **TFE731-2-2B** nacelles. Inspect front geared fan blades (rotate gently if checking—never force a stiff fan) and verify **Dee Howard TR-4000** clamshell thrust reverser buckets are stowed flush. Inspect the **T-tail** vertical fin, rudder, horizontal stabilizer, elevator, ventral fin (if Long-Range variant), and optional **drag chute** compartment door closed/latched.
4. **Left Wing & Clamshell Airstair Door:** Sweep down the left wing (leading edge, left **MLG chocks**, tip tank cap, spoileron, flap, aileron). Confirm the two-piece **clamshell cabin door** seals cleanly once aboard—on the Learjet 35A, the upper door swings up and the lower airstair folds down; both must latch completely so the `CABIN DOOR` annunciator extinguishes.

### Step 1.3: Preliminary Cockpit Safety Sweep (Power Off)
1. **Sidewall Circuit Breaker Panels (Left & Right):** Scan all **179 circuit breakers**—confirm all required breakers are **IN** (flush).
2. **Center Pedestal:**
   - **Parking Brake Handle:** **SET** (pull and lock; note in MSFS 2024 v0.4.1 Hydraulic V2, the parking brake requires brake hydraulic pressure to hold—if pressure has bled down overnight, you will recharge it with the Aux Hydraulic Pump in Step 1.4).
   - **Thrust Levers:** **CUTOFF** (aft of idle detent latches).
   - **Thrust Reverser Arm Switches (`T/R ARM`):** **OFF**.
   - **Flap Lever:** **UP (0°)**; **Spoiler Switch:** **RET (Retracted)**.
   - **Landing Gear Handle (Lower Instrument Panel):** **DN**.
   - **Fuel Control Panel:** `L/R STBY PUMPS` **OFF**, `X-FLOW` **OFF**, `FUS TRANS` **OFF**, `JET PUMP` switches **ON** (normal).
3. **Pilot & Copilot Lower Switch Panels:**
   - `BAT 1` & `BAT 2` Switches: **OFF**; `GEN 1` & `GEN 2` (`START-GEN`): **OFF**.
   - `PRI INV` & `SEC INV` (Static Inverters): **OFF**; `AVIONICS MASTER`: **OFF**.
   - `AUX HYD PUMP`: **OFF**; `ANTI-SKID`: **ON**; `CABIN AIR` / `BLEED AIR` / `AIR COND`: **OFF**; `ANTI-ICE` switches: **OFF**; `ENG CMPTR` (`L` & `R`): **ON** (guarded/normal); `ENG SYNC`: **OFF**.
   - **Emergency Battery (`EMER BATT`):** **OFF** (ready to test).
   - **Oxygen Supply Valve:** **ON** (verify bottle pressure **1,550–1,850 PSI** on the Oxygen Pressure gauge).

### Step 1.4: Electrical Power-Up, Hydraulic Pre-Charge & Pre-Start Tests
1. **Emergency Battery Check:** Set **`EMER BATT`** to **`STBY`** (or `ON` briefly to confirm standby attitude gyro erection and backup altimeter illumination, then set to **`STBY`**—amber `EMER PWR` annunciator extinguishes when main buses come online).
2. **Main Batteries & Voltage Check:** Flip **`BAT 1`** and **`BAT 2`** **ON** (Pilot Switch Panel). Verify **DC Voltmeter** shows at least **24.0 V** on each battery (minimum for a battery start; check battery temperature normal, well below the **140 °F / 160 °F** thermal-runaway warnings).
3. **GPU Connection (Recommended):** Connect the **Ground Power Unit (GPU)** via the **EFB Tablet** (`28 V DC`, regulated **1,100 A max**). Verify external power online on the DC voltmeter (~**28.0–28.5 V**).
4. **Static Inverters (115V 400 Hz AC):** Switch **`PRI INV`** and **`SEC INV`** **ON** (or select Primary with Secondary ready per checklist). Verify `PRI INV` / `SEC INV` annunciators extinguish and AC voltmeter reads in the green arc (**115 V AC**).
   - *Verify both Engine Oil Pressure needles are alive and reading 0 PSI (no `OFF` flags).*
5. **Hydraulic Pressure & Parking Brake Check (Hydraulic System V2):** Check the **Hydraulic Pressure** gauge (Center Instrument Panel). If below **1,000 PSI**, switch **`AUX HYD PUMP`** **ON** until pressure builds to **1,500 PSI** (accumulator charged), confirm **Parking Brake** holds firmly, then switch **`AUX HYD PUMP`** **OFF** *(strict duty cycle: **3 minutes ON, then 20 minutes OFF** to prevent electric motor overheat)*.
6. **Annunciator, Fire & Fuel System Tests:**
   - Press **`ANNUNCIATOR TEST`** to verify all glareshield warning/caution bulbs illuminate; confirm `CABIN DOOR` is **OUT** once the cabin door is closed and locked.
   - Rotate the **Rotary Test Switch** (Center/Lower Panel) through **`FIRE DET`** (confirm `L/R ENG FIRE` T-Handles illuminate and fire bell sounds; verify Halon fire bottle pressure **600 PSI** at 70 °F), **`GEAR`** (verify 3 green `LOCKED DN` lights and gear horn), **`CABIN ALT`** (confirm cabin altitude warning horn sounds), and **`OVERSPEED`** (confirm overspeed clacker/horn sounds).
   - **Fuel Pump & Crossflow Check:** Briefly toggle `L STBY PUMP` **ON** (confirm `L FUEL PRESS` light extinguishes), then **OFF**; repeat for `R STBY PUMP`; briefly toggle `X-FLOW` **ON** (`X-FLOW` light illuminates), then **OFF**. Confirm `L/R JET PUMPS` **ON**.
7. **Avionics & Flight Plan Setup:** Switch **`AVIONICS MASTER`** **ON**. Program your route, SID, and cruise flight level into your selected GPS (**PMS50 GTN 750/650**, **TDS GTN 750Xi/650Xi**, or **WT GNS 530/430**). Set **Altimeters** to local QNH, set initial **Altitude Preselector** to cleared departure altitude, set **Transponder** to `STBY`, and turn **`NAV`** and red **`BEACON`** lights **ON**.

> [!NOTE]
> **Why Both Static Inverters Matter Before Engine Start:** On the Learjet 35A, 28V DC powers the starters, fuel pumps, and lighting, but critical analog instruments—including the **Engine Oil Pressure gauges**, **N2/N1 synchros**, **Autopilot / Flight Director**, and **Mach Trim**—rely on **115V 400 Hz AC** from the Primary and Secondary Static Inverters. Starting an engine with inverters off leaves you completely blind to oil pressure during the most critical 10 seconds of light-off!

---

## Phase 2: Engine Start — Twin Garrett TFE731-2-2B Geared Turbofans

The **TFE731-2-2B** is a two-spool geared turbofan: a high-pressure core (**$N_2$**, 1-stage centrifugal compressor driven by a 1-stage axial HP turbine) drives the accessory gearbox and starts first; its exhaust spins a 3-stage axial LP turbine connected to a 4-stage axial LP compressor (**$N_1$**) and—through a **planetary reduction gearbox**—the front fan. Because the fan turns through a gearbox, verify smooth **$N_1$ rotation** on every start!

### Step 2.1: Pre-Start Checklist
1. **Cabin Door:** Closed, locked, `CABIN DOOR` annunciator **OUT**.
2. **Parking Brake:** **SET** (hydraulic pressure ≥ 1,000–1,500 PSI).
3. **`ENG CMPTR` (L & R):** **ON** (Electronic Engine Computers active for fuel scheduling and surge bleed control).
4. **`AIR COND` / `CABIN AIR` / `BLEED AIR`:** **OFF** (minimizes electrical and pneumatic load during cranking).
5. **Thrust Levers:** **CUTOFF**; **`T/R ARM`:** **OFF**.
6. **Ramp Area:** Clear; **`BEACON`:** **ON**.

### Step 2.2: Starting Right Engine (#2) First, Then Left Engine (#1)
Always start the **Right Engine (#2) first**—the clamshell cabin door and GPU receptacle live on the **left** side, so starting #2 keeps intake suction and jet blast away from ground personnel and lets you bring a generator online before disconnecting the GPU if starting on batteries.

1. **Right Standby Fuel Pump:** Switch **`R STBY PUMP`** **ON** (or confirm `AUTO`/boost pressure; `R FUEL PRESS` annunciator extinguishes).
2. **Engage Starter (Right Engine):** Move the **`R START-GEN`** switch (Pilot Switch Panel) to **`START`** (momentary/latching start position). Confirm `R START` / `R AIR IGN` indications active and DC amps spike normally.
3. **Monitor Core Spool-Up ($N_2$) & Fan Rotation ($N_1$):**
   - Watch **`R N2`** climb smoothly through **10%–15%**.
   - Confirm positive **`R N1`** rotation (proves the planetary fan gearbox is free and unseized!).
4. **Introduce Fuel (`CUTOFF` → `IDLE`):** At **15% $N_2$** (acceptable window 10%–15% $N_2$), lift the **Right Thrust Lever** latch and advance smoothly from **`CUTOFF`** to **`IDLE`**.
5. **Monitor Light-Off & Acceleration (Hands on Thrust Lever!):**
   - **Fuel Flow:** Increases steadily (~150–250 PPH initial).
   - **ITT:** Expect light-off within **10 seconds** (normal start peak **550–700 °C**; strict **860 °C** starting redline!).
   - **Oil Pressure:** Must show positive rise within **10 seconds** of light-off, climbing above **23 PSI** (`OIL PRESS` annunciator extinguishes above **30 PSI**; normal idle **35–48 PSI**).
6. **Starter Cutout & Stabilization:** At **45%–50% $N_2$**, the starter and igniters automatically disengage (`START` / `IGN` lights extinguish). Return **`R START-GEN`** switch to **`OFF`** (briefly check stabilization), then switch **`R STBY PUMP`** **OFF** (confirm engine-driven pump + motive-flow jet pump maintain fuel pressure with `R FUEL PRESS` **OUT**).
   - **Normal Ground Idle:** **~24–28% $N_1$**, **~56–60% $N_2$**, **ITT ~400–520 °C**, **Oil Pressure 35–48 PSI**.
7. **Bring Right Generator Online (if Battery Start) / Disconnect GPU Later:** If starting on GPU, leave `R GEN` **OFF** until both engines are running and the GPU is disconnected (preventing GPU/generator paralleling transients), or per SOP bring `R GEN` **ON** after GPU disconnect. If performing a **battery-only start**, turn **`R GEN`** **ON** now to recharge the batteries and assist the Left start!
8. **Start Left Engine (#1):** Repeat Steps 1–6 on the **Left Engine (#1)**: `L STBY PUMP` **ON** → `L START-GEN` to **`START`** → at **15% $N_2$** with positive **$N_1$**, advance **Left Thrust Lever** **`CUTOFF` → `IDLE`** → verify ITT **≤ 860 °C**, Oil Pressure rising within 10 seconds, starter cutout at **45%–50% $N_2$** → `L STBY PUMP` **OFF**.

> [!CAUTION]
> **Abort Start Immediately (`Thrust Lever → CUTOFF`, `START-GEN → OFF`) If:**
> - **ITT** climbs rapidly toward **860 °C** (hot start).
> - **No ITT rise** within **10 seconds** of moving the thrust lever to `IDLE` (no light-off / wet start—motor the engine with starter only for 15–20 seconds after cutoff to clear pooled kerosene!).
> - **No Oil Pressure** indication within **10 seconds** of light-off.
> - **$N_2$ stagnates** below **45%** while ITT climbs (hung start) or **$N_1$ fails to rotate** by idle.
> - Respect starter duty cycles (**30 sec ON / 60 sec OFF**, max 3 cycles then 15–30 min cool-down) to avoid cooking the starter-generator brushes.

---

## Phase 3: After Start, Systems Online & Taxi

### Step 3.1: Electrical Transition, Hydraulics & Environmental Setup
1. **Disconnect GPU:** Use the **EFB Tablet** to disconnect and remove the **GPU**.
2. **Generators Online:** Switch **`L GEN`** and **`R GEN`** to **`GEN` (ON)**. Confirm both `L/R GEN` amber annunciators extinguish, DC voltage regulates cleanly to **28.0–28.5 V**, and generator loads balance evenly (ground limit: **320 A max** per generator; flight limit: **400 A max**).
3. **Engine-Driven Hydraulics:** Confirm Hydraulic Pressure holds steady at **1,500–1,550 PSI** with `AUX HYD PUMP` **OFF** and `HYD PRESS` annunciator **OUT**.
4. **Pressurization & Bleed Air:**
   - Switch **`L BLEED AIR`** and **`R BLEED AIR`** **ON** (`NORM`), and **`CABIN AIR`** **ON** (verify pneumatic flow on the **EFB Live Pneumatics** page!).
   - Set **Pressurization Controller** (Copilot Lower Panel) to **`AUTO`**, dial **Landing Field Elevation** (or **Cruise Altitude + 500 ft** on classic manual-rate controllers; verify cabin rate knob centered for ~300–500 fpm climb schedule).
   - Set **Cabin Temperature** (`AUTO` / desired comfort setting); switch **Freon Air Conditioning** `ON` only if needed on hot ramps (turn `OFF` for takeoff).
5. **Warm-Up Check:** Allow engines to stabilize at idle for **at least 2 minutes** (or **3+ minutes** in sub-zero temperatures below −25 °C) until **Oil Temperature** climbs cleanly into the green arc (**≥ 10 °C** before takeoff).
6. **Avionics, Altimeters & Flight Director:** Confirm GPS flight plan active, HSI/CDI slaved, **V-speeds** computed via the **EFB Takeoff Calculator** and airspeed bugs set on the Airspeed Indicator, and **`N1` Takeoff Target** calculated for field elevation and OAT.

### Step 3.2: Taxi & Nosewheel Steering (`STEER LOCK`)
1. **Lights & Clearance:** Switch **`TAXI`** light **ON** (retractable landing/taxi lights on lower switch panel), verify **`ANTI-SKID`** **ON**, and obtain taxi clearance.
2. **Engage Nosewheel Steering:** Verify **`STEER LOCK`** is **ENGAGED** (Pedestal / Yoke switch; green/amber steering indication active per panel). Release the **Parking Brake**.
3. **Brake & Steering Check:** Advance thrust levers gently (**~35–40% $N_1$** breakaway; idle thrust often rolls a light 35A on flat pavement!). Immediately test **toe brakes** (both sides) and **rudder-pedal nosewheel steering**.
4. **Taxi Speed & Brake Energy Discipline:** Keep taxi speeds below **20–25 kt** on straightaways and **10 kt** in turns. Never exceed **45 kt GS** with `STEER LOCK` engaged (or **10 kt GS** if two anti-skid lights are inoperative). Use brief, firm brake applications rather than riding the brakes continuously—hot carbon/steel brakes drastically increase reject-takeoff stopping distance and accelerate MSFS 2024 brake wear!

> [!NOTE]
> **How `STEER LOCK` Works on the Learjet 35A:** Unlike airliners with a separate side-console steering tiller, the Learjet 35A couples an electro-hydraulic nosewheel steering actuator directly to the **rudder pedals** when `STEER LOCK` is active. It gives crisp ground authority up to **45 kt GS**, and automatically locks out (or must be switched off) at high runway speeds so a small rudder correction during a crosswind takeoff doesn't jerk the nose tire sideways at 120 knots!

---

## Phase 4: Before Takeoff — Flight Controls, Stall Pusher & Mach Trim Checks

The Learjet 35A has no traditional piston "run-up," but its **high-altitude, swept-wing flight-control and stall-protection checks** are sacred. Perform them completely at the run-up pad or holding short of the runway.

### Step 4.1: Flight Controls, Flaps, Spoilers & Trim Verification
1. **Flight Controls:** Cycle yoke and rudder pedals **Free and Correct**—confirm smooth cable travel on ailerons, elevator, and rudder, and verify **spoileron roll-assist** deflects upward symmetrically on the down-going wing during large aileron deflections.
2. **Spoilers / Speedbrakes:** Extend **`SPOILER`** switch (Center Pedestal) to **`EXT`**—verify white/amber `SPOILER EXT` light illuminates and visually confirm both wing spoiler panels pop up evenly. Return to **`RET`** and verify light extinguishes.
3. **Flaps:** Cycle flaps **`0° → 20° → 40°`** (confirm smooth hydraulic transit and indicator match), then retract to your planned takeoff setting:
   - **Flaps `8°`:** Standard takeoff configuration for most runways (best climb gradient and lower drag).
   - **Flaps `20°`:** Short-field / heavy takeoff configuration (lowers $V_R$ by ~6–7 kt—e.g. from ~144 KIAS to ~137 KIAS at 18,300 lb ISA SL).
4. **Pitch Trim & Takeoff Trim Band:** Test **Primary Pitch Trim** (control-wheel dual-element arm + barrel switch) and **Secondary Pitch Trim** (pedestal switch—runs at ½ speed of primary), verifying the **Master Switch (MSW)** on the yoke immediately stops trim motion. Set **Pitch Trim** cleanly inside the **green `T.O.` band** (confirm `T.O. TRIM` warning light is **OUT**), and confirm **Aileron & Rudder Trim** centered at **0**.

### Step 4.2: Mandatory Learjet Protection Tests (Stall, Mach Trim, Yaw Dampers & Reversers)
1. **Stall Warning, Stick Shaker & Stick Pusher Test:**
   - Ensure **Stall Warning switches (`L STALL` & `R STALL`)** are **ON** (Lower Panel).
   - Rotate/press the **Stall Test** (`L` then `R`, or `STALL TEST` on rotary test switch): watch the **AOA indicator** sweep smoothly from green through yellow into the red band, confirm the **Stick Shaker** rattles the control column and red `STALL` glareshield lights flash, and—when testing both channels—verify the **Stick Pusher** drives the yoke briskly forward! Release test and confirm AOA needles return to green/yellow.
2. **Mach Trim & Overspeed Test:**
   - Switch **`MACH TRIM`** **ON** (verify `MACH TRIM` annunciator **OUT**).
   - Run the **Mach Trim / Overspeed Test**: confirm the overspeed clacker/horn sounds and `MACH TRIM` light tests cleanly, then release and verify horn stops and `MACH TRIM` light extinguishes.
3. **Dual Yaw Dampers Test:**
   - Engage **`PRI YD`** (Primary Yaw Damper) and verify `PRI` active, then disengage; engage **`SEC YD`** (Secondary Yaw Damper) and verify active, then **disengage both** (or leave `PRI YD` ready to engage immediately after liftoff per SOP—never take off with autopilot servos engaged).
4. **Dee Howard TR-4000 Thrust Reverser Preflight Check:**
   - Switch **`T/R ARM`** switches **ON** (verify `ARM` lights illuminate).
   - Briefly lift reverse levers (at idle) to confirm `UNLOCK` / `DEPLOY` lights illuminate cleanly and hydraulic pressure dips slightly then recovers to **1,500 PSI**; stow reversers (`DEPLOY` & `UNLOCK` lights **OUT**), and keep **`T/R ARM`** **ON** for takeoff (armed for rejected takeoff).
5. **Final Line-Up Items (Entering the Runway):**
   - **`ENG SYNC`:** **OFF** *(mandatory for takeoff—amber `ENG SYNC` light must be OUT)*.
   - **`PITOT HEAT` (L & R) & `STALL VANE HEAT`:** **ON**; **`WINDSHIELD HEAT`:** **ON** (or `LOW` as required); **`NAC HEAT` / `WING-STAB ANTI-ICE`:** **AS REQUIRED** *(ON if OAT ≤ +10 °C with visible moisture)*.
   - **`AIR IGN` (Continuous Ignition):** **ON** for takeoff in heavy rain, standing water, or icing; **OFF** (auto-start only) on dry runways.
   - **`FREON AIR COND`:** **OFF**; **`CABIN AIR`:** **ON**.
   - **Landing & Strobe Lights:** **ON**; **Transponder:** **`ALT` (Mode C / TA-RA)**.
   - **Flight Director:** Set initial takeoff pitch (~10°–12° nose-up) and heading bug aligned with runway heading.

> [!WARNING]
> **Why You NEVER Skip the Stick Pusher & Dual Yaw Damper Checks:** The Learjet 35A's high **T-tail** sits directly above the wing wake. If the wing stalls deeply at high angle of attack, turbulent low-energy wake blankets the horizontal stabilizer (**deep stall / super-stall**), robbing the elevator of pitch-down recovery authority. The **Stick Pusher** physically shoves the yoke forward *before* the wing ever reaches deep-stall angle of attack—so verifying both AOA channels before every flight is non-negotiable.

---

## Phase 5: Takeoff & Initial Climb — The "Civilian Fighter Jet" Launch

The Learjet 35A accelerates with startling authority—a light 35A leaps off the runway like a T-38 trainer, and even at **18,300 lb MTOW** it climbs at **4,340+ fpm**. Stay ahead of the airplane: set takeoff power cleanly, keep your eyes on the **860 °C ITT** limit, and do not bust the **200 KIAS $V_{FE}$** flap limit five seconds after liftoff!

### Step 5.1: Takeoff Roll & Power Setting
1. **Align on Centerline:** Confirm runway heading matches HSI and heading bug.
2. **Advance Thrust Levers Smoothly to Takeoff $N_1$:**
   - Advance smoothly to ~**60% $N_1$**, verify symmetrical spool-up, stable oil pressure (**35–48 PSI**), and no warnings.
   - Advance smoothly to your calculated **Takeoff $N_1$** (typically **95%–100.0% $N_1$** depending on OAT and field elevation—never exceed **100.0% $N_1$**, **100.0% $N_2$**, or **860 °C ITT**; takeoff rating limit is **5 minutes**).
3. **Directional Control & `STEER LOCK` Transition:**
   - Keep directional control smoothly with rudder pedals; as airspeed passes **45–60 KIAS**, aerodynamic rudder takes full authority (**disengage `STEER LOCK`** if your SOP calls for manual release, or let high-speed lockout transition cleanly to rudder).
   - Call **"80 knots — Airspeed Alive / Crosscheck."** Confirm both airspeed indicators agree and engine instruments are green.

### Step 5.2: Rotation, Liftoff & Clean-Up
1. **Decision ($V_1$) & Rotation ($V_R$):**
   - Typical **$V_1 / V_R$** ranges from **125 to 144 KIAS** depending on weight, elevation, and flap setting (e.g., at **18,300 lb MTOW ISA SL**: **~144 KIAS** at Flaps 8°, **~137 KIAS** at Flaps 20°; always fly the exact **EFB Takeoff Calculator** values).
   - At **$V_R$**, apply smooth, deliberate back pressure to rotate cleanly to **10°–12° nose-up** (be careful not to over-rotate—especially light, pitch accelerates rapidly!).
2. **Positive Rate → Gear Up:**
   - Confirm positive climb on VSI and Altimeter, then raise the **Landing Gear Handle** to **`UP`** (must be retracted below **$V_{LO}$ = 200 KIAS**).
   - Verify all three green lights extinguish and gear-in-transit red light goes out.
3. **Accelerate & Retract Flaps:**
   - Passing **400 ft AGL** and accelerating safely through **$V_2 + 10$ to $V_2 + 20$ KIAS** (minimum **150–160 KIAS**, well below **$V_{FE}$ 8° = 200 KIAS** and **$V_{FE}$ 20° = 185 KIAS**), retract **Flaps** smoothly to **`0° (UP)`**.
   - Re-trim promptly as flaps retract—pitch attitude will shift nose-down slightly as flap camber disappears.
4. **Thrust Reduction & After-Takeoff Flow (1,000–1,500 ft AGL):**
   - Reduce thrust smoothly from Takeoff power to **Maximum Continuous / Climb Thrust**: **ITT ≤ 832 °C** (Garrett/Honeywell recommends **≤ 795 °C ITT** for hot-section longevity, typically **94%–97% $N_1$**).
   - **Engage Primary Yaw Damper (`PRI YD`):** **ON** (mandatory prior to **FL250**, best engaged as soon as clean and trimmed!).
   - **`T/R ARM` Switches:** **OFF** (disarm thrust reversers once safely airborne and climbing).
   - **Landing / Taxi Lights:** **OFF** (retract below 200–250 KIAS); **`AIR IGN`:** **OFF** (unless in heavy precipitation/turbulence).
   - Confirm **`ENG SYNC`:** Switch **ON** (`N1` or `N2` mode) only after engines are manually matched within **2.5%**.

> [!IMPORTANT]
> **Watch the 250 KIAS / 10,000 ft Speed Limit & Two-Step $V_{MO}$:** Because a light Learjet 35A accelerates like a rocket after flap retraction, pitch up promptly to **12°–15° nose-up** (or engage `SPD` mode at **250 KIAS**) so you don't blow straight through **250 KIAS** below 10,000 ft or tag the **300 KIAS $V_{MO}$** barber pole below 8,000 ft!

---

## Phase 6: Climb, Cruise, Five-Tank Fuel Management & Autopilot Operations

### Step 6.1: Climb Schedule to FL450
1. **Below 10,000 ft MSL:** Climb at **250 KIAS** (or lower per SID restriction) using **Climb Thrust** (**≤ 795 °C ITT** recommended; **832 °C** max continuous; **≤ 100% $N_1 / N_2$**).
2. **Above 10,000 ft MSL to Mach Crossover (~FL240–FL250):**
   - Accelerate smoothly to **250–280 KIAS** (**250 KIAS** for best time-to-climb/angle; **270–280 KIAS** for high-speed en-route climb). Note that above **8,000 ft**, $V_{MO}$ steps up from **300 KIAS** to **350 KIAS**.
   - At **18,000 ft** (US Transition Altitude), set both altimeters to **29.92 inHg (1013 hPa)**.
3. **Passing FL240–FL250 (Mach Crossover & Mandatory Yaw Damper Check):**
   - Verify at least **one Yaw Damper (`PRI YD` or `SEC YD`) is ON** (strictly mandatory above **FL250**!) and **`MACH TRIM` is ON**.
   - At **Mach 0.72–0.74** (~FL240–FL250 depending on OAT), transition from **IAS climb (`SPD`)** to **Mach climb (`MACH`)** and hold **Mach 0.72–0.74** all the way to cruise (**FL390–FL450**).
   - Monitor **ITT** as air thins above FL300: the TFE731-2-2B becomes temperature-limited at high altitude, so gently trim thrust levers back as needed to stay at or below **795 °C ITT** (never exceeding **832 °C**).
4. **Pressurization Check During Climb:** Confirm cabin differential rises smoothly toward **8.7–9.4 psid** (at **FL450**, **9.4 psid** holds cabin altitude around **~7,200 ft**; never exceed **10.0 psid** structural relief, and verify cabin altitude stays safely below the **8,700 ft** auto-to-manual threshold and **10,100 ft** warning horn!).

### Step 6.2: Operating the Jet FC-200 / FC-530 Autopilot Console *(Center Pedestal)*
The Learjet 35A's **Jet FC-200 / FC-530** autopilot requires a deliberate engagement rhythm—there is **no autothrottle**, so vertical modes control airspeed with **pitch** while your hand controls thrust:

1. **Master Engagement:**
   - Ensure **`PRI YD` (or `SEC YD`)** is **ON** and the aircraft is trimmed near zero control force.
   - Press **`ENG`** (Autopilot Engage on Center Pedestal) — `ENG` illuminates, engaging pitch and roll servos in basic attitude/wings-level hold (`LVL` if selected).
2. **Lateral Modes:**
   - **`HDG`:** Tracks the HSI heading bug (normal bank limit **~25°**).
   - **`½ BNK` (Half-Bank):** Limits bank angle to **~15°**—mandatory practice at high cruise altitudes (above FL300) to avoid high-altitude Mach buffet during turns!
   - **`NAV`:** Tracks active **NAV 1** (VOR/LOC) or **GPS** (PMS50 GTN 750, TDS GTN 750Xi, or WT GNS 530—set GPS `CDI` source to `GPS` or `VLOC`; Flysimware illuminates **`LRN`** on GPS course capture).
   - **`BLC` (Back-Course Localizer):** Reverses localizer sensing for back-course localizer approaches (never use `GS` in `BLC`).
   - **`LVL`:** Commands wings level roll attitude.
3. **Vertical Modes:**
   - **`ALT SEL` (Altitude Preselect):** Always dial your target altitude on the **Altitude Preselector** (Main Instrument Panel) and press **`ALT SEL`** to arm automatic level-off!
   - **`SPD` (Indicated Airspeed Hold):** Holds current KIAS via pitch—use this during climb (**250–280 KIAS**) so the jet cannot stall if thrust drops.
   - **`MACH` (Mach Hold):** Holds current Mach number via pitch—press **`MACH`** at **M0.72–0.74** during high-altitude climb.
   - **`VS` (Vertical Speed):** Holds current vertical speed via pitch; adjust rate smoothly with the pitch wheel / trim rocker (**use `VS` with caution in climb**—if thrust fades at FL410, `VS` will pitch up into a stall!).
   - **`ALT HLD`:** Holds current barometric altitude immediately.
   - **`GS` (Glideslope):** Arms/captures ILS glideslope (and GPS LPV glidepath when supported by GTN/GNS in `APR`/`NAV`+`GS` mode; Flysimware illuminates **`FNL`** below 1,000 ft AGL for tighter approach tracking).
   - **`SOFT RIDE` / `TURB`:** Reduces autopilot servo gain in moderate turbulence to avoid chasing gusts.

### Step 6.3: High-Altitude Cruise (FL390–FL450)
1. **Level-Off & Power Setting:** As `ALT SEL` captures cruise altitude and transitions to `ALT HLD`, let the jet accelerate smoothly toward cruise Mach, then pull thrust levers back promptly **before** tagging **$M_{MO}$ = Mach 0.81**!
   - **High-Speed Cruise (FL410):** **Mach 0.78–0.80** (**~445–455 KTAS**; ~**91%–94% $N_1$**, ~1,100–1,250 PPH total fuel burn).
   - **Long-Range Economy Cruise (FL430–FL450):** **Mach 0.74–0.76** (**~418–425 KTAS**; ~**88%–91% $N_1$**, ~900–1,050 PPH total fuel burn—stretching range past **1,900–2,050 NM**).
2. **Match Engines & Engage `ENG SYNC`:** Match `L` and `R` $N_1$ within **2.5%**, then turn **`ENG SYNC`** **ON** to eliminate propeller-like acoustic beating between the twin geared fans.
3. **High-Altitude Limits Watch:** Keep **Engine Oil Temp ≤ 140 °C** (above FL300; **≤ 127 °C** below FL300), **Fuel Temp ≥ −54 °C** (Jet A), and engage **`½ BNK`** for any heading changes above FL300.

### Step 6.4: Five-Tank Fuel Management — Tip Burn, Fuselage Transfer & Balance *(Fuel Control Panel)*
This is the signature cruise discipline of the Gates Learjet 35A:

1. **Phase A — Automatic Tip-to-Wing Burn (Climb & Early Cruise):**
   - With **`L/R JET PUMPS` ON**, motive flow continuously draws fuel from the **Left & Right Wingtip Tanks** into the **Left & Right Wing Tanks**, keeping both wings topped up while the tips drain first.
   - Monitor the **Fuel Quantity Selector** (`TOTAL`, `FUS`, `L WING`, `R WING`, `L TIP`, `R TIP`) and the **EFB Live Fuel** schematic every 20 minutes.
   - **Balance Rule:** If Left and Right wing/tip quantities diverge by more than **100 lb** (AFM max lateral imbalance: **200 lb**), open **`X-FLOW`** and switch the **heavier side's `STBY PUMP` ON** until balanced, then return both switches **OFF**.
2. **Phase B — Mandatory Fuselage Tank Transfer (CG & Bending Relief):**
   - The **Aft Fuselage Tank** (~1,340 lb) sits far aft between the engines and does **not** feed the engines directly.
   - **As soon as the Tip Tanks are empty** (or as soon as both wing tanks have burned down enough space—about 200–300 lb below full—so wing pressure stays below the **5 PSI** auto-shutoff switch), switch **`FUS TRANS`** (Fuselage Transfer / Transfer Valve) to **`TRANS` (ON)**.
   - The electric fuselage transfer pump pushes aft fuel forward into **both wing tanks**, shifting CG safely forward, restoring **wing-bending relief** inside the wings, and ensuring you won't be trapped with untransferable aft fuel (and a **325 KIAS $V_{MO}$** penalty!) if the pump later fails.
   - Monitor transfer until **`FUS` reads 0 lb** (empty light illuminates), then switch **`FUS TRANS`** **OFF**.
3. **Phase C — Wing-Tank Burn & Reserve Verification:**
   - For the remainder of the flight, both engines draw symmetrically from the **Wing Tanks**. Confirm **Tip Tanks ≤ 925 lb combined** (normally **0 lb**) prior to descent, and monitor for the amber **`FUEL`** low-fuel caution (**400–500 lb** remaining in either wing tank).

> [!IMPORTANT]
> **Never Wait Until Low Fuel to Transfer the Fuselage Tank:** Real-world Learjet 35A crews transfer the fuselage tank **as soon as the tip tanks run dry**—never at the end of the flight. Transferring early confirms the fuselage transfer pump works while you still have hours of fuel in the wings, keeps CG comfortably forward, and ensures wing-tank fuel carries you cleanly through descent and any missed approach!

---

## Phase 7: Descent & Approach — Managing a Slippery Fighter Wing

With a thin **NACA 64A-109 (mod)** wing and low-drag tip pods, the Learjet 35A does **not** want to slow down and go down simultaneously. Plan your Top of Descent (TOD) conservatively and use the **symmetrical spoilers** freely—they are certified at **any speed up to $V_{MO}$ / $M_{MO}$**!

### Step 7.1: Top of Descent (TOD) & Descent Profile
1. **Compute TOD (3:1 Rule + Speed Cushion):** Multiply thousands of feet to lose by **3 NM**, then add **10–15 NM** to decelerate from Mach 0.78–0.80 down to **250 KIAS** below 10,000 ft.
   - *Example (FL430 → Sea Level):* $43 \times 3 = 129\text{ NM} + 15\text{ NM} \approx \mathbf{144\text{ NM}}$ out!
2. **Pre-Descent Preparation (20 NM Prior to TOD):**
   - Obtain destination ATIS/METAR; compute exact **$V_{REF}$** (Flaps 40°) and landing distance on the **EFB Approach Calculator** (confirm landing weight **≤ 15,300 lb MLW** and tip fuel **≤ 925 lb total**).
   - Set **Pressurization Controller** to destination **Field Elevation + 500 ft** (or verify smooth 300–500 fpm cabin descent so cabin altitude meets the runway just before touchdown without ear-popping!).
   - **`ENG SYNC`:** **OFF** prior to descent thrust reductions.
   - **Ice Protection:** If descending through clouds with OAT **≤ +10 °C**, switch **`NAC HEAT`** and **`WING / STAB ANTI-ICE`** **ON** *before* entering moisture (never wait until ice bridges the intake lips!).
3. **Initial Descent (FL450 → 10,000 ft):**
   - Dial lower altitude into **Altitude Preselector** and arm **`ALT SEL`**.
   - Retard thrust levers gently toward **flight idle** (~**55%–62% $N_1$** / keep adequate bleed pressure for pressurization and anti-ice!).
   - Descend at **Mach 0.76–0.78** transitioning to **280–300 KIAS** (use `VS` at **−2,000 to −3,000 fpm** or `SPD` mode).
   - If high on profile, extend **`SPOILERS`** (`EXT`) smoothly—expect a subtle nose-up pitch trim change and mild airframe rumble as symmetrical drag adds **~1,000–1,500 fpm** of clean sink rate.
4. **Passing 18,000 ft & 10,000 ft:**
   - Passing **18,000 ft**, set local **QNH** on both altimeters.
   - Level or shallow descent by **12,000 ft** (with spoilers if needed) to cross **10,000 ft at ≤ 250 KIAS**.
   - **Below 8,000 ft:** Remember $V_{MO}$ steps down from **350 KIAS** to **300 KIAS**! Switch **Landing / Recognition Lights** **ON** and **`AIR IGN`** **ON** if weather is wet/turbulent.

### Step 7.2: Approach & Pattern Configuration Schedule

| Approach Segment | Target Airspeed (KIAS) | Flaps | Landing Gear | Spoilers / Speedbrakes | Typical Power ($N_1$) | Key Actions |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Terminal Arrival / Initial** | **200–220 KIAS** | `0°` | `UP` | As required (retract by 180 kt) | 50–60% $N_1$ | Brief ILS/RNAV, verify `VREF` bug & AOA |
| **Base / Prior to IAF or Glidepath** | **180–200 KIAS** | **`8°`** ($V_{FE}$ 200) | `UP` | **`RET` (Stowed)** | 55–62% $N_1$ | Arm `NAV` / `GS` (or `BLC` for back-course) |
| **1–1.5 Dots Below Glideslope** | **160–175 KIAS** | **`20°`** ($V_{FE}$ 185) | **`DN`** ($V_{LO}$ 200) | **`RET`** | 58–65% $N_1$ | Confirm **3 Green `LOCKED DN`**, `ANTI-SKID` ON |
| **Glideslope Intercept / FAF** | **140–150 KIAS** | **`40°`** ($V_{FE}$ 150) | `DN` | **`RET`** | 65–72% $N_1$ | Flaps 40° adds heavy drag—add thrust proactively! |
| **Stabilized Final (1,000–500 ft)** | **$V_{REF}$ to $V_{REF} + 5$** *(116–134 KIAS)* | **`40°`** | `DN` | **`RET`** | 62–70% $N_1$ | **`T/R ARM` ON**, AOA centered in green ("on speed") |
| **Short Final / Threshold (50 ft)** | **$V_{REF}$** *(116–134 KIAS)* | **`40°`** | `DN` | **`RET`** | Smoothly to **`IDLE`** | **Autopilot OFF**, **Yaw Damper OFF in flare!** |

### Step 7.3: Before Landing Checklist (Complete by 1,000 ft AGL)
1. **Landing Gear:** **`DN` — 3 Green `LOCKED DN`**, Hydraulic Pressure **1,500 PSI**, **`ANTI-SKID` ON**.
2. **Flaps:** **`40°`** (confirm ≤ 150 KIAS before selecting 40°; Flaps 40° acts like an aerodynamic barn door, so advance thrust levers proactively to prevent speed decay!).
3. **Spoilers:** **`RET` (Retracted)** — *strictly prohibited with flaps extended below 500 ft AGL or in the flare!*
4. **`T/R ARM` Switches:** **ON** (amber/white `ARM` lights illuminated—required by TrueSim Hydraulic V2 to unlock reverse thrust on touchdown).
5. **`ENG SYNC`:** **OFF**; **`FREON AIR COND`:** **OFF**; **Cabin Pressurization:** Differential approaching **0.0 psid**.
6. **`STEER LOCK`:** **OFF / Standby** until slowed below **45 kt GS** after touchdown (or engage only once decelerating smoothly on rollout).
7. **Autopilot & Yaw Damper:** Disengage **Autopilot** no later than decision height / minimums (**200 ft AGL** on ILS). **Disengage Yaw Damper (`PRI YD` / `SEC YD` OFF)** on short final / entering the flare—landing with Yaw Damper engaged on the FC-200 is **prohibited** because the servo opposes manual rudder decrab inputs!

> [!CAUTION]
> **Respect Flaps 40° Drag & Minimum Approach Speed:** On the Learjet 35A, extending flaps from `20°` to `40°` creates massive aerodynamic drag. At $V_{REF}$ (typically **116–134 KIAS** depending on weight), you fly deep on the front/bottom edge of the drag curve with **62%–72% $N_1$** carried all the way down final—which is actually a gift, because the TFE731 cores stay spooled up and respond briskly if you need a go-around. Never let airspeed sag below **$V_{REF}$** or let the AOA needle creep into the yellow/red zone!

---

## Phase 8: Landing Technique, Dee Howard Reversers & Go-Around

### Step 8.1: Crossing the Threshold, Flare & Touchdown
1. **Fly the AOA & $V_{REF}$:** Hold **$V_{REF}$** (typical **116 KIAS** light up to **134 KIAS** at 15,300 lb MLW) with the **AOA needle** centered right on the green "donut / on-speed" index. Aim for the 1,000-foot touchdown markers on a crisp 3° glideslope.
2. **The Learjet Flare (Subtle, Not Floaty!):**
   - Cross the threshold at **50 ft AGL** at **$V_{REF}$**.
   - At **20–30 ft AGL**, smoothly retard both **Thrust Levers to `IDLE`** and raise the nose only **2°–3°** to arrest the sink rate.
   - **Do NOT over-flare!** The thin Century III wing sits close to the pavement in strong ground effect; holding it off looking for a "greaser" eats thousands of feet of runway and risks floating straight past the touchdown zone. Fly it firmly onto the main wheels!
3. **Touchdown & Immediate Stopping Sequence:**
   - **Lower the Nosewheel Gently** onto the runway right after main-wheel contact.
   - **Extend `SPOILERS` (`EXT`) IMMEDIATELY:** Dumping wing lift transfers the jet's full weight onto the main tires so the anti-skid brakes grip immediately.
   - **Deploy Dee Howard TR-4000 Thrust Reversers:** With `T/R ARM` **ON**, main wheels on the runway, and thrust levers at `IDLE`, lift the **Reverse Levers** smoothly into reverse detent (confirm `UNLOCK` → `DEPLOY` lights illuminate cleanly and hydraulic pressure stays healthy). Apply up to **~80% $N_1$ reverse thrust** symmetrically.
   - **Apply Smooth, Firm Toe Brakes:** Let **`ANTI-SKID`** modulate maximum dry/wet deceleration without locking a tire.
4. **Stow Reversers by 60 KIAS:** Passing **60 KIAS**, smoothly return reverse levers to **stowed / forward idle** (`DEPLOY` and `UNLOCK` lights **OUT**) to prevent foreign-object damage (FOD) and hot exhaust re-ingestion into the aft-mounted fans.
5. **Engage `STEER LOCK` Below 45 kt GS:** Once slowed below **45 kt GS**, confirm **`STEER LOCK`** **ON** and exit the runway cleanly.

### Step 8.2: Go-Around / Missed Approach Procedure
If unstable at 500–1,000 ft AGL or instructed to go around:
1. **Thrust Levers:** Advance smoothly to **Takeoff Power** (**≤ 100% $N_1$**, **≤ 860 °C ITT**).
2. **Spoilers:** Confirm **`RET`** immediately!
3. **Pitch & Flaps:** Rotate smoothly to **+10°–12° nose-up**, retract **Flaps** from `40°` to **`20°`** immediately.
4. **Positive Rate → Gear Up:** Raise **Landing Gear** to **`UP`**, accelerate past **$V_{REF} + 20$ / 150+ KIAS**, retract **Flaps** **`20° → 8° → 0°`** on schedule, and clean up at Climb Thrust (**≤ 795 °C ITT** recommended).

---

## Phase 9: After Landing, Cool-Down & Securing

### Step 9.1: Clearing the Runway
1. **`SPOILERS`:** **`RET`** (confirm `SPOILER EXT` light **OUT**).
2. **`T/R ARM` Switches:** **OFF** (`ARM` lights **OUT**).
3. **Flaps:** **`0° (UP)`** (clears debris away from flap tracks).
4. **Ice Protection & Probes:** **`PITOT HEAT`**, **`STALL VANE HEAT`**, **`WINDSHIELD HEAT`**, **`NAC HEAT`**, **`WING/STAB ANTI-ICE`:** **OFF** *(critical—ground overheating damages heated probes and windshield elements!)*.
5. **`AIR IGN` & `STALL WARNING`:** **OFF** (keep stall switches off on the ground only per shutdown flow; leave `ANTI-SKID` **ON** during taxi).
6. **Lights & Transponder:** **Landing / Strobe Lights OFF**, **`TAXI` Light ON**; **Transponder `STBY`** (or `GND` per airport SOP).
7. **Start 2-Minute Engine Cool-Down Clock:** Taxi time at or near idle counts toward the **mandatory 2-minute thermal stabilization cool-down** for both TFE731-2-2B hot sections!

### Step 9.2: Parking, Engine Shutdown & Cold-and-Dark Securing
1. **Park & Set Brakes:** Stop smoothly at the FBO ramp, align nosewheel straight, confirm Hydraulic Pressure **~1,500 PSI**, and **SET Parking Brake**.
2. **Pre-Shutdown Switches:**
   - **`CABIN AIR`**, **`BLEED AIR`**, **`AIR COND`:** **OFF**.
   - **`AVIONICS MASTER`:** **OFF** (prevents electrical spikes during generator drop).
   - **Standby Attitude Indicator:** **CAGE**.
3. **Engine Shutdown (After ≥ 2 Minutes at Idle):**
   - Verify ITT has stabilized at normal idle (~400–500 °C).
   - Lift latches and move both **Thrust Levers** from **`IDLE` → `CUTOFF`**.
   - Watch **$N_2$**, **$N_1$**, and **ITT** wind down smoothly; verify Fuel Flow drops to **0 PPH** within seconds (listen for smooth Boris Audio spool-down!).
4. **Securing Electrical & Oxygen:**
   - **`L GEN` & `R GEN`:** **OFF**.
   - **`PRI INV` & `SEC INV`:** **OFF**.
   - **`TAXI`**, **`NAV`**, and **`BEACON` Lights:** **OFF** (once fans stop rotating).
   - **`EMER BATT`:** **OFF**.
   - **`BAT 1` & `BAT 2`:** **OFF**.
   - **Oxygen Supply Valve:** **OFF** (for overnight secure).
5. **Post-Flight Walk-Around & EFB Maintenance:** Open the **clamshell airstair door**, install **wheel chocks**, **pitot covers**, **engine intake/exhaust covers**, and **windshield cover** via Walk-Around or the **EFB Tablet**. Check the **EFB Failures & Wear** page (and **Wash Aircraft** if bug splatter accumulated on the nose and tip tanks!).

---

## Quick-Reference Sheet

### Power & Configuration Schedule (Gates Learjet 35A — TFE731-2-2B)

| Flight Phase | Thrust / $N_1$ Target | ITT Limit / Target | Flaps | Gear | Spoilers / Reversers | Target Airspeed / Mach |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| **Engine Start** | Fuel at **15% $N_2$** (+$N_1$ rot.) | **≤ 860 °C** (peak 550–700 °C) | `0°` | `DN` | Stowed / `T/R` OFF | 0 kt (Brakes Set) |
| **Ground Idle / Warm-Up** | ~24–28% $N_1$ / ~56–60% $N_2$ | ~400–520 °C | `0°` | `DN` | Stowed / `T/R` OFF | ≤ 20–25 kt taxi (`STEER LOCK` ≤ 45 kt) |
| **Takeoff (5-Min Limit)** | Calculated T/O $N_1$ (**≤ 100.0%**) | **≤ 860 °C** (870 °C 10s trans.) | `8°` (std) / `20°` | `DN` → `UP` | `RET` / `T/R ARM` ON | $V_R$ 125–144 KIAS / $V_2$ 132–148 KIAS |
| **Initial Climb (< 10,000 ft)** | Climb / MCT (~94–97% $N_1$) | **≤ 795 °C rec.** (832 °C MCT) | `0°` | `UP` | `RET` / `T/R` OFF | **250 KIAS** |
| **En-Route Climb (10k–FL450)** | Climb / MCT (≤ 100.0% $N_1$) | **≤ 795 °C rec.** (832 °C MCT) | `0°` | `UP` | `RET` / `T/R` OFF | **250–280 KIAS** → **Mach 0.72–0.74** |
| **High-Speed Cruise (FL410)** | ~91–94% $N_1$ (`ENG SYNC` ON) | **≤ 795 °C rec.** (832 °C MCT) | `0°` | `UP` | `RET` / `T/R` OFF | **Mach 0.78–0.80** (~451 KTAS) |
| **Long-Range Cruise (FL430–450)** | ~88–91% $N_1$ (`ENG SYNC` ON) | **≤ 795 °C rec.** (832 °C MCT) | `0°` | `UP` | `RET` / `T/R` OFF | **Mach 0.74–0.76** (~418–424 KTAS) |
| **En-Route Descent** | Flight Idle (~55–62% $N_1$) | Normal | `0°` | `UP` | `EXT` as req. (up to $V_{MO}/M_{MO}$) | **M0.76–0.78** → **280–300 KIAS** → **250 KIAS** |
| **Approach & Base** | ~55–65% $N_1$ | Normal | `8°` → `20°` | `UP` → `DN` | **`RET`** | **180–200** → **160–175 KIAS** |
| **Stabilized Final** | ~62–72% $N_1$ (`ENG SYNC` OFF) | Normal | **`40°`** | `DN` | **`RET`** / `T/R ARM` ON | **$V_{REF}$ 116–134 KIAS** (AOA centered) |
| **Landing Rollout** | `IDLE` → Reverse **≤ 80% $N_1$** | Normal | `40°` | `DN` | **`EXT` + `TR-4000`** → Stow 60 kt | Decel to **60 KIAS**, `STEER LOCK` ≤ 45 kt |
| **Shutdown Cool-Down** | Ground Idle (**≥ 2 min**) | Stabilized ~400–500 °C | `0°` | `DN` | `RET` / `T/R` OFF | 0 kt → Thrust Levers `CUTOFF` |

### Airspeed & Aerodynamic Limitations (KIAS & Mach)

| Designation | Limit Value | Notes & Operational Context |
| :--- | :---: | :--- |
| **$V_{MO}$ (Sea Level – 8,000 ft)** | **300 KIAS** | Lower-altitude dynamic-pressure barber pole |
| **$V_{MO}$ (Above 8,000 ft – Crossover)** | **350 KIAS** | Restricted to **325 KIAS** if fuselage fuel above MZFW cannot transfer |
| **$M_{MO}$ (Normal — Mach Trim & AP ON)** | **Mach 0.81** | Crossover ~FL240–FL250; up to ~460–471 KTAS |
| **$M_{MO}$ (Mach Trim & AP Inop/OFF)** | **Mach 0.77** | **Mach 0.74** if Stick Puller is inoperative |
| **$V_{FE}$ (Flaps `1°–8°`)** | **200 KIAS** | Max flap extension altitude: **20,000 ft** |
| **$V_{FE}$ (Flaps `9°–20°`)** | **185 KIAS** | Short-field takeoff / intermediate approach flap |
| **$V_{FE}$ (Flaps `21°–40°`)** | **150 KIAS** | Full landing flap; high drag requires proactive thrust |
| **$V_{LO}$ (Landing Gear Operating)** | **200 KIAS** | Maximum speed for gear extension or retraction |
| **$V_{LE}$ (Landing Gear Extended)** | **260 KIAS** | Maximum speed flying with gear locked down |
| **$V_{SB}$ (Spoilers / Speedbrakes)** | **Up to $V_{MO}$ / $M_{MO}$** | Symmetrical drag; prohibited with flaps below 500 ft AGL or in flare |
| **$V_{S0}$ (Landing Stall, Mid-Weight)** | **~96 KIAS** | Stick shaker ~7–10% above stall; stick pusher precedes deep stall |
| **Max Tire Ground Speed** | **182 kt GS** | Critical at hot/high-elevation runways |
| **Max Nosewheel Steering (`STEER LOCK`)** | **45 kt GS** | **10 kt GS** if two anti-skid lights are inoperative |
| **Max Crosswind / Max Tailwind** | **24.7 kt / 10 kt** | Demonstrated crosswind / certified tailwind limit |

### Engine, Fuel & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Limit |
| :--- | :---: | :---: | :---: |
| **Takeoff Thrust (TFE731-2-2B)** | — | 3,500 lbf (SL to 72 °F / 22 °C) | 3,500 lbf per engine (5 min) |
| **ITT — Start / Takeoff (5 min)** | — | 550–700 °C (start) | **860 °C** (**870 °C** trans. 10 s) |
| **ITT — Continuous / Climb-Cruise** | — | **≤ 795 °C** (recommended) | **832 °C** (Max Continuous) |
| **$N_1$ (Geared Fan / LP Spool)** | ~24–28% (idle) | 55–97% | **100.0%** (**103%** 1 min / **105%** 5 s) |
| **$N_2$ (Core / HP Spool)** | ~56–60% (idle) | 60–99% | **100.0%** (**103%** 1 min / **105%** 5 s) |
| **Engine Oil Pressure** | **23 PSI** (warn < 23) | **35–48 PSI** (requires AC Inverter) | **50 PSI** |
| **Engine Oil Temperature** | **−40 °C** (start) | **10–127 °C** (≤ FL300) / **140 °C** (> FL300) | **127 °C / 140 °C** (**149 °C** 2 min trans.) |
| **Fuel Capacity (5 Tanks Usable)** | **400–500 lb** (`FUEL` warn) | **6,238 lb (931 US gal)** total | **925 lb** max landing tip fuel / **200 lb** max imbalance |
| **Fuel Temperature (Jet A)** | **−54 °C** (in-flight) | Above −29 °C (takeoff) | — |
| **Hydraulic Pressure (Main System)** | **1,125 PSI** (warn) | **1,500–1,550 PSI** | Aux Pump: **3 min ON / 20 min OFF** |
| **Cabin Pressurization (to FL450)** | 0.0 psid | **8.7–9.4 psid** (SL cabin to 25,700 ft) | **10.0 psid** relief / Horn **10,100 ft** cabin |
| **Electrical (28V DC / 115V AC)** | **24.0 V** (batt start) | 28.0–28.5 V DC / 115 V AC | **320 A** ground / **400 A** flight per gen; GPU **1,100 A** |
| **Weights (MRW / MTOW / MLW / MZFW)** | — | BOW ~10,120–10,500 lb | **18,500 / 18,300 / 15,300 / 13,500 lb** *(14,000 ZW+TF)* |
| **Dual Yaw Dampers** | 1 ON above **FL250** | `PRI YD` engaged climb–approach | **OFF in landing flare** (FC-200) |
