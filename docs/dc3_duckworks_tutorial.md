# Douglas DC-3 Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the Duckworks DC-3 Improvement Mod (MSFS 2020 / 2024)

Welcome to the left seat of the legendary **Douglas DC-3** (powered by twin **Pratt & Whitney R-1830-92 Twin Wasp** 14-cylinder, twin-row, air-cooled radial engines rated at 1,200 HP each).

Unlike modern airliners—or even modern general aviation aircraft—the DC-3 is a 1930s mechanical machine with zero electronic FADECs, no automated engine protection, an open-center hydraulic system that shares pressure across critical flight systems, and taildragger ground handling that demands respect. The **Duckworks DC-3 Improvement Mod** restores many of these authentic behaviors to the Aeroplane Heaven DC-3 in MSFS: realistic radial startup logic, gated Stromberg mixture detents, working carburetor heat and icing, manual 2-stage supercharger control, oil temperature/pressure dynamics, auxiliary fuel tank logic, and hydraulic requirements for the autopilot.

This tutorial takes you from a completely **Cold & Dark** cockpit all the way through **engine start, run-up, takeoff, climb, cruise, descent, wheel landing, and shutdown**. Every step tells you **what to do in the Duckworks cockpit** and explains **how the real aircraft works** to justify the procedure.

---

## 0. Before You Fly: Duckworks Mod Orientation & Setup

### Speed Units Warning: MPH vs. Knots
> [!IMPORTANT]
> The default and Duckworks Classic/Retrofit DC-3 Airspeed Indicator (ASI) is calibrated in **statute Miles Per Hour (MPH)**, **not knots** (unless you have installed a third-party knots-gauge mod). Confusing knots for MPH during takeoff or approach is the #1 cause of premature rotation or low-speed stalls in the DC-3. Throughout this guide, airspeeds are listed as **`MPH (Knots)`** so you can read the cockpit gauge directly while staying aligned with ATC/charts.

> [!TIP]
> **Duckworks Switch & Hardware Notes:**
> - **Avionics Master & Beacon Light:** Duckworks replaces Aeroplane Heaven's unrealistic "Cold & Dark" and "Quick Start" overhead buttons with functional **Avionics Master** and **Beacon Light** switches.
> - **Hide Yokes:** Click the center of the control pedestal (or yoke base) to toggle the control yokes hidden for unobstructed access to lower switches.
> - **Hardware Bindings:** Duckworks supports custom LVars (`DUCKWORKS_THROTTLE1_SET`, `DUCKWORKS_THROTTLE2_SET`, `DUCKWORKS_MIXTURE1_SET`, `DUCKWORKS_MIXTURE2_SET`, `DUCKWORKS_PARKING_BRAKE_SET`) for external throttles/SPAD.neXt/AxisAndOhs. If you use a Honeycomb Alpha/Bravo, ensure your physical magneto switch is set to `BOTH` or unbound so it doesn't silently override the cockpit magnetos.
> - **Free-Castering Tailwheel:** On the ground, rudder pedals alone give minimal steering until airflow hits the rudder. Plan to use **differential throttle** (split left/right engines) plus gentle **differential toe brakes**.

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nHydraulics & Preflight"] --> B["2. Engine Start\n#2 Right, then #1 Left"]
    B --> C["3. Warm-Up & Taxi\nOil >= 40C, S-Turns"]
    C --> D["4. Run-Up\nProps, Mags, Trim"]
    D --> E["5. Takeoff\n48in / 2700 RPM\nRotate 97 MPH"]
    E --> F["6. Climb & Cruise\nMETO -> Climb -> Cruise\nAuto-Lean, Blowers"]
    F --> G["7. Descent & Approach\nAnti-Backloading\nCowl Flaps Trail"]
    G --> H["8. Wheel Landing\n80-85 MPH Touchdown\nPin Mains, Shutdown"]
