# Cirrus SR22T G6 Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the Working Title Cirrus SR22T G6 (MSFS 2020 SU14+ / MSFS 2024)

Welcome to the left seat of the **Cirrus SR22T G6 GTS**, powered by the **Continental TSIO-550-K** 6-cylinder, horizontally opposed, air-cooled, continuous-flow fuel-injected, **twin-turbocharged and twin-intercooled** piston engine rated at **315 BHP at 2,500 RPM** driving a **3-blade Hartzell lightweight composite constant-speed propeller**.

While the SR22T looks like a sleek luxury sports coupe on the ramp, it is a genuine high-altitude cross-country machine capable of **200+ KTAS** up to **FL250 (25,000 ft MSL)**, equipped with a **free-castering nosewheel**, **single-lever power control** (with a cable-less 2,500-RPM propeller governor), **Flight Into Known Icing (FIKI) TKS weeping-wing de-ice**, a **Precise Flight 77 cu ft built-in oxygen system**, **Cirrus Perspective+ by Garmin** avionics with the **GFC 700** autopilot, and the **Cirrus Airframe Parachute System (CAPS)**.

In **MSFS 2020 (Sim Update 14+)** and **MSFS 2024**, the **Working Title SR22T G6** completely replaces the legacy stock model with a custom CFD flight model, authentic Continental TSIO-550-K turbocharger/EGT/CHT/detonation and lean-misfire simulation, dynamic fuel-flow green bands and cyan **Lean Assist** targets, functional **FIKI TKS** fluid consumption and windshield spray, **Precise Flight oxygen** (with hypoxia effects in MSFS 2024), a working **GCU 479** alphanumeric keypad, **Stabilized Approach** callouts, **LVL / TO / GA** autopilot modes, and a comprehensive suite of interactive **Perspective+ electronic checklists**.

This tutorial takes you from a completely **Cold & Dark** cockpit through **walkaround, engine start, taxi, run-up, takeoff, climb, high-altitude LOP cruise, TKS & oxygen management, GFC 700 autopilot operation, descent, landing, and shutdown**. Every step tells you **what to do in the MSFS Working Title cockpit** and explains **how the real SR22T G6 works** to justify the procedure.

---

## 0. Before You Fly: Working Title SR22T G6 Orientation & Setup

### Airspeed Units & High-Altitude Envelope Warning
> [!IMPORTANT]
> Unlike vintage imperial-gauge aircraft, the Cirrus Perspective+ Primary Flight Display (PFD) airspeed tape reads directly in **Knots Indicated Airspeed (KIAS)** — matching charts and ATC. However, the SR22T carries two critical airspeed traps that catch pilots transitioning from normally aspirated trainers:
> 1. **High-Altitude $V_{no}$ and $V_{ne}$ Reduction:** Because True Airspeed (KTAS) rises dramatically above **17,500 ft MSL** (increasing aerodynamic flutter energy even when KIAS looks modest), **$V_{no}$ drops linearly from 176 KIAS at 17,500 ft to 150 KIAS at 25,000 ft**, and **$V_{ne}$ drops linearly from 205 KIAS at 17,500 ft to 175 KIAS at 25,000 ft**. Never descend steeply out of the flight levels without watching the barber pole!
> 2. **Flap Altitude Ceiling:** Wing flaps are **prohibited above 17,500 ft MSL**, and maximum flap speeds are **$V_{fe}$ (50%) = 150 KIAS** and **$V_{fe}$ (100%) = 110 KIAS**.

> [!TIP]
> **Working Title SR22T G6 Simulator & Hardware Notes:**
> - **Interactive Electronic Checklists:** On the MFD, press the **CHKLIST** softkey (or scroll the FMS knob to the Checklist group) to step through Working Title's built-in Normal, Abnormal, and Emergency SR22T G6 checklists right on the glass.
> - **Single-Lever Hardware Binding:** The SR22T has **no propeller lever** — bind only **Throttle** (Power Lever) and **Mixture** on your quadrant. If your hardware has an extra prop axis, leave it unbound or at 100% so it cannot interfere with the cable-less 2,500-RPM governor.
> - **Free-Castering Nosewheel Taxi:** The real SR22T nosewheel is **not connected to the rudder pedals** — it swivels freely like a shopping-cart caster. Use **differential toe brakes** (gentle taps, never riding the brakes) combined with rudder airflow once rolling. If you lack rudder pedals with toe brakes, enable MSFS auto-rudder assist or bind independent left/right brake buttons for smooth taxiing.
> - **MSFS 2024 Walkaround & EFB:** In MSFS 2024, start outside the aircraft to remove **chocks and pitot/static covers** and inspect surfaces before entering the cabin, and use the built-in **EFB** to configure fuel (up to 92.0 gal usable), payload (up to 3,600 lb MTOW), and flight plan upload to the G1000 NXi.
> - **CAPS in MSFS:** In MSFS 2020 (SU14+), the CAPS pin and overhead handle are modeled visually; in **MSFS 2024**, the CAPS handle can be pulled to deploy the parachute, though sim tether physics are simplified compared to the real-world rear harness line-cutter transition that levels the fuselage.
> - **High-Altitude Oxygen (MSFS 2024):** Above **12,000 ft MSL**, the PFD displays `O2 REQ'D`. With realism/hypoxia enabled in MSFS 2024, leaving the console **Oxygen Switch OFF** causes progressive visual dimming above 12,000 ft and severe hypoxia/blackout above 18,000 ft.

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nCAPS Pin, Dual Bat,\nFuel & W&B"] --> B["2. Engine Start\nPRIME -> BOOST\nTSIO-550-K Catch"]
    B --> C["3. Warm-Up & Taxi\n1,000 RPM, Lean,\nCastering Brakes"]
    C --> D["4. Run-Up\n1,700 RPM, Mags,\nFlaps 50%, Trims"]
    D --> E["5. Takeoff\n36.5 inHg / 2500 RPM\nRotate 80-83 KIAS"]
    E --> F["6. Climb & Cruise\n120 KIAS -> FL250\n30.5 inHg, LOP, O2"]
    F --> G["7. Descent & Approach\n18-20 inHg, CHT >= 240F\nFlaps 50% -> 100%"]
    G --> H["8. Landing\n80-85 KIAS Final\nHold Off Nosewheel"]
    H --> I["9. Shutdown\nTurbo Cool-Down\nCAPS Pin In"]
