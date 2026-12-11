# Beechcraft Bonanza A36 / A36TC Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the Black Square Bonanza (Steam Gauge Overhaul & Bonanza Professional — MSFS 2020 / 2024)

Welcome to the left seat of the **Beechcraft Bonanza A36** (powered by the **Continental IO-550-B** 300 HP normally aspirated, continuous-flow fuel-injected flat-six) and its high-altitude sibling, the **turbonormalized A36TC** (an A36 fitted with an aftermarket turbonormalizing package maintaining **29.6 in. Hg** sea-level manifold pressure up to ~20,000 ft and cruising comfortably into the flight levels up to **25,000 ft**).

Often called the "Cadillac of the Sky," the Bonanza is a remarkably clean, Utility-Category-strong airframe with heavy electric landing gear, an unforgivingly slick descent profile, and a big-bore Continental engine that rewards disciplined thermal and mixture management. **Black Square's Analog Bonanza (Steam Gauge Overhaul)** and its standalone successor **Bonanza Professional** (MSFS 2020 & 2024) bring every wire, valve, and thermodynamic quirk to life: 80–110+ circuit-breaker-backed failures, a fully functional **JPI EDM-800** engine monitor with **Lean Find**, continuous-flow fuel injection with **vapor lock** and **flooding**, **spark plug fouling** from rich ground idling, realistic **magneto impulse couplings**, working **oxygen depletion**, **carbon monoxide detection**, **tip tank transfer pumps**, and **12 hot-swappable avionics configurations** (including no-GPS IFR with the **KNS-81 RNAV**).

This tutorial guides you from a completely **Cold & Dark** ramp all the way through **cold/hot starts, run-up, takeoff, climb, ROP/LOP cruise leaning, KFC 150 autopilot operation, speedbrake-style descent, landing, and thermal cool-down**. Every checklist action tells you **what to click in the Black Square cockpit** and explains **how the real Bonanza works** underneath the cowling.

---

## 0. Before You Fly: Black Square Orientation & Setup