```

---

## Phase 1: Cold & Dark — Cockpit Safety & Hydraulic Prep

Before touching a single electrical switch, a DC-3 crew inspects the mechanical state of the cockpit—starting with **hydraulics and landing gear safety**.

### Step 1.1: Hydraulic & Landing Gear Safety Check
1. **Parking Brake:** Verify **SET** (pull the red parking brake knob on the lower pedestal out while depressing toe brakes, or verify it is pulled out).
2. **Landing Gear Lever:** Verify **NEUTRAL** (or DOWN if on ground per local SOP, with latch engaged) and verify the **Landing Gear Safety Latch** (red latch handle on the floor by the pilot's right hip) is **DOWN / LOCKED**.
3. **Wing Flap Lever:** Verify **NEUTRAL** (flaps UP).
4. **Manual Hydraulic Hand Pump, Star Valve & Pressure Check:**
   - Check the **Main Hydraulic Pressure** gauge and **Brake Pressure** accumulator gauge on the right side of the cockpit.
   - If hydraulic pressure is below **500–600 PSI**:
     1. **OPEN** the **Hand Pump Shutoff Valve ("Star Valve")** — the red star-shaped wheel valve on the hydraulic control panel wall beside the hand pump.
     2. Pump the **Hydraulic Hand Pump** (between the seats) up and down (~6+ strokes) until pressure builds solidly into the green arc (**600–850 PSI**) — you will also see the red fluid-level marker drop in the hydraulic reservoir sight glass as fluid moves into the accumulator.
     3. **CLOSE** the **Star Valve** once pressure is charged so the accumulator is isolated again for normal engine-driven operation.
5. **Engine Hydraulic Pump Selector (Blue Lever, behind/right of pedestal):** Verify accessible—you will verify it **FORWARD** before flight (critical for the autopilot in Duckworks).

> [!NOTE]
> **Why It Matters — The Real DC-3 Hydraulic System:**
> The DC-3 uses a single **open-center hydraulic system** operating at **650–850 PSI** (regulated by a pressure unloading valve). It powers almost everything heavy on the aircraft: **landing gear, wing flaps, cowl flaps, wheel brakes, windshield wipers, and the Sperry Gyro-Pilot**.
> - **Why check pressure BEFORE start?** The DC-3's parking brake is *not* a mechanical ratchet cable—it is a hydraulic check valve that traps brake-line pressure from the **brake accumulator**! If hydraulic pressure bleeds down overnight, your "set" parking brake has zero holding force, and the plane will roll forward the moment an engine catches.
> - **Why open (and re-close) the "Star Valve"?** The Hand Pump Shutoff Valve (nicknamed the **Star Valve** for its star-shaped wheel) connects the manual hand pump to the **pressure accumulator**. On real DC-3s it is kept **CLOSED** (and often safety-wired closed) in normal flight to lock the accumulator out of the hand-pump circuit; you open it to manually charge the accumulator with engines off, then close it again once pressure is built.
> - **Why the Gear Safety Latch?** The DC-3 has no modern squat-switch electronic interlock on the gear handle itself. The floor-mounted **safety latch** physically blocks the hydraulic gear lever from being pushed to UP on the ground—and engages mechanical down-locks (bungees/pins) on the main gear struts.
> - **Why NEUTRAL for Gear & Flap Handles?** The DC-3 uses selector valves that must be returned to **NEUTRAL** once travel finishes. Leaving a valve in UP or DOWN keeps the system pressurized against the end stops or allows fluid to bypass back to the reservoir, bleeding off pressure needed for brakes and other systems.

### Step 1.2: Pedestal & Controls Setup
1. **Control Gust Locks:** Verify removed / flight controls move freely.
2. **Throttles (Center levers):** **CLOSED**, then cracked open approximately **½ inch (~10–15%)** once ready for start.
3. **Propeller Levers (Left levers):** **FULL FORWARD** (Low Pitch / High RPM — *"Forward for Fine Pitch"*).
4. **Mixture Levers (Right levers):** **IDLE CUT-OFF** (full aft).
5. **Supercharger / Blower Levers (Yellow levers):** **LOW BLOWER** (verify tooltip reads **LOW**).
   - *What is this?* Each R-1830 engine has a gear-driven centrifugal air compressor—the **supercharger** (nicknamed the **"blower"**)—built into the rear of the engine. It pressurizes the incoming air-fuel charge so the engine can still breathe and make power in thin, high-altitude air. The yellow levers control a hydraulic two-speed gear clutch: **LOW** (~7.15:1 impeller speed) and **HIGH** (~10:1 impeller speed).
   - *Why LOW before start?* On the ground, outside air is already thick and dense. **LOW BLOWER** is all the engine needs from sea level up to ~8,000–10,000 ft. Leaving the blower in HIGH on the ground or at low altitude wastes 50–80 HP just spinning the faster gear train, adds unnecessary drag during cranking, and dangerously over-compresses and overheats the intake charge—leading to **overboosting** and destructive **detonation** once you add power. (We will only touch HIGH BLOWER if climbing above ~8,000–10,000 ft in Phase 6.)
6. **Carburetor Heat Levers (Small levers behind mixtures):** **COLD** (full forward) and friction/lock set.
7. **Cowl Flaps:** **OPEN** (full open for ground cooling).
   - *What are these & why OPEN?* Cowl flaps are a ring of hydraulically actuated hinged metal doors around the trailing edge of each engine cowling (nacelle). Because the R-1830 is **100% air-cooled**—with no radiator or electric fan—it depends on an air-pressure drop from the front of the cowling to the rear to pull air through tight metal baffles around all 14 cylinders (especially the **rear row of 7 cylinders**, which sit tucked behind the front row). Sitting still or taxiing on the ground, you have **no forward ram air**, only weak prop wash near the blade roots. Opening the cowl flaps wide opens the exit path so heat can escape and cooling air can circulate; leaving them closed on the ground traps stagnant, superheated air inside the cowling and will rapidly overheat the cylinders and oil. *(Note: Because cowl flaps are hydraulic on the DC-3, you need the hand-pumped pressure from Step 1.1 to open them if they were left closed after the last flight!)*
8. **Tailwheel Lock:** **UNLOCKED** for ramp taxi (you will lock it on the runway).
9. **Fuel Tank Selectors:**
   - **Left Engine Selector:** **LEFT MAIN**
   - **Right Engine Selector:** **RIGHT MAIN**
   - **Fuel Crossfeed Valve:** **OFF**

> [!NOTE]
> **Why It Matters — Center-Section Fuel Tanks & Starting on Mains:**
> The DC-3 holds **804 US gallons** across four welded aluminum tanks nestled inside the center wing section under the cabin floor: **Left Main (202 gal)**, **Right Main (202 gal)**, **Left Aux (200 gal)**, and **Right Aux (200 gal)**.
> - Unlike modern airliners, there is **no fuel transfer pump** between tanks. Instead, either engine can draw from any tank via its selector valve, and a crossfeed valve lets one engine's mechanical fuel pump feed both engines in an emergency.
> - **Always start, take off, and land on the MAIN tanks.** The main tanks are positioned forward near the center of gravity, have superior baffled sump geometry to prevent unporting (sucking air) during steep nose-high climbs or pitch changes, and carry the primary fuel-level sensors. Aux tanks are strictly for level cruise.

### Step 1.3: Electrical Power & Overhead Setup
1. **Magneto Switches (Left & Right):** Verify **OFF**.
2. **Master Ignition Switch (White circular "PULL OFF" knob between L/R Mag switches):** Verify **OFF** (pulled out) while setting up switches.
3. **All Exterior & Interior Lights:** **OFF** (except Navigation Lights ON if night/dusk, and **Beacon Light ON** immediately prior to engine start).
4. **Avionics Master Switch:** **OFF** (protects vintage vacuum-tube radios/modern retrofit avionics from voltage spikes during starter cranking).
5. **Inverter Switch:** **OFF** (or Standby until engines are running).
6. **Battery / Ground Power Selector (3-way switch on upper right overhead):**
   - Select **BATTERY CART** (External Power) if available at the ramp, or **SHIP BATTERY** (ON) if starting in the bush without ground power.
7. **Master Battery Switch:** **ON**.
8. **Check Fuel Quantities:** Rotate the 4-way **Fuel Quantity Selector** through Left Main, Right Main, Left Aux, and Right Aux to verify your fuel load matches your flight plan.
9. **Warning Lights & Gauges:** Verify low oil pressure and low fuel pressure warning lights illuminate (confirming bulbs work!).
10. **Beacon Light:** **ON** (signals ramp crew that props are about to turn).

> [!NOTE]
> **Why It Matters — The Ground Battery Cart & Overhead Ignition:**
> - **Why use the Battery Cart?** Cranking two 1,830-cubic-inch radial engines with inertia starters, primer solenoids, and electric fuel boost pumps pulls hundreds of amps. Starting on a ground cart preserves the DC-3's two 12V (wired in series for 24V) onboard batteries in case of an in-flight generator failure.
> - **Why is the Master Ignition switch up on the overhead panel?** On the real DC-3, ground mechanics must hand-pull the propeller blades before the first flight of the day to check for hydraulic lock. Placing the big "PULL OFF" ignition master switch right behind the windshield overhead allowed mechanics standing in front of the nose to visually confirm the magnetos were dead before touching a blade!

---

## Phase 2: Engine Start (Radial Engine Mastery)

**Start Order: Engine #2 (Right) FIRST, then Engine #1 (Left).**

> [!NOTE]
> **Why Start Right (#2) Engine First?**
> 1. **Safety:** The DC-3's main passenger and cargo door is on the **left** side of the fuselage. Starting the right engine first keeps the spinning propeller and blast away from the boarding side while the door is still being closed or ground crew are finishing up on the left.
> 2. **Systems:** Engine #2 drives the right hydraulic pump and generator; getting it running stabilizes hydraulic pressure for brakes and steering immediately. (Note: In many real DC-3s, the external battery cart receptacle is located on the nose/right side, so crews sometimes adjust start order to keep ground handlers safe when unplugging the cart—always confirm clear prop!).

### Understanding the R-1830 Starting Sequence (Real World vs. Duckworks)
Before you touch the starter, understand *why* starting a big radial is a choreographed dance:
1. **Hydraulic Lock Prevention:** When a radial engine sits shut down, oil seeps past piston rings into the bottom cylinders (which point upside down!). Because liquid oil is incompressible, if a piston tries to compress a cylinder full of oil under combustion power, it will **bend or snap a connecting rod** ("hydraulic lock"). On the real airplane, mechanics pull the prop through 12 blades by hand; then in the cockpit, you crank **6 to 12 blades with Magnetos OFF and Mixture in IDLE CUT-OFF** to clear any residual oil and build initial oil pressure before adding spark or fuel.
2. **Inertia Starter (Energize → Mesh):** Turning over 14 huge pistons takes immense torque. The DC-3 uses an **inertia starter**—an electric motor spins a small, heavy brass flywheel up to ~12,000–16,000 RPM (**ENERGIZE**), and then a clutch engages that spinning flywheel to the engine crankshaft (**MESH**), using stored kinetic energy to whip the engine over.
3. **Ignition Booster ("Shower of Sparks"):** Magnetos generate their own electricity by spinning magnets—which means at slow cranking speeds, magneto spark is too weak to reliably light cold fuel. The **Ignition Booster** coil feeds battery power into a vibrating induction coil to deliver a hot, continuous shower of sparks to the starting spark plugs until the engine fires.
4. **Electric Primer:** With the mixture in **IDLE CUT-OFF**, the Stromberg carburetor delivers *zero* fuel. Holding the **Primer** switch sprays raw atomized fuel directly into the top intake ports (supercharger diffuser / cylinder intake pipes) so the engine catches smoothly without backfiring out the carburetor.

### Step 2.1: Starting Engine #2 (Right Engine)
1. **Master Ignition ("PULL OFF" knob):** Push **IN (ON)**.
2. **Right Fuel Boost Pump:** **ON**.
   - Look at the **Fuel Pressure Gauge**: verify Right fuel pressure rises to **14–16 PSI** and the Right Low Fuel Pressure light extinguishes.
3. **Right Throttle:** Cracked open **~½ inch (10–15%)**.
4. **Right Propeller:** Confirm **FULL FORWARD** (Fine Pitch).
5. **Right Mixture:** Confirm **IDLE CUT-OFF**.
6. **Clear Area:** Visually check out the right window—*"Clear Right!"*
7. **Pre-Prime:** Click and **HOLD** the **Right Engine Primer** switch for **3–5 seconds** (longer—up to 6–8 seconds—if outside air temperature is near freezing; note Duckworks models cold-weather starting difficulty!).
   - *Duckworks Tip:* The primer switch is **momentary (spring-loaded)** and has a small clickspot—you must **click and hold** it; it will not latch on its own.
8. **Energize / Crank Starter:**
   - Engage the **Right Starter (Energize / Start)** switch. Wait **~3–5 seconds** (simulating flywheel spin-up) or engage **Mesh** to begin turning the blades.
   - Let the right propeller turn **6 to 9 blades** with Magnetos still OFF (clearing hydraulic lock and scavenging oil).
9. **Magnetos & Ignition Boost:**
   - Turn **Right Magneto** switch to **BOTH**.
   - Engage **Right Ignition Booster** (if modeled as separate/integrated with mesh) and **click-and-hold the Right Primer** while cranking until the engine coughs and catches with a puff of radial smoke!
10. **Mixture Forward:**
    - **The instant the engine fires and catches**, smoothly move the **Right Mixture Lever** from **IDLE CUT-OFF** up to **AUTO-RICH** (third detent from bottom: *Cut-Off → Auto-Lean → Auto-Rich → Full Rich*).
    - Release the primer and confirm starter/mesh switches return to OFF.
11. **Immediate Post-Start Check:**
    - **Throttle:** Adjust immediately to hold **800–1,000 RPM** (do NOT let a cold radial race above 1,000 RPM!).
    - **Oil Pressure:** Must rise into the normal range (**50–90 PSI** cold; normal warm is **75–85 PSI**) within **30 seconds**. If no oil pressure in 30 seconds, pull mixture to IDLE CUT-OFF immediately!
    - **Right Fuel Boost Pump:** Switch **OFF** and confirm the engine-driven mechanical fuel pump holds **14–16 PSI** on its own.

> [!CAUTION]
> **Cold-Weather / Duckworks Tip:** Do not let a freshly started engine rev above 1,000 RPM while oil is cold and thick (oil temperature < 40°C). Cold oil has high viscosity; revving the engine spikes oil pressure above 100 PSI, risking a burst oil cooler core (a notoriously expensive failure on real DC-3s). Also, if outside temperatures are below -20°C to -30°C in MSFS live weather, Duckworks faithfully simulates engines refusing to fire without preheating!

### Step 2.2: Starting Engine #1 (Left Engine)
Repeat the exact same procedure for **Engine #1 (Left)**:
1. **Left Fuel Boost Pump:** **ON** → verify **14–16 PSI** fuel pressure.
2. **Left Throttle:** Cracked **½ inch**; **Prop:** Full Forward; **Mixture:** Idle Cut-Off.
3. **Clear Left:** Visually confirm clear!
4. **Left Primer:** Click and **HOLD 3–5 seconds**.
5. **Left Starter / Mesh:** Crank **6–9 blades** with Mags OFF.
6. **Left Magneto:** **BOTH** + hold **Left Primer** until engine catches.
7. **Left Mixture:** Move smoothly to **AUTO-RICH** as engine fires.
8. **Stabilize:** Set **800–1,000 RPM**, verify **Oil Pressure** within 30 seconds, turn **Left Fuel Boost Pump OFF** and confirm engine-driven pump maintains **14–16 PSI**.

---

## Phase 3: After Start, Warm-Up & Taxi

### Step 3.1: Electrical Transition & Systems Checks
1. **Generator Check & Battery Cart Disconnect:**
   - Briefly nudge RPM to ~1,200–1,400 RPM (only once oil pressure is steady) or observe the **Left & Right Ammeters**. On the DC-3, the engine-driven DC generators don't generate enough voltage to close their reverse-current relays ("cut in") until roughly **1,200–1,400 RPM**.
   - Switch **Battery / Ground Power Selector** from **BATTERY CART** to **SHIP BATTERY** (charging the aircraft's batteries on the generators).
2. **Inverter Switch:** **ON** (powers AC cockpit instruments/avionics).
3. **Avionics Master Switch:** **ON**.
   - Now configure your **radios, transponder (STBY), VOR/ADF frequencies, or GNS 530/430 (Retrofit)**.
4. **Vacuum / Suction Gauge:** Verify **4.0–5.0" Hg** (3.75–4.25" Hg minimum). Vacuum pumps on the engines spin the air-driven **Attitude Indicator**, **Directional Gyro**, and **Sperry A-3 Gyro-Pilot**.
5. **Hydraulic Pressure:** Verify **650–850 PSI** steady from the engine-driven pumps.
6. **Engine Hydraulic Pump Selector (Blue Lever):**
   - Move the **Blue Lever FORWARD** (and lock/seat it).
   - *Duckworks Critical Note:* In Duckworks, the **Sperry Gyro-Pilot** (and Retrofit autopilot) **will NOT engage** unless this blue hydraulic selector lever is set to the **FORWARD** position!
7. **Warm-Up Patience:**
   - Warm both engines at **1,000 RPM** with **Cowl Flaps FULL OPEN** until:
     - **Oil Temperature** reaches at least **40°C** (green arc).
     - **Cylinder Head Temperature (CHT)** reaches at least **100°C**.
   - *Why 1,000 RPM?* Below 800 RPM, radial spark plugs (especially on the bottom cylinders where oil accumulates) foul quickly with lead and carbon, and piston lubrication from splash oil is minimal. At 1,000 RPM, the engines warm cleanly and smoothly.
8. **Flight Instruments:**
   - Set **Altimeter** to local barometric pressure (QNH).
   - Uncage and align **Directional Gyro / Gyro Compass** with the magnetic whiskey compass.
9. **Lights:** **Navigation Lights ON** (as required), **Taxi / Passing Light ON** when ready to roll.

### Step 3.2: Taxiing a Large Taildragger
1. **Tailwheel Lock:** Verify **UNLOCKED** (free-castering 360°) for turns out of parking.
2. **Release Parking Brake:** Push the red knob in while tapping toe brakes.
3. **Steering Technique:**
   - **Lead with Differential Throttle, Finish with Brakes:** To turn left, advance the **Right (#2)** throttle slightly while keeping Left (#1) at idle. Use brief, light taps on the left toe brake only to initiate or tighten the turn.
   - **Never ride the brakes!** Real DC-3 hydraulic expander-tube / drum brakes overheat rapidly, causing brake fade or blown tires.
   - **Hold the Yoke Slightly Aft (Elevator UP)** when taxiing slowly over rough pavement or into a headwind (keeps weight on the tailwheel so a hard brake application won't tip the nose over), and **neutral/slightly forward** with a strong tailwind so wind doesn't lift the tail.
   - **S-Turns:** Because the DC-3 sits nose-high on the ground, you cannot see straight ahead over the nose! Taxi slowly (fast walking pace) and weave in gentle S-turns so you can scan the taxiway ahead.
   - **Long Straight Taxiways:** Once lined up straight, you may engage the **Tailwheel Lock** to prevent wandering, then unlock before turning.

---

## Phase 4: Engine Run-Up & Before Takeoff

Stop at the run-up bay facing into the wind (for maximum cooling airflow over the cylinders), align straight, **lock the tailwheel** (optional while parked), and **set the Parking Brake**.

### Step 4.1: Engine Run-Up
1. **Verify Temperatures First:**
   - **Oil Temp:** **≥ 40°C** (critical before cycling propellers!).
   - **CHT:** **100°C–200°C**.
2. **Hold Control Yoke Full Aft:** Keeps the tail firmly planted on the ground during high-power ground checks!
3. **Exercise Propellers (One Engine at a Time):**
   - Advance Left throttle to **1,500–1,600 RPM**.
   - Pull **Left Prop Lever** aft until RPM drops by **~300 RPM**, then return **FULL FORWARD**. Repeat **2–3 times**.
   - Watch **Oil Pressure** dip slightly and recover, and watch **Manifold Pressure** rise slightly as blades coarsen.
   - Repeat for the **Right Engine**.

> [!NOTE]
> **Why Exercise the Propellers?**
> The DC-3 uses **Hamilton Standard Hydromatic** constant-speed propellers. Engine oil is pumped into the propeller dome to change blade pitch. Cold, congealed oil trapped overnight in the prop hub makes the governor sluggish—which can cause a dangerous **propeller overspeed** on takeoff or prevent **feathering** in an engine-out emergency. Cycling the prop 2–3 times flushes cold oil out of the dome and replaces it with warm circulating engine oil.

4. **Magneto Check (at Field Barometric Pressure — ~30" Hg):**
   - Advance throttle to **~30" Hg** (or **~1,700–2,000 RPM** per local run-up practice; standard DC-3 manuals check mags at **field barometric pressure / ~30" Hg** so the supercharger isn't working under heavy load).
   - Switch **Left Magneto** from **BOTH → LEFT** (note RPM drop, should be **≤ 75–100 RPM**, typically ~40–65 RPM) → **BOTH** → **RIGHT** (note RPM drop) → **BOTH**.
   - Repeat for **Right Engine**.
   - *Why check at field barometric pressure?* At ~30" Hg (ambient pressure), the supercharger impeller is neither choking nor heavily compressing intake air, giving a clean, repeatable baseline where a fouled spark plug or failing magneto coil immediately reveals itself without stressing the engine on the ground.
5. **Carburetor Heat Check:**
   - At ~1,500–1,700 RPM, pull each **Carb Heat lever** aft to **HOT**.
   - Confirm a slight drop in Manifold Pressure / RPM and a **rise in Carburetor Air Temperature (CAT)** on the center panel gauge.
   - Return **Carb Heat** to **COLD** and verify lock is set.
6. **Supercharger (Blower) Check *(Optional — High-Altitude Ops Only)*:**
   - If you plan to cruise above 10,000 ft, at **1,700 RPM** (minimum **45 PSI oil pressure** required to actuate the hydraulic blower clutch), briefly shift **Blower Lever → HIGH** (confirm a slight MP rise / brief oil pressure dip), then immediately return to **LOW BLOWER** for takeoff.
7. **Throttle Back to Idle (~800–1,000 RPM):** Verify engines idle smoothly without stalling.

### Step 4.2: Before Takeoff Checklist
1. **Flight Controls:** Full, free, and correct movement (check rudder, ailerons, elevator).
2. **Trim Settings:**
   - **Elevator Trim:** Set slightly **Nose Down** (approx. **0 to 1° nose down**, or slightly forward of neutral depending on CG). *Important in MSFS/Duckworks:* Default neutral/aft trim makes the DC-3 pitch violently nose-up right off the runway!
   - **Rudder Trim:** Set **2°–3° Right (Nose Right)** to counter left-turning propeller torque/P-factor on takeoff.
   - **Aileron Trim:** **0° (Neutral)**.
3. **Fuel Selectors:** **LEFT MAIN / RIGHT MAIN**, Crossfeed **OFF**.
4. **Fuel Boost Pumps:** **ON** (Left & Right — mandatory below 1,000 ft AGL so an engine-driven fuel pump failure on takeoff won't kill an engine at V2!).
5. **Mixtures:** **AUTO-RICH**.
   - *Note on Auto-Rich vs. Full Rich:* The Stromberg carburetor's **AUTO-RICH** setting automatically meters the exact rich mixture needed for cooling and detonation prevention at 48" Hg takeoff power, compensated for barometric altitude. **FULL RICH (Emergency)** bypasses the aneroid bellows and floods excess fuel—reserved for emergencies (carburetor bellows failure or single-engine maximum power).
6. **Propellers:** **FULL FORWARD** (2,700 RPM).
7. **Supercharger Blowers:** **LOW BLOWER**.
8. **Carburetor Heat:** **COLD & LOCKED**.
9. **Cowl Flaps:** **TRAIL** (or **OPEN** if outside air temperature is very hot > 30°C; **TRAIL** is standard for normal takeoff to reduce drag and prevent tail buffet, while keeping CHT below 232°C).
10. **Wing Flaps:** **UP (0°)** (standard takeoff) and handle **NEUTRAL**.
    - *Why No Flaps?* The DC-3's huge split flaps create enormous drag and very little extra lift. Standard takeoffs are always **0° flaps** (quarter flaps / ~10°–20° are only used for extreme short/soft-field operations).
11. **Hydraulic Pressure & Selector:** Pressure **650–850 PSI**, **Blue Pump Selector FORWARD**, **Gear Safety Latch DOWN** (you will unlock it only after liftoff—or confirm how Duckworks requires it unlocked prior to retraction).
12. **Lights & Avionics:** **Landing Lights ON**, **Pitot Heat ON** (if IMC or OAT < 10°C), **Transponder ALT**.
13. **Line Up on Runway & LOCK TAILWHEEL:**
    - Roll straight ahead for 10–15 feet on the runway centerline so the free-castering tailwheel straightens behind the fuselage.
    - Push/pull the **Tailwheel Lock Lever** to **LOCKED**.

> [!WARNING]
> **Never Forget the Tailwheel Lock!**
> Advancing 2,400 horsepower with an unlocked tailwheel before the rudder gains aerodynamic authority (~45–50 MPH) is the classic recipe for an uncontrollable **ground loop**. Roll straight first so the locking pin drops cleanly into the tailwheel housing.

---

## Phase 5: Takeoff & Initial Climb

### The Golden Rule of Engine Power Changes
Memorize this before moving a single lever in flight:
- **Increasing Power:** **PROPS → POWER (Throttles) → MIXTURE** *(or Mixture Rich first if coming from Auto-Lean)*
- **Decreasing Power:** **POWER (Throttles) → PROPS → MIXTURE**

> [!NOTE]
> **Why This Order Matters — BMEP & Detonation:**
> High manifold pressure combined with low RPM creates extreme internal cylinder pressure (**Brake Mean Effective Pressure — BMEP**)—just like flooring the gas pedal of a manual-transmission car uphill in 5th gear. That lugs the engine, spikes cylinder head temperatures, and triggers destructive **detonation** (explosive pre-ignition that melts pistons). Always give the engine high RPM *before* high boost, and reduce boost *before* reducing RPM.

### Step 5.1: Takeoff Roll & Rotation
1. **Smooth Power Application:**
   - Hold slight **back pressure** initially while slowly advancing both throttles together to **~30" Hg** (confirm both engines spool symmetrically and you are tracking straight down the centerline).
   - Smoothly advance throttles to **Takeoff Power: 48" Hg Manifold Pressure / 2,700 RPM** *(1-minute maximum limit!)*.
   - **Throttle Friction:** Snug the friction knob lightly so throttles don't creep back.
   - *Real-World Engine Fact:* Why use full rated 48" Hg instead of babying the engine at 42" Hg? Pratt & Whitney found that repeatedly flying "derated" takeoffs wears a microscopic ridge in the cylinder walls at the lower-pressure piston stroke limit; if you later demand full 48" Hg during a single-engine emergency, the piston rings slam over that wear ridge and snap!
2. **Directional Control & Raising the Tail:**
   - Keep straight with smooth, small rudder inputs (do NOT use brakes once rolling fast!).
   - Around **50–55 MPH (43–48 kt)**, the tail becomes aerodynamically alive. Gently relax back pressure / apply **slight forward yoke** to lift the tail into a level flight attitude—do NOT push the tail too high (prop clearance!).
3. **Hold Her on the Ground Until Safe Single-Engine Speed!**
   - The DC-3's huge wings produce massive ground effect and will try to float off the runway around 75–80 MPH. **Resist the temptation to yank it into the air early!**
   - Keep the main wheels lightly on the runway until **95–97 MPH (83–84 kt)** — this is **$V_2$ / Safe Single-Engine Speed** (above $V_{mc}$ of **84–88 MPH / 73–76 kt**).
   - *Why wait for 97 MPH?* If an engine fails at 75 MPH in the air, the remaining 1,200 HP engine creates more asymmetric yaw than the rudder can oppose—rolling the airplane inverted into the ground. Staying on the runway until 97 MPH ensures you can either chop power and stop, or fly away safely on one engine.
4. **Rotate:** At **97 MPH (84 kt)**, apply gentle back pressure to lift off cleanly into a shallow climb pitch (**~5°–7° nose up**).

### Step 5.2: After Takeoff & METO Power Transition
1. **Positive Rate of Climb — Landing Gear UP:**
   - Once climbing steadily with no usable runway remaining, tap the toe brakes momentarily (stops spinning main wheels before they retract into the nacelles!).
   - Unlock the **Landing Gear Safety Latch (UP)**, move the **Landing Gear Lever to UP**.
   - Watch the gear retract (the DC-3's main wheels remain partially exposed in the nacelles by design—this saved weight and protected the nacelles in a wheels-up belly landing!).
   - Once the gear indicator shows UP / red light out and hydraulic pressure spikes back to 850 PSI, return the **Landing Gear Lever to NEUTRAL**!
2. **First Power Reduction — METO Power (at ~400–500 ft AGL or passing 105 MPH / 91 kt):**
   - Remember: **POWER first, then PROPS!**
   - Reduce Throttles to **40–42" Hg**.
   - Reduce Propellers to **2,550 RPM**.
   - *What is METO?* **M**aximum **E**xcept **T**ake-**O**ff power (1,050 HP per engine—rated for continuous operation if needed, whereas 48" / 2,700 RPM is strictly limited to 1 minute).
   - Keep **Mixtures: AUTO-RICH**.
3. **Accelerate to Climb Speed:**
   - Hold a gentle pitch to accelerate smoothly to **120 MPH (105 kt)** (best rate-of-climb / engine-cooling climb speed).
4. **Climb Power & Cleanup (passing 1,000 ft AGL):**
   - **Throttles:** Reduce to **36" Hg**.
   - **Propellers:** Reduce to **2,350 RPM** (sync both needles to eliminate the propeller "wah-wah-wah" beat!).
   - **Fuel Boost Pumps:** **OFF** (above 1,000 ft AGL; confirm engine-driven pumps hold 14–16 PSI).
   - **Cowl Flaps:** **TRAIL** (open slightly if CHT climbs above **205°C / 400°F**; max continuous CHT is **232°C / 450°F**).
   - **Landing Lights:** **OFF**.
   - **Trim:** Re-trim elevator and rudder for hands-off **120 MPH (105 kt)** climb (~600–800 FPM).

---

## Phase 6: Climb, Superchargers, Cruise & Autopilot

### Step 6.1: Managing the Climb & Two-Stage Supercharger
As you climb into thinner air:
- **Advance Throttles Gradually:** Every 1,000–2,000 feet, manifold pressure will slowly sag as outside air density drops. Gently push the throttles forward to hold **36" Hg**.
- **Monitor Temperatures:**
  - Keep **CHT** in the **150°C–205°C** sweet spot (limit 232°C continuous / 260°C takeoff).
  - Keep **Oil Temp** between **60°C–85°C** (max 100°C).
  - Watch **Carburetor Air Temp (CAT)** if flying through clouds or moist air: if CAT sits between **-5°C and +15°C** in visible moisture or high humidity, you are in the **carburetor icing zone**! Add just enough **Carb Heat** to keep CAT around **+15°C to +25°C** (or above +30°C briefly to melt existing ice).

#### Using the Manual 2-Stage Supercharger (Duckworks Feature)
Eventually (around **7,500–9,500 ft MSL** depending on outside temperature), your throttles will reach **full forward** in **LOW BLOWER**, and manifold pressure will begin falling below 36" Hg (this is the **critical altitude** of the Low Blower stage).

> [!NOTE]
> **How the Real 2-Stage Supercharger Works:**
> Behind the R-1830's 14 cylinders sits a gear-driven centrifugal compressor (the "blower") that compresses incoming air/fuel mixture before forcing it into the cylinders.
> - **Low Blower (~7.15:1 impeller gear ratio):** Used from sea level up to ~8,000–10,000 ft.
> - **High Blower (~10:1 impeller gear ratio on 2-speed R-1830 models):** Spins the impeller much faster to restore sea-level air density at high altitude.
> - **Why NOT use High Blower at low altitude?** Spinning the faster gear train steals ~50–80 extra horsepower directly off the crankshaft *and* heats the compressed intake charge dramatically—raising cylinder temperatures and risking catastrophic detonation!

**How to Shift to High Blower Safely (Above ~8,000–10,000 ft when needed):**
1. Ensure **Mixtures** are in **AUTO-RICH**.
2. **Retard Throttles slightly** (~4–6" Hg reduction) *before* shifting so the sudden boost jump doesn't overboost the engines!
3. Move **Supercharger / Blower Levers** smoothly to **HIGH BLOWER** (one engine at a time or together, watching MP).
4. Adjust throttles smoothly back to desired climb/cruise manifold pressure (do not exceed **36" Hg** climb or **30" Hg** cruise).
5. *Before Descending Below 8,000–9,000 ft:* Retard throttles slightly and shift **Blowers back to LOW BLOWER**!

> [!TIP]
> Most real DC-3 flights cruise comfortably at **6,000–10,000 ft MSL** because the cabin is **unpressurized** (oxygen is required for crew/passengers above 10,000–12,500 ft). If cruising at or below 9,000 ft, you can remain in **LOW BLOWER** for the entire flight. Above 10,000 ft, turn **Fuel Boost Pumps ON** to prevent fuel vapor lock in the lower ambient pressure!

### Step 6.2: Leveling Off & Setting Cruise Power
Never chop power the instant you reach cruise altitude—the DC-3 is a heavy draggy airframe that accelerates slowly!
1. **Level the Nose:** At cruise altitude, lower the nose to level flight and **leave Climb Power (36" / 2,350 RPM)** set for 1–2 minutes until indicated airspeed accelerates to **~155–165 MPH (135–145 kt)**.
2. **Set Cruise Power (Power → Props → Mixture):**
   - **Throttles:** Reduce smoothly to **30" Hg** (Normal Cruise) — or **26"–28" Hg** for Long-Range Economy Cruise.
   - **Propellers:** Reduce smoothly to **2,050 RPM** (Normal Cruise) — or **1,800–1,950 RPM** for Long-Range Economy Cruise. Sync both props carefully!
   - **Mixtures:** Move from **AUTO-RICH** back one detent to **AUTO-LEAN**.
     - *How Duckworks Models Auto-Lean:* The Stromberg carburetor's barometric bellows automatically adjust fuel flow for air density as altitude changes, leaning the mixture by ~15–20% compared to Auto-Rich—dropping combined fuel burn from ~120 GPH in climb down to **~85–95 GPH** in cruise!
3. **Cowl Flaps:** **CLOSED** (or **TRAIL** if warm weather keeps CHT above 180°C). Closing cowl flaps in cruise reduces drag noticeably and adds ~5–8 MPH of airspeed!
4. **Fuel Management (Aux Tanks in Cruise):**
   - Once established in level cruise, switch **Left & Right Fuel Selectors** to **LEFT AUX / RIGHT AUX** (turn Boost Pumps ON momentarily while switching tanks, confirm steady 14–16 PSI fuel pressure, then Boost Pumps OFF).
   - Burn the Auxiliary tanks down first (leaving a 15–20 gal safety buffer so you never run a tank dry), then return to **MAIN TANKS** well before descent and landing.

### Step 6.3: Operating the Autopilot

> [!IMPORTANT]
> **Duckworks Prerequisite (Both Classic & Retrofit):**
> Before engaging **either** autopilot, move the **Blue Engine Hydraulic Pump Selector Lever** (behind and to the right of the pilot's seat) to **FORWARD**: click once to **unlock / pull the handle out**, move it **FORWARD** into the **Gyro-Pilot** position, and lock/seat it. If it stays aft, hydraulic pressure never reaches the autopilot servo loop and the autopilot will refuse to engage or immediately disconnect.

#### Option A: Classic Cockpit — Sperry A-3 Gyro-Pilot

The **Sperry A-3** is a 1930s **pneumatic-hydraulic** autopilot with **zero electronics** (electricity powers only its dial lights). Understanding its four mechanical pieces makes it effortless—and genuinely fun—to fly:

- **Vacuum Gyros & Air Pick-Offs:** Engine-driven vacuum pumps (**4.0–5.0" Hg**) spin two brass gyroscopes: the **Directional Gyro** (left window) and the **Bank & Climb Gyro** (right window). When the DC-3 drifts off reference, a tiny slotted shutter (**air pick-off**) uncovers one vacuum port more than its twin.
- **Air Relays → Balanced Oil Valves → Hydraulic Servos:** That suction imbalance moves a leather diaphragm, sliding a **balanced oil valve** that routes regulated hydraulic oil (**~100–200 PSI**, stepped down from the 650–850 PSI main system) into three hydraulic servo cylinders clamped directly to the **rudder, aileron, and elevator cables**.
- **Mechanical Follow-Up Cables:** Braided cables link each servo piston back to its air pick-off housing, centering the valve in proportion to surface travel so the aircraft corrects smoothly without oscillating.
- **Three Servo Speed Control Valves (`RUD`, `AIL`, `ELEV`):** Needle valves beneath the Sperry unit throttle oil flow to each servo—dial them back in choppy turbulence for a softer ride, or open them slightly in smooth air for crisper tracking.

##### Sperry A-3 Controls at a Glance

| Control | Location | What It Does |
| :--- | :--- | :--- |
| **Blue Engine Hyd. Pump Selector** | Behind pilot's right shoulder | Unlock → push **FORWARD** → lock to supply hydraulic oil to the Sperry circuit |
| **Gyro-Pilot Master Lever / Valve** | Center pedestal / base of Sperry | **ON** closes the hydraulic bypass to engage servos; **OFF** opens bypass for free manual flight |
| **Directional Gyro (Left Window)** | Sperry center console | **Lower card** = actual gyro heading (synced via caging knob); **Upper card** = desired heading |
| **`RUD` Knob** | Above/on Directional Gyro | Rotates the **upper desired heading card** (in MSFS/Duckworks, clicking the top `RUD` knob toggles Heading Hold while turning adjusts target heading) |
| **Bank & Climb Gyro (Right Window)** | Sperry center console | Artificial horizon showing bank angle and a **pitch reference index** on the right margin |
| **`AIL` (Bank) Knob** | Below Bank & Climb horizon | Commands wing bank angle (`0°` wings level, or `15°–30°` left/right for coordinated turns) |
| **`ELEV` (Pitch) Knob** | Side of Bank & Climb horizon | Tilts pitch reference up (`+`) or down (`-`) — holds **pitch attitude, NOT altitude** |

##### Step-by-Step Sperry A-3 Operation

1. **Simulator Prerequisite:** Confirm MSFS **Auto-Rudder** assistance is **OFF** (the Sperry drives rudder and aileron axes independently).
2. **Hand-Fly & Trim Completely First:** Level off, set cruise power, and trim elevator, rudder, and aileron until the DC-3 flies **hands-off** on your desired heading and altitude.
3. **Check Suction & Hydraulics:** Verify **Vacuum `4.0–5.0" Hg`**, **Hydraulic Pressure `650–850 PSI`**, and the **Blue Hydraulic Pump Selector Lever** locked **FORWARD**.
4. **Uncage & Match Both Gyro Cards Before Engaging:**
   - Confirm both Sperry gyros are **UNCAGED**.
   - Sync the **lower Directional Gyro card** to your magnetic whiskey compass.
   - Rotate the **`RUD` knob** until the **upper desired card matches the lower actual card** — engaging with mismatched cards causes an abrupt yaw as the rudder servo chases the old heading!
   - Confirm the **Bank & Climb horizon** sits **wings level (`0°`)** with neutral pitch index.