```

---

## Phase 1: Cold & Dark — Preflight, Safety & Electrical Power

Before energizing the all-electric avionics bus, verify aircraft security, walkaround items, and the **CAPS safety pin**.

### Step 1.1: Walkaround & Cabin Entry
1. **MSFS 2024 Walkaround:** Remove wheel chocks, pitot cover, and tie-downs; check the **cuffed leading edge**, **TKS titanium leading-edge porous panels**, propeller blades, and composite landing gear legs. Verify gull-wing cabin doors latch firmly *(a classic Cirrus preflight item — unlatched gull-wing doors can pop open in flight)*.
2. **Parking Brake:** Verify **SET** (pull and twist/lock the parking brake knob beneath the center console).
3. **Circuit Breakers:** Verify all breakers are **IN**.
4. **Ignition / Magneto Key:** Verify **OFF**.
5. **CAPS Safety Pin:** Look up at the overhead red CAPS T-handle. **Remove the safety pin** and stow it in the console holder (in real operations, verify the pin is removed *before* taxi/flight and reinstalled immediately at shutdown).
6. **Fuel Tank Selector:** Select the **fuller tank** (or **LEFT** if balanced). Never leave it on `OFF`.
7. **Power Lever & Mixture:**
   - **Power Lever:** **IDLE** (full aft).
   - **Mixture Lever:** **IDLE CUT-OFF** (full aft).
8. **Flaps:** Verify **UP (0%)**.
9. **Alternate Induction Air:** Verify **NORMAL** (closed / pushed in).

> [!NOTE]
> **Why It Matters — The CAPS Safety Pin & Dual-Door Latch Check:**
> The **Cirrus Airframe Parachute System (CAPS)** uses a solid-propellant rocket mounted behind the rear baggage bulkhead connected to the ceiling red T-handle by a mechanical cable. A steel safety pin locks the handle on the ground so maintenance crews or boarding passengers cannot accidentally fire the rocket inside a hangar. Flying with the pin installed disables the parachute when seconds count.

### Step 1.2: Dual-Battery Power-Up & Avionics Initialization
1. **Avionics Master Switch:** Verify **OFF** (optional during initial battery check; keep OFF until engine start if preserving battery or minimizing transient loads, though modern Cirrus Perspective+ checklists turn BAT 2 & BAT 1 ON first to verify EIS/fuel before start).
2. **BAT 2 Master Switch:** **ON** — powers the **Essential Bus** (PFD, standby instruments, essential avionics).
3. **BAT 1 Master Switch:** **ON** — powers **Main Bus 1 & 2** and the **MFD**.
4. **Verify Perspective+ Boot & Voltages:**
   - Confirm **PFD** and **MFD** boot cleanly and **Essential Bus** / **Main Bus** voltages read **$\ge 24.0\text{ V}$** (green arc: **24.5–32.0 V** once alternators come online).
   - Press the MFD right-most softkey to acknowledge the start-up screen.
5. **Check Fuel, TKS & Oxygen on MFD:**
   - Open the **ENGINE → SYSTEM** and **FUEL** pages on the MFD.
   - Verify usable fuel quantity (up to **92.0 US gal** usable / **46.0 gal** per side) matches your flight plan and imbalance is well below **10.0 US gal**.
   - Verify **TKS Fluid Quantity** (up to **8.0 US gal** for FIKI flights) and **Oxygen Bottle Pressure** (**1,800 psig** full; verify sufficient pressure if climbing above 12,000 ft MSL).
   - Open **AUX → WEIGHT & BALANCE** to confirm Takeoff Weight $\le \mathbf{3{,}600\text{ lb}}$ and Center of Gravity is within the green envelope.
6. **Navigation Lights:** **ON** (day or night; Strobe Lights ON before engine start/runway entry, or Strobe ON right now to warn ramp personnel since Cirrus uses wingtip strobes instead of a rotating red beacon).

> [!NOTE]
> **Why It Matters — All-Electric Dual-Bus Redundancy:**
> The SR22T has **zero vacuum pumps**. Every flight instrument, trim servo, flap actuator, and fuel gauge runs on a **28-volt DC dual-bus electrical system**:
> - **BAT 1 (24V, 10 Ah)** and **ALT 1 (100 A, regulated to 28.0 V)** feed Main Bus 1 and heavy loads.
> - **BAT 2 (24V, 7 Ah)** and **ALT 2 (70 A, regulated to 28.75 V)** feed the **Essential Bus** (PFD, ADAHRS 1, COM/NAV/GPS 1, engine gauges).
> Because **ALT 2 is regulated 0.75 V higher than ALT 1**, ALT 2 naturally carries the Essential Bus in normal flight while diodes isolate it from Main Bus shorts. If ALT 1 fails, you shed non-essential loads and fly home effortlessly on ALT 2; if *both* alternators fail, BAT 2 keeps the Essential Bus alive for ~30+ minutes of IFR recovery.

---

## Phase 2: Engine Start (Continental TSIO-550-K)

Starting a **continuous-flow fuel-injected, twin-turbocharged Continental TSIO-550-K** requires clean priming without flooding (cold start) or vapor purging (hot start).

### Step 2.1: Normal Cold Start
1. **Strobe Lights:** **ON** (prop-clear warning).
2. **Clear Propeller Area:** Visually verify clear of ground crew and obstacles.
3. **Mixture Lever:** **FULL RICH** (full forward).
4. **Power Lever:** Open **¼ inch** (approx. 10–15% travel).
5. **Fuel Pump Switch:** Select **PRIME** (press and hold or switch to `PRIME` for **2–5 seconds** until fuel flow peaks around **4–6 GPH** on the MFD EIS, then immediately switch to **BOOST**).
   - *Caution:* Do **not** over-prime — excessive liquid fuel in the intake manifold can pool and cause an induction fire or hydraulic lock.
6. **Magneto / Starter Key:** Rotate to **START** and engage the starter.
   - **Starter Duty Limit:** Crank for a maximum of **10 seconds**. If the engine fails to fire, release and wait **20 seconds** to cool the starter motor before retrying.
7. **As Engine Fires:**
   - Release key to **BOTH**.
   - Immediately retard **Power Lever** smoothly to establish **1,000 RPM** idle.
8. **Oil Pressure Check:** Verify oil pressure rises into the green (**30–60 PSI**, minimum **10 PSI** at warm idle; up to **100 PSI** allowed briefly when cold) within **30 seconds**. If no oil pressure appears within 30 seconds, shut down immediately!
9. **Fuel Pump Switch:** Leave in **BOOST** if required by checklist during warm-up/hot weather, or select **OFF** during normal taxi once stable (you will select **BOOST** again before takeoff!).

> [!WARNING]
> **Hot Start & Vapor Lock (Real-World & Working Title Simulation):**
> After a short fuel stop, heat radiating off the TSIO-550-K twin turbochargers boils 100LL fuel inside the spider manifold lines, causing **vapor lock**. If the engine is hot (oil temp $> 150^\circ\text{F}$) and refuses to catch:
> 1. **Mixture:** **IDLE CUT-OFF** (full aft).
> 2. **Power Lever:** **FULL FORWARD**.
> 3. **Fuel Pump:** **PRIME** for **15–20 seconds** — with mixture at Idle Cut-Off, cool liquid fuel circulates through the metering unit and purges vapor bubbles back to the selected wing tank via the fuel return line without flooding the cylinders!
> 4. **Fuel Pump:** **OFF** (or **BOOST**), **Power Lever:** ¼ inch open, **Mixture:** **FULL RICH** (or advance smoothly as it catches), and crank **START**.

> [!CAUTION]
> **Never Leave the Fuel Pump in PRIME After Start!**
> The SR22T's electric fuel pump has three positions: **OFF**, **BOOST** (low pressure, used for takeoff, climb, landing, and tank switching), and **PRIME** (high pressure, ~16 PSI / up to 42 GPH). Accidentally selecting **PRIME** instead of **BOOST** on takeoff or climb can flood the TSIO-550-K with excessive fuel flow (>30+ GPH at low airflow), causing a rich-cut engine failure right after liftoff!

---

## Phase 3: After Start, Avionics Setup, Warm-Up & Taxi

### Step 3.1: Electrical & Avionics Bring-Up
1. **ALT 1 & ALT 2 Switches:** **ON**.
   - Verify on the MFD **ENGINE → SYSTEM** page that both alternators show positive amperage load and Main/Essential Bus voltages stabilize at **27.6–28.8 V** (ALT 2 slightly higher than ALT 1).
2. **Avionics Master Switch:** **ON** (if kept off for start).
3. **Lean for Ground Operations:** Pull the **Mixture Lever** back smoothly until RPM peaks and leans slightly (typically ~50–60% aft on the ground) to maintain a crisp **1,000 RPM** idle without lead-fouling the bottom spark plugs.
4. **Avionics, Flight Plan & Autopilot Pre-Brief:**
   - Set **Barometric Altimeter** (`BARO` knob on PFD or GCU 479) to local QNH/altimeter setting.
   - Load or verify your **Flight Plan** via the **GCU 479** keypad (`FPL` button → type waypoints directly using the alphanumeric keys!) or MSFS 2024 EFB upload.
   - Set initial **Assigned Altitude** (`ALT` knob) and **Runway Heading** (`HDG` bug — press the HDG knob center to sync).
   - Check **Transponder** (`XPDR` → `ALT` mode on PFD softkey before entering the runway).
   - Check **Electronic Checklist** on MFD (`CHKLIST` softkey) to confirm Before Taxi items complete.
5. **Oil Temperature Warm-Up:** Monitor oil temperature — minimum oil temperature for takeoff is **75°F (24°C)**, and normal green operating range begins at **100°F**. Never advance to high boost with cold oil (thick oil causes sluggish wastegate response and overboost spikes above **36.5 inHg**!).

### Step 3.2: Taxiing with a Free-Castering Nosewheel
1. **Landing / Taxi Light:** **ON** (if required/night).
2. **Parking Brake:** **RELEASE**.
3. **Brake Check:** Roll forward 5 feet at minimal power and smoothly tap both toe brakes to verify braking action and straight tracking.
4. **Taxi Speed & Steering Discipline:**
   - Keep engine speed at or below **1,000 RPM** continuous on hard surfaces (POH limit).
   - Use **brief, gentle taps** on the left or right toe brake to initiate turns, then immediately **get your heels back down on the floor** so you do not drag the brake pads.
   - Above ~10–15 knots of propwash/airflow, the rudder gains authority — use rudder first and differential braking only as needed.

> [!WARNING]
> **Why It Matters — Unvented Wheel Pants & Brake Fires:**
> Because the SR22T nosewheel is **free-castering** (zero mechanical steering linkage to the rudder pedals), pilots unfamiliar with the airplane often taxi at 1,200+ RPM while riding the brakes to stay on the centerline. The SR22T's sleek composite wheel fairings are **unvented**, trapping brake heat around the calipers. Real SR22Ts carry **brake-temperature indicator stickers** (and electronic brake-temp sensors on late G6/G7 airframes) because riding the brakes during a long taxi has actually ignited wheel-pant brake fires! Keep RPM $\le 1{,}000$, keep heels on the floor, and tap—never ride—the brakes.

---

## Phase 4: Engine Run-Up & Before Takeoff

Stop at the run-up bay facing into the wind, set the **Parking Brake**, and keep heels ready on the toe brakes.

### Step 4.1: TSIO-550-K Run-Up Sequence
1. **Fuel Tank Selector:** Confirm on the **fullest tank** (left or right).
2. **Mixture Lever:** **FULL RICH** (full forward).
3. **Power Lever:** Advance smoothly to **1,700 RPM**.
4. **Magneto Check:**
   - Rotate key from `BOTH` → `R` → back to `BOTH` → `L` → back to `BOTH`.
   - **Limits:** Maximum RPM drop **150 RPM** on either magneto; maximum spread between Left and Right magnetos **50 RPM**.
   - Verify EGT rises slightly on single-mag operation (confirming delayed combustion) and engine runs smoothly.
5. **Propeller Governor Check:**
   - *Note:* Because the SR22T uses a **cable-less Hartzell governor** permanently set to **2,500 RPM** (with no cockpit prop lever), you **cannot** manually cycle the prop at 1,700 RPM as in a Piper Arrow or Bonanza! Instead, verify oil pressure stays solidly in the green (**30–60 PSI**) and bus voltages remain healthy (**27.6–28.8 V**).
6. **Engine Gauges:**
   - **Oil Temp:** **$\ge 75^\circ\text{F}$** (ideally $\ge 100^\circ\text{F}$).
   - **Oil Pressure:** **30–60 PSI**.
   - **CHT:** All 6 cylinders green and rising normally (well below **420°F**).
   - **Bus Volts:** **24.5–32.0 V** (green), ALT 1 & ALT 2 positive amps.
7. **Power Lever:** Retard smoothly to **1,000 RPM** idle (confirm smooth idle and $\ge 10\text{ PSI}$ oil pressure).

### Step 4.2: Before Takeoff Configuration
1. **Flight Controls:** Check full, free, and correct movement of the **side-yoke** and rudder pedals.
2. **Flaps:** Set **50%** (standard normal and short-field takeoff setting; verify green `50%` light illuminates).
3. **Trim:**
   - **Elevator Trim:** Set to **TAKEOFF** (green band on MFD/trim indicator) using the side-yoke hat switch.
   - **Aileron Trim:** **NEUTRAL** (centered).
4. **Fuel Pump:** Select **BOOST** (NOT `PRIME`!).
5. **Pitot Heat:** **ON** if OAT $\le 41^\circ\text{F}$ ($5^\circ\text{C}$) or entering visible moisture/IMC (leave OFF on hot ground days to avoid `AOA OVERHEAT` warnings).
6. **TKS Anti-Ice:** **OFF** for clear weather, or **NORM** if departing into known icing (verify fluid $\ge 8.0$ gal or mission-planned reserve before FIKI dispatch).
7. **CAPS Safety Pin:** **VERIFY REMOVED**.
8. **Autopilot & Flight Director:** Press **TO/GA** button (located on the left side of the power lever grip) if flying an IFR departure — commands wings-level and ~7°–8° nose-up flight-director pitch bars.
9. **Doors & Harnesses:** Confirm both gull-wing doors are latched and seatbelts fastened.
10. **Exterior Lights & Transponder:** **Landing Light ON**, **Strobes ON**, **Nav ON**, **XPDR ALT**.
11. **Takeoff Safety Briefing (The Cirrus CAPS Callout):**
    - *0 to 600 ft AGL:* Engine failure → land straight ahead / within $\pm 30^\circ$ of runway centerline.
    - *At **600 ft AGL**:* Call **"CAPS Available"** — above 600 ft AGL, if an engine fails without an assured runway landing, **activate CAPS immediately**.

---

## Phase 5: Takeoff & Initial Climb

### Step 5.1: Takeoff Roll & Rotation
1. **Line Up:** Align straight on the runway centerline using brief rudder/brake inputs so the free-castering nosewheel trails dead straight.
2. **Release Brakes & Apply Power Smoothly:**
   - Advance the **Single Power Lever** smoothly over 2–3 seconds to **FULL FORWARD**.
   - **Hold firm right rudder** as torque, P-factor, and spiraling slipstream build rapidly behind 315 turbocharged horsepower!
3. **Verify Takeoff Power:**
   - **Manifold Pressure:** **36.0–36.5 inHg** (green arc max is **36.5 inHg**; yellow is **36.5–37.5 inHg**; redline **37.5 inHg** — if MAP exceeds **37.0 inHg** due to cold oil, ease the power lever slightly aft to keep MAP $\le 36.5\text{ inHg}$).
   - **RPM:** **2,500 RPM** (cable-less governor holds 2,500 RPM automatically; redline **2,550 RPM**).
   - **Fuel Flow:** **~33–36 GPH** — verify the needle sits inside the **dynamic green arc/box** on the MFD EIS!
   - **Airspeed Alive:** Confirm airspeed tape moves smoothly.
4. **Rotate at $V_r$ = 80–83 KIAS** *(POH 3,600 lb, Flaps 50%; ~73–78 KIAS at lighter weights)*:
   - Apply gentle back-pressure on the side-yoke to pitch up smoothly to ~8°–10° nose-up.
   - Do **not** yank the side-yoke — the side-yoke has light pitch forces with spring bungees that feel different from a traditional center yoke.
5. **Initial Climb:**
   - Accelerate smoothly to **88 KIAS ($V_x$)** for obstacle clearance or **90–95 KIAS** normal initial climb.

### Step 5.2: Climb Transition & Cleanup
1. **At 600 ft AGL ("CAPS Available"):**
   - Verify airspeed $\ge \mathbf{85\text{ KIAS}}$ (safe flap retraction speed; well below $V_{fe}$ 50% of **150 KIAS**).
   - **Flaps:** Retract to **UP (0%)**.
   - Pitch gently to hold **103 KIAS ($V_y$)** for maximum climb rate or accelerate to **120 KIAS** for normal full-power cruise climb.
2. **At 1,000 ft AGL:**
   - **Power Lever:** Remains **FULL FORWARD** (~36.0–36.5 inHg, 2,500 RPM) — unlike a naturally aspirated engine, the twin-turbocharged TSIO-550-K holds full rated takeoff power all the way into the flight levels!
   - **Mixture:** Remains **FULL RICH** for full-power climb (fuel flow in the dynamic green target band cools the cylinders and prevents detonation).
   - **Fuel Pump:** Keep **BOOST ON** throughout full-power climb (POH requires BOOST for takeoff, climb, landing, and tank switching to prevent vapor lock in the engine-driven pump).
   - **Landing Light:** **OFF** (or leave ON in busy terminal airspace below 10,000 ft).
   - **Autopilot:** May engage **GFC 700** above **400 ft AGL** (automatic **Yaw Damper** engages automatically above **200 ft AGL**!).

> [!NOTE]
> **Why It Matters — Full-Power Climb at 120 KIAS & No Cowl Flaps:**
> The SR22T has **no movable cowl flaps** — its composite cowling uses fixed aerodynamic inlets and NACA turbo-induction ducts sized for climb cooling at **120 KIAS**. Climbing slower at $V_y$ (103 KIAS) on a warm day reduces ram-air pressure drop across the cylinder fins and can push CHTs toward the **420°F** yellow arc (**460°F** redline). Lowering the nose to **120 KIAS** gives crisp forward visibility, keeps CHTs well below **380–400°F**, and still delivers **~1,174 fpm** at sea level at 3,600 lb!

---

## Phase 6: High-Altitude Climb, Cruise, Fuel, Engine Management & Autopilot

### Step 6.1: Climb & Supplemental Oxygen
1. **Full-Power Climb (Standard):**
   - **Power:** **FULL FORWARD** (~36.0–36.5 inHg, 2,500 RPM), **Mixture FULL RICH**, **Fuel Pump BOOST**, **120 KIAS** (use GFC 700 **FLC** mode dialed to `120 KT`).
   - Monitor **CHT** ($\le 420^\circ\text{F}$ green; redline **460°F**) and **Oil Temp** ($\le 240^\circ\text{F}$). If CHT approaches 400–420°F on a hot day, increase climb speed to **125–130 KIAS** (or reduce to **Cruise Climb**: **30.5 inHg**, leaned to the cyan target, minimum **120 KIAS**).
2. **Oxygen System Activation:**
   - Turn the center-console **Oxygen Switch ON** when climbing through **10,000 ft MSL** (required legally by FAR 91.211 above 12,500 ft for >30 min and continuously above 14,000 ft; Perspective+ triggers `O2 REQ'D` above **12,000 ft**).
   - **Cannulas vs. Masks:** Nasal cannulas are approved up to **18,000 ft MSL**; face masks covering nose and mouth are required **above 18,000 ft up to 25,000 ft MSL**.
   - Monitor remaining **Oxygen Pressure** on the MFD **ENGINE → SYSTEM** page (full bottle = **77 cu ft at 1,800 psig**).
