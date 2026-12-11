# Socata/Daher TBM 850 Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the Black Square TBM 850 (MSFS 2020 / 2024)

Welcome to the left seat of the **Socata/Daher TBM 850** (certificated as the **TBM 700N**), powered by a single **Pratt & Whitney Canada PT6A-66D** reverse-flow free-turbine turboprop thermodynamically capable of 1,825 SHP and flat-rated to **850 SHP**, turning a **91-inch Hartzell 4-blade** constant-speed, full-feathering, reversible propeller.

Sitting at the boundary between classic steam-gauge/CRT avionics and modern turbine speed, the analog-panel TBM 850 is a pilot's airplane in the truest sense. Unlike the later G1000-equipped TBM 850s or FADEC-controlled TBM 960, the **2006–2007 analog TBM 850** modeled by **Black Square** has no electronic engine computer guarding the hot section. You manage a mechanical hydropneumatic fuel control unit (FCU), monitor interstage turbine temperature (ITT) during every start, manually release the engine's **torque limiter** via the infamous **`850` flap-gate switch**, hand-manage altitude-dependent torque tables in the climb, and balance a 6.2 psid pressurization system across a 31,000-foot flight envelope.

The **Black Square TBM 850** for MSFS 2020 and 2024 recreates this machine with deep systems fidelity: custom PT6A turbine dynamics (including hot starts, secondary injector light-off, inertial separator penalties, compressor surge, and torque-limiter physics), 15 electrical buses with 85+ pullable circuit breakers, over 95 persistent and schedulable failures, full 260+ parameter state saving, an interactive tablet with live engine/electrical/cabin visualizers, hot-swappable avionics (from all-analog KX-155B + KNS-80 RNAV up to Dual GTN 750/GTNxi), a working Bendix RDR 1150XL weather radar, and custom Beta/Reverse propeller physics.

This tutorial takes you from a completely **Cold & Dark** cockpit all the way through **engine start, taxi in Beta, run-up, 700-SHP takeoff, `850`-mode climb, FL260–FL310 cruise, KFC 325 autopilot management, descent, approach, landing, and shutdown**. Every step tells you **what to do in the Black Square cockpit** and explains **how the real aircraft works** to justify the procedure.

---

## 0. Before You Fly: Black Square Orientation & Hardware Setup

### Primary Airspeed Units & Engine-Limit Philosophy
> [!IMPORTANT]
> The TBM 850 Airspeed Indicator (ASI) reads in **Knots Indicated Airspeed (KIAS)**, with a barber-pole $V_{MO}/M_{MO}$ needle that drops from **266 KIAS** as you climb above ~22,000 ft. Unlike a piston aircraft where redlines are fixed numbers, the TBM 850's engine limits are **dynamic**: down low you are **torque-limited** (**100.0% TRQ** with the torque limiter ON, up to **121.4% TRQ** in `850` Mode), while at high altitude and warm temperatures you become **ITT-limited** (**840°C** max continuous) or **$N_g$-limited** (**104.0%** max continuous). In `850` Mode, **the torque limiter is disabled**—pushing the power lever blindly to the top of the green arc can overtorque and damage the reduction gearbox.

> [!TIP]
> **Black Square Hardware, Avionics & Beta/Reverse Notes:**
> - **Avionics Hot-Swapping:** Open the **Black Square Tablet** before flight (or anytime via the Options tab) to choose your radio stack: **Single or Dual Garmin GTN 750 / GTNxi 750** (PMS50 or TDS), **GNS 530W + GNS 430W**, or **All-Analog IFR** (Dual **KX-155B** + **KNS-80 RNAV**). State saving preserves your choice and stored frequencies across sessions.
> - **Propeller Beta & Reverse Hardware Setup:** Black Square enforces an authentic **in-flight Beta lockout**—in the air, your throttle stops at **Flight Idle (~15% MSFS throttle axis)** so you cannot accidentally drag the prop into ground Beta in flight. On the ground, pulling below Flight Idle enters **Beta (taxi control)** and further aft enters **Reverse Thrust**.
>   - *Single-detent or standard throttles:* Bind MSFS **`Toggle Throttle Reverse Thrust`** (or **`Hold Throttle Reverse Thrust`**) to a button to cross the Flight Idle gate on the ground.
>   - *Dual-detent quadrants (e.g., Honeycomb Bravo / TQ6+):* Configure your axis curve (or SPAD.neXt / AxisAndOhs) so your physical idle detent sits at **+15% throttle**. That way, pulling to idle during the landing flare hits Flight Idle cleanly, and pulling past the detent after touchdown drops immediately into Beta and Reverse without needing to nudge the lever forward first.
> - **Hide Yokes & Active Noise Canceling:** Click the yoke shaft base to hide the control yokes for an unobstructed view of the lower left ice/pressurization panel. Click the **headphone jack** on the side wall to toggle headset noise attenuation.
> - **External Power Anywhere:** Black Square includes a custom **Ground Power Unit (GPU)** on the Tablet that works at *any* parking spot without relying on MSFS airport ground-service trucks.
> - **Engine Covers & Chocks:** If you enabled external covers/chocks (or loaded an MSFS 2024 walkaround), **remove the engine inlet covers and pitot covers before starting**—attempting to start with the engine inlet plugged will trigger an instant, catastrophic hot start!

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nCovers, Crash Lever,\nGPU, Auto Fuel"] --> B["2. PT6A Start\nStarter -> 13% Ng\nLO IDLE -> HI IDLE"]
    B --> C["3. After Start & Taxi\nINERT SEP ON, GEN MAIN\nTaxi in Beta Range"]
    C --> D["4. Run-Up & Lineup\nTrims, Flaps TO\nPressurization & Ice"]
    D --> E["5. Takeoff\n700 SHP / 100% TRQ\nRotate 85 KIAS"]
    E --> F["6. Climb & Cruise\nFlap Switch -> 850 Mode\n121.4% TRQ -> FL260-310"]
    F --> G["7. Descent & Approach\n850 -> UP Before TOD\nINERT SEP ON, GIFY"]
    G --> H["8. Landing & Rollout\n80-85 KIAS Final\nReverse Out by 40 KIAS"]
    H --> I["9. Cool-Down & Shutdown\nLO IDLE 1-2 Min\nCutoff, Feather, Secure"]