5. **Engage the Master Lever:** Move the **Gyro-Pilot Master Lever / Switch ON** (and click `RUD` if required in your MSFS interaction mode to engage Heading Hold).
6. **Holding Altitude (Pitch-Attitude Flying):**
   - The Sperry has **no barometric altitude hold**—it holds a fixed **pitch angle**.
   - Watch your Vertical Speed Indicator (VSI) and nudge the **`ELEV` knob** in tiny increments (`+` nose up / `-` nose down) until VSI sits at **0 FPM**.
   - Re-check every 10–15 minutes: as fuel burns off and the aircraft lightens, the same pitch attitude slowly creeps into a gentle climb.
7. **Making Heading Changes & Coordinated Turns:**
   - **Small Course Tweaks (±2°–10°):** Gently turn the **`RUD` knob** left or right to nudge the nose onto a VOR radial, NDB bearing, or crosswind heading correction.
   - **Standard Turns (15°–180°):** Dial your new target heading on the upper card with **`RUD`**, *and* smoothly dial **15°–25° of bank** in the same direction with the **`AIL` knob** so the turn stays coordinated instead of skidding flat on rudder alone. Lead your rollout by **~5°–10°** and return **`AIL` strictly to `0°` (wings level)**—leaving even a tiny bank dialed in forces the rudder servo to fight the tilted wings in a constant sideslip!