3. **Transition Altitude (18,000 ft MSL in US):** Press the **STD BARO** softkey on the PFD (`29.92 inHg`).

### Step 6.2: Level-Off & Lean-of-Peak (LOP) Cruise
The Continental TSIO-550-K is specifically engineered to cruise **Lean of Peak (LOP)** at or below **30.5 inHg** using Garmin Perspective+'s **Lean Assist** and dynamic **Cyan Fuel-Flow Target**:

1. **Accelerate to Cruise Speed:** Let the SR22T accelerate in level flight for 30–60 seconds before reducing power.
2. **Set Cruise Power Lever:**
   - Pull the **Power Lever** back to **30.5 inHg or less** (typically **29.5–30.5 inHg** for 75%–85% power, or **27.0–28.5 inHg** for 65% economy cruise).
   - **RPM** remains rock-steady at **2,500 RPM** automatically via the cable-less governor.
3. **Fuel Pump:** Switch **OFF** once leveled in cruise (unless switching fuel tanks or experiencing vapor fluctuations at high altitude/OAT).
4. **Engage Lean Assist & Lean to LOP:**
   - On the MFD, press **ENGINE → LEAN** to display individual cylinder EGT/CHT bars and **TIT (Turbine Inlet Temperature)**.
   - Notice the **dynamic green arc** on the fuel-flow gauge and the **cyan (blue) triangle** — Perspective+ automatically computes the target LOP fuel flow for your current MAP and altitude!
   - Smoothly pull the **Mixture Lever** back in one crisp, continuous motion ("the big mixture pull") across the rich-side peak zone directly to the **cyan fuel-flow target** (approx. **16.4 GPH** for **75% power** or **18.3 GPH** for **85% power**; **~14.0–14.5 GPH** for **65% economy cruise**).
   - Fine-tune using **ASSIST** softkey to confirm you are **50–75°F Lean of Peak** (first cylinder to peak sets the reference).