```

---

## Phase 1: Cold & Dark — Preflight, Safety & Electrical Setup

Before energizing a 15-bus turbine cockpit, verify the physical airplane, ground safety gear, and mechanical levers.

### Step 1.1: External Walkaround & Tablet Setup
1. **Tablet — Exterior & Ground Equipment:** Verify **Engine Intake Covers**, **Exhaust Covers**, **Pitot Covers**, and **Wheel Chocks** are **REMOVED** (or leave chocks in until ready to taxi; remove engine covers **before** touching the starter!).
2. **Doors:** Verify **Nose Baggage Door**, **Aft Baggage Door**, **Cabin Airstair Door** (ladder stowed), and optional **Pilot Door** are **CLOSED & LOCKED** (check the inflatable door-seal annunciators once powered).
3. **Payload, Fuel & Oxygen:**
   - Set passenger/baggage load within **MTOW (7,394 lb)** and **MLW (7,024 lb)**.
   - Load Jet-A fuel evenly across Left and Right wing tanks (total capacity **290.6 US gal / 281.6 US gal usable**, or **1,858 lb usable**). Keep initial imbalance well under **15 US gal**.
   - Check **Oxygen Cylinder Pressure** on the Tablet / right panel: verify **> 1,000 PSI** (top up to ~1,800 PSI on the tablet if needed).
4. **Avionics Selection:** Confirm your preferred radio stack (GTN 750, Dual GTN 750, GNS 530/430, or KX-155B + KNS-80 RNAV) before powering the avionics bus.

### Step 1.2: Cockpit Mechanical & Lever Safety Check
1. **Parking Brake:** **SET** (pulled and locked; verify pedal pressure).
2. **Landing Gear Lever:** **DOWN** (verify handle is in the down detent).
3. **Power Lever:** **FLIGHT IDLE** (aft against the Flight Idle gate, *not* in Reverse).
4. **Propeller Lever:** **FULL FORWARD** (2,000 RPM / Fine Pitch — *note: on the PT6A, the blades rest near feathered pitch via spring/counterweight action while shut down until oil pressure builds, then govern to the lever setting*).
5. **Condition Lever:** **CUT-OFF** (full aft, red guard/gate).
6. **Manual Override (MOR) Lever:** **FULL AFT (OFF / NORMAL)** and guarded.
7. **Flap Switch:** **UP** (verify *not* in `850` mode!).
8. **Fuel Tank Selector:** Select **LEFT** or **RIGHT** tank (not `OFF`; pick the fuller tank if slightly uneven).
9. **Bleed Air Switch:** **OFF** (reduces compressor bleed load during start so ITT stays cooler).
10. **Pressurization `DUMP` Switch:** **NORMAL** (red guard closed).
11. **Inertial Separator (`INERT SEP`):** **ON** (amber/advisory indicator active once powered — protects the compressor from tarmac gravel, dust, and debris).

> [!NOTE]
> **Why It Matters — The PT6A Reverse-Flow Intake & MOR Lever:**
> - **Why `INERT SEP` ON on the ground?** The PT6A draws air into an intake plenum at the *rear* of the engine via a belly scoop under the spinner. When `INERT SEP` is **ON**, an electrically actuated vane deflects the airflow around a sharp bend and opens a bypass door. Lightweight air easily makes the corner into the axial compressor, while heavy pebbles, sand, ice crystals, and water droplets carry straight through the bypass duct and exit harmlessly overboard.
> - **What is the MOR Lever?** The Manual Override lever mechanically bypasses the pneumatic $P_y$ fuel-metering governor in the FCU and meters fuel directly into the combustor. It is strictly for an **in-flight FCU / $P_y$ failure** (engine rollback to flight idle). Leaving it forward during start will dump raw Jet-A into a slow-spinning core and melt the hot section in seconds.

### Step 1.3: Electrical Power & Overhead Initialization
1. **Overhead Switches:** Verify **Starter OFF**, **Ignition AUTO** (or OFF until start), **Aux Boost Pump (`AUX BP`) OFF**, **Radio/Avionics Master OFF**, **All De-Ice OFF**, and exterior lights **OFF**.
2. **Circuit Breakers:** Scan the right-wall breaker panel (and verify on the Tablet Electrical Schematic) — confirm all 85+ breakers are **IN**.
3. **Crash Lever:** Raise **UP** (lifts the master safety bar so electrical switches can be turned on).
4. **External Power (Optional, Recommended):** On the Tablet, connect the **GPU**.
5. **Source Selector:** Select **GPU** (if using external power) or **BAT** (for battery start).
   - *Voltage check:* Verify **≥ 24.0 V** on battery (28.0 V on GPU). Never attempt a battery start below **23.5–24.0 V** — a weak battery spins the gas generator too slowly, starving the combustor of cooling air and causing a **hot start**!
6. **Generator Switch:** **MAIN** (arm the 300A starter-generator; it remains offline until the starter disengages after engine start).
7. **Annunciator & Lamp Test:** Press the **TEST** button on the annunciator panel and verify all warning/caution lights illuminate and the stall/gear/fire tones sound.
8. **Fuel System Pre-Start Check:**
   - Verify Left & Right fuel quantities match your flight plan.
   - Set **Auto Fuel Selector** to **AUTO**; verify `AUTO SEL` caution light is **EXTINGUISHED**.
   - Test **SHIFT** button momentarily — confirm the active tank indicator switches to the opposite wing, then leave on the desired tank in **AUTO**.
   - Set **Aux Boost Pump (`AUX BP`)** to **ON** briefly: verify `AUX BP ON` illuminates, `FUEL PRESS` warning extinguishes, and Fuel Pressure rises into **10–50 PSI** (typically ~20–30 PSI). Return `AUX BP` to **AUTO** (or leave **ON** for start per checklist).
9. **Oxygen Master Switch:** **ON** (verify `OXYGEN` caution extinguishes and bottle pressure is > 1,000 PSI).
10. **Navigation & Strobe/Beacon Lights:** **NAV** ON (if dusk/night) and **PULSE / STROBE** OFF on ramp; turn **TAXI / BEACON** (TBM uses red anti-collision beacon or pulse/nav protocol — switch **STROBE** OFF until runway entry, **NAV** ON to signal energized aircraft).

> [!CAUTION]
> **Why Battery Voltage Matters More Than Almost Anything Else on Start:**
> In a free-turbine PT6A, **compressor airflow ($N_g$) is what cools the turbine blades during ignition**. A low battery (< 24.0 V) cranks the starter-generator sluggishly, leaving $N_g$ stuck at 10–12% instead of accelerating briskly past 13–15%. If you introduce Jet-A into a slow-spinning compressor, there isn't enough mass airflow to dilute the flame—ITT skyrockets past 1,000°C in two seconds, scorching the first-stage turbine vanes. Black Square models this thermal physics directly: use the **GPU** whenever available!

---

## Phase 2: Engine Start — Waking the PT6A-66D

Starting a PT6A is mechanically simple, yet demands undivided attention on **four gauges**: **$N_g$**, **ITT**, **Oil Pressure**, and **$N_p$**.

### Step 2.1: Pre-Start Thermal Check
1. **Check Residual ITT:** Before cranking, read the ITT gauge.
   - Cold engine: ambient temperature.
   - Warm / Quick-turn engine: if ITT is above **100°C** (mandatory **< 99°C** at high density altitudes; **< 150°C** absolute sea-level ceiling), perform a **Dry Motoring Run** first: set Ignition **OFF**, Condition Lever **CUT-OFF**, Starter **ON** for up to 15–20 seconds until ITT drops below **100°C**, then Starter **OFF**.
2. **Prop Area:** Visually confirm prop arc is **CLEAR**.

### Step 2.2: Normal Start Sequence
1. **Aux Boost Pump (`AUX BP`):** **ON** (confirm fuel pressure 10–50 PSI, `FUEL PRESS` out).
2. **Ignition Switch:** **AUTO** (excites dual spark igniters automatically while the starter is engaged).
3. **Starter Switch:** **ON** (up/momentary engage; note the `IGNITION` and `STARTER` annunciators illuminate, and monitor starter duty cycle: max 20–30 seconds ON, 60 seconds cool-down between attempts).
4. **Watch $N_g$ Accelerate:** Wait patiently until **$N_g$ reaches at least 13% and stabilizes** (14–16% on GPU is even cooler and healthier!).
   - *Verify Oil Pressure:* Needle begins rising off zero as the core spins.
5. **Condition Lever:** Move smoothly from **CUT-OFF** to **LO IDLE** (first forward detent).
6. **Monitor Light-Off & Secondary Injector Kick:**
   - Within **10 seconds**, ITT rises briskly and you hear the unmistakable low PT6 *whoosh* as primary fuel nozzles ignite.
   - Around **25–35% $N_g$**, the flow divider opens the **secondary fuel injector ring** (audibly and visibly modeled in Black Square's engine visualizer!) — expect a second surge in $N_g$ acceleration and a brief ITT peak.
   - **ITT Limit:** Normal start peak is **700–820°C**. Maximum transient limit is **1,000°C for 5 seconds max** (gauge redline **1,090°C**).
   - **ABORT START IMMEDIATELY** (Condition Lever → **CUT-OFF**, keep Starter **ON** for 15 sec to dry-motor cool air through the hot section, then Starter **OFF**) if:
     - No ITT rise within **10 seconds** of selecting `LO IDLE` (failed ignition — prevents pooled raw fuel explosion);
     - ITT accelerates rapidly past **850–900°C** heading toward **1,000°C** (hot start);
     - $N_g$ stagnates below **50%** while ITT climbs (hung start).
7. **Starter Cutout at 52% $N_g$:**
   - At **52% $N_g$**, the engine is self-sustaining: switch **Starter** to **OFF** (in the real TBM 850 and Black Square, monitor that `STARTER` and `IGNITION` extinguish; verify **LO IDLE** stabilizes around **~52% $N_g$**, ITT drops to **550–650°C**, Oil Pressure is **≥ 60 PSI**, and Propeller **$N_p$** comes smoothly out of feather to **~1,100–1,300 RPM**).
8. **Condition Lever:** Once stabilized at Low Idle with Oil Pressure in the green (**60–135 PSI**), advance smoothly from **LO IDLE** to **HI IDLE** (**~70% $N_g$**; propeller climbs smoothly through the yellow resonance band to **~1,600–2,000 RPM**).

> [!WARNING]
> **Operate and Taxi in HI IDLE, Never LO IDLE:**
> On the TBM 850, **LO IDLE (~52% $N_g$) is used ONLY for initial engine start stabilization and pre-shutdown cool-down**. Never taxi or fly in LO IDLE! At LO IDLE, the starter-generator lacks sufficient RPM to handle high electrical loads (avionics, AC, radar), propeller RPM can sit in the low-RPM blade resonance band, and engine spool-up response during a go-around is dangerously sluggish. Advance to **HI IDLE (~70% $N_g$)** before taxi and leave the Condition Lever in **HI IDLE** until after landing!

---

## Phase 3: After Start, Avionics Initialization & Taxi

### Step 3.1: Electrical Transition & Systems Online
1. **External Power / Source:**
   - If started on GPU: switch **Source Selector** from **GPU** to **BAT**, then disconnect the GPU on the Tablet.
   - Verify **MAIN Generator** is online (`MAIN GEN` annunciator extinguished), Bus Voltage reads **28.0–28.5 V**, and battery charging amps taper down smoothly as the battery recharges.
2. **Aux Boost Pump (`AUX BP`):** Switch from **ON** to **AUTO** (`AUX BP ON` extinguishes; the mechanical engine-driven pump now maintains 10–50 PSI, and the electric pump stands guard automatically).
3. **Auto Fuel Selector:** Confirm **AUTO** (on the ground, the sequencer alternates Left/Right tanks roughly every **1 minute 15 seconds** so both feed lines are verified before flight).
4. **Avionics Master & Inverter / EFIS:**
   - Switch **AP/TRIMS** to **OFF** (until tested) or **TRIM ONLY** during taxi; switch **Radio/Avionics Master** **ON**.
   - Verify **Bendix/King EFS 40** EADI and EHSI boot cleanly, slaved compass synchroscope (**KA 51B**) centers, and your chosen GPS/NAV stack (GTN 750, GNS 530/430, or KX-155B + KNS-80) powers up.
5. **Bleed Air & Cabin Climate:**
   - Set **Bleed Air** to **AUTO** (selects efficient **P2.5** mid-compressor bleed air; use **HI** temporarily on freezing mornings only if rapid cabin heat is needed, watching ITT).
   - Set Cabin Temperature / A/C as desired (check the Tablet Cabin Visualizer to verify comfortable airflow and zero overheating).
6. **Pressurization Controller:**
   - Dial **Cruise Altitude + 500 ft** into the outer scale (e.g., for FL280 cruise, set **28,500 ft** on the `ACFT ALT` scale, which sets cabin altitude around ~8,000 ft; at FL310 max altitude, cabin climbs to ~9,350 ft at 6.2 psid).
   - Set Cabin Rate knob to **12 o'clock** (~500 fpm climb / 300–400 fpm descent).
7. **Weather Radar (`RDR 1150XL`):** Switch to **STBY** (warm-up only — **never** transmit `ON` / `WX` on the ramp where microwave energy endangers ground personnel!).
8. **Flight Plan, Radios & Altimeters:**
   - Load your route into the GTN/GNS (or program VOR/DME phantom waypoints into the **KNS-80 RNAV**).
   - Set local altimeter setting on both the Honeywell AM-250 and standby/copilot altimeters.
   - Set **KAS 297B** Altitude Preselector to your initial cleared altitude and press **ARM**.
   - Set **GTX 327** Transponder to **GND** / **STBY** with assigned squawk.

### Step 3.2: Taxiing in Beta Range
1. **Taxi Lights:** **TAXI** ON, **NAV** ON.
2. **Inertial Separator:** Confirm **ON** (`INERT SEP` advisory lit).
3. **Parking Brake:** **RELEASE** and check toe brakes immediately as the aircraft rolls.
4. **Speed Control via Beta Range:**
   - At **HI IDLE (~70% $N_g$)** with the lever at Flight Idle, a PT6A produces considerable residual forward thrust—the TBM 850 will rapidly accelerate past 20–25 knots if you leave the lever forward.
   - **Never ride the wheel brakes** to hold taxi speed! Riding brakes overheats the small TBM main brake discs and can melt tire fusible plugs.
   - Instead, gently cross the Flight Idle gate into the **Beta Range** (flattening the Hartzell blades toward 0° / slight negative pitch) to modulate taxi speed smoothly with zero brake wear. Listen for the crisp pitch change as the blades flatten!
   - Keep turns gentle; nosewheel steering is linked directly to the rudder pedals.

> [!NOTE]
> **Why It Matters — Beta vs. Constant-Speed Governing:**
> Above Flight Idle (**Alpha Range**), the propeller governor automatically changes blade pitch to hold **2,000 RPM** while the Power Lever schedules fuel flow. Below Flight Idle (**Beta Range**), the Power Lever takes **direct mechanical control of propeller blade pitch** via the Beta valve—flattening the blades toward zero thrust and then negative pitch (Reverse) while $N_g$ remains near idle (until you pull deep into Reverse, where fuel flow increases again to produce braking power).

---

## Phase 4: Engine Run-Up & Before Takeoff Checks

Stop at the run-up pad pointing into the wind if possible, set the **Parking Brake**, and keep `INERT SEP` **ON**.

### Step 4.1: Flight Controls, Trims & Autopilot Test
1. **Flight Controls:** Full, free, and correct movement of ailerons (watch the upper-wing **roll spoilers** rise smoothly on the up-aileron wing!), elevator, and rudder.
2. **KFC 325 Autopilot & Trim Test:**
   - Switch **AP/TRIMS** *(overhead/panel)* to **AP ON**.
   - Press **TEST** on the **KMC 321** autopilot mode controller: verify all annunciators flash, aural disconnect chimes, and the self-test passes with no persistent `AP FAIL`.
   - Test electric pitch trim on the yoke, then press the red yoke **AP DISC** button to verify disconnect.
3. **Set Takeoff Trims:**
   - **Elevator Trim:** Set cleanly within the green **TO** band.
   - **Aileron Trim:** Neutral (**0**).
   - **Rudder Trim:** Set **right rudder trim** to the green **TO** mark (or *just shy* of the TO mark—a real-world TBM chief pilot technique that compensates for takeoff torque/P-factor while reducing sudden yaw release when engaging the Yaw Damper after liftoff!).
4. **Flaps:** Extend flaps to **TO (10°)** and visually confirm the **flap position indicator** (not just the lever!) reads **TO**.
   - *Critical Warning:* Never rush past `TO` into `LDG` (34°) on takeoff—and never touch `850` mode on the ground!

### Step 4.2: Engine, Oil, Fuel & Final Line-Up
1. **Oil Temperature & Pressure:**
   - Verify **Oil Temp ≥ +10°C** (in the green arc; normal warm-up 55–80°C) before applying takeoff power.
   - Verify **Oil Pressure 60–135 PSI** (green).
2. **Fuel Balance & Selectors:**
   - Confirm fuel imbalance **< 15 US gal**, **Auto Fuel Selector AUTO**, and **Aux Boost Pump AUTO**.
3. **Ice Protection & Pitot Heat:**
   - **Pitot Heat (L & R) & Stall Heat:** **ON** (mandatory prior to takeoff).
   - **Prop De-Ice / Windshield Heat / Airframe Boots:** **ON/READY** if OAT ≤ +5°C with visible moisture; otherwise OFF until needed.
   - **Inertial Separator (`INERT SEP`):** Confirm **ON** for takeoff (prevents runway debris/water ingestion; turn OFF only after passing clear of clouds/precipitation above ~1,000–2,000 ft AGL or during climb).
4. **Engine & Propeller Check:**
   - **Propeller Lever:** Confirm **FULL FORWARD (2,000 RPM)**.
   - **Condition Lever:** Confirm **HI IDLE**.
   - **Overspeed Governor / Feather Check (first flight of day):** Briefly verify prop responds cleanly if performing the full POH check, then return FULL FORWARD.
5. **Annunciator Panel:** **CLEAR** of all red warnings and amber cautions (only expected advisories like `INERT SEP` illuminated).
6. **Before Entering Runway (LAFTIC / Lights):**
   - **L**ights: **LANDING** ON, **STROBE** ON.
   - **A**ux Boost Pump: **AUTO**.
   - **F**laps: **TO** (verified on indicator!).
   - **T**rims: Elevator, Aileron, **Rudder Trim** set in green **TO**.
   - **I**nertial Separator: **ON** (and **I**gnition **AUTO** if heavy rain/standing water).
   - **C**ondition Lever: **HI IDLE**; Transponder **ALT**; Weather Radar **WX** (if convective weather ahead).

---

## Phase 5: Takeoff & Initial Climb (700 SHP → 850 Mode Transition)

Every TBM 850 takes off as a **700-SHP TBM 700**—because with the flap switch in **`TO`**, the pneumatic torque limiter caps engine output at **100.0% TRQ**. Even at 700 SHP, a 7,394-lb single-engine turboprop produces formidable left-turning yaw and roll tendencies!

### Step 5.1: Takeoff Roll & Rotation
1. **Line Up & Align:** Center on the runway centerline, release brakes (or hold brakes briefly for short-field static power check up to ~50–60% TRQ).
2. **Advance Power Smoothly:**
   - Push the Power Lever smoothly forward over **3–5 seconds** (never slam a PT6 throttle!) to **95% TRQ** initially. As forward ram air builds down the runway, torque will naturally rise to **100.0% TRQ** (governed by the torque limiter).
   - **Monitor Limits:** TRQ **≤ 100.0%**, ITT **≤ 840°C**, $N_g$ **≤ 104.0%**, $N_p$ **2,000 RPM**, Oil Press **90–135 PSI**.
   - *Left-Turning Tendencies:* Even with right rudder trim set, anticipate additional **right rudder** as torque peaks and airspeed builds. Keep wings level with gentle aileron input.
3. **Airspeed Alive & Rotate:**
   - Call out **"Airspeed Alive"** by 40 KIAS.
   - At **$V_R = 85\text{ KIAS}$** (75–80 KIAS at light weight, 85 KIAS standard MTOW), apply smooth, deliberate backpressure to pitch to **+7° to +10° nose-up**.
   - Expected ground roll at sea level, ISA, MTOW: **~2,035 ft** (**2,840 ft** over a 50-ft obstacle).

### Step 5.2: Initial Climb & Cleanup
1. **Positive Rate of Climb:** Verify positive VSI and altimeter climb → **Landing Gear UP** (must be retracted below **$V_{LO\text{ retract}} = 128\text{ KIAS}$**! Do not let the TBM accelerate past 128 KIAS with the gear still dangling!).
2. **Initial Climb Speed:**
   - Obstacle clearance ($V_X$): **95 KIAS** (flaps `TO`).
   - Best Rate ($V_Y$): **123 KIAS**.
3. **Flaps Retraction (≥ 400–500 ft AGL and ≥ 110 KIAS):**
   - Move Flap Switch from **`TO`** to **`UP`** (must be below **$V_{FE\text{ TO}} = 178\text{ KIAS}$**). Re-trim nose down slightly as the double-slotted Fowler flaps retract.
4. **Yaw Damper & Climb Speed:**
   - Once clean and accelerating through **130–140 KIAS**, engage **Yaw Damper (`YD`)** on the KFC 325 (re-center rudder trim smoothly as airspeed increases).
   - Transition to the standard TBM en route cruise-climb speed of **140–160 KIAS** (gives ~1,800–2,000+ fpm initial climb with excellent forward visibility and ram-air cooling).
5. **Passing 1,000–2,000 ft AGL (Clear of Obstacles, Dust & Icing):**
   - **Landing / Taxi Lights:** **OFF** (or leave Landing/Pulse ON to 10,000 ft per SOP).
   - **Inertial Separator (`INERT SEP`):** Switch **OFF** if in clear air / outside visible moisture (expect ITT to drop ~10–15°C and torque to jump slightly as ram air enters the compressor directly!).

### Step 5.3: Engaging `850` Mode — Unleashing 850 SHP
> [!WARNING]
> **Critical Procedure — You Are Now the Torque Limiter:**
> Moving the flap switch forward from **`UP`** to **`850`** physically cuts the pneumatic torque limiter out of the FCU loop. Your maximum torque ceiling jumps from **100.0% (700 SHP)** to **121.4% (850 SHP)**—**but nothing stops you from pushing past 121.4% down low or exceeding the altitude-reduced torque limit up high!**
> - **Always** check your current torque and altitude before moving the lever after selecting `850`.
> - If you overtorque the engine, you have **20 seconds** to reduce power before mandatory gearbox inspection (Black Square tracks engine wear and can trigger `CHIP` warnings or mechanical failure!).

1. **Above 1,500–2,000 ft AGL (Flaps `UP`, clean, stable climb):**
   - Move the **Flap Switch** forward from **`UP`** to **`850`**.
   - Smoothly advance the **Power Lever** to set your altitude-appropriate **Max Climb Torque** (up to **121.4% TRQ** at lower altitudes, keeping **ITT ≤ 840°C** and **$N_g$ ≤ 104.0%**).
   - **As You Climb — Follow the Decreasing Torque Schedule:** Because the PT6A-66D's gearbox/power-section aerodynamic limits tighten with altitude (and Black Square models the real-world POH torque reduction curve accurately!), steadily monitor and trim back torque as you climb:
     - **SL to ~10,000 ft:** up to **121.4% TRQ** (ISA; lower on hot days).
     - **FL150 – FL200:** ~**115–118% TRQ** (watch ITT approaching 780–820°C).
     - **FL220 – FL260:** ~**109–114% TRQ** (climbs at 1,500–1,900 fpm! Sea level to FL260 takes just **~15 minutes**).
     - **FL280 – FL310:** ~**95–105% TRQ** (ITT becomes your primary ceiling at **800–840°C**; sea level to FL310 takes **~20 minutes**).
   - *Keep $N_p$ at **2,000 RPM** throughout the climb!*

---

## Phase 6: Climb, Cruise, Systems Management & KFC 325 Autopilot

### Step 6.1: Operating the Bendix/King KFC 325 Autopilot & KAS 297B
The analog TBM 850 pairs the **Bendix/King KFC 325** digital flight control system (**KMC 321** mode controller on the glareshield/pedestal) with the **KAS 297B** Altitude/Vertical Speed Preselector and the **EFS 40** EADI/EHSI.

1. **Autopilot Master (`AP/TRIMS`):** Confirm **AP ON**.
2. **Pre-Select Target Altitude (`KAS 297B`):**
   - Rotate the outer/inner knobs to dial your cleared altitude (e.g., `28000` for FL280).
   - Press **`ARM`** on the KAS 297B (amber/white `ALT ARM` appears on the EADI/KAS).
3. **Engage Flight Director & Autopilot (`KMC 321`):**
   - Press **`AP`** (engages autopilot + **`YD`** Yaw Damper automatically; pitch holds current attitude and roll holds wings level or heading).
   - **Lateral Modes:**
     - **`HDG`:** Tracks the heading bug on the EHSI.
     - **`NAV`:** Tracks the active navigation source selected on the EFIS/NAV source switch (GPS/FMS from GTN 750 / GNS 530, VOR 1 from KX-155B, or **KNS-80 RNAV** phantom waypoints!).
     - **`HALF BANK`:** Limits bank angle to ~12–15° for passenger comfort at high-altitude cruise (recommended above FL200).
   - **Vertical Modes:**
     - **`IAS` (Recommended for ALL Climbs!):** Holds your current indicated airspeed (e.g., **150–160 KIAS** down low, tapering toward **130–140 KIAS** above FL200). Use the **`UP`/`DN`** pitch rocker on the KMC 321 to adjust selected IAS (changes by ~0.75 kt/sec while held). *Why `IAS` instead of `VS` in climb?* If you climb in `VS` mode and forget to adjust as air thins, the autopilot will pitch higher and higher to chase a climb rate the engine can no longer sustain—straight into a high-altitude stall!
     - **`VS`:** Dial a target vertical speed on the **KAS 297B** (press `ALT/VS` toggle button to switch the display to FPM, dial e.g., `-1500` for descent, press **`ARM`**, or press `VS` on the KMC 321 and adjust with `UP`/`DN`). Best reserved for controlled **descents** or shallow altitude changes.
     - **`CWS` (Control Wheel Steering):** Hold your bound CWS button on the yoke to temporarily hand-fly pitch/roll while keeping the autopilot engaged; releasing CWS syncs the flight director to your new attitude.
4. **EFS 40 Composite Backup Mode:** If an electrical or display failure knocks out either CRT screen in Black Square, press the **Composite (`COMP`)** button on the EFIS control panel to combine both EADI attitude and EHSI navigation onto the surviving display.

### Step 6.2: Level-Off & Cruise Management (FL260 – FL310)
1. **Transition Altimeter:** Passing Transition Altitude (**18,000 ft** in North America, or local TA in Europe), set **`29.92 inHg` / `1013 hPa` (STD)** on both altimeters.
2. **Choosing Your Cruise Profile:**
   - **Max-Speed Cruise (Sweet Spot: FL260 – FL280):**
     - Keep Flap Switch in **`850`** mode and Propeller at **2,000 RPM**.
     - Set Power Lever to the lower of: POH **Max Cruise Torque** (~**100–111% TRQ** at FL260–FL280 depending on OAT), **ITT ≤ 800–840°C** (many real-world owners cap continuous cruise at **780–800°C** to protect hot-section longevity, though 840°C is certified continuous!), or **$N_g$ ≤ 104.0%**.
     - *Expected Performance (ISA):* **317–320 KTAS at FL260** (~66.6 GPH / 441 PPH, 1,365 NM range w/ 45-min reserve), or **~305–319 KTAS at FL280–FL310** (~55–60 GPH, Mach ~0.52).
   - **Long-Range Economy Cruise (FL300 – FL310):**
     - Reduce power to **~65–75% TRQ** (ITT ~680–720°C), Propeller **2,000 RPM**.
     - *Expected Performance:* **~252 KTAS** burning just **~39.2 GPH (258 PPH)** — stretching range to **1,520 NM** with 45-minute IFR reserves!
3. **Pressurization & Oxygen Monitoring:**
   - Verify **Cabin Differential Pressure ($\Delta P$)** stays cleanly within **≤ 6.2 psid** (gives a **sea-level cabin up to 14,390 ft**, ~8,000 ft cabin at FL280, and **9,350 ft cabin at FL310**).
   - Keep **Bleed Air** in **AUTO** (P2.5 air) for lowest ITT and best fuel burn; switch to **HI** (P3.0) only if cabin differential lags at low power or extreme cold cabin heating is required.
   - Check **Cabin Altitude < 10,000 ft** and monitor the Tablet's **Ear Discomfort Index** during altitude changes.
4. **Automatic Fuel Balancing:**
   - In **`AUTO`**, the TBM 850 switches tanks automatically every **10 minutes in flight** (or if imbalance grows), keeping left/right tanks closely matched well within the **15 US gal** imbalance limit.
   - Periodically verify both wing gauges against your **ETM (Engine Trend Monitor)** fuel-used readout—in Black Square, random fuel leaks and fuel-gauge/pump failures can occur! If `AUTO` fails (`AUTO SEL` caution), switch to **`MAN`** and alternate the center pedestal Left/Right selector every 15–20 minutes.
5. **Icing & Weather Radar Management:**
   - If entering visible moisture at **OAT ≤ +5°C**: immediately turn **`INERT SEP` ON** (must be **≤ 200 KIAS** when cycling/activating!), **Prop De-Ice ON**, **Windshield Heat ON**, and **Ignition AUTO/ON**.
   - Wait until ~¼–½ inch of rime/mixed ice builds on the wing leading edges (visible from the cockpit!), then cycle **De-Ice Boots** (`AIRFRAME DE-ICE`) — Black Square models sequential boot inflation and sheds leading-edge ice while non-booted surfaces retain ice.
   - Use the **Bendix RDR 1150XL** in **`WX`** mode (adjust tilt slightly down at high altitude to scan convective cells ahead, avoiding magenta/red cores). Watch for **St. Elmo's Fire** across the windshield in severe convective weather!

> [!NOTE]
> **Why It Matters — Flat-Rating & the 975-SHP Hidden Reserve:**
> Why does the TBM 850 climb to FL260 in 15 minutes and cruise at 320 KTAS while a piston twin runs out of breath at 12,000 ft? Because the **PT6A-66D core is thermodynamically a 1,825-SHP engine**, electronically/mechanically **flat-rated to 850 SHP**. At sea level, you are barely asking for 47% of what the core can burn; as you climb into thin air, air density drops, yet the engine simply opens its fuel metering valve wider and keeps delivering full 850 SHP (or high torque) all the way into the mid-20s without hitting its **840°C ITT** ceiling!

---

## Phase 7: Descent & Approach

The TBM 850 is sleek, fast, and slippery—yet its 91-inch Hartzell propeller gives you a phenomenal built-in speedbrake once you pull torque back. Unlike a turbocharged piston engine, a turboprop does **not** suffer piston shock-cooling, **but** descending in the TBM 850 carries two critical threats: **overspeeding the barber pole ($V_{MO} = 266\text{ KIAS}$)** and **forgetting to re-enable the torque limiter before entering the terminal area**.

### Step 7.1: Top of Descent (TOD) & Re-Arming the Torque Limiter
1. **TOD Planning:**
   - At ~300–320 KTAS descending at **1,500–2,000 fpm**, plan TOD using the classic turbine rule of thumb:
     $$\text{TOD Distance (NM)} \approx \frac{\text{Altitude to Lose (ft)}}{1,000} \times 3 + 10\text{ NM (slowdown buffer)}$$
   - Example: FL280 down to 3,000 ft (25,000 ft to lose) → $25 \times 3 + 10 = \mathbf{85\text{ NM}}$ out.
2. **Disarm `850` Mode BEFORE Descent:**
   - First, confirm torque is **below 100%** (reduce Power Lever smoothly to ~50–70% TRQ).
   - Move the **Flap Switch** aft from **`850`** back to **`UP`**.
   - *Why do this BEFORE TOD (and strictly no later than 1,500 ft AGL)?* Returning to `UP` puts the **700-SHP (100.0% TRQ) torque limiter** back online so if you have to execute an abrupt go-around on short final, you can push the power lever straight forward without overtorquing the gearbox. Doing it with altitude in hand also protects you against the ultra-rare $P_y$ bleed-line failure rollback!
3. **Pressurization Descent Setup:**
   - Dial **Destination Field Elevation + 500 ft** on the pressurization controller's `CABIN ALT` scale (so the cabin smoothly reaches ambient pressure just before touchdown, avoiding a painful pressure bump on landing!).
   - Keep Cabin Rate around **300–500 fpm** (watch the Tablet's **Ear Discomfort Index**!).
4. **Descent Execution:**
   - Select cleared lower altitude on **KAS 297B** and press **`ARM`**.
   - Select **`VS`** mode (**-1,500 to -2,000 fpm**) on the KFC 325.
   - Modulate Power Lever (**~35–55% TRQ**) to keep airspeed **10–15 knots below the $V_{MO}/M_{MO}$ barber pole** (max **266 KIAS**; slow to **≤ 200–220 KIAS** in smooth air below 10,000 ft, and **≤ $V_A = 158\text{ KIAS}$** or ~140 KIAS mid-weight in turbulence!).
   - Passing Transition Level (FL180 in North America), reset altimeters to local **QNH**.
5. **Passing 10,000 ft / Terminal Area:**
   - **Landing / Pulse Lights:** **ON** (for traffic visibility).
   - **Fuel Imbalance:** Verify **< 15 US gal** and **Auto Fuel Selector AUTO**.
   - **Inertial Separator (`INERT SEP`):** Slow below **200 KIAS** and switch **`INERT SEP` ON** (mandatory for approach, landing, and rollout FOD protection!).
   - **Weather Radar:** **STBY** once clear of weather / before landing.

### Step 7.2: Approach & Pattern Configuration Schedule
The TBM 850's approach speeds and torque settings are remarkably predictable when flown "by the numbers":

| Approach Phase | Target Airspeed (KIAS) | Torque (TRQ) | Prop ($N_p$) | Flaps | Gear | Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Terminal / Downwind** | **150 – 160 KIAS** | ~30 – 35% | 2,000 RPM | `UP` | UP | `INERT SEP` ON (≤ 200 KIAS); `850` Mode OFF! |
| **Abeam Numbers / Initial Approach** | **120 – 130 KIAS** | ~25 – 30% | 2,000 RPM | **`TO`** (≤ 178) | **DOWN** (≤ 178) | Gear DOWN + Flaps `TO`; verify **3 GREEN** |
| **Base / Final Approach Fix (FAF)** | **100 – 110 KIAS** | ~22 – 28% | 2,000 RPM | **`TO`** | DOWN | Track ILS/RNAV glideslope; pitch nose down slightly |
| **Short Final (≤ 500 ft AGL)** | **80 – 85 KIAS** ($V_{REF}$) | ~15 – 22% | 2,000 RPM | **`LDG`** (≤ 122) | DOWN | **85 KIAS** heavy / **80 KIAS** light; **YD OFF**! |
| **Over Threshold (50 ft)** | **80 KIAS** | Smoothly → Flight Idle | 2,000 RPM | **`LDG`** | DOWN | Smooth flare; do **not** chop power high! |
| **Touchdown** | **70 – 75 KIAS** | **Flight Idle** | 2,000 RPM | **`LDG`** | DOWN | Mains first, lower nose smoothly → **Beta / Reverse** |

### Step 7.3: Before Landing — The TBM "GIFY" Final Check
Before crossing 500 ft AGL (when the TAWS audio calls *"Five Hundred"*), perform the classic TBM owners' **GIFY** check:
- **G — Gear:** **DOWN**, **3 GREEN** lights illuminated, no red unsafe light.
- **I — Inertial Separator:** **ON** and indicating (`INERT SEP` advisory lit).
- **F — Flaps:** **`LDG` (34°)** selected below **122 KIAS** and verified on the flap indicator (only when landing is assured; note the strong nose-down pitch trim change!).
- **Y — Yaw Damper:** **OFF** (and **Autopilot OFF**; never touch down with Yaw Damper fighting your crosswind rudder!).
- *Confirm also:* **Propeller FULL FORWARD (2,000 RPM)**, **Condition Lever HI IDLE**, **Flap Switch NOT in `850`**, **Aux Boost Pump AUTO**, and **Cabin $\Delta P \approx 0$ PSI**.

> [!CAUTION]
> **Low-Speed Power-On Roll Hazard (BEA Safety Lesson):**
> Real-world TBM safety studies by the French BEA highlight one vital aerodynamic rule: if you get slow on final approach (near 70–75 KIAS with `LDG` flaps) and **slam the Power Lever forward** for a go-around without simultaneous strong right rudder and gentle roll correction, the huge 700-SHP torque reaction and swirling propwash over the wing can induce a sudden, violent **left roll**! Always fly final stabilized at **80–85 KIAS** (never below 80 KIAS with `LDG` flaps), and during any go-around advance power smoothly while applying firm **right rudder** and leveling the wings.

---

## Phase 8: Landing Technique & Rollout

The TBM 850 has **straight-legged (non-trailing-link) main landing gear**—a deliberate engineering trade-off by Socata to preserve maximum wing volume for 290.6 gallons of fuel. Because straight struts lack the trailing-link "cushion" of a King Air or Citation, sloppy airspeed control or flat touchdowns reward you with a firm arrival or a bounce. Fly the numbers, and she kisses the pavement like a glider.

### Step 8.1: Stabilized Final, Flare & Touchdown
1. **Approach Attitude & Energy:**
   - Fly the final glidepath at **85 KIAS** (near MLW of 7,024 lb) or **80 KIAS** (light weight), keeping a slight amount of power on (**~15–20% TRQ**).
   - *Remember Black Square's propeller drag physics:* At Flight Idle with `LDG` flaps deployed, the 91-inch flat-pitched Hartzell disc creates enormous aerodynamic drag. If you chop power to Flight Idle at 100 feet AGL, the nose drops and sink rate spikes rapidly! Keep carrying ~15–20% torque right down to the runway threshold.
2. **Round-Out & Flare (20–30 ft AGL):**
   - Crossing the threshold at **80 KIAS**, begin a smooth, modest flare to arrest the descent rate while **slowly retarding the Power Lever to Flight Idle** (never cross the Flight Idle gate in the air!).
   - Hold a slight nose-high attitude (just enough to let the main wheels kiss first at **~70–75 KIAS**). Do not over-flare—the TBM sits close to the ground and has a relatively low tail-strike margin compared to high-wing turboprops.
3. **Touchdown & Reverse Thrust:**
   - Immediately after the mains touch firmly, gently lower the nosewheel onto the runway (don't hold the nose high—get weight on all three wheels for directional authority).
   - Once all three wheels are planted, smoothly cross the Flight Idle gate into **Beta** and pull into **Reverse Thrust** (monitoring ITT ≤ 840°C and TRQ well within limits).
   - Expected ground roll at sea level, ISA, MLW: **~1,840 ft** (**2,430 ft** over a 50-ft obstacle) — much shorter with crisp reverse!
4. **Exit Reverse by 40 KIAS (FOD Rule!):**
   - As groundspeed decelerates through **40 KIAS**, smoothly return the Power Lever forward out of Reverse into **Beta / Flight Idle** and finish braking gently with toe brakes.
   - *Why out of Reverse by 40 KIAS?* Below 40 knots, reverse propwash blows exhaust gases, gravel, and tarmac debris forward in a recirculating cloud right into the spinning propeller tips and belly intake—causing rapid blade erosion and FOD damage.

---

## Phase 9: After Landing, Cool-Down & Shutdown

Turbine engines love thermal symmetry. Shutting down a blazing-hot PT6A the instant you roll off the runway causes uneven heat soak in the turbine shroud and cokes oil inside the hot bearings. Give the engine a disciplined cool-down.

### Step 9.1: Clearing the Runway
Once clear of the runway hold-short line:
1. **Flaps:** **UP** (never leave flaps down in taxi; verifies `850` is not selected).
2. **Exterior Lights:** **LANDING** OFF, **STROBE** OFF, **TAXI** ON.
3. **Ice Protection:** **Pitot Heat**, **Stall Heat**, **Prop De-Ice**, **Windshield Heat**, and **Boots** — **OFF** (leaving pitot/windshield heat baking on a stationary airplane can overheat elements!). Keep **`INERT SEP` ON** for taxi FOD protection.
4. **Trims:** Reset **Rudder Trim** and **Elevator Trim** toward neutral/TO.
5. **Transponder & Radar:** Transponder **STBY/GND**, Weather Radar **OFF**.
6. **Taxi to Parking:** Modulate taxi speed smoothly using **Beta Range** (Condition Lever still in **HI IDLE**).

### Step 9.2: Thermal Stabilization & Engine Shutdown
1. **Parking Brake:** **SET** at the ramp spot.
2. **Condition Lever:** Pull smoothly from **HI IDLE** back to **LO IDLE** (~52% $N_g$).
3. **Turbine Cool-Down (1–2 Minutes Minimum):**
   - Set **Bleed Air** to **OFF** (reduces compressor load and lets ITT drop faster).
   - Switch **Air Conditioning / High-Draw Accessories** **OFF**.
   - Switch **Avionics Master** **OFF** (protects avionics from shutdown voltage transients).
   - Watch **ITT** stabilize at its lowest idle temperature (typically **~550–620°C**) for at least **1 to 2 minutes** (per Pratt & Whitney Canada PT6A guidelines, 1 minute minimum at lowest stabilized ITT before cutoff).
4. **Propeller Lever:** Pull aft to **FEATHER** (reduces windmilling spin-down time, protects the reduction gearbox from low-oil-pressure rattling, and parks the blades neatly feathered for ramp safety!).
5. **Condition Lever:** Move smoothly from **LO IDLE** to **CUT-OFF** (full aft).
   - *Diagnostic Listen:* Listen as the gas generator coasts smoothly down (in a healthy PT6, $N_g$ should coast down cleanly with zero metallic scraping—typically 20–30 seconds to stop) and watch the feathered Hartzell blades halt briskly.
6. **Post-Shutdown Switches:**
   - **Aux Boost Pump (`AUX BP`):** **OFF**.
   - **Ignition Switch:** **OFF**.
   - **Auto Fuel Selector:** **MAN** (or leave ready per SOP); **Fuel Tank Selector** → **OFF** (for overnight securing).
   - **Inertial Separator (`INERT SEP`):** **OFF** (closes the bypass vane after the engine stops so birds/debris stay out).
   - **Oxygen Master:** **OFF** (prevents slow leak/drain overnight).
   - **All Exterior & Interior Lights:** **OFF**.
   - **Generator Switch:** **OFF**.
   - **Source Selector:** **OFF**.
   - **Crash Lever:** Pull **DOWN** (masters locked OFF — safe for maintenance and ramp crew).
7. **Secure Aircraft:** On the Black Square Tablet, deploy **Wheel Chocks**, install **Engine Intake/Exhaust & Pitot Covers** (once exhaust stubs cool!), open the **Cabin Airstair Door** (or Pilot Door), and check your **ETM** log to verify zero exceedances—Black Square's 260-parameter state saving will remember every switch, fluid level, and ounce of engine health for your next flight!

---

## Quick-Reference Sheet (Socata/Daher TBM 850 — Black Square)

### Power & Configuration Schedule
| Flight Phase | Torque (TRQ) | Prop ($N_p$) | Condition Lever | Flap Switch | Inertial Sep. | Bleed Air | Target Airspeed / Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Start & Stabilization** | Min (Idle) | ~1,100–1,300 RPM | `LO IDLE` (~52% $N_g$) | `UP` | **ON** | **OFF** | Introduce `LO IDLE` at **≥ 13% $N_g$**; Starter OFF at **52% $N_g$** |
| **Taxi (Beta Range)** | Modulate in Beta | ~1,600–2,000 RPM | `HI IDLE` (~70% $N_g$) | `UP` | **ON** | `AUTO` | Control speed with **Beta**, not wheel brakes |
| **Takeoff (700 SHP)** | **95% → 100.0%** | **2,000 RPM** | `HI IDLE` | **`TO` (10°)** | **ON** | `AUTO` | Torque limiter ON; $V_R = \mathbf{85\text{ KIAS}}$; Gear UP < 128 KIAS |
| **Initial Climb** | **100.0%** | **2,000 RPM** | `HI IDLE` | `UP` (≥ 400 ft) | **ON** → OFF | `AUTO` | $V_X = 95$, $V_Y = 123$, En route **140–160 KIAS** |
| **850-Mode Climb** | **Up to 121.4%** *(drops w/ alt)* | **2,000 RPM** | `HI IDLE` | **`850`** | OFF *(ON in ice)* | `AUTO` | Pilot is torque limiter! ITT ≤ 840°C; SL→FL260 in ~15 min |
| **Max-Speed Cruise (FL260–280)** | **~100–111%** *(per OAT/alt)* | **2,000 RPM** | `HI IDLE` | **`850`** | OFF *(ON in ice)* | `AUTO` | **317–320 KTAS** @ FL260 (~66.6 GPH) / ~315 KTAS @ FL280 (~58–60 GPH) |
| **Long-Range Cruise (FL310)** | **~65–75%** | **2,000 RPM** | `HI IDLE` | **`850`** or `UP` | OFF *(ON in ice)* | `AUTO` | **252 KTAS** (~39.2 GPH / 258 PPH), **1,520 NM** range |
| **Descent (TOD)** | **~35–55%** | **2,000 RPM** | `HI IDLE` | **`UP`** *(disarm `850`!)* | OFF → **ON** (≤ 200) | `AUTO` | -1,500 to -2,000 fpm; stay below $V_{MO}$ (**266 KIAS**) |
| **Final Approach (`LDG`)** | **~15–22%** | **2,000 RPM** | `HI IDLE` | **`LDG` (34°)** | **ON** | `AUTO` | **80–85 KIAS** ($V_{REF}$); Gear DOWN (3 green); **YD OFF** |
| **Touchdown & Rollout** | Flight Idle → **Reverse** | 2,000 RPM → Beta | `HI IDLE` | **`LDG`** | **ON** | `AUTO` | Touchdown **70–75 KIAS**; **exit Reverse by 40 KIAS** |
| **Cool-Down & Shutdown** | Idle (1–2 min) | **FEATHER** | `LO IDLE` → `CUT-OFF` | `UP` | **ON** → OFF | **OFF** | Stabilize ITT (~550–620°C) 1–2 min, Feather, then Cut-Off |

---

### Airspeed Limitations (Primary Cockpit Unit: KIAS)
| V-Speed / Limitation | Speed (KIAS) | Notes & Operational Meaning |
|:--- |:--- |:--- |
| **$V_{MO}$** (Max Operating Speed) | **266 KIAS** | Redline / Barber pole (tapers with Mach limit ~$M_{MO} = 0.55$ at high FL) |
| **Max Inertial Separator Operating** | **200 KIAS** | Maximum airspeed to extend/deploy the inertial separator vane |
| **$V_{FE}$ (`TO` Flaps, 10°)** | **178 KIAS** | Maximum speed with Takeoff flaps extended |
| **$V_{LE}$ / $V_{LO}$ (Gear Extend)** | **178 KIAS** | Maximum speed to extend landing gear and fly with gear extended |
| **$V_A$ (Design Maneuvering)** | **158 KIAS** | At MTOW (7,394 lb); reduces at lighter weights (~140 KIAS mid-weight) |
| **$V_{LO}$ (Gear Retract)** | **128 KIAS** | Maximum speed to **retract** gear — retract immediately after positive rate! |
| **$V_Y$ (Best Rate of Climb)** | **123 KIAS** | Clean configuration (en route cruise-climb **140–160 KIAS**) |
| **$V_{FE}$ (`LDG` Flaps, 34°)** | **122 KIAS** | Top of white arc; maximum speed for Landing flaps |
| **$V_G$ (Best Glide)** | **120 KIAS** | Clean, propeller feathered (engine-out glide) |
| **$V_X$ (Best Angle of Climb)** | **95 KIAS** | Obstacle clearance climb (`TO` flaps) |
| **$V_R$ (Rotation Speed)** | **85 KIAS** | Standard MTOW rotation (75–85 KIAS by weight) |
| **$V_{REF}$ (Final Approach)** | **80 – 85 KIAS** | `LDG` flaps (85 KIAS heavy, 80 KIAS light) |
| **$V_{S1}$ (Stall, Clean)** | **81 KIAS** | MTOW, flaps `UP`, gear UP |
| **$V_{S0}$ (Stall, Landing)** | **65 KIAS** | Bottom of white arc; MTOW, `LDG` flaps, gear DOWN |

---

### Engine & Systems Operating Limits (PT6A-66D / TBM 850)
| Parameter | Minimum | Normal Operating | Maximum / Redline Limit |
|:--- |:--- |:--- |:--- |
| **Torque (`850` Mode OFF)** | 0% | 0 – 100.0% | **100.0%** (700 SHP, torque limiter active) |
| **Torque (`850` Mode ON)** | 0% | Per altitude/OAT table | **121.4%** (850 SHP; max **20 sec** overtorque grace before inspection) |
| **ITT (Normal / Continuous)** | — | 550 – 800°C | **840°C** Max Continuous (840–870°C caution / 20s transient) |
| **ITT (Starting Peak)** | < 100°C pre-start dry motor | 700 – 820°C peak | **1,000°C** (5 sec max) / **1,090°C** absolute starting redline |
| **Gas Generator ($N_g$)** | **13%** (fuel intro) / 52% `LO` | 70% `HI IDLE` – 103% | **104.0%** max continuous (**104.1%** redline; ETM flags 105.5%) |
| **Propeller RPM ($N_p$)** | Avoid 450–1,100 yellow band | **2,000 RPM** (1,600–2,000 green) | **2,000 RPM** continuous (**2,050 RPM** transient redline) |
| **Oil Pressure** | **60 PSI** (idle) | **90 – 135 PSI** | **135 PSI** normal max (200 PSI cold-start transient) |
| **Oil Temperature** | **-40°C** start / **+10°C** takeoff | **55 – 99°C** | **104°C** maximum |
| **Fuel Pressure** | **10 PSI** | **10 – 50 PSI** | **50 PSI** |
| **Usable Fuel & Imbalance** | — | **281.6 US gal** (290.6 total; 1,858 lb) | **15 US gal (57 L / ~100 lb)** max lateral imbalance |
| **Pressurization ($\Delta P$) & Ceiling** | 0 psid (landing) | Sea-level cabin to **14,390 ft** | **6.2 psid** max; **FL310 (31,000 ft)** ceiling (**9,350 ft** cabin) |
| **Weights (MTOW / MLW / Ramp)** | ~4,698 lb empty | Useful load ~2,632 lb | **7,430 lb** Ramp / **7,394 lb** MTOW / **7,024 lb** MLW |
| **Electrical System** | **24.0 V** min battery start | **28.0 – 28.5 V** (MAIN Gen) | 300A Main Starter-Gen / 75A Standby Alt / 15 Buses / 85+ Breakers |