### Airspeed Units & Variant Overview
> [!IMPORTANT]
> **Primary Airspeed Scale is KIAS (Knots Indicated Airspeed):**
> Unlike vintage 1940s–1960s Bonanzas calibrated in statute MPH, the mid-2000s A36 and A36TC cockpit Airspeed Indicator (ASI) uses **KIAS** on its primary outer scale. Throughout this guide, speeds are listed in **KIAS** (with approximate MPH equivalents in the Quick-Reference tables).
>
> **Which Black Square Piston Variant Are You Flying?**
> - **A36 (Normally Aspirated):** Continental **IO-550-B** (300 HP @ 2,700 RPM), **74 US gal** usable fuel (**104 US gal** with Black Square's optional **+30 gal Tip Tanks**). Practical cruise: 7,000–12,000 ft.
> - **A36TC (Turbonormalized):** IO-550-B with aftermarket turbonormalizer (300 HP @ **29.6 in. Hg** & 2,700 RPM up to ~20,000 ft critical altitude; **1,650°F** TIT limit; **25,000 ft** ceiling; onboard oxygen required at altitude). *(Note: Real-world factory Beechcraft A36TC/B36TC models used the ground-boosted TSIO-520-UB at **36.0 in. Hg**; Black Square models the aftermarket turbonormalized 29.6 in. Hg installation. Bonanza Professional also includes a third airframe — the PT6A-powered **B36TP** turboprop — which uses separate turbine procedures not covered in this piston manual.)*

> [!TIP]
> **Black Square Mod Quirks & Hardware Tips:**
> - **Analog Bonanza vs. Bonanza Professional UI:** In *Steam Gauge Overhaul — Analog Bonanza*, configure failures, engine maintenance (fouling/damage repair), and options through the **Bendix RDR1150XL Weather Radar** display (press `AUX` / Systems pages) and the radio-swap switches on the right subpanel. In *Bonanza Professional* (MSFS 2020/2024), everything lives cleanly inside the **EFB Tablet** — including interactive chocks, engine preheater, and ground power cart!
> - **Hide the Yoke:** Click the base/center boss of the pilot's control yoke to hide it — essential for reading the lower electrical switch panel and landing gear lights.
> - **Turbonormalized Mixture Axis Caveat:** In the turbonormalized A36TC, Black Square simulates custom high-altitude mixture sensitivity and fuel-flow scaling. If your hardware mixture lever behaves erratically above 10,000 ft, check the Black Square manual's axis binding note and verify no secondary controller is double-bound to `MIXTURE`.
> - **Honeycomb Alpha / Bravo Users:** Ensure your physical magneto key is set to `OFF` before loading Cold & Dark (or unbind the starter switch) so MSFS does not silently flip the ignition key or lock out the starter.
> - **Environmental Drag:** Opening the **cowl flaps** or running the **air conditioner** (which deploys a belly condenser scoop) increases aerodynamic drag and noticeably trims a few knots off cruise TAS!

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nTablet, Fuel & 28V Bus"] --> B["2. Engine Start\nCold Prime or\nHot Vapor Purge"]
    B --> C["3. Warm-Up & Taxi\nLean Aggressively\nOil >= 75F"]
    C --> D["4. Run-Up\n1700 RPM, Mags,\nProp 3x, Alt Air"]
    D --> E["5. Takeoff\nFull / 29.6in, 2700 RPM\nRotate 73 KIAS"]
    E --> F["6. Climb & Cruise\n110-120 KIAS Climb\nEDM-800 ROP/LOP\nKFC 150 AP"]
    F --> G["7. Descent & Approach\n154 KIAS Gear & Flaps\nSpeedbrake Utility"]
    G --> H["8. Landing\n80-85 Final, 65-70 Touch\nNo Porpoising"]
    H --> I["9. Cool-Down & Shutdown\nTurbo Spool-Down\nCutoff RPM Check"]
```

---

## Phase 1: Cold & Dark — Preflight, Safety & 28V Electrical Prep

### Step 1.1: Exterior Walkaround & Tablet / Payload Setup
1. **Static Elements & Covers (Bonanza Pro Tablet):** Remove **wheel chocks**, **pitot tube cover**, **engine inlet plugs**, and **control lock**.
2. **Cold-Weather Preheating:** If Outside Air Temperature (OAT) is below **20°F (−7°C)**, connect the **Engine Preheater** via the Tablet until oil and cylinder temperatures rise above freezing before cranking — cranking thick, frozen oil accelerates engine wear and triggers extreme cold oil pressure spikes (> 100 PSI).
3. **Ground Power Cart (Optional):** Connect the **External Power Cart (GPU)** if performing extended avionics programming or cold-weather starts to preserve the 24V ship battery.
4. **Avionics Suite Selection:** Choose your desired stack (e.g., **GTN 750 + KX-155B**, **GNS 530W + GNS 430W**, or pure analog **dual KX-155B + KNS-81 RNAV + KR 87 ADF**).
5. **Fuel & Weight Check:** Verify takeoff weight is within **3,650 lbs** (standard A36) and check CG is inside the envelope (aft baggage + rear club seats shift CG aft!). Verify fuel quantity in the **Left Main** and **Right Main** tanks (up to **37 US gal usable per side = 74 US gal**), plus **Tip Tanks** (**+15 gal per side = +30 gal**, total **104 US gal usable** if equipped).

### Step 1.2: Cockpit Mechanical & Fuel Setup
1. **Parking Brake:** Pull handle out and verify **SET**.
2. **Landing Gear Handle:** Verify **DOWN** (guarded wheel-shaped knob down).
3. **Flap Switch:** Verify **UP** (0°).
4. **Circuit Breakers:** Scan all 80+ thermal breakers on the right subpanel — verify all are **IN**.
5. **Avionics Master & All Electrical Switches:** Verify **OFF** (prevents starter voltage spikes from frying avionics and reduces battery draw).
6. **Air Conditioning:** **OFF** (reduces starting drag on the accessory belt and keeps the belly condenser scoop retracted).
7. **Cowl Flaps:** Pull/set to **FULL OPEN** (maximum cooling airflow for ground operations).
8. **Alternate Air:** Push **IN / CLOSED** (normal filtered ram-air intake).
9. **Fuel Tank Selector Valve *(floor left of pilot's legs)*:** Select the fuller main tank (**LEFT MAIN** or **RIGHT MAIN**).
10. **Tip Tank Transfer Switches *(if equipped)*:** Verify **OFF** (never transfer tip fuel into full main tanks, or fuel will vent overboard!).
11. **Oxygen System *(A36TC or high-altitude NA)*:** Check **Oxygen Pressure Gauge** (normal full bottle **1,500–1,850 PSI**; minimum usable **400 PSI**). Verify cabin oxygen knob is **OFF** until climbing above 10,000 ft.

> [!NOTE]
> **Why There Is No "BOTH" Position on the Bonanza Fuel Selector:**
> Unlike a high-wing Cessna 172, the low-wing Bonanza feeds its Continental IO-550-B through a **LEFT / RIGHT / OFF** selector valve. Why? Because Continental's continuous-flow fuel injection uses an engine-driven fuel pump that circulates *excess* fuel and vapor back to the wing through a **vapor-return line** (typically to the selected tank on late-model A36s). A gravity-fed "BOTH" cross-connection would risk unporting one tank in a slip or flooding the opposite tank via return flow. You must consciously swap tanks every **30–60 minutes** in flight to keep lateral balance within limits!

### Step 1.3: Electrical Power-Up & Pre-Start Checks
1. **Battery Master Switch (`BAT`):** **ON**.
2. **Alternator Master (`ALT`) & Standby Alternator (`STBY ALT`):** **ON** (the Standby Alternator sits dormant on standby and automatically picks up essential loads at 20A if the primary 100A alternator fails).
3. **Bus Voltage Check:** Verify battery voltage reads **≥ 24.0 V** (or ~28.0 V if GPU is connected).
4. **Landing Gear Position Lights:** Verify **3 GREEN** safe lights illuminate (press-to-test).
5. **Annunciator Panel & Stall Warning Test:** Press **Annunciator Test** — confirm all warning lamps light (LOW BUS VOLTS, ALT LOAD, OIL PRESS, FUEL FLOW, etc.).
6. **Fuel Quantity Gauges:** Cross-check Left and Right Main (and Tip Tank, if installed) needles against your preflight fuel plan.
7. **CO Detector:** Verify indicator dot/readout shows **Normal / Clear** (Black Square simulates exhaust manifold cracks leaking CO into cabin heat!).
8. **Beacon Light:** **ON** (alerts ramp traffic before prop rotation).

---

## Phase 2: Engine Start (Continental Fuel Injection — Cold vs. Hot Start)

The **Continental IO-550-B** uses a **continuous-flow fuel injection system** (no carburetor, no carburetor ice!). Fuel is metered continuously to a top-mounted **fuel manifold valve ("spider")** and sprayed straight into all six intake ports. Starting it cleanly depends entirely on whether the engine is **cold** or **hot-soaked**.

### Procedure A: Normal Cold Start *(Engine Cool / First Flight of Day)*
1. **Propeller Control:** **FULL FORWARD** (High RPM / Fine Pitch).
2. **Throttle:** **FULL FORWARD** (Open) for priming.
3. **Mixture:** **FULL RICH** (Forward).
4. **Clear Prop:** Visually verify area clear outside — *"Clear Prop!"*
5. **Prime via Aux Fuel Pump:**
   - Flip **Aux Fuel Pump** switch to **HI** for **3–5 seconds** (watch the **Fuel Flow** gauge surge to **~4–6 GPH** and stabilize — longer, up to 6–8 seconds, in very cold air).
   - Flip **Aux Fuel Pump** back to **OFF**.
6. **Set Start Throttle:** Retard **Throttle** to **½ inch open (~10–15% travel)** — *or leave open 1/4 inch on cold mornings*.
7. **Crank Starter:**
   - Turn Magneto/Ignition key through `R` → `L` → `BOTH` → push/twist to **`START`**.
   - Listen for the distinct metallic *clack-clack* of the **magneto impulse couplings** in Black Square's sound engine!
   - Release the key back to **`BOTH`** the instant the IO-550 catches. *(Starter limit: crank max **30 seconds**, then cool 2–3 minutes if it fails to catch.)*
8. **Immediate Post-Start Check:**
   - **Throttle:** Adjust immediately to **1,000 RPM** (never exceed 1,200 RPM on a cold engine).
   - **Oil Pressure:** Must rise into the green (**30–60 PSI**, or up to 100 PSI cold) within **30 seconds**. If no oil pressure in 30 seconds, pull Mixture to **IDLE CUT-OFF** immediately!
   - **Disconnect GPU** (if used) via the Tablet once engine is stable.

### Procedure B: Hot Start & Vapor Lock Recovery *(Engine Shut Down < 60–90 Min Ago)*
> [!WARNING]
> **Why Hot Continentals Refuse to Start (Vapor Lock):**
> After shutdown, heat radiates upward from the six hot cylinders directly into the aluminum **fuel spider** and steel injector lines sitting on top of the crankcase. Aviation gasoline (100LL) boils inside those lines, filling them with **fuel vapor bubbles** instead of liquid fuel. If you prime normally with Mixture Rich, you flood the intake ports while the injector lines still spit vapor!

**The Real-World & Black Square Continental Vapor-Purge Procedure:**
1. **Throttle:** **HALF TO FULL OPEN** (keeps air flowing and prevents raw-fuel pooling).
2. **Mixture:** **IDLE CUT-OFF** (full aft — closes the metering valve to the spider so NO fuel enters the cylinders!).
3. **Purge Vapor Lines:** Flip **Aux Fuel Pump** to **HI** for **30 to 60 seconds** (up to 90 seconds on scorching summer ramps).
   - *What is happening?* With Mixture in Idle Cut-Off, the high-pressure boost pump forces cool, liquid fuel from the wing tank through the engine-driven pump and back to the tank via the **vapor-return line**, flushing vapor bubbles out and cooling the pump housing! Watch Fuel Flow stay near zero during the purge.
4. **Aux Fuel Pump:** **OFF**.
5. **Normal Warm Start:**
   - Set **Throttle** to **¼ open**.
   - Set **Mixture** to **FULL RICH** (or briefly blip Aux Pump **HI** for 1–2 seconds until Fuel Flow twitches, then **OFF**).
   - Engage **`START`**. If the engine sputters after catching due to residual vapor in the spider, briefly flick **Aux Fuel Pump** to **LO** (never HI once running unless needed for momentary surge) until idle smooths out, then **OFF**.
6. **If Flooded:** Throttle **FULL OPEN**, Mixture **IDLE CUT-OFF**, Aux Pump **OFF**, crank until it fires, then smoothly advance Mixture to **FULL RICH** while simultaneously pulling Throttle back to **1,000 RPM**.

---

## Phase 3: After Start, Warm-Up & Taxi

### Step 3.1: Aggressive Ground Leaning & Electrical Verification
1. **Lean Aggressively for Taxi:**
   - Once idling smoothly at **1,000 RPM**, pull the **Mixture** vernier aft **1–2 inches** (watch RPM rise slightly by 25–50 RPM, then lean just shy of roughness).

> [!CAUTION]
> **Black Square Spark Plug Fouling Simulation:**
> Continental IO-550 engines run notoriously rich at idle. Taxiing for 10 minutes at **Full Rich** deposits lead and carbon fouling directly onto the lower spark plugs (`L:var_engineFouling`), causing rough running, oscillating Manifold Pressure/Fuel Flow needles, and excessive magneto drops during run-up! **Always lean aggressively for taxi** (and restore Full Rich during your Before Takeoff checklist — you literally *cannot* take off leaned because the engine will stumble if you advance throttle!).
2. **Electrical & Alternator Check:**
   - Verify **Main Alternator** charging (**28.0–28.5 V**, positive Loadmeter indication).
   - Verify **LOW BUS VOLTS** and **ALT** annunciators are **EXTINGUISHED**.
3. **Avionics Master:** **ON**.
   - Allow GPS (**GTN 750 / GNS 530W**), **JPI EDM-800**, **KFC 150 Autopilot** (watch for self-test completion!), and **KNS-81 / KX-155B** to boot.
   - Check **Vacuum Suction Gauge**: **4.8–5.2 in. Hg** (gyros spinning up).
4. **Flight Plan, Radios & Altimeter:**
   - Obtain ATIS/AWOS, set **Altimeter**, verify slaved **HSI** matches magnetic compass, set **Transponder** to `ALT` (or `GND` per airport SOP) with assigned squawk, and program your departure route/frequencies.
5. **Exterior Lights:** **NAV** lights ON (as required), **Taxi Light** ON.

### Step 3.2: Taxi & Steering Handling
1. **Release Parking Brake** and test toe brakes immediately upon rolling.
2. **Steering:** The A36 features positive, direct-linked **nosewheel steering** via the rudder pedals (~17° left/right authority, tightening with light differential toe braking). Keep taxi speed brisk-walk slow (10–15 kt) and avoid riding the brakes.
3. **Flight Instruments Check During Turns:** Confirm Turn Coordinator banks properly, HSI rotates smoothly, and ball swings opposite the turn.
4. **Warm-Up Target:** Monitor **Oil Temperature**. Do **NOT** exceed **1,700 RPM** until **Oil Temp ≥ 75°F (24°C)** and **Oil Pressure is 30–60 PSI**.

---

## Phase 4: Engine Run-Up & Before Takeoff

Position the Bonanza into the wind on the run-up pad, hold brakes (or set Parking Brake), and confirm **Oil Temp ≥ 75°F (24°C)**.

### Step 4.1: Engine Run-Up Checklist
1. **Mixture:** **FULL RICH** *(for field elevations below ~3,000 ft; at high density-altitude airports > 5,000 ft, lean for smooth maximum takeoff fuel flow per POH on the NA A36 — keep **FULL RICH** on the turbonormalized A36TC!)*.
2. **Throttle:** Smoothly advance to **1,700 RPM**.
3. **Propeller Exercise (3 Cycles):**
   - Pull **Propeller** vernier smoothly aft until RPM drops **100–300 RPM**, then return **FULL FORWARD**. Repeat **3 times** (flushes cold oil from the Hartzell propeller hub and confirms governor response; watch oil pressure dip briefly and recover).
4. **Magneto Check:**
   - Switch ignition key from `BOTH` → `R` → `BOTH` → `L` → `BOTH`.
   - **Limits:** Maximum drop **150 RPM** on either magneto; maximum differential **50 RPM** between Left and Right.
   - *Suspect Spark Plug Fouling?* If a mag drops > 150 RPM or runs rough, advance to **2,000–2,200 RPM**, lean mixture aggressively until **EGT peaks** on the **EDM-800**, hold **30–60 seconds** to burn lead deposits off the plugs, enrich, and retest!
5. **Alternate Air Check:**
   - Pull **Alternate Air** knob **OUT (OPEN)** briefly — confirm slight drop in RPM / Manifold Pressure (proves the induction bypass door opens), then push **IN (CLOSED)**.
6. **Engine Gauges & Suction:**
   - Oil Pressure **30–60 PSI**, Oil Temp **≥ 75°F**, CHT **< 380°F**, Vacuum **4.8–5.2 in. Hg**, Bus **28.0–28.5 V**.
7. **Throttle:** Retard to **1,000 RPM** (check smooth idle at ~600–700 RPM briefly, then return to 1,000 RPM).

### Step 4.2: Before Takeoff Configuration
1. **Flight Controls:** Full, free, and correct movement (check ailerons, elevator, rudder).
2. **Fuel Selector:** Confirm on **FULLEST MAIN TANK** (Left or Right Main); **Tip Tank Transfers OFF**.
3. **Electric Trim & Takeoff Trim:**
   - Test **Electric Pitch Trim** switch (yoke) — confirm smooth motion and verify **AP / Trim Disconnect** button works.
   - Set **Elevator Trim** to **Takeoff** mark (**~3°–5° nose-up**, adjusted slightly more nose-up if heavily forward-loaded or solo, closer to neutral if aft-loaded).
   - Set **Aileron Trim** to **0 (Neutral)**.
4. **Wing Flaps:** **UP (0°)** for normal takeoff *(Approach 12° optional for short/soft-field takeoff)*.
5. **Cowl Flaps:** **FULL OPEN** (critical for climb cooling!).
6. **Autopilot:** **OFF** (Flight Director optional; pre-set initial altitude in **KAS 297B** and runway heading bug on HSI).
7. **Doors & Windows:** Confirm cabin door, rear double club doors, and storm window **LATCHED** (an unlatched storm window or door in Black Square creates loud wind noise and drag!).
8. **Lights & Pitot Heat:** **Strobe Lights ON**, **Landing Light ON**, **Pitot Heat ON** (if IMC or OAT < 40°F/4°C).
9. **Aux Fuel Pump:** **OFF** (the IO-550 engine-driven fuel pump supplies full takeoff fuel flow; Aux Pump is emergency-only on takeoff).

---

## Phase 5: Takeoff & Initial Climb

### Step 5.1: Takeoff Roll & Rotation
1. **Line Up:** Align with runway centerline; verify HSI matches runway magnetic heading.
2. **Smooth Full Power:**
   - Smoothly advance **Throttle** to **FULL FORWARD** (taking ~3 seconds — never slam the throttle on a turbonormalized engine!).
   - **Normally Aspirated A36:** Expect **~29–30 in. Hg** (at sea level), **2,700 RPM**, and **~27.4 GPH** fuel flow.
   - **Turbonormalized A36TC:** Watch Manifold Pressure stabilize right at the **29.6 in. Hg** redline (automatic wastegate), **2,700 RPM**, and **32–35 GPH** fuel flow! *(If MP tries to creep past 29.6" Hg on a cold day, ease throttle slightly to stay at or below 29.6" Hg.)*
   - *Right Rudder:* Expect firm **right rudder** pressure to counter P-factor and spiraling slipstream from 300 HP.
3. **Instrument Scan:** Verify airspeed alive, green oil pressure, **2,700 RPM**, and full takeoff fuel flow before passing 50 KIAS.
4. **Rotation at 73 KIAS:**
   - At **73 KIAS**, apply smooth, deliberate back pressure to pitch nose up to **~+10°** (the Bonanza's heavy nose requires a noticeable pull at rotation, easing as speed builds toward trim speed).
   - Climb through 50 ft AGL at **$V_x$ = 84 KIAS** (obstacle clearance) and accelerate toward **$V_y$ = 100 KIAS**.

### Step 5.2: Cleanup & Climb Transition
1. **Gear Retraction:** Once positive rate of climb is confirmed and no usable runway remains, pull out and move **Landing Gear Handle** to **UP**.
   - *Beechcraft Hallmark:* The Bonanza's powerful electric motor and bellcrank linkage retract all three wheels in just **~4.5 seconds** — watch the gear-in-transit light extinguish and confirm zero green lights!
2. **Flaps (if Approach 12° used):** Retract to **UP (0°)** above **85 KIAS**.
3. **Cruise Climb Transition (500–1,000 ft AGL):**
   - Lower the nose to accelerate to **110–120 KIAS** (**Cruise Climb**).
   - *Why 110–120 KIAS instead of $V_y$ (100 KIAS)?* Both the NA IO-550-B and turbonormalized A36TC generate massive waste heat at 300 HP. Pitching down 2–3° to **115–120 KIAS** gives you dramatically better forward visibility over the long cowling *and* forces significantly higher cooling airflow across the rear #2 and #6 cylinders — keeping **CHTs safely below 380–400°F**!
   - **Power in Climb:**
     - **A36 (NA):** Leave **Throttle FULL FORWARD** and **2,700 RPM** (or reduce to **2,500 RPM** for noise abatement after 1,000 ft AGL). Above 5,000 ft, lean smoothly to maintain target climb EGT (~1,300°F / takeoff EGT target) as ambient density drops.
     - **A36TC (Turbonormalized):** Maintain **29.6 in. Hg / 2,700 RPM** (or **2,500 RPM** cruise climb) and **FULL RICH** (32–35 GPH) all the way up to cruise altitude — the wastegate automatically holds sea-level manifold pressure up to ~20,000 ft, so you **must keep high fuel flow** for detonation and CHT protection!
   - **Landing Light:** **OFF** passing 1,000 ft AGL (or 10,000 ft per airline-style SOP).
   - **Oxygen:** Passing **10,000 ft MSL**, pull the **Oxygen Knob ON** and monitor bottle pressure & depletion rate (mandatory above 12,500 ft for > 30 min and continuously above 14,000 ft).

---

## Phase 6: Climb, Cruise, Engine Leaning & Autopilot Mastery

### Step 6.1: Level-Off & Cruise Power Setup
1. **Accelerate Before Pulling Power:** Level off at cruise altitude and let the sleek A36 accelerate to cruise airspeed with climb power still set (gets you "on the step" faster).
2. **Cowl Flaps:** Smoothly set to **CLOSED** (watch airspeed jump by ~3–5 knots; crack slightly to Trail only if any cylinder exceeds **380–400°F**).
3. **Set Cruise Power:**
   - **A36 (Normally Aspirated, 7,000–11,000 ft):** **Full Throttle** (typically 21–23 in. Hg at altitude) or **23–25 in. Hg** down low; **Propeller 2,300–2,500 RPM**.
   - **A36TC (Turbonormalized, 14,000–25,000 ft):** **27.0–29.6 in. Hg** (up to critical altitude ~20,000 ft); **Propeller 2,300–2,500 RPM**.

### Step 6.2: Precision Mixture Leaning with the JPI EDM-800
> [!IMPORTANT]
> **Avoid the "Red Box" (0°F to +50°F Rich of Peak at > 65% Power):**
> Never cruise with your mixture sitting right at or just rich of peak EGT at high power! That narrow zone produces peak internal cylinder pressures (ICP) right at Top Dead Center — spiking CHTs above 420°F, inviting detonation, and steadily degrading engine health in Black Square. Always park your mixture cleanly **Rich of Peak (50–100°F ROP)** *or* **Lean of Peak (20–50°F LOP)**.

**Using `LF` (Lean Find) on the JPI EDM-800:**
1. Press the **`LF`** button on the **EDM-800** bezel.
2. Begin pulling the **Mixture** vernier smoothly aft (leaning) at a steady rate (~10–15°F/sec). Watch the six vertical EGT bars climb on the display.
3. **Option A — Rich of Peak (ROP) Cruise (Max Speed):**
   - As soon as the *first* cylinder peaks (the EDM-800 flashes that cylinder column and displays `PEAK`), stop leaning and **enrich** smoothly until that hottest cylinder drops **50–100°F Rich of Peak** (`-50` to `-100` on the rich side).
   - *Typical Result:* **~15.5–17.5 GPH**, **165–174 KTAS** (NA) or **195–205 KTAS** (TC @ FL180–220). Keep **CHT ≤ 380°F** (target) and **TIT ≤ 1,600°F** (hard limit **1,650°F**).
4. **Option B — Lean of Peak (LOP) Cruise (Coolest Engine & Max Range):**
   - Instead of stopping at peak, press `LF` (set to LOP mode if supported, or continue past peak) and smoothly pull mixture **straight through peak** until the *last* cylinder peaks, then lean an additional **20–50°F Lean of Peak** (typically **~12.0–14.0 GPH**).
   - *Typical Result:* **CHTs plunge by 30–50°F** (often sitting at a chilly 310–350°F!), fuel burn drops 20–25%, and you only give up ~8–10 knots (**155–165 KTAS** NA / **185–195 KTAS** TC)! Verify the engine runs glass-smooth (matched fuel injectors) and **TIT ≤ 1,600°F**.

### Step 6.3: Fuel Management & Tip Tank Transfers
1. **Main Tank Balancing:** Burn from the starting tank for **1 hour** (to create room for tip transfers and maintain lateral balance), then switch the floor **Fuel Selector** to the opposite main tank and alternate every **30–60 minutes**. Never allow more than ~15 gallons imbalance between wings.
2. **Tip Tank Transfer *(if equipped)*:**
   - Once the corresponding **Main Tank** is down by at least **15–20 gallons** (half full or less), flip that wing's **Tip Tank Transfer Pump** switch **ON**.
   - Watch the main tank fuel gauge steadily rise as fuel pumps inboard from the tip tank (**15 gal usable per tip = 30 gal total** in Black Square).
   - Switch the transfer pump **OFF** as soon as the tip tank empties (or main tank approaches full) — never run the pump dry for extended periods or overflow the main tank!

### Step 6.4: Autopilot & Avionics Workflows

#### A. Bendix/King KFC 150 Autopilot + KAS 297B Altitude Preselector
1. **Pre-Engagement:** Verify Flight Director (`FD`) is clear of faults (self-test passed on ground) and aircraft is reasonably trimmed.
2. **Basic Engagement:**
   - Press **`FD`** (activates Flight Director bars on Attitude Indicator) and **`AP`** (engages pitch & roll servos).
   - **Lateral Modes:** Press **`HDG`** (tracks HSI heading bug) or **`NAV`** (tracks GPS/VOR/RNAV active course — set CDI source on GTN/GNS or NAV switch first!).
   - **Vertical Modes (KAS 297B):** Dial your target altitude into the **KAS 297B** outer/inner knobs, press **`ARM`** (arms altitude capture), then dial a climb/descent rate in **VS** mode (`ENG` on KAS 297B) *or* use the **`UP` / `DN`** pitch rocker on the KFC 150 bezel to hold desired climb/descent attitude.
   - **Altitude Hold:** Press **`ALT`** to lock current pressure altitude.
   - **Control Wheel Steering (`CWS`):** Hold CWS (if bound) to hand-fly a new pitch/bank attitude without disconnecting the autopilot, then release to lock it.
   - **Approaches:** Press **`APR`** when intercepting an ILS/LPV localizer and glideslope (or **`BC`** for Back Course).

#### B. Swappable Avionics Modes (GPS vs. Classic No-GPS IFR)
- **Modern GPS Stack (GTN 750 / GNS 530W + 430W):** Verify CDI is in `GPS` for enroute LNAV/RNAV and switches to `VLOC` for ILS/VOR approaches.
- **Classic No-GPS IFR (Dual KX-155B + KNS-81 RNAV + KR 87 ADF):**
  - Tune your reference **VOR/DME** frequency into the **KNS-81** (`FRQ`), enter a **Radial (`RAD`)** and **Distance (`DST`)** offset to create a phantom RNAV waypoint anywhere within VOR reception range, select **`RNAV`** mode (`RNV ENR` or `RNV APR`), and couple **`NAV`** on the **KFC 150**! *(In Bonanza Professional, the KNS-81 couples directly to the KFC 150 autopilot with zero GPS required!)*

---

## Phase 7: Descent & Approach — The 154-Knot Speedbrake Advantage

The Bonanza A36 is notoriously slippery: reduce power carelessly without a plan, and you will either dive into the yellow arc (**> 167 KIAS**) or shock-cool a scorching-hot cylinder head. Plan your Top of Descent (TOD) early and exploit the Bonanza's signature engineering gift: **a 154 KIAS landing gear and approach flap speed!**

### Step 7.1: Top of Descent & Engine Cooling Discipline
1. **TOD Planning Rule of Thumb:** At **500 fpm** and ~160–180 KTAS groundspeed, start down roughly **3 NM per 1,000 ft** of altitude to lose (e.g., 10,000 ft to lose → begin descent **30 NM** out).
2. **Smooth Power Reduction (Anti-Shock-Cooling):**
   - Keep **Cowl Flaps CLOSED** throughout the descent (retains engine heat).
   - Reduce **Manifold Pressure** smoothly by **1–2 in. Hg per minute** down to **18–22 in. Hg** (leaving RPM at **2,300–2,500 RPM**). Never chop throttle to idle at 18,000 ft!
   - Enrich the **Mixture** gradually as you descend through thicker air so the engine never gets excessively lean, keeping **CHTs above ~280°F** and cooling rate **< 50°F/min**.
   - **Keep Airspeed in the Green Arc (≤ 167 KIAS)** if descending into turbulence or convective clouds!
3. **Oxygen Off:** Passing below **10,000 ft MSL**, push the **Oxygen Knob** **OFF**.

### Step 7.2: The 154 KIAS Speedbrake Technique
> [!TIP]
> **Using Gear & Approach Flaps as Speedbrakes:**
> Most retractable singles force you to slow to 105–120 KIAS before dropping the gear. Not the Beechcraft Bonanza! Its rugged electric gear and Approach Flaps (**12°**) are both certified to **$V_{lo}$ / $V_{le}$ / $V_{fe}$ (Approach) = 154 KIAS**.
> - Need to slow down fast for ATC spacing or drop rapidly onto a steep glideslope without chopping the throttle to idle? Slow gently below **154 KIAS**, drop **Approach Flaps (12°)** and **Landing Gear DOWN**, and leave power at **15–17 in. Hg** — the huge main gear doors and wheels act like instant airbrakes, settling you straight into a rock-solid **110 KIAS** approach speed while keeping the engine warm!

### Approach & Pattern Configuration Table (A36 / A36TC)

| Approach Segment | Manifold Pressure | Prop RPM | Mixture | Gear | Flaps | Cowl Flaps | Target Airspeed |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Initial Arrival / Descent** | 18–22" Hg | 2,300–2,500 | Enrich smoothly | UP | UP (0°) | CLOSED | **155–165 KIAS** (≤ 167 KIAS in bumps) |
| **Pattern Entry / Downwind** | 16–18" Hg | 2,300–2,500 | Full Rich (or Best Power high DA) | UP → **DOWN** (≤ 154) | UP → **12°** (≤ 154) | CLOSED | **120 → 110 KIAS** |
| **Abeam Threshold / FAF (3° GS)** | **15–17" Hg** | 2,300–2,500 | **Full Rich** | **DOWN (3 Green)** | **Approach (12°)** | CLOSED | **110 KIAS** (~500–600 fpm descent) |
| **Base Leg** | 13–15" Hg | 2,500 | **Full Rich** | **DOWN (3 Green)** | **12° → 30°** (≤ 124) | CLOSED | **95 KIAS** |
| **Final Approach** | 12–15" Hg (as req) | **2,700 RPM** *(short final)* | **Full Rich** | **DOWN (3 Green)** | **Full (30°)** | CLOSED | **80–85 KIAS** |
| **Short Final / Threshold** | Smooth → **Idle** | **2,700 RPM** | **Full Rich** | **DOWN (3 Green)** | **Full (30°)** | CLOSED | **75–80 KIAS** → Touch **65–70 KIAS** |

### Step 7.3: Before Landing Checklist (`GUMPS` — On Downwind / Prior to FAF)
- **G — Gas:** **Fuel Selector** on **FULLEST MAIN TANK**; Tip Tank Transfers **OFF**; Aux Fuel Pump **OFF**.
- **U — Undercarriage:** Airspeed ≤ **154 KIAS** → **Landing Gear Handle DOWN** → verify **3 GREEN** lights & Gear Warning Horn silent!
- **M — Mixture:** **FULL RICH** *(or Best Power if landing at high-elevation airport > 5,000 ft DA in NA A36; Full Rich in A36TC)*.
- **P — Propeller & Power:** **2,500 RPM** on base → **FULL FORWARD (2,700 RPM)** on short final once landing is assured (ready for an instant go-around!).
- **S — Switches, Seatbelts & Speed:** **Landing Light ON**, **Air Conditioning OFF** (retract condenser scoop for maximum go-around climb performance!), Autopilot **OFF** before minimums, Approach Flaps **12°** (≤ 154 KIAS) → Full Flaps **30°** (≤ 124 KIAS).

---

## Phase 8: Landing Technique — Speed Discipline & Nosewheel Protection

The Bonanza A36 is one of the finest-handling landing airplanes ever built — *provided* you nail your final approach speed and trim properly for the flare. Because the stretched A36 carries a heavy 300-HP Continental far ahead of the main wing spar, it tends to be nose-heavy when flying solo or lightly loaded.

### Step-by-Step Landing Technique
1. **Nail Final Speed (80–85 KIAS):**
   - Cross the runway fence at **75–80 KIAS** with **Full Flaps (30°)** and **3 GREEN** gear lights verified.
   - *Why speed discipline matters:* Carry even 10 extra knots (90–95 KIAS) over the threshold and the sleek Bonanza will float endlessly in ground effect — tempting you to force the nose down onto the nosewheel!
2. **Trim for the Flare:**
   - Keep **nose-up elevator trim** dialed in smoothly as you decelerate on final (real A36 pilots commonly land with **7.5°–12° nose-up trim** so the flare requires gentle fingertip pressure rather than a two-handed heave).
3. **Round-Out & Hold-Off:**
   - At ~15–20 ft AGL, smoothly bring **Throttle to IDLE** while raising the nose just enough to arrest descent and fly level a few feet above the asphalt.
   - As speed bleeds through **70 → 65 KIAS**, progressively add back pressure to keep the nosewheel well clear of the runway — hear the stall warning horn chirp right as the **main tires kiss the pavement** at **~65–70 KIAS**.
4. **Never Force a Bounce (Porpoise Protection):**

> [!CAUTION]
> **Zero Tolerance for Nosewheel-First Touchdowns:**
> If you touch down too fast and bounce, **NEVER push forward on the yoke** to pin the airplane back onto the runway! Pushing forward drives the nose strut into the tarmac, launching you into a violent, self-amplifying **porpoise** that bends the nosegear and strikes the Hartzell prop. Hold the landing attitude smoothly and add a touch of power to settle softly — or smoothly apply **Full Power, level pitch, verify positive climb, retract flaps to 12°, gear UP, and GO AROUND!**
5. **Aerodynamic Braking & Rollout:**
   - Gently lower the nosewheel onto the runway once speed drops below ~55 KIAS.
   - Keep wings level with aileron into any crosswind, track centerline with rudder, and apply smooth, symmetric toe braking only once all three wheels are firmly planted.
   - Do **NOT** touch the **Flap** or **Gear** handles while still rolling on the runway! Wait until completely clear of the hold-short line.

---

## Phase 9: After Landing, Cool-Down & Shutdown

### Step 9.1: After Landing Cleanup *(Clear of Active Runway)*
1. **Wing Flaps:** Retract to **UP (0°)** *(double-check you grab the flap switch, NOT the gear handle!)*.
2. **Cowl Flaps:** **FULL OPEN** (immediate ground cooling).
3. **Mixture:** **Lean aggressively** for taxi back to the ramp (prevents spark plug fouling!).
4. **Pitot Heat / Prop De-Ice:** **OFF**.
5. **Lights:** **Landing & Strobe Lights OFF**; **Taxi Light ON** as needed.
6. **Transponder:** **STBY** (or `GND` per airport SOP).
7. **Trim:** Return elevator trim toward neutral.

### Step 9.2: Parking, Thermal Cool-Down & Shutdown
1. **Park & Set Brakes:** Taxi into your ramp spot, straighten the nosewheel, and set **Parking Brake**.
2. **Thermal Stabilization & Turbo Spool-Down (2–3 Minutes at 1,000 RPM):**
   - Let the engine idle at **1,000 RPM** with **Cowl Flaps OPEN** for **2–3 minutes** until **CHTs stabilize below 300°F** and **Oil Temp settles**.

> [!WARNING]
> **Critical for the Turbonormalized A36TC:**
> Never shut down a turbocharged piston engine immediately after pulling off the runway! The exhaust turbine spins at tens of thousands of RPM and glows cherry-hot; cutting oil pressure before the center bearing cools **cokes (bakes) oil into carbon grit** inside the bearing housing, ruining the turbocharger. Always cool down at **≤ 1,000 RPM for 2–3 minutes** (or until **TIT stabilizes at idle minimum**)!
3. **Avionics & Electrical Load Shedding:**
   - **Air Conditioning / Cabin Blower:** **OFF**.
   - **Avionics Master:** **OFF**.
   - **Taxi / Nav / Interior Lights:** **OFF** *(leave **Beacon ON** until propeller stops)*.
4. **Live-Mag Check & Idle Cut-Off Shutdown:**
   - Briefly turn Magneto key to **`OFF`** for a split second at idle and immediately back to **`BOTH`** — confirm the engine stumbles cleanly (verifies the magneto P-leads are grounded so the prop isn't "hot" after shutdown!).
   - Pull **Mixture** smoothly to **IDLE CUT-OFF**.
   - *Mechanic's Diagnostic Check:* Watch the tachometer just before the engine dies — a brief **25–50 RPM rise** confirms proper idle mixture calibration!
5. **Final Cockpit Securing:**
   - Once the propeller stops completely:
     - **Magneto / Ignition Key:** **OFF** (remove keys).
     - **Beacon Light:** **OFF**.
     - **Alternator (`ALT`), Standby Alternator (`STBY ALT`) & Battery (`BAT`):** **OFF**.
     - **Fuel Selector:** **OFF** (optional per local SOP, prevents cross-siphoning on sloped ramps).
     - **Oxygen Knob:** Verify **OFF**.
     - **Cowl Flaps:** **CLOSED** (keeps rain and birds out overnight — remember to open them next flight!).
     - **Static Elements (Bonanza Pro Tablet):** Install **chocks**, **pitot cover**, **engine plugs**, and **control lock**.

---

## Quick-Reference Sheet: Beechcraft Bonanza A36 / A36TC (Black Square)

### Power Settings & Configuration Schedule

| Flight Phase | Manifold Pressure (A36 NA / A36TC) | Prop RPM | Mixture / Fuel Flow | Cowl Flaps | Aux Fuel Pump | Target Airspeed / Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Idle / Warm-Up / Taxi** | ~10–13" Hg | **1,000** | **Lean aggressively** | **OPEN** | OFF | Oil Temp ≥ 75°F before >1,700 RPM |
| **Run-Up** | ~17–19" Hg | **1,700** | Full Rich *(lean high DA NA)* | **OPEN** | OFF | Mag drop ≤ 150 RPM (diff ≤ 50); prop 3× |
| **Takeoff** | **Full** (~29–30" NA / **29.6" TC**) | **2,700** | **Full Rich** (~27.4 NA / **32–35 GPH TC**) | **OPEN** | OFF | Rotate **73 KIAS**, 50 ft **84 KIAS** |
| **Climb ($V_y$ / Cruise Climb)** | **Full** (**29.6" TC**) | **2,700** (or **2,500**) | Full Rich *(lean >5k' NA; Full Rich TC)* | **OPEN** | OFF | $V_y$ **100 KIAS**; Cruise Climb **110–120 KIAS** |
| **High-Speed Cruise (ROP)** | 23–25" or WOT (NA) / **27–29.6"** (TC) | **2,500** | **50–100°F ROP** (~15.5–17.5 GPH) | **CLOSED** | OFF | **165–174 KTAS** (NA) / **195–205 KTAS** (TC) |
| **Economy Cruise (LOP)** | WOT (NA ≥ 7k') / **27–29.6"** (TC) | **2,300–2,500** | **20–50°F LOP** (~12.0–14.0 GPH) | **CLOSED** | OFF | **155–165 KTAS** (NA) / **185–195 KTAS** (TC) |
| **Enroute Descent** | **18–22" Hg** (reduce 1–2"/min) | **2,300–2,500** | Enrich smoothly | **CLOSED** | OFF | **155–165 KIAS** (≤ 167 in turbulence) |
| **Approach / Downwind** | **15–17" Hg** | **2,300–2,500** | **Full Rich** | **CLOSED** | OFF | ≤ **154 KIAS** → Gear **DOWN** + Flaps **12°** → **110 KIAS** |
| **Final / Touchdown** | 12–15" Hg → **Idle** | **2,700** *(short final)* | **Full Rich** | **CLOSED** | OFF | **80–85 KIAS** (Flaps 30°) → Touch **65–70 KIAS** |
| **Cool-Down / Shutdown** | Idle | **1,000** (2–3 min) | Lean taxi → **IDLE CUT-OFF** | **OPEN** | OFF | CHT < 300°F; mandatory TC turbo spool-down |

### Airspeed Limitations (KIAS & MPH)

| Speed / Limit | KIAS (Primary ASI) | MPH (Approx.) | Notes |
|:--- |:--- |:--- |:--- |
| **$V_{ne}$ (Never Exceed)** | **205 KIAS** | 236 MPH | Red radial line — absolute structural limit |
| **$V_{no}$ (Max Structural Cruise)** | **167 KIAS** | 192 MPH | Top of green arc / start of yellow caution arc |
| **$V_{lo}$ / $V_{le}$ (Max Gear Operate/Extend)** | **154 KIAS** | 177 MPH | High speedbrake utility for rapid descent/slowing |
| **$V_{fe}$ Approach Flaps (12°)** | **154 KIAS** | 177 MPH | White triangle mark on ASI (matches $V_{lo}$!) |
| **$V_a$ (Design Maneuvering Speed)** | **141 KIAS** | 162 MPH | At 3,650 lbs MTOW (decreases at lighter weights) |
| **$V_{fe}$ Full Flaps (30°)** | **124 KIAS** | 143 MPH | Top of white arc |
| **$V_g$ (Best Glide, Clean)** | **110 KIAS** | 127 MPH | ~10:1 glide ratio clean (prop pulled back to low RPM) |
| **$V_y$ (Best Rate of Climb)** | **100 KIAS** | 115 MPH | Use **110–120 KIAS** cruise climb for cylinder cooling |
| **$V_x$ (Best Angle of Climb)** | **84 KIAS** | 97 MPH | 50 ft obstacle clearance speed |
| **$V_r$ (Rotation Speed)** | **73 KIAS** | 84 MPH | Normal flaps-UP takeoff |
| **$V_{s1}$ (Stall, Clean)** | **68 KIAS** | 78 MPH | Bottom of green arc at 3,650 lbs |
| **$V_{s0}$ (Stall, Full Flaps & Gear)** | **61 KIAS** | 70 MPH | Bottom of white arc at 3,650 lbs |

### Engine & Systems Operating Limits (IO-550-B & Turbonormalized A36TC)

| Parameter | Minimum | Normal Operating | Maximum Limit (Redline) |
|:--- |:--- |:--- |:--- |
| **Engine Speed (RPM)** | 600–700 (idle) | 2,100 – 2,500 (cruise) | **2,700 RPM** |
| **Manifold Pressure (NA / TC)** | — | 15 – 25" Hg (NA) / 22 – 29.6" Hg (TC) | Ambient (NA) / **29.6" Hg** (Black Square A36TC) *(36.0" factory TSIO-520-UB)* |
| **Cylinder Head Temp (CHT)** | 200°F (warm-up) | **300°F – 380°F** *(target ≤ 380°F)* | **460°F (238°C)** *(avoid > 400°F)* |
| **Exhaust Gas Temp (EGT)** | — | 1,300°F – 1,550°F (use EDM-800 Lean Find) | Avoid **0–50°F ROP** at > 65% power ("Red Box") |
| **Turbine Inlet Temp (TIT, TC)** | — | 1,450°F – 1,600°F | **1,650°F (900°C)** |
| **Oil Temperature** | **75°F (24°C)** (run-up/takeoff) | **160°F – 200°F** (71°C – 93°C) | **240°F (116°C)** |
| **Oil Pressure** | **10 PSI** (idle) / **30 PSI** (flight) | **30 – 60 PSI** | **100 PSI** (cold start max) |
| **Fuel Flow (Takeoff)** | 24.0 GPH (min NA SL) | **27.4 GPH** (NA) / **32–35 GPH** (TC) | Per POH altitude / boost schedule |
| **Electrical System (28V DC)** | **24.0 V** (battery) | **28.0 – 28.5 V** (100A Main / 20A Stby Alt) | 30.0 V (overvoltage trip) |
| **Gyro Vacuum / Suction** | **4.5" Hg** | **4.8 – 5.2" Hg** | **5.5" Hg** |
| **Fuel Capacity (Usable)** | — | **74 US Gal** (37 gal/wing, 80 total) | **104 US Gal** w/ Black Square Tip Tanks (+30 gal) |
| **Oxygen System (A36TC)** | 400 PSI min usable | 1,500 – 1,850 PSI (full bottle) | Mandatory > 12,500 ft (>30 min) & > 14,000 ft always |