5. **Verify Thermal Margins:**
   - **TIT:** Target **$\le 1{,}650^\circ\text{F}$** in cruise for turbocharger turbine-wheel longevity *(POH hard redline is **1,750°F**; never exceed 1,750°F!)*.
   - **CHT:** All 6 cylinders ideally **320–380°F** (green up to **420°F**; redline **460°F**).
   - **Oil Temp:** **160–220°F** (redline **240°F**).
   - **True Airspeed:** At FL200–FL250, expect **195–213 KTAS** (~190–203 KTAS at 75% power / 16.4 GPH; up to ~213 KTAS at 85% power / 18.3 GPH).

> [!WARNING]
> **Why It Matters — "The Big Mixture Pull" & The Red Box:**
> Slowly creeping the mixture lever through Peak EGT at high power (30.5 inHg) lingers inside the **detonation "Red Box"** (~25°F LOP to ~100°F ROP), where internal cylinder peak pressures (ICP) spike violently and CHTs skyrocket past 420°F. In the Working Title SR22T G6's custom engine simulation, lingering in the Red Box at high power triggers real CHT spikes, detonation, and engine damage! Pull smoothly and decisively right past peak onto the cool, clean **Lean of Peak** side (~50°F LOP / cyan target), where excess air cools the combustion event, lowers CHTs by 30–50°F, keeps TIT comfortably below **1,650°F**, and saves 2–4 GPH.