8. **Climbing & Descending on the Sperry:**
   - **Climb:** Set **36" Hg / 2,350 RPM**, trim near **120 MPH (105 kt)**, engage the Sperry, and adjust **`ELEV`** smoothly to hold **120 MPH** (nudge slightly nose-down as air thins with altitude).
   - **Descent:** Reduce power gently per the Anti-Backloading Rule (**22–25" Hg / 1,900–2,050 RPM**), then dial **`ELEV`** slightly nose-down to hold **500–700 FPM** at **150–160 MPH (130–140 kt)**.
9. **Correct Gyro Precession Every 15–20 Minutes:** Compare the lower Sperry Directional Gyro card to your magnetic whiskey compass during straight, unaccelerated flight and re-sync drift (disengage momentarily if making a large correction so the airplane doesn't swerve).
10. **Clean Disengagement (Before Final Approach):** Never flip the Sperry OFF mid-turn or under heavy out-of-trim load. First center **`AIL` to wings level**, stabilize pitch and speed, rest a light hand on the yoke, and switch the **Gyro-Pilot Master Lever OFF**—opening the hydraulic bypass cleanly back to manual flight.

#### Option B: Retrofit Cockpit — KAP 140 & GNS 530/430
1. Verify **Blue Hydraulic Lever** is **FORWARD** and **Avionics Master** is **ON**.
2. Trim the aircraft near level flight.
3. Press **AP** on the KAP 140, then select **HDG** (Duckworks enables heading bug adjustment via the gyro compass knob!) or **NAV** (with GNS 530 in VLOC or GPS mode), and **ALT** or **VS** (use UP/DN buttons to set vertical speed).

---

## Phase 7: Descent & Approach (Protecting the Engines)

Descending a radial-engine airliner requires **planning 25–35 miles out**. You cannot chop throttles to idle and dive at 2,000 FPM without causing two severe real-world mechanical failures:
1. **Shock Cooling:** Pulling power abruptly from hot cruise to idle while diving blasts icy high-speed air across 200°C aluminum cylinder heads. The aluminum heads shrink faster than the steel cylinder barrels and valve seats—causing **cracked cylinder heads and warped exhaust valves**.
2. **Propeller Backloading (Negative Thrust):** Remember the R-1830 uses a **16:9 planetary reduction gearbox** between the crankshaft and propeller. If you pull manifold pressure low while keeping RPM high at fast airspeeds, the airstream turns the propeller into a windmill that *drives the engine backwards* through the gears—hammering the reduction gear teeth and starving the master-rod bearing of oil!

> [!CAUTION]
> **The Anti-Backloading Rule:**
> During descent and approach, **NEVER reduce Manifold Pressure (in inches) below the first two digits of your RPM** (e.g., at **2,000 RPM**, keep at least **20" Hg**; at **1,800 RPM**, keep at least **18" Hg**) until you are slowed down on final approach with landing assured!

### Step 7.1: Top of Descent (TOD)
Calculate TOD for a gentle **500 FPM** descent (~3 nm per 1,000 ft to lose, plus ~5 nm to slow down):
1. **Fuel Selectors:** Confirm **LEFT MAIN / RIGHT MAIN** (never descend/land on Aux tanks!).
2. **Carburetor Heat:** Monitor **Carb Air Temp (CAT)** closely! Throttling back for descent lowers engine heat and dramatically increases carburetor icing risk. Add Carb Heat as needed to keep CAT out of the icing zone (**+15°C to +25°C**).
3. **Gradual Power Reduction:**
   - Reduce Throttles slowly—**no more than 2–3" Hg every 1–2 minutes**—down to **~22"–25" Hg**.
   - Keep **Props** at **2,000–2,050 RPM** (or reduce slightly to 1,900 RPM so MP stays ≥ RPM/100).
   - Keep **Cowl Flaps CLOSED** during descent to retain cylinder warmth (**keep CHT > 120°C–150°C**!).
   - Pitch smoothly for **500–700 FPM** descent at **150–160 MPH (130–140 kt)**.
4. **Passing 9,000–8,000 ft MSL:**
   - If you used High Blower, retard throttles slightly and return **Superchargers to LOW BLOWER**.
   - Switch **Mixtures** from **AUTO-LEAN → AUTO-RICH** (around 5,000 ft AGL or before entering the terminal area so engines are ready for a go-around).
   - If Fuel Boost Pumps were ON above 10,000 ft, turn them OFF until entering the traffic pattern / below 1,000–2,000 ft AGL.

### Step 7.2: Approach & Pattern Configuration
The DC-3 is remarkably slippery when clean and takes real distance to slow down. Start slowing **8–10 nm from the runway**!

| Phase / Distance | Target Speed: **MPH (Knots)** | Power & Prop Setting | Configuration |
|:--- |:--- |:--- |:--- |
| **Downwind / Initial Approach** | **120–125 MPH (105–110 kt)** | ~20–22" Hg / **2,050 RPM** | Flaps UP, Gear UP, Cowl Flaps **TRAIL**, Mixtures **AUTO-RICH**, Boost Pumps **ON** |
| **Abeam Threshold / Outer Marker** | **110–115 MPH (95–100 kt)** | ~18–20" Hg / **2,050 RPM** | **Landing Gear DOWN** (check 3 green / pressure / **Latch DOWN**), Flaps **¼ (10°–15°)** |
| **Base Turn** | **100–105 MPH (87–91 kt)** | ~17–19" Hg / **2,050 RPM** | Flaps **½ (20°–25°)** *(max 110 MPH / 95 kt for >½ flaps)* |
| **Final Approach (Stabilized)** | **90–95 MPH (78–83 kt)** | Adjust MP for glidepath | Flaps **¾ to FULL (30°–45°)** *(max 105–110 MPH)*, Carb Heat **COLD** on short final |
| **Over the Fence (Threshold)** | **85–90 MPH (74–78 kt)** | Smoothly reducing | **Props FULL FORWARD (2,700 RPM)** once landing assured / throttles near idle |
| **Wheel Landing Touchdown** | **78–82 MPH (68–71 kt)** | **IDLE** | Main wheels touch gently in level attitude |

### Step 7.3: Before Landing Checklist
1. **Autopilot (Sperry / KAP 140):** **DISENGAGED** (hand-fly the final approach).
2. **Fuel Selectors:** **LEFT MAIN / RIGHT MAIN**, Crossfeed **OFF**.
3. **Fuel Boost Pumps:** **ON**.
4. **Mixtures:** **AUTO-RICH**.
5. **Superchargers:** **LOW BLOWER**.
6. **Cowl Flaps:** **TRAIL** (never full open on approach—they cause heavy elevator/tail buffet!).
7. **Landing Gear:**
   - Move **Gear Lever DOWN** (there is no strict low Vlo on a stock DC-3 with no gear doors, though real crews extend below **140 MPH / 120 kt** for comfort and gear-strut longevity).
   - Confirm **Green Gear-Down Light ON** and hydraulic pressure returns to **850 PSI**.
   - Move **Landing Gear Lever to NEUTRAL** and push the **Gear Safety Latch DOWN (LOCKED)**!
   - *(Note: If you pull throttles back with gear UP, the gear warning horn will blare—confirm gear down and locked, don't just hit the horn cancel button!)*
8. **Wing Flaps:** Extend in increments (`¼ → ½ → ¾ → FULL`) below **112 MPH (97 kt)**, returning the **Flap Lever to NEUTRAL** after each increment!
   - *Important Pitch Cue:* Expect a noticeable **nose-down pitch moment** (or trim change) when dropping gear and flaps—trim it out smoothly.
9. **Tailwheel Lock:** **LOCKED!**
   - *Why lock the tailwheel for landing?* Just like takeoff, touching down with an unlocked tailwheel invites a sudden swerve and ground loop the instant the tail comes down. Keep it **LOCKED** until you have slowed to taxi speed and are ready to turn off the runway!
10. **Landing Lights:** **ON**.
11. **Short Final (~300–500 ft AGL):**
    - **Carb Heat:** **COLD** (full power available immediately for a go-around).
    - **Propellers:** Only advance **FULL FORWARD (2,700 RPM)** on very short final once airspeed is below 90 MPH and throttles are nearly closed (remember anti-backloading—pushing props to 2,700 RPM early at 110 MPH creates huge prop drag and backloads the gearboxes!).

---

## Phase 8: The DC-3 Wheel Landing (Why Never Three-Point?)

> [!IMPORTANT]
> **Why Airlines Always Wheel-Land the DC-3:**
> Real DC-3 pilots almost **never perform a three-point landing** except in dire short-field emergencies. Here is why:
> 1. **Rudder Blanketing:** In the steep nose-high three-point attitude, the massive center wing section blocks smooth airflow over the vertical stabilizer and rudder—stripping away your directional control right at touchdown!
> 2. **Structural Weakness at the Cabin Door:** The DC-3 fuselage is structurally weakest around the large left-side passenger/cargo door cutout. A hard or bounced three-point landing slams the tailwheel bulkhead upward, flexing the aft fuselage and cracking door frames or tailwheel mounts.
> 3. **Crosswind & Visibility:** In a level two-point wheel landing, you maintain full forward view over the nose, crisp rudder authority, and wing-low crosswind control.

### Step-by-Step Wheel Landing Technique
1. **Stabilized Final:** Fly a steady **90–95 MPH (78–83 kt)** down a standard 3° glidepath, crossing the threshold at **85–90 MPH (74–78 kt)**.
2. **Gentle Round-Out (Not a High Flare!):**
   - Around **20–30 feet AGL**, smoothly bring throttles back to **IDLE** and gently arrest your sink rate so the aircraft flies nearly **level** (just slightly nose-up, ~1°–2°) inches above the runway.
   - Do **NOT** pull back into a steep flare like a Cessna 172! If you hold it off trying to stall onto all three wheels, you will float half the runway and drop it in tail-first.
3. **Touchdown & "Pinning the Mains":**
   - Let the main wheels kiss the runway smoothly at **~78–82 MPH (68–71 kt)**.
   - **The Crucial Taildragger Move:** The *instant* the main tires touch asphalt, apply a **gentle, deliberate forward push on the yoke** ("checking forward" / pinning the mains).
   - *Why push forward?!* Touching down slightly reduces angle of attack, but springy oleo struts and ground effect love to rebound a taildragger back into the air. Pushing the nose down just 1–2° instantly dumps wing lift, planting the main tires firmly on the pavement so it **cannot bounce**!
   - *(Caution: Do not shove the stick full forward—just enough to keep the tail flying level and the props clear of the tarmac!)*
4. **Rollout & Lowering the Tail:**
   - Keep tracking straight down the centerline with **rudder** (your tailwheel is locked!).
   - As speed bleeds below **50–55 MPH (43–48 kt)**, elevator authority fades and the tail will naturally settle onto the runway.
   - The moment the tailwheel touches down, smoothly pull the **yoke FULL AFT** and hold it there to keep weight pinned on the tailwheel.
5. **Braking:**
   - Apply smooth, equal toe braking only once the tail is down and speed is controlled (balancing brake force with aft yoke so the nose stays high).
6. **Exiting the Runway:**
   - Slow to a brisk walk (~10–15 MPH) **before** unlocking the **Tailwheel Lock** and turning onto the taxiway!

---

## Phase 9: After Landing, Cool-Down & Shutdown

### Step 9.1: After Landing Cleanup *(Clear of Runway)*
1. **Tailwheel Lock:** **UNLOCKED** for taxi.
2. **Wing Flaps:** Move lever to **UP**; once fully retracted, return lever to **NEUTRAL**.
3. **Cowl Flaps:** **FULL OPEN** (maximum cooling airflow on the ground).
4. **Fuel Boost Pumps:** **OFF**.
5. **Carburetor Heat:** **COLD**.
6. **Pitot Heat & De-Ice:** **OFF**.
7. **Landing Lights:** **OFF**; **Taxi Light ON** as needed.
8. **Transponder:** **STBY**.
9. **Trim Tabs:** Return to neutral.

### Step 9.2: Parking, Thermal Cool-Down & Shutdown
1. **Park & Secure:**
   - Roll straight into your parking spot so the tailwheel aligns, set **Parking Brake** (verify hydraulic brake pressure ≥ 500 PSI!), and **Lock Tailwheel** if parking in wind.
2. **Engine Cool-Down (2–3 Minutes at 800–1,000 RPM):**
   - Let both engines idle at **800–1,000 RPM** with **Cowl Flaps OPEN** until **CHT drops below 150°C** and **Oil Temp stabilizes**.
   - *Why cool down before shutdown?* Cutting off airflow and oil circulation to a scorching-hot radial causes **heat soak**—residual heat boils fuel inside the carburetor/lines (making hot restarts impossible) and bakes oil into sludge inside cylinder guides.
3. **Avionics & Electrical Load Shedding:**
   - **Avionics Master:** **OFF**.
   - **Inverter:** **OFF**.
   - **Taxi / Nav / Interior Lights:** **OFF** (leave **Beacon ON** until props stop!).
4. **Shutdown Engine #1 (Left) First (Diagnostic Check):**
   - **Mixtures:** Pull **Left Mixture Lever** smoothly to **IDLE CUT-OFF**.
   - *Real Mechanic's Trick:* Watch the tachometer as you pull to Cut-Off—you should see a brief **10–25 RPM rise** just before the engine dies (proving your idle mixture isn't too lean!).
   - Watch the **Left Low Fuel Pressure & Low Oil Pressure warning lights** come ON (confirming the warning switches work!).
   - **Hydraulic Pump Cross-Check:** With Left (#1) shut down and Right (#2) still idling, verify **Hydraulic Pressure** remains **650–850 PSI** (proving Right engine's hydraulic pump is healthy!).
5. **Shutdown Engine #2 (Right):**
   - Pull **Right Mixture Lever** smoothly to **IDLE CUT-OFF**.
   - Once **both propellers come to a complete stop**:
     - **Left & Right Magnetos:** **OFF**.
     - **Master Ignition ("PULL OFF"):** **PULL OUT (OFF)**.
6. **Final Cockpit Securing:**
   - **Fuel Tank Selectors:** **OFF** (Left & Right).
   - **Cowl Flaps:** **CLOSED** (keeps rain, dust, and birds' nests out of the cylinders overnight—*open them again on next preflight!*).
   - **Blue Hydraulic Pump Selector:** Neutral/Aft as desired.
   - **Beacon Light:** **OFF**.
   - **Master Battery / Ground Power:** **OFF**.

---

## Quick-Reference Sheet: DC-3 (R-1830-92) Numbers & Limits

### Power Settings Table

| Flight Phase | Manifold Pressure | Propeller RPM | Mixture | Cowl Flaps | Boost Pumps | Target Airspeed |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Idle / Warm-up** | ~12–15" Hg | 800–1,000 | Auto-Rich | **OPEN** | OFF | — |
| **Takeoff (1 min max)** | **48" Hg** | **2,700** | Auto-Rich | **TRAIL** | **ON** | Rotate **97 MPH (84 kt)** |
| **Initial Climb (METO)** | **40–42" Hg** | **2,550** | Auto-Rich | **TRAIL** | **ON** (<1,000') | **105–115 MPH (91–100 kt)** |
| **Normal Climb** | **36" Hg** | **2,350** | Auto-Rich | **TRAIL** | OFF | **120 MPH (105 kt)** |
| **Normal Cruise** | **30" Hg** | **2,050** | **Auto-Lean** | **CLOSED** | OFF (<10k') | **165–175 MPH (145–152 kt)** |
| **Economy Cruise** | **26–28" Hg** | **1,800–1,950** | **Auto-Lean** | **CLOSED** | OFF (<10k') | **150–160 MPH (130–140 kt)** |
| **Descent** | **22–25" Hg** *(≥ RPM/100)* | **1,900–2,050** | Auto-Lean → Rich | **CLOSED** | OFF | **150–160 MPH (130–140 kt)** |
| **Approach / Pattern** | **18–22" Hg** *(≥ RPM/100)* | **2,050** | **Auto-Rich** | **TRAIL** | **ON** | **110–120 MPH (95–105 kt)** |
| **Final / Touchdown** | As req → Idle | **2,700** *(short final)* | **Auto-Rich** | **TRAIL** | **ON** | **90 MPH (78 kt)** → Touch **80 MPH (70 kt)** |

### Airspeed Limitations (MPH & Knots)

| Speed / Limit | MPH (Cockpit ASI) | Knots (KTAS/KIAS) | Notes |
|:--- |:--- |:--- |:--- |
| **$V_{ne}$ (Never Exceed)** | **256 MPH** | 222 kt | Structural limit |
| **$V_{no}$ (Max Structural Cruise)** | **211 MPH** | 183 kt | Yellow arc start |
| **$V_{fe}$ (Max Flaps Extended)** | **112 MPH** | 97 kt | Full flaps (10°–15° up to ~130 MPH on some POHs) |
| **$V_{mc}$ (Min Control Speed, 1 Eng)** | **84–88 MPH** | 73–76 kt | Never rotate below this! |
| **$V_2$ (Safe Single-Engine Climb)** | **97 MPH** | 84 kt | Target liftoff speed |
| **$V_{s1}$ (Stall, Clean)** | **75 MPH** | 65 kt | At max gross weight (~25,200 lb) |
| **$V_{s0}$ (Stall, Full Flaps)** | **67 MPH** | 58 kt | At max gross weight |

### Engine & Systems Operating Limits (R-1830-92)

| Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **Oil Temperature** | **40°C** (for run-up/takeoff) | **60°C – 85°C** | **100°C** |
| **Oil Pressure** | **50 PSI** (idle) / **65 PSI** (flight) | **75 – 85 PSI** | **100 PSI** (cold limit) |
| **Cylinder Head Temp (CHT)** | **100°C** (for takeoff) | **150°C – 205°C** | **232°C** cont. / **260°C** (1 min) |
| **Fuel Pressure** | **13 PSI** | **14 – 16 PSI** | **17 PSI** |
| **Hydraulic Pressure** | **500 PSI** (brakes) | **650 – 850 PSI** | **900 PSI** |
| **Vacuum Suction** | **3.75" Hg** | **4.0 – 5.0" Hg** | **5.25" Hg** |
| **Fuel Capacity** | — | **804 US Gal** (4 × ~200 gal) | ~90 GPH cruise (~7.5–8 hr endurance) |