### Step 6.3: Fuel Tank Balancing
The SR22T has **no "BOTH" fuel selector position** — it draws strictly from `LEFT` or `RIGHT`:
1. Monitor the MFD **FUEL** page (and the built-in Perspective+ fuel-tank timer / `FUEL IMBALANCE` CAS alert).
2. Switch tanks every **30 minutes** (roughly **7–8 gallons** burned) to stay comfortably within the **10.0 US gal maximum fuel imbalance** limit.
3. **Tank Switch Procedure:**
   - **Fuel Pump:** **BOOST** (prevents momentary fuel-pressure dip during valve transition).
   - **Fuel Selector:** Rotate to the fuller tank (`LEFT` or `RIGHT`).
   - Verify stable fuel flow and pressure, then **Fuel Pump OFF** (if in level cruise).

### Step 6.4: FIKI TKS Ice Protection Operations
If flying in visible moisture with Outside Air Temperature (OAT) $\le +5^\circ\text{C}$ ($+41^\circ\text{F}$) or forecasted icing:
1. **Pitot Heat:** **ON** (also heats the stall-warning lift transducer vane).
2. **Ice Inspection Light:** **ON** at night to check the left wing leading edge.
3. **Prime Before Entering Ice:** Turn **TKS** to **NORM** (or **HIGH** for 2 minutes) *before* entering icing clouds so the porous laser-drilled titanium panels are fully wetted with glycol fluid.
4. **Select Mode & Track Endurance:**
   - **NORM:** 1 pump normal flow — **3.2 GPH** → **150 minutes (2.5 hours)** from full **8.0 US gal** tanks.
   - **HIGH:** 1 pump continuous (200% flow) — **6.4 GPH** → **75 minutes** endurance.
   - **MAX:** Both pumps continuous (400% flow) — **12.8 GPH** → **37.5 minutes** endurance (for shedding accumulated ice or exiting severe icing).
   - **WSHLD (Windshield Spray):** Momentary press sprays glycol across the pilot's windshield to clear ice.
   - **BKP (Pump Backup):** Switches metering to Pump #2 if Pump #1 fails (`ANTI ICE` CAS alert).
5. **Monitor TKS Fluid on MFD** (`ENGINE → ANTI-ICE`): Always exit icing well before exhausting your TKS reserve!

### Step 6.5: GFC 700 Autopilot, LVL, ESP & VNAV
The Perspective+ **GFC 700** is one of the most capable general aviation autopilots in MSFS:
- **Lateral Modes:**
  - **`HDG`**: Tracks the cyan heading bug on the PFD HSI.
  - **`NAV`**: Tracks active GPS flight plan (magenta) or VOR/LOC (green) selected via the PFD `CDI` softkey.
  - **`APR`**: Arms both lateral (LOC/GPS) and vertical (GS/GP) approach guidance for ILS and RNAV LPV approaches.
- **Vertical Modes:**
  - **`FLC` (Flight Level Change — Recommended for Climbs):** Holds your dialed airspeed (`NOSE UP`/`NOSE DN` wheel — e.g., **120 KIAS**) using pitch while you control climb rate with the power lever. *Never stalls the airplane in a climb!*
  - **`VS` (Vertical Speed — Great for Smooth Descents):** Holds a dialed vertical rate (e.g., `-500` to `-1,000 fpm`). Always watch airspeed!
  - **`VNV` (Vertical Navigation):** Load crossing altitudes in the MFD `FPL` page, dial `ALT` selector down to the bottom altitude before Top of Descent (TOD), and press **`VNV`** within 5 minutes of TOD — the GFC 700 automatically pitches down at TOD (`VPTH`) and captures every step-down!
  - **`ALT`**: Holds current barometric altitude.
- **Safety Envelope Modes:**
  - **Blue `LVL` Button:** One press immediately engages the autopilot and rolls wings level (`LVL` lateral) and zero vertical speed (`LVL` vertical) from any unusual attitude or spatial disorientation!
  - **Electronic Stability & Protection (ESP):** Active when hand-flying (AP OFF); gently nudges the side-yoke back toward level if bank exceeds 45° or pitch exceeds $+20^\circ / -15^\circ$, and automatically engages `LVL` mode if tripped repeatedly.
  - **Underspeed Protection (USP):** If airspeed decays near stall with the autopilot engaged, GFC 700 pitches the nose down automatically (`MINSPD`) to maintain safe flying speed.
  - **Automatic Yaw Damper:** Engages automatically above **200 ft AGL** (disengages below 200 ft AGL for crosswind landing alignment).

---

## Phase 7: Descent & Approach

Because the SR22T is aerodynamically slick (no speedbrakes!) and turbocharged, a rushed descent will simultaneously overspeed the airframe and **shock-cool** the TSIO-550-K cylinders. Plan ahead!

### Step 7.1: Top-of-Descent (TOD) Planning & Engine Protection
1. **Calculate TOD:** For a comfortable **500–800 fpm** descent at **~160–170 KIAS** (~190+ KTAS at altitude), begin descending approximately **3.5–4.0 NM per 1,000 ft** to lose (or let Perspective+ **VNAV** compute TOD automatically).
2. **High-Altitude Airspeed Watch:** Remember that **$V_{no}$ is only 150 KIAS at FL250** (increasing linearly to **176 KIAS** at 17,500 ft)! Keep indicated airspeed inside the green arc in any turbulence.
3. **Throttle & Thermal Management (Shock-Cooling & Turbo Seal Rule):**
   - Reduce **Power Lever** gradually (2–3 inHg every 1–2 minutes) to **18–20 inHg** for a steady descent.
   - **High-Altitude MAP Floor:** Above **18,000 ft MSL**, keep **MAP $\ge 15.0\text{ inHg}$** to prevent negative pressure differentials across the turbocharger oil seals and avoid oil coking/leakage.
   - **CHT Floor:** Keep **CHT $\ge 240^\circ\text{F}$** (bottom of the green arc) to prevent cylinder-head thermal shock and valve-guide cracking.
   - **Mixture:** Leave **leaned** during the high-altitude descent (gradually enriching as you descend into denser lower-altitude air so the engine stays smooth), then go **FULL RICH** below **5,000 ft MSL** or before entering the pattern/approach.
4. **Transition Level (FL180):** Set local **Barometric Altimeter** (`BARO`).
5. **Oxygen Switch:** Turn **OFF** once safely below **10,000 ft MSL**.

### Step 7.2: Approach & Pattern Configuration Schedule (SR22T G6)
Speed control is the #1 skill in landing a Cirrus. The SR22T's clean composite wing will not slow down while descending unless power is set accurately! Use these verified targets:

| Phase / Segment | Power (MAP) | RPM | Mixture | Flaps | Fuel Pump | Target Airspeed (KIAS) |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **En-Route Descent** | 18–20 inHg ($\ge 15\text{ inHg}$ above 18k) | 2,500 | Leaned (enrich < 5,000 ft) | UP (0%) | OFF | 150–170 (respect alt $V_{no}$) |
| **Terminal / Downwind Entry** | ~16–18 inHg | ~2,300–2,500 | FULL RICH | UP (0%) | BOOST | **100–110** (below $V_{fe}$ 50% = 150) |
| **Abeam Touchdown / FAF** | ~14–16 inHg | ~2,100–2,300 | FULL RICH | **50%** | BOOST | **90–95** |
| **Base / Intermediate Approach** | ~13–15 inHg | ~2,000–2,200 | FULL RICH | **50%** | BOOST | **85–90** |
| **Final Approach (Normal)** | ~12–14 inHg | ~1,900–2,100 | FULL RICH | **100%** (below 110 KIAS) | BOOST | **80–85** (**79** Short Field) |
| **Short Final (Over Fence)** | Smoothly to IDLE | Idle | FULL RICH | **100%** | BOOST | **75–79** → flare ~65–70 |
| **Go-Around (Balked Landing)** | **FULL FORWARD** (36.5 inHg) | 2,500 | FULL RICH | **50%** immediately, UP > 85 KIAS | BOOST | **80–85** → **103 ($V_y$)** |

### Step 7.3: Before Landing Checklist
1. **Fuel Selector:** Confirm on the **fuller tank**.
2. **Fuel Pump:** **BOOST** (NOT `PRIME`!).
3. **Mixture:** **FULL RICH** (at high-elevation airports > 5,000 ft DA, lean slightly only as required for smooth max power on go-around).
4. **Seatbelts & Harnesses:** Fastened; cabin secure.
5. **Landing Light:** **ON**.
6. **Flaps:** **50%** below **150 KIAS**, then **100%** on final below **110 KIAS**.
7. **Autopilot:** Disconnect smoothly (`AP Disc` red button on side-yoke) by **200 ft AGL** (or minimums on an IFR approach) — watch Working Title's **Stabilized Approach** PFD monitor (it alerts for baro mismatch, flaps, crosswind/tailwind, or excessive lateral/vertical deviation!).

---

## Phase 8: Landing Technique — Mastering the Clean Composite Flare

Unlike high-drag trainers that sink like stones the second you pull power, the SR22T carries tremendous kinetic energy into ground effect. Almost every Cirrus landing accident traces back to arriving on final 10–15 knots too fast!

### Step 8.1: Stabilized Final & Touchdown
1. **Nail 80–85 KIAS on Final (79 KIAS Short Field):**
   - Trim hands-off for **80 KIAS** with **Flaps 100%**.
   - Control **airspeed with pitch** and **glidepath with the power lever**.
   - If you cross the threshold above **85–90 KIAS** and try to force the airplane onto the runway, you will touch down nosewheel-first and **porpoise** — risking a prop strike or nose-gear collapse!
2. **Round-Out & Flare:**
   - Crossing the threshold (~50 ft AGL) at **79–80 KIAS**, smoothly reduce the **Power Lever to IDLE** as you begin a gentle round-out at ~15–20 ft AGL.
   - Shift your gaze to the far end of the runway.
   - Hold the airplane just off the pavement as airspeed bleeds down; progressively apply steady back-pressure on the side-yoke so the nose rises slightly (just covering the horizon) and the **main wheels touch first** around **65–68 KIAS** (just above $V_{s0}$ = **64 KIAS**).
3. **Hold Off the Nosewheel & Aerodynamic Braking:**
   - After main-wheel touchdown, **hold back-pressure** on the side-yoke to gently lower the nosewheel as speed decays below ~45 knots.
   - Let aerodynamic drag slow you down on long runways; apply smooth, symmetrical **toe brakes** only as needed (remember those unvented wheel pants!).
   - Keep **heels on the floor** when not braking.
4. **Go-Around (If Bounced or Unstabilized):**
   - **Never try to salvage a bounce!** Smoothly push **Power Lever FULL FORWARD** (expect strong left-turning yaw → **firm right rudder!**), pitch for **80–85 KIAS**, retract **Flaps to 50%** immediately, establish a positive climb, and retract flaps to **UP (0%)** above **85 KIAS** and safe obstacle clearance.

> [!CAUTION]
> **The Single Most Important Cirrus Rule on Final:**
> If you arrive high and fast, or bounce onto the nosewheel, **GO AROUND IMMEDIATELY**. The SR22T has composite main gear legs and a free-castering steel-strut nosewheel designed for normal nose-high landings — forcing a fast Cirrus onto the tarmac creates an escalating pilot-induced oscillation (porpoise) that bends firewalls and strikes propellers. **80 KIAS over the fence = effortless greaser every time.**

---

## Phase 9: After Landing, Turbo Cool-Down & Shutdown

### Step 9.1: Clearing the Runway
1. **Flaps:** **UP (0%)**.
2. **Fuel Pump:** **OFF**.
3. **Pitot Heat & TKS Anti-Ice:** **OFF**.
4. **Lights:** **Strobes OFF**, **Landing Light OFF** (leave Nav ON if dusk/night).
5. **Mixture:** **Lean aggressively** for taxi (~1,000 RPM) to prevent spark-plug fouling.
6. **Transponder:** Leave in `ALT` / `GND` per airport SOP until parked.

### Step 9.2: Turbocharger Cool-Down & Shutdown
1. **Parking Brake:** **SET** once stopped in your parking spot.
2. **Turbocharger Thermal Stabilization (CRITICAL — 3 to 5 Minutes):**
   - Run the TSIO-550-K at **1,000 RPM** for **3–5 minutes** (counting normal low-power taxi time) until **TIT drops below ~1,100–1,200°F** and CHTs/oil temps stabilize.
   - *Why?* Twin turbocharger turbines spin at **100,000+ RPM** and glow dull orange at high power. Shutting down a hot engine cuts pressurized engine-oil flow instantly, baking stagnant oil inside the red-hot center bearing housing into abrasive carbon sludge (**oil coking**), which destroys turbo bearings in a fraction of their life!
3. **Throttle & Avionics:**
   - **Power Lever:** **IDLE (~1,000 RPM)**.
   - **Avionics Master:** **OFF** (and verify Oxygen, A/C, and TKS are OFF).
4. **Mixture:** Pull smoothly to **IDLE CUT-OFF** (full aft). Wait for the propeller to come to a complete stop.
5. **Ignition / Magneto Key:** **OFF** (remove key).
6. **Master Switches:** **ALT 1 OFF**, **ALT 2 OFF**, **BAT 1 OFF**, **BAT 2 OFF** (all exterior lights OFF).
7. **CAPS Safety Pin:** **REINSTALL** the safety pin into the overhead CAPS T-handle before exiting the cabin!
8. **Chocks & Covers *(MSFS 2024 Walkaround)*:** Release parking brake once chocked (if real-world hot brakes, never leave parking brake clamped on glowing rotors!) and install pitot cover.

---

## Quick-Reference Sheet (SR22T G6 — Working Title MSFS)

### Power & Configuration Schedule

| Flight Phase | Power (MAP) | RPM | Mixture | Flaps | Fuel Pump | Target Airspeed (KIAS) |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Engine Start** | Open ¼ in | Catch → 1,000 | FULL RICH | UP (0%) | PRIME (2–5 s) → BOOST | 0 |
| **Taxi / Ground Ops** | Idle | $\le 1{,}000$ max | Leaned for ground | UP (0%) | OFF | Walk / brisk jog |
| **Run-Up** | ~15–17 inHg | **1,700** | FULL RICH | UP (0%) | OFF | 0 (brakes set) |
| **Takeoff** | **FULL FWD (36.0–36.5 inHg)** | **2,500** | FULL RICH | **50%** | **BOOST** | Rotate **80–83** |
| **Full-Power Climb** | **FULL FWD (36.0–36.5 inHg)** | **2,500** | FULL RICH (green box) | UP (> 600 ft / 85 kt) | **BOOST** | **120** ($V_y$ = **103**, $V_x$ = **88**) |
| **Cruise Climb (LOP)** | **30.5 inHg** | **2,500** | Leaned to cyan target | UP (0%) | **BOOST** | **$\ge 120$** |
| **High-Speed Cruise (85% LOP)** | **30.5 inHg** | **2,500** | LOP (~**18.3 GPH**) | UP (0%) | OFF | ~205–213 KTAS (FL200–250) |
| **Normal Cruise (75% LOP)** | **29.5–30.5 inHg** | **2,500** | LOP (~**16.4 GPH**) | UP (0%) | OFF | ~190–203 KTAS (15k–25k ft) |
| **Economy Cruise (65% LOP)** | **27.0–28.5 inHg** | **2,500** | LOP (~**14.0–14.5 GPH**) | UP (0%) | OFF | ~175–185 KTAS |
| **Descent** | **18–20 inHg** ($\ge 15$ above 18k) | **2,500** | Leaned → RICH < 5k ft | UP (0%) | OFF | 150–170 (respect alt $V_{no}$) |
| **Downwind / Approach** | 14–16 inHg | ~2,100–2,300 | FULL RICH | **50%** (< 150 KIAS) | **BOOST** | **85–95** |
| **Final Approach** | 12–14 inHg | ~1,900–2,100 | FULL RICH | **100%** (< 110 KIAS) | **BOOST** | **80–85** (**79** short field) |
| **Go-Around** | **FULL FWD (36.5 inHg)** | **2,500** | FULL RICH | **50%** → UP (> 85 kt) | **BOOST** | **80–85** → **103 ($V_y$)** |
| **Cool-Down / Shutdown** | Idle | **1,000** (3–5 min) | Leaned → **IDLE CUT-OFF** | UP (0%) | OFF | 0 |

### Airspeed Limitations (SR22T G6 POH — 3,600 lb MTOW)

| Speed | KIAS | Notes & Operational Context |
|:--- |:--- |:--- |
| **$V_{ne}$** (Never Exceed) | **205** (SL–17,500 ft) | **Reduces linearly to 175 KIAS at 25,000 ft MSL** (flutter margin) |
| **$V_{no}$** (Max Structural Cruise) | **176** (SL–17,500 ft) | **Reduces linearly to 150 KIAS at 25,000 ft MSL**; smooth air only above |
| **$V_o$ / $V_a$** (Maneuvering) | **140** (3,600 lb) | Reduces to **123 KIAS** at 2,900 lb; max turbulent-air penetration |
| **$V_{pd}$** (Max CAPS Deployment) | **140** | Maximum demonstrated ballistic parachute deployment speed (G5/G6) |
| **$V_{fe}$** (Flaps 50%) | **150** | Normal/short-field takeoff, approach, go-around; **prohibited > 17,500 ft** |
| **$V_{fe}$** (Flaps 100%) | **110** | Normal/short-field landing only (never takeoff); **prohibited > 17,500 ft** |
| **Normal Climb** | **120** | Full-power full-rich climb; minimum airspeed for LOP cruise climb |
| **$V_y$** (Best Rate of Climb) | **103** | Sea level (102 KIAS at 10,000 ft), Flaps UP |
| **$V_g$ / $V_{bg}$** (Best Glide) | **92** | All weights (~8.6:1 glide ratio; ~14.2 NM from 10,000 ft AGL) |
| **$V_x$** (Best Angle of Climb) | **88** | Obstacle clearance, SL to 10,000 ft |
| **$V_r$** (Rotation, Flaps 50%) | **80–83** | POH at 3,600 lb (~73–78 KIAS at lighter weights) |
| **$V_{ref}$** (Short-Field Final) | **79** | Flaps 100% (normal final approach **80–85 KIAS**) |
| **$V_{s1}$** (Stall, Clean) | **74** | Flaps 0%, idle, 3,600 lb, forward CG (bottom of green arc) |
| **$V_{s0}$** (Stall, Landing) | **64** | Flaps 100%, idle, 3,600 lb, forward CG (bottom of white arc; ~60 KIAS light) |
| **Max Demonstrated Crosswind** | **21 kt** | Not limiting; avoid side-loading free-castering nosewheel |

### Engine & Systems Operating Limits (Continental TSIO-550-K)

| Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **Engine Speed (RPM)** | 500 (green arc low) | 1,000 idle / **2,500** flight | **2,550 RPM** (redline) |
| **Manifold Pressure (MAP)** | **15.0 inHg** (above 18,000 ft) | 15.0–36.5 inHg (cruise $\le 30.5$) | **37.5 inHg** (yellow 36.5–37.5) |
| **Cylinder Head Temp (CHT)** | **240°F** (descent floor) | 240–420°F (target $\le 380^\circ\text{F}$) | **460°F** (yellow 420–460°F) |
| **Turbine Inlet Temp (TIT)** | 1,000°F (scale) | $\le 1{,}650^\circ\text{F}$ recommended LOP | **1,750°F** (POH hard redline) |
| **Oil Temperature** | **75°F** (min takeoff) | 100–240°F (160–220°F typical) | **240°F** (redline) |
| **Oil Pressure** | **10 PSI** (warm idle) | **30–60 PSI** | **100 PSI** (cold start max) |
| **Oil Quantity** | **6 US qt** (min dispatch) | 6–8 US qt | **8 US qt** |
| **Fuel Capacity & Imbalance** | — | **92.0 US gal usable** (94.5 total) | **10.0 US gal** max L/R imbalance |
| **Electrical Bus Voltage** | **24.5 V** (green low) | 27.6–28.8 V (ALT 1: 28.0 V / ALT 2: 28.75 V) | **32.0 V** (ALT 1: 100 A / ALT 2: 70 A) |
| **Starter Duty Cycle** | 20 s cool between cranks | $\le 10\text{ s}$ crank | **10 s max** per attempt |
| **TKS FIKI Fluid (8.0 gal)** | — | NORM: 3.2 GPH (**150 min**) / HIGH: 6.4 GPH (**75 min**) | MAX: 12.8 GPH (**37.5 min**) |
| **Oxygen (Precise Flight)** | `O2 REQ'D` > 12,000 ft | **77 cu ft @ 1,800 psig** (masks > 18,000 ft) | **25,000 ft MSL** max ceiling |
| **CAPS Envelope (G5/G6)** | **600 ft AGL** level (~1,000 ft spin) | Pull **45–90 lb**; ~1,700 fpm descent | **$V_{pd}$ = 140 KIAS** max speed |
| **Weights & Load Factor** | — | **3,600 lb MTOW** / 3,400 lb MZFW / 130 lb bag | **+3.8 / -1.9 g** (0% flaps); **+1.9 / 0 g** (50%/100%) |
