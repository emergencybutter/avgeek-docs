# Beechcraft Baron 58 / 58P Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for Black Square's Analog Baron (Steam Gauge Overhaul) & Baron Professional (MSFS 2020 / 2024)

Welcome to the left seat of the **Beechcraft Baron 58** and its high-altitude, pressurized sibling, the **Baron 58P** (plus the turbocharged, unpressurized **58TC** in Baron Professional). Depending on which variant you roll out of the hangar, you are commanding either twin normally aspirated **Continental IO-550-C** six-cylinder engines rated at **300 HP** each (600 HP total) or twin turbocharged, intercooled **Continental TSIO-520-WB** six-cylinder engines rated at **325 HP** each (650 HP total) with a **3.9 psid** pressurized cabin capable of cruising at **241 KTAS** in the flight levels.

Unlike stock MSFS piston twins, **Black Square's Baron** (both the *Steam Gauge Overhaul — Analog Baron* and the standalone *Baron Professional* for MSFS 2020/2024) models the airplane down to its plumbing, electrons, and thermodynamics: continuous-flow fuel injection with **vapor lock, flooding, spark-plug fouling, and cold-weather preheating**; a custom **turbocharger** and **compressor-bleed pressurization** simulation; **70–85 functional thermal circuit breakers** across four electrical buses; **100+ random, scheduled, or abuse-triggered failures**; a **JPI EDM-760** digital engine monitor with Lean Find; **hot-swappable avionics** (GTN 750, GNS 530/430, KX-155, KNS-81 RNAV, Bendix RDR1150XL weather radar, KFC 150 autopilot + KAS 297B); a **Janitrol 50,000 BTU combustion heater** with carbon monoxide detection; pneumatic de-ice boots and prop/windshield anti-ice; and propeller hubs with centrifugal start locks and nitrogen-charged **unfeathering accumulators**.

This tutorial takes you from a completely **Cold & Dark** cockpit all the way through **engine start, lean-for-taxi, run-up, takeoff, single-engine emergency physics, turbocharged climb & pressurization, cruise leaning, anti-shock-cooling descent, approach, landing, turbo cool-down, and shutdown**. Every step tells you **what to do in the Black Square cockpit** for both the **58** and **58P/58TC**, and explains **how the real aircraft works** to justify every action.

---

## 0. Before You Fly: Black Square Orientation, Variants & Setup

### Variant & Airspeed Unit Orientation
> [!IMPORTANT]
> **Knots Indicated Airspeed (KIAS) — Plus Critical 58 vs. 58P V-Speed Differences:**
> Unlike 1930s aircraft, the Baron's Airspeed Indicator reads in **Knots Indicated Airspeed (KIAS)** on the main scale (with a rotatable outer True Airspeed bezel ring). However, the **Baron 58** and **Baron 58P/58TC** have **significantly different V-speeds and structural limits**—most critically, the single-engine Blue Line ($V_{yse}$) is **101 KIAS** in the Baron 58, but **115 KIAS** in the heavier 6,200 lb Baron 58P! Furthermore, above **16,000 ft** in the 58P/58TC, $V_{ne}$ decreases by **5 KIAS per 1,000 ft** and $V_{no}$ decreases by **4 KIAS per 1,000 ft** to protect against high-TAS flutter. Throughout this manual, variant-specific numbers are explicitly labeled **`58`** and **`58P/58TC`**.

### Choosing Your Variant & Avionics Suite
Black Square models the **post-1984 Beechcraft cockpit** (dual yokes, industry-standard left-to-right `Throttle – Prop – Mixture` pedestal, and gear-left / flaps-right switches):
- **Steam Gauge Overhaul — Analog Baron (MSFS 2020):** Includes the normally aspirated **B58** (IO-550-C) and pressurized **B58P** (TSIO-520-WB), configured via the in-cockpit avionics radio-configuration switches and **Weather Radar / Systems Failure Display** interface.
- **Baron Professional (MSFS 2020 / 2024):** Standalone three-in-one package adding the turbocharged unpressurized **B58TC**, interactive exterior walkaround elements (chocks, pitot covers, engine covers, engine preheater, ground power cart), a **cockpit Tablet interface** (for payload, fuel, failures, 12 hot-swappable radio configs, and live engine/electrical/environmental visualizers), physics-based needle stiction (tap the glass!), and propeller unfeathering accumulators with feather-locking pins.

**Hot-Swappable Avionics Options (via Tablet in Baron Pro or Overhead/Console Radio Switch in Analog Baron):**
1. **Modern GPS + Radar:** PMS50 or TDS GTNxi **750** (COM 1 / NAV 1) + **KX-155B** (COM 2 / NAV 2) + **Bendix RDR1150XL** Color Weather Radar.
2. **Classic Dual Garmin:** Working Title **GNS 530W** + **GNS 430W**.
3. **Full Steam / No-GPS IFR:** Dual **KX-155B** NAV/COM + **Bendix/King KNS-81 RNAV** (waypoint synthesizer using VOR/DME) + **KR 87 ADF** + **KDI 572R DME**.
4. **Autopilot & Engine Monitor (All Variants):** **Bendix/King KFC 150** 2-axis Flight Director / Autopilot paired with the **KAS 297B** Altitude & Vertical Speed Preselector, plus the **JPI EDM-760** 12-cylinder Engine Data Monitor.

> [!TIP]
> **Black Square Hardware, Binding & Cockpit Quirks (Read Before First Flight!):**
> - **Turbocharged Mixture Axis (58P / 58TC):** Because MSFS's stock turbocharger mixture physics are fundamentally flawed, Black Square intercepts mixture inputs with a custom engine model. Bind your hardware mixture levers using standard MSFS Key Events (`K:MIXTURE1_SET`, `K:MIXTURE2_SET`, or `K:MIXTURE1_DECR_SMALL`)—do **not** write directly to `A:GENERAL ENG MIXTURE LEVER POSITION:1` or `B:FUEL_Mixture_1_Set`. In SPAD.neXt / AxisAndOhs, you can also drive `L:BKSQ_MixtureLeverPosition_1` and `L:BKSQ_MixtureLeverPosition_2` (`0–100`).
> - **Alternator Switch Bindings (Honeycomb Alpha/Bravo):** Never bind a continuously polled switch to `A:GENERAL ENG MASTER ALTERNATOR`, or the alternator annunciators will flash and fight the electrical bus. Use event triggers: `TOGGLE_ALTERNATOR1`, `TOGGLE_ALTERNATOR2`, `ALTERNATOR_ON`, `ALTERNATOR_OFF`.
> - **Propeller Feather Detent Protection:** On a dual-lever quadrant (e.g., Honeycomb Bravo), set your prop axis range to `0..1` (0%–100% normal governing range) so pulling props back for climb/cruise cannot accidentally enter feather. Bind the below-detent microswitches to `-25` on `A:GENERAL ENG PROPELLER LEVER POSITION:1/2` (or `DECREASE PROPELLER PITCH`) to feather deliberately.
> - **Hide Yokes & Tap Gauges:** Click the base of the pilot/copilot yoke column to hide the yokes when accessing the lower left subpanel switches. In Baron Professional, before engine vibration begins, mechanical needle stiction can hold needles slightly off true—click the gauge glass to tap them free!
> - **Rudder Pedals & Differential Braking:** The Baron has steerable nosewheel linkage connected directly to the rudder pedals (plus differential toe brakes for tight ramp turns). Calibrate a slight null zone and smooth curve on your rudder axis—you will need confident, crisp rudder input if an engine quits near $V_{mc}$!

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nTablet, Fuel, Breakers\nPressurization Setup"] --> B["2. Engine Start\nPrime, Avoid Flooding\nRight Then Left"]
    B --> C["3. Warm-Up & Taxi\nLean for Taxi\nOil >= 75F, Avionics"]
    C --> D["4. Run-Up\n1700 RPM Props/Mags\nFeather Lock Check"]
    D --> E["5. Takeoff\n58: WOT/2700, Vr 85\n58P: 39.5in/2700, Vr 90"]
    E --> F["6. Climb & Cruise\n58: 25/2500 -> 23/2300\n58P: 34/2500 -> FL220\nEDM-760 Leaning"]
    F --> G["7. Descent & Approach\n1-2 in/min Anti-Shock\n58P: Keep Bleed Air\nGear <= 152/177 kt"]
    G --> H["8. Landing & Shutdown\n85-95 kt Over Fence\n58P: 3-5 min Turbo Cool\nIdle Cut-Off"]
```

---

## Phase 1: Cold & Dark — Inspection, Plumbing & Cockpit Preparation

Before spinning a single propeller, treat the Baron like a real six-seat twin: verify your exterior pins and covers, check fuel and oil quantities, verify every breaker is in, and configure the environmental/pressurization controls so you aren't scrambling in the climb.

### Step 1.1: Exterior Walkaround, Cold-Weather Preheating & Cabin Prep
1. **Exterior Elements (Baron Professional Tablet / Walkaround):** Remove **wheel chocks**, **pitot covers**, **engine cowl plugs**, and **control gust lock** (verify flight controls move freely through full travel).
2. **Cold-Weather Engine Preheating (OAT < 32 °F / 0 °C):**
   - Check engine oil temperature on the panel or Tablet Engine Visualizer.
   - If the engines are cold-soaked below freezing, connect the **Engine Preheater** (and **Ground Power Cart**) via the Tablet until oil and cylinder temperatures rise above **40–50 °F**. Attempting to crank thick, cold-soaked oil drains the battery, spikes cold oil pressure toward **100 PSI**, and accelerates simulated engine wear.
3. **Cabin Doors & Pressurization Seal (58P):**
   - Verify the aft cabin door(s) and forward baggage door are **CLOSED AND LATCHED** (check the **DOOR AJAR** annunciator).
   - On the **58P**, note the pneumatic **inflatable door seal**—once airborne with bleed air online, it inflates to seal the pressure vessel and noticeably drops cockpit ambient noise.
4. **Carbon Monoxide (CO) Detector & Oxygen:**
   - Visually inspect the **CO detector** spot (tan/yellow = safe; dark gray/black = CO leak from exhaust or Janitrol heater).
   - Check the **Oxygen Pressure Gauge** (right subpanel). Even in the pressurized **58P**, FAR 91.211 requires supplemental oxygen onboard when operating in the flight levels in case of a pressurization failure (and in the unpressurized **58 / 58TC**, oxygen is mandatory above 12,500–14,000 ft—Black Square depletes oxygen based on altitude and passenger count!).

### Step 1.2: Mechanical Controls, Fuel Selectors & Circuit Breakers
1. **Parking Brake:** Verify **SET** (pulled out while pressing toe brakes).
2. **Landing Gear Handle *(Left of Quadrant)*:** Verify **DOWN** (wheel-shaped knob down).
3. **Flap Switch *(Right of Quadrant)*:** Verify **UP**.
4. **Circuit Breakers:** Scan all four bus rows (**70–85 thermal breakers**) on the right sidewall; verify all are **IN** (flush).
5. **Pedestal Controls:**
   - **Throttles (Left):** **CLOSED** (full aft).
   - **Propeller Levers (Center):** **FULL FORWARD** (High RPM / Low Pitch).
   - **Mixture Levers (Right):** **IDLE CUT-OFF** (full aft).
   - **Cowl Flaps:** **OPEN** (full open for ground cooling).
6. **Fuel Tank Selectors *(Floor Between Seats)*:**
   - **Left Fuel Selector:** **ON** (feeds left engine from left wing tanks).
   - **Right Fuel Selector:** **ON** (feeds right engine from right wing tanks).
   - Verify **neither** selector is in **CROSSFEED** or **OFF**.

> [!NOTE]
> **Why It Matters — The Baron Fuel System & Crossfeed Trap:**
> Late-model Baron 58s carry **200 US gal total (194 US gal usable)** across interconnected fuel cells in each wing (**97 gal usable per side**); the 58P/58TC carries **166 gal usable** standard or **190–194 gal usable** long-range (plus optional tip tanks with transfer pumps in Black Square). Because all cells in a wing gravity-feed into a single inboard sump, each engine only needs a simple 3-position valve: **ON, OFF, CROSSFEED**.
> - **Critical Continuous-Flow Return Fuel Rule:** Continental's fuel-injection system pumps *more* fuel than the engine burns and sends the unused excess (and vapor bubbles!) back via a **return line** to the active engine's *own* wing tank. When you select **CROSSFEED** on the live engine (drawing fuel from the dead engine's wing), the excess fuel still returns to the *live* engine's tank! If the live engine's tank is near full, crossfeeding will overfill it and **vent fuel overboard out the wing vent**. Therefore, crossfeed is strictly for **level flight after burning down at least 15–20 gallons** from the operating engine's wing.

### Step 1.3: Electrical Setup & Pre-Start Checks
1. **Avionics Master Switch:** Verify **OFF** (protects radios and gyros from cranking voltage spikes).
2. **All Anti-Ice / De-Ice, Heater, A/C, and Exterior Lights:** **OFF**.
3. **Left & Right Alternator Switches:** **ON** (or ON immediately after each engine starts—Black Square models realistic alternator field switching and load balancing).
4. **External Power (Optional):** Connect the **Ground Power Cart** via the Tablet if available, especially on cold mornings or long avionics setups.
5. **Battery Master Switch:** **ON**.
6. **Voltmeter / Annunciator Test:**
   - Verify bus voltage reads **23.5–24.5 V** on ship battery (or **28.0 V** on ground cart).
   - Press **Annunciator Press-to-Test**; confirm all warning lamps illuminate (including **L ALT OUT**, **R ALT OUT**, **CABIN ALT** on 58P, **FUEL FLOW / LOW FUEL**, **DOOR AJAR**, **HEATER OVERHEAT**).
   - Verify **3 GREEN** landing gear down-and-locked lights.
7. **Fuel Quantity Gauges:** Confirm left and right main quantities match your flight plan (and check tip tank gauges if installed).
8. **Pressurization Controller Pre-Set — 58P Only:**
   - Verify **Cabin Pressure Switch** is **PRESS** (normal), **Dump Switch** guarded/closed.
   - Set the **Cabin Altitude Selector** outer ring (`ACFT ALT`) to **Cruise Altitude + 1,000 ft** (or set inner `CABIN ALT` directly—for example, for a **FL220** cruise, dial ACFT ALT to **23,000 ft**, which schedules a ~**10,000 ft** cabin).
   - Set the **Cabin Rate Knob** to the **12 o'clock index** (approximately **300–500 FPM** cabin climb/descent rate—comfortable for passenger ears).
9. **Beacon Light:** **ON** (and **Nav Lights ON** at dusk/night).

---

## Phase 2: Engine Start — Fuel Injection, Vapor Lock & Impulse Couplings

Black Square models Continental's **continuous-flow fuel injection** with uncompromising fidelity: too little prime and the engine refuses to catch; too much prime and raw avgas pools in the intake tubes (**flooding** and potential exhaust **backfires**); too much heat on a quick turnaround and fuel boils inside the spider lines (**vapor lock**).

### Start Order: Right Engine (#2) First, Then Left Engine (#1)
Start the **Right (#2) Engine first**. On the Baron 58, the forward boarding door and aft club doors are on the right side (so you confirm the right side is clear first before starting), and on the **58P** the pressurized airstair door is on the left aft side, keeping the left prop still until boarding is complete; additionally, the external power receptacle on Barons is positioned to keep ramp personnel clear of spinning blades depending on variant—starting **Right (#2) first** gives you immediate generator power (28 V) to crank **Left (#1)** smoothly without dragging down the battery.

### Step 2.1: Normal Cold Engine Start (IO-550-C & TSIO-520-WB)
Perform on **Right Engine (#2)** first, then repeat for **Left Engine (#1)**:
1. **Propeller Area:** Visually clear ("Clear Right!").
2. **Propeller Lever:** **FULL FORWARD** (High RPM).
3. **Throttle:** **FULL FORWARD** *(for priming only!)*.
4. **Mixture:** **FULL RICH** *(for priming only!)*.
5. **Auxiliary Fuel Pump (`R AUX FUEL PUMP`):** Switch to **HI** for **3–5 seconds** (5–8 seconds if very cold) while watching the **Fuel Flow Gauge** rise and peak at roughly **8–12 GPH** (58) or **12–16 GPH** (58P), then immediately switch Aux Fuel Pump **OFF**.
   - *Why full throttle & rich during prime?* Continental's fuel-control unit meters fuel proportionally to throttle and mixture lever position. With throttle closed, almost zero priming fuel reaches the intake ports!
6. **Throttle:** Pull back to **¼ inch open (~10–15% travel)** for start.
7. **Mixture:** Pull back to **IDLE CUT-OFF** (or leave ~½ inch forward on warm-ish starts—starting from IDLE CUT-OFF and smoothly advancing as it fires prevents flooding!).
8. **Magneto / Start Key Switch:** Turn to **START** (crank maximum **15–20 seconds**, then cool starter 2 minutes if no start). Listen for the crisp rhythmic *clack-clack* of the simulated **magneto impulse coupling** snapping retarded sparks across the plugs at cranking RPM!
9. **When Engine Fires:** Smoothly advance **Mixture to FULL RICH** and immediately adjust **Throttle** for **1,000–1,200 RPM**.
10. **Oil Pressure Check (CRITICAL — 30-Second Rule):** Verify **Oil Pressure** rises into the green (**30–60 PSI**, up to **100 PSI** max if oil is cold) within **30 seconds**. If no oil pressure appears within 30 seconds, pull Mixture to **IDLE CUT-OFF** immediately!
11. **Alternator & Voltage Check:** Verify **R ALT OUT** annunciator extinguishes and bus voltage climbs to **28.0–28.5 V** with positive ammeter load.
12. **Repeat Steps 1–11 for Left Engine (#1).**

### Step 2.2: Hot Start & Flooded Start Procedures (Black Square Modeled!)
> [!WARNING]
> **Vapor Lock (Hot Engine Restart):**
> On a hot summer ramp—or 15–45 minutes after shutting down a hot Baron—radiant heat from the cylinders boils 100LL avgas inside the fuel spider and injection lines lying on top of the engine. If you try a normal start, the engine sputters on vapor bubbles and dies.
> - **Hot Start / Vapor Purge Fix:** Set **Mixture IDLE CUT-OFF**, **Throttle FULL OPEN** (or ½ open), and run the **Aux Fuel Pump on HI for 30–60 seconds**. This circulates cool liquid fuel from the wing through the fuel-control unit and flushes the vapor bubbles back to the wing tank via the return line! Then close throttle to ¼ inch, crank with Mixture at IDLE CUT-OFF, and smoothly advance Mixture as the engine catches (leave Aux Pump **LO** briefly if fuel flow fluctuates).
> - **Flooded Engine Clear:** If you over-primed and flooded the cylinders, set **Aux Fuel Pump OFF**, **Mixture IDLE CUT-OFF**, **Throttle FULL OPEN**, and crank to blow excess liquid fuel out the exhaust. The moment it fires, smoothly retard the throttle to idle while advancing the mixture to Rich.

---

## Phase 3: After Start, Lean-for-Taxi & Ground Handling

### Step 3.1: After-Start Electrical, Avionics & Anti-Fouling Setup
1. **Ground Power Cart (if used):** Disconnect via Tablet and verify both alternators carry equal loads on the **L/R Ammeters** at **28.0–28.5 V**.
2. **Engine RPM:** Stabilize at **1,000–1,200 RPM** (never idle below 900 RPM—low RPM allows alternator voltage to dip/pulse, reduces oil splash to cam lobes, and worsens plug fouling).
3. **LEAN FOR TAXI (Mandatory in Black Square!):**
   - Pull **both Mixture Levers** aft roughly **40–50%** (until RPM rises slightly and peaks, then lean just shy of roughness—if you add full throttle by accident while leaned for taxi, the engine will immediately stumble, reminding you to go full rich before takeoff!).
4. **Avionics Master Switch:** **ON**.
5. **Gyro & Instrument Air Check:**
   - Verify **Instrument Air** gauge reads in the green (**4.3–5.9 in. Hg**, nominal ~**5.0 in. Hg**).
   - Confirm the **KI 256 Attitude Gyro** erects cleanly and the **KA 51B Slaved Compass** synchronizes the HSI to magnetic heading.
   - Check the **JPI EDM-760** engine monitor self-test and confirm all 12 cylinder EGT/CHT bars appear.
6. **Avionics, Weather Radar & Autopilot Pre-Flight:**
   - Program your **GTN 750 / GNS 530** flight plan (or tune VOR/DME radials into the **KNS-81 RNAV** if flying classic no-GPS IFR!).
   - Set **RDR1150XL Weather Radar** to **STBY** (never transmit radar `ON` on the ramp—microwave radiation hazard to ground crew!).
   - Press **TEST** on the **KFC 150** autopilot; verify all annunciators light and flash cleanly, then extinguish.
   - Set your initial cleared altitude on the **KAS 297B** Altitude Preselector (e.g., `8,000 ft` for 58, or `FL200` for 58P).
7. **Environmental / Janitrol Heater (Cold Weather):**
   - If the cabin is frigid, turn **Cabin Blower Fan ON** and **Heater Switch ON** (remember: the **50,000 BTU Janitrol combustion heater** burns **~0.5 GPH** from the **Left Main Fuel Tank**—account for slight left-wing fuel imbalance on long winter flights, and keep an eye on the **CO Detector**!).
   - In hot weather, turn on **Air Conditioning** (remember: deploying the belly A/C condenser scoop adds slight aerodynamic drag—turn A/C **OFF** before takeoff for maximum climb performance!).

> [!CAUTION]
> **Why Lean for Taxi Matters — Spark Plug Lead Fouling:**
> 100LL ("Low Lead") avgas still contains tetraethyl lead. At low ground-idle cylinder temperatures, lead doesn't fully vaporize and instead deposits conductive lead-bromide globules across the bottom spark plug electrodes. **Black Square actively simulates spark-plug fouling!** If you taxi for 10 minutes at Full Rich, your engines will shudder and fail the magneto check during run-up. If a plug fouls, set **2,000 RPM** and aggressively lean the mixture until EGT peaks (short of roughness) for **30–60 seconds** to burn off the lead deposits, then re-test magnetos.

### Step 3.2: Taxi & Steering
1. **Taxi Light:** **ON** (Strobes remain **OFF** until entering the runway).
2. **Parking Brake:** **RELEASE** (push handle in).
3. **Brake Check:** Test left and right toe brakes immediately as you begin rolling.
4. **Steering & Taxi Speed:** Keep taxi speed below **15–20 knots**. The Baron uses direct rudder-pedal nosewheel steering; for tight ramp turns, add a touch of **differential throttle** (advance the outside engine slightly) and light **inside toe brake**.
5. **Flight Instrument Taxi Check:** During turns, verify the turn coordinator banks with the turn, the ball swings to the outside of the turn, and the HSI/magnetic compass rotate smoothly in the correct direction.

---

## Phase 4: Engine Run-Up & Before-Takeoff Checks

Hold short of the departure runway, angle into the wind if possible, and hold firm toe brakes (or set parking brake).

### Step 4.1: Engine Warm-Up & Run-Up Sequence
1. **Oil Temperature Check:** Verify **Oil Temp ≥ 75 °F** (minimum for run-up and takeoff; oil pressure **30–60 PSI**). Never run up cold oil!
2. **Mixtures:** **FULL RICH** (or leaned slightly for high field elevation > 5,000 ft DA).
3. **Propellers:** **FULL FORWARD**.
4. **Throttles:** Advance smoothly to **1,700 RPM** (both engines).
5. **Propeller Governor Exercise (3 Cycles):**
   - Pull **Left Prop Lever** aft until RPM drops **200–300 RPM**, then return **FULL FORWARD**; repeat 2–3 times (especially on the first flight of the day) to circulate warm oil into the propeller hub piston.
   - Repeat for **Right Prop Lever**. Confirm oil pressure flickers slightly and recovers cleanly.
6. **Feathering & Start-Lock Check (at 1,500 RPM):**
   - Pull both throttles to **1,500 RPM**.
   - Pull one **Prop Lever** briefly into the **FEATHER** detent until RPM drops **no more than 300 RPM**, then immediately return **FULL FORWARD**. Repeat for the other engine.
   - *Why?* This confirms the feathering dump valve releases hub oil pressure and that the nitrogen-charged **unfeathering accumulator** (Baron Pro) is charged and ready! *(Do NOT let RPM drop below ~1,000 RPM during a ground feather check, or the heavy centrifugal pitch-change forces will hammer the engine mounts.)*
7. **Magneto Check (at 1,700 RPM):**
   - Return throttles to **1,700 RPM**.
   - Test Left Engine: `BOTH → R → BOTH → L → BOTH`. Max drop: **150 RPM**; max differential between L and R mags: **50 RPM**. Watch EGT rise slightly on single-mag operation on the EDM-760 (normal, slower combustion!).
   - Repeat for Right Engine.
8. **Idle & Alternate Air Check:**
   - Pull throttles smoothly to **IDLE** (**600–700 RPM**); confirm smooth idle without dying, then restore **1,000–1,200 RPM**.
   - Confirm **Alternate Air** (induction anti-ice doors) are **CLOSED / NORMAL**.

### Step 4.2: Before-Takeoff Configuration & Emergency Briefing
1. **Flight Controls:** Full, free, and correct movement (check aileron, elevator, and rudder travel).
2. **Trims:**
   - **Elevator Trim:** Set to **TAKEOFF** (approx. 2–3° nose-up, adjusted for CG).
   - **Rudder Trim:** Set **2–3° RIGHT** (or neutral/slight right to help counter takeoff P-factor).
   - **Aileron Trim:** **NEUTRAL (0°)**.
3. **Flaps:** **UP (0°)** for normal takeoff *(Approach 15° optional only for short-field departures—note that flaps severely degrade single-engine climb performance!)*.
4. **Cowl Flaps:** **OPEN**.
5. **Fuel Selectors:** Double-check both **ON** (not crossfeed!).
6. **Aux Fuel Pumps:** **OFF** for normal takeoff *(Baron 58 POH: use **LO** only if ambient temperature is ≥ 90 °F / 32 °C to suppress vapor lock; never use **HI** for takeoff—HI will flood an operating engine!)*.
7. **Prop Sync:** **OFF** (always OFF for takeoff and landing—if the master engine fails with prop sync ON, the slave prop can droop slightly before you catch it!).
8. **Air Conditioning:** **OFF** (retracts condenser scoop, saves horsepower).
9. **Pressurization Check (58P Only):** Verify **Cabin Alt Selector** set to `Cruise Alt + 1,000 ft`, **Rate** at 12 o'clock, **Switch PRESS**, **Door Ajar** extinguished.
10. **Lights, Pitot & Transponder:** **Landing, Taxi, and Strobe Lights ON**; **Pitot Heat ON** (if OAT < 40 °F or visible moisture); **Transponder ALT**; **Weather Radar ON** (once cleared onto runway, if weather present).
11. **MANDATORY Multi-Engine Departure Briefing (Say It Aloud!):**
    - *"If an engine fails **before rotation** ($V_r$: **85 KIAS** in 58 / **90 KIAS** in 58P) or with runway remaining: **Throttles IDLE, Brakes MAX, Stop Straight Ahead**."*
    - *"If an engine fails **after liftoff with no runway remaining**: **Maintain directional control, Pitch for Blue Line ($V_{yse}$: 101 KIAS in 58 / 115 KIAS in 58P), Mixtures-Props-Throttles FULL, Gear UP, Flaps UP, Identify (Dead Foot = Dead Engine), Verify (close failed throttle), Feather (failed prop)**."*

---

## Phase 5: Takeoff, Initial Climb & Single-Engine Physics ($V_{mc}$ / PAST)

### Step 5.1: Normal Takeoff Roll & Rotation
1. **Align with Centerline:** Hold brakes briefly, smoothly advance **both Throttles** together while guarding against asymmetric surge:
   - **Baron 58 (IO-550-C):** Advance to **FULL THROTTLE** (~**29.5–29.9 in. Hg** at sea level), **2,700 RPM**, **Fuel Flow ~24–26 GPH per side** (green takeoff arc).
   - **Baron 58P / 58TC (TSIO-520-WB):** Advance **smoothly and deliberately** (allow 3–4 seconds for the turbochargers to spool up!) to **39.5 in. Hg** (**do NOT slam throttles to the firewall on a cold sea-level day**, or manifold pressure can spike past **40.0 in. Hg** into **overboost**!), **2,700 RPM**, **Fuel Flow ~30–32 GPH per side**.
2. **Release Brakes & Scan Gauges:** Verify airspeed alive, both engines symmetric, oil pressure/temp green, no annunciators. Apply firm **right rudder** to hold centerline against P-factor and torque.
3. **Rotation ($V_r$):**
   - **Baron 58:** Rotate smoothly at **85 KIAS** (above $V_{mc}$ = **84 KIAS**!).
   - **Baron 58P / 58TC:** Rotate smoothly at **90 KIAS** (comfortably above $V_{mc}$ = **81 KIAS**!).
   - **Never rotate below $V_{mc}$!** Lifting off below $V_{mc}$ puts you airborne where an engine failure makes directional control aerodynamically impossible.
4. **Initial Acceleration & Cleanup:**
   - Pitch to ~**8–10° nose-up** to accelerate rapidly through the "deadly gap" toward **Blue Line ($V_{yse}$)**: **101 KIAS** (58) or **115 KIAS** (58P/58TC).
   - The moment you have a **positive rate of climb** and **no usable runway remaining ahead**, retract **Landing Gear UP** (note how fast the Baron's 24V electric gear snaps up—just **4–5 seconds**!).

### Step 5.2: Power-Change Order & Transition to Climb
> [!IMPORTANT]
> **The Golden Piston Power-Change Rule:**
> - **Increasing Power:** **Mixture → Props → Throttles** (fuel & high RPM first, then boost/MP).
> - **Reducing Power:** **Throttles → Props → Mixture** (reduce MP first, then pull back RPM, then lean).
> *Never* pull RPM back to 2,300 while leaving throttles at 39.5 in. Hg—you spike cylinder combustion pressure (BMEP) straight into destructive detonation!

At **500–1,000 ft AGL** (once clear of obstacles and accelerating past $V_y$):
- **Baron 58:** Reduce to **25.0 in. Hg** (throttles) → **2,500 RPM** (props). Above ~4,500 ft, throttles reach Full Open naturally—keep WOT and **2,500 RPM**, and lean gently during climb to track the climb fuel-flow target (~20→15 GPH as altitude rises) while keeping **CHT < 400 °F**. Climb at **105 KIAS** ($V_y$) or **120 KIAS** (cruise climb for better cooling and visibility).
- **Baron 58P / 58TC:** Reduce to **33.0–35.0 in. Hg** (throttles) → **2,500 RPM** (props). Keep Mixtures **FULL RICH** (or ~24 GPH/side) for detonation margin and cooling; watch **TIT ≤ 1,600 °F** and **CHT < 400 °F**. Climb at **115 KIAS** ($V_y$/$V_{yse}$) or **130–140 KIAS** (cruise climb).
- **Prop Sync:** May be switched **ON** once climb power is stabilized (turn OFF before any major power change or approach).
- **Landing & Taxi Lights:** **OFF** passing 1,000 ft AGL (or 10,000 ft per SOP).

### Step 5.3: Single-Engine Emergency Aerodynamics ($V_{mc}$, Critical Engine & "PAST")
> [!CAUTION]
> **Why the Left Engine (#1) Is the "Critical Engine" (P.A.S.T.):**
> Both propellers on the Baron 58 and 58P rotate **clockwise** (viewed from the cockpit). When the **left engine fails**, the surviving **right engine** creates a far stronger yawing moment toward the dead engine than the reverse case—making the **left engine the critical engine** due to four physical effects (**PAST**):
> 1. **P-Factor (Asymmetric Blade Effect):** At high angle of attack (climb), the descending right-hand blade of each prop takes a deeper bite of air than the ascending left-hand blade, shifting each thrust vector to the right of the spinner. On the right engine, that puts the thrust vector *farther* outboard from the fuselage CG (longer lever arm!), creating greater left yaw.
> 2. **Accelerated Slipstream:** The live right prop's high-velocity wash flows over the right wing, generating extra lift on the right side—rolling the airplane *left* into the dead engine.
> 3. **Spiraling Slipstream:** A clockwise-spinning prop corkscrews air aft. The left engine's spiraling slipstream normally pushes against the left side of the vertical stabilizer, *helping* push the nose right. Lose the left engine and you lose that stabilizing tail push; the right engine's corkscrew swirls *away* from the vertical fin.
> 4. **Torque:** By Newton's third law, a clockwise-spinning right propeller produces a counter-clockwise reaction roll—rolling the airplane **left**, directly *into* the dead left engine!
>
> **Flying Single-Engine Safely:**
> - **Control Speed ($V_{mc}$):** Red radial (**84 KIAS** on 58 / **81 KIAS** on 58P) is the minimum airspeed at which full rudder + up to **5° bank into the live engine** ("Raise the Dead!") can hold heading at sea level, max power, aft CG, gear up, dead prop windmilling. **Never let speed decay toward $V_{mc}$**—if you lose directional control, **immediately reduce power on the live engine** and pitch nose down!
> - **Zero Sideslip ("Raise the Dead"):** Bank **2–3° (up to 5°) toward the operating engine** and center the slip/skid ball roughly **half a ball toward the live engine**. Flying wings-level creates huge fuselage sideslip drag that can cut your single-engine climb rate from +270 FPM to negative!
> - **Feather Immediately:** A windmilling 3-blade propeller creates as much drag as a solid plywood sheet the size of the prop disc. Pull the failed engine's **Prop Lever** all the way aft through the detent into **FEATHER** (~82.5° blade angle) before the engine slows below **~800 RPM** (below ~600–800 RPM, centrifugal anti-feather start locks engage and prevent feathering!).
> - **In-Flight Unfeathering (Baron Pro Accumulators):** To restart a feathered engine in flight, push the **Prop Lever** forward from FEATHER into the governing range—the nitrogen-charged **unfeathering accumulator** injects stored high-pressure oil into the hub, twisting the blades out of feather so airflow windmills the engine back to life without punishing the starter!

---

## Phase 6: Climb, Pressurization, Cruise Leaning & Avionics/Autopilot

### Step 6.1: Pressurization Management & Critical Altitude (58P / 58TC)
As you climb in the **Baron 58P**, monitor the **Cabin Altitude & Differential ($\Delta P$) Gauge** and **Cabin VSI**:
1. **Door Seal & Initial Pressurization:** Passing ~1,000–2,000 ft AGL, verify cabin rate climbs smoothly at **300–500 FPM** and $\Delta P$ begins rising.
2. **Maximum Differential Limit:** The post-1979 58P's pressure vessel is certified to **3.9 psid** (early 1976–1978 models: **3.7 psid**). Verify $\Delta P$ stabilizes at or below **3.9 psi** (never let it peg into the red zone past 4.0 psi; relief valves open around 4.0–4.1 psid).
   - At **8,350 ft** aircraft altitude → **Sea-Level cabin** (3.9 psid).
   - At **18,000 ft (FL180)** → **~7,200–7,700 ft cabin**.
   - At **22,000 ft (FL220)** → **~10,000 ft cabin**.
   - At **25,000 ft (FL250, max certified ceiling)** → **~11,800–11,900 ft cabin** (have supplemental oxygen ready if above 10,000–12,500 ft cabin!).
3. **Critical Altitude (22,000 ft):** Because the **TSIO-520-WB** turbochargers compress thin outside air back up to sea-level+ density (and pass it through nacelle-mounted **intercoolers** to cool the compressed charge), the automatic wastegate gradually closes as you climb, holding full **39.5 in. Hg** all the way to **22,000 ft** (**critical altitude**). Above **22,000 ft**, the wastegate is 100% closed and manifold pressure begins dropping off just like a normally aspirated engine.
4. **High-Altitude $V_{ne}$/$V_{no}$ Reduction (58P/58TC):** Above **16,000 ft**, remember that $V_{ne}$ drops **5 kt per 1,000 ft** (at FL250, $V_{ne} = 190\text{ KIAS}$!) and $V_{no}$ drops **4 kt per 1,000 ft** (at FL250, $V_{no} = 160\text{ KIAS}$!). Watch your IAS carefully in smooth-air descents!

### Step 6.2: Level-Off, Cruise Power & JPI EDM-760 Leaning
Let the Baron accelerate to cruise airspeed before pulling back power so you don't sit "behind the power curve":
1. **Set Cruise Power (Throttles first, then Props):**
   - **Baron 58 (Optimal 7,000–10,000 ft):**
     - *75% High-Speed Cruise:* **23.0 in. Hg** (or WOT above ~7,500 ft) / **2,300 RPM** → **~195–202 KTAS**, ~**15.0 GPH/side** (30 GPH total ROP).
     - *65% Economy / Long-Range Cruise:* **21.0–22.0 in. Hg** / **2,300 RPM** → **~180–188 KTAS**, ~**12.0–12.5 GPH/side** (or ~**11.0 GPH/side** LOP).
   - **Baron 58P / 58TC (Optimal FL180–FL240):**
     - *75% High-Speed Cruise:* **30.0–31.0 in. Hg** / **2,300 RPM** → **~225–241 KTAS**, ~**17.0–18.0 GPH/side** (34–36 GPH total).
     - *65% Economy Cruise:* **28.0–29.0 in. Hg** / **2,200–2,300 RPM** → **~210–220 KTAS**, ~**14.0–15.0 GPH/side** (28–30 GPH total).
2. **Cowl Flaps:** **CLOSED** (reduces cooling drag by 4–6 knots; crack slightly to TRAIL only if any CHT creeps above **380–400 °F**).
3. **Prop Sync:** **ON** (eliminates acoustic propeller beating!).
4. **Precision Leaning with the JPI EDM-760 (`LF` Lean Find):**
   - Press **`LF`** (Lean Find) on the **EDM-760** to select **ROP** (Rich of Peak) or **LOP** (Lean of Peak) mode.
   - Slowly pull the **Left Mixture** aft while watching the 6-cylinder EGT bar graph. The EDM-760 automatically detects the **first cylinder to peak** (blinking column) and displays `°F` offset from peak:
     - **Rich of Peak (ROP — Max Speed):** Enrichen to **50–100 °F ROP** (Baron 58) or **75–100 °F ROP** (Baron 58P, keeping **TIT ≤ 1,600 °F**, redline **1,650 °F**).
     - **Lean of Peak (LOP — Max Range & Coolest Cylinders, ≤ 65% power):** Continue leaning smoothly past the *last* cylinder to peak until **25–50 °F LOP**; confirm smooth operation, **CHT 320–360 °F**, and **TIT ≤ 1,580 °F**.
   - Repeat for the **Right Mixture**.

### Step 6.3: Operating the KFC 150 Autopilot, KAS 297B, KNS-81 & Weather Radar
- **Bendix/King KFC 150 + KAS 297B Altitude Preselector:**
  1. **Lateral Modes:** Press **`HDG`** (tracks HSI heading bug), **`NAV`** (tracks GPS/VOR/KNS-81 depending on GPS/VLOC/RNAV source switch), or **`APR`** (localizer + glideslope capture).
  2. **Vertical Modes (KAS 297B):** Dial your target altitude on the **KAS 297B** inner/outer knobs and press **`ARM`** (lights `ALT ARM`). Push the knob (`ENG` / VS toggle) to dial a climb or descent rate in hundreds of FPM (e.g., `+800` or `-500`), then press **`AP`** on the KFC 150 (also ensure **`FD`** is active and **Yaw Damper** if equipped). You can also press **`ALT`** on the KFC 150 to hold current altitude or tap the **`UP/DN`** rocker to adjust pitch/VS.
- **Classic No-GPS IFR — Bendix/King KNS-81 RNAV:**
  1. Tune a VORTAC frequency (`FRQ`) into waypoint slot `1`, enter the waypoint's **Radial (`RAD`)** and **Distance (`DST`, in NM)** from that VORTAC, and select **`RNV`** mode (enroute) or **`RNV APR`** (approach sensitivity).
  2. Set the **NAV/RNAV Source Switch** to **RNAV**; the HSI and KFC 150 `NAV` mode will now fly directly to your phantom offset waypoint!
- **Bendix RDR1150XL Color Weather Radar:**
  - Switch from `STBY` to **`WX`** (Weather) or **`WXA`** (Weather Alert, flashes magenta on severe cells). Adjust **Tilt** (+1° to -2° at cruise altitude to catch storm cores without ground clutter) and **Range** (`20–80 NM`).

### Step 6.4: Icing Protection (Known Icing / FIKI Operations)
> [!WARNING]
> **Minimum Icing Airspeed — 130 KIAS!**
> Both the Baron 58 and 58P POHs mandate a **minimum airspeed of 130 KIAS** whenever operating in icing conditions (and **do not use flaps** if heavy tail ice is suspected!). Falling below 130 KIAS exposes the unprotected lower wing surface behind the boots to ice accretion and risks tailplane stall.
- **Before Entering Visible Moisture at OAT ≤ +5 °C:** **Pitot Heat ON**, **Stall Warning / Fuel Vent Heat ON**, **Windshield Heat / Alcohol Anti-Ice** ready, **Propeller De-Ice ON** (electrothermal boots draw **14–18 A** cycling automatically on the **Prop Amps** gauge; or if flying the alcohol slinger-ring configuration, turn **Prop Anti-Ice ON** to wet blades at **2.25–2.75 qt/hr per prop**).
- **Pneumatic De-Ice Boots (Wings & Horizontal Stabilizer):** Wait until **¼ to ½ inch** of ice accumulates on the leading edge, then toggle **Surface De-Ice** to **SINGLE CYCLE** (watch **De-Ice Pressure** jump to **15–18 PSI** for a 6-second inflation cycle to crack the ice cleanly, then deflate back under vacuum suction). Cycling boots continuously on thin frost risks **ice bridging**.

---

## Phase 7: Descent, Pressurization Letdown & Approach Configuration

### Step 7.1: Top-of-Descent (TOD) & Anti-Shock-Cooling Rules
Big air-cooled Continental six-cylinders—especially the turbocharged **TSIO-520-WB**—hate sudden thermal contraction. Slamming the throttles to idle from cruise at FL220 blasts **-30 °C** ram air across **380 °F** aluminum heads, warping valves, cracking cylinder heads, and starving the **58P's** pressurization system of turbocharger bleed air!

1. **Plan Your Top of Descent (3:1 Rule + Speed Margin):**
   - At a comfortable **500 FPM** descent rate and ~**180–210 KTAS** groundspeed (~3.0–3.5 NM/min), allow **6–7 NM per 1,000 ft** of altitude to lose! (Descending from FL220 to 2,000 ft takes **~40 minutes** at 500 FPM or **~25 minutes** at 800 FPM—start early!)
2. **Pre-Set Pressurization for Landing — 58P Only:**
   - Dial the **Cabin Altitude Selector** (`CABIN ALT` inner scale) to **Destination Field Elevation + 500 ft** (e.g., for a 1,000 ft airport, set **1,500 ft** cabin so the cabin gently depressurizes to match ambient air *before* touchdown—avoiding an ear-popping bump on landing!).
   - Verify **Cabin Rate Knob** is set to **300–500 FPM** descent.
3. **Gradual Power Reduction (1–2 in. Hg per Minute):**
   - Reduce throttles by **1–2 in. Hg per minute** down to **18–22 in. Hg** (Baron 58) or **22–25 in. Hg** (Baron 58P—keeps turbo bleed air above the threshold required to hold cabin pressurization!).
   - Keep **RPM at 2,300 RPM** and **Cowl Flaps CLOSED** (retains heat inside the cowling).
   - Pitch down for **500–800 FPM** at **160–185 KIAS** (stay safely below $V_{no}$ = **195 / 196 KIAS** in any turbulence, and respect the 58P's high-altitude $V_{ne}$/$V_{no}$ reduction!).
   - **Enrichen Mixtures Gradually** as you descend into denser air so EGT/TIT stays steady without leaning out unintentionally.
4. **Crossing 10,000 ft MSL:** **Landing / Taxi Lights ON** (per SOP), check ATIS, verify altimeter QNH, and confirm **58P Cabin $\Delta P$** is steadily trending toward **0.0 psi** prior to final approach.

### Step 7.2: Approach & Traffic Pattern Configuration Schedule
The Baron is a sleek, slippery airframe—it **will not slow down and go down at the same time** without a plan. Use **Approach Flaps (15°)** and **Landing Gear** (both certified up to **152 KIAS** on the 58 and a generous **177 KIAS** on the 58P!) as your built-in speedbrakes:

| Approach Segment | Baron 58 (IO-550-C) Power & Speed | Baron 58P / 58TC (TSIO-520-WB) Power & Speed | Configuration |
|:--- |:--- |:--- |:--- |
| **Terminal Entry / 10 NM Out** | **19–21 in. Hg** / **2,300 RPM** → **140–150 KIAS** | **22–24 in. Hg** / **2,300 RPM** → **150–165 KIAS** | Clean, Cowl Flaps **CLOSED**, Prop Sync **OFF** |
| **Downwind / Initial Approach** | **17–19 in. Hg** / **2,300 RPM** → **120–130 KIAS** | **20–22 in. Hg** / **2,300 RPM** → **125–135 KIAS** | **Flaps 15° (Approach)** (≤ 152 / 177 KIAS) |
| **Abeam Threshold / 1 Dot Below GS** | **15–17 in. Hg** / **2,500 RPM** → **105–110 KIAS** | **18–20 in. Hg** / **2,500 RPM** → **110–115 KIAS** | **Gear DOWN (3 Green)** (≤ 152 / 177 KIAS), Mixtures **RICH** (or field DA), **500 FPM** |
| **Base / Final (Stabilized)** | **14–16 in. Hg** / **2,700 RPM** (Full Fwd) → **95–100 KIAS** | **16–18 in. Hg** / **2,700 RPM** (Full Fwd) → **100–105 KIAS** | **Flaps 30° (Full)** (≤ 122 / 143 KIAS), Autopilot **OFF** |
| **Short Final (Over Fence)** | **11–13 in. Hg** → **85–90 KIAS** | **13–15 in. Hg** → **90–95 KIAS** | Wings level, aligned, ready to flare |
| **Touchdown** | Smoothly **IDLE** in flare → **~78–82 KIAS** | Smoothly **IDLE** in flare → **~82–86 KIAS** | Main wheels first, hold nose off gently |

### Step 7.3: Before-Landing Checklist (G.U.M.P.S. + Baron Checks)
- **G — Gas:** Both **Fuel Selectors ON** (never land on Crossfeed!), Aux Fuel Pumps **OFF** (or LO if ≥ 90 °F).
- **U — Undercarriage:** **Gear DOWN — 3 GREEN** illuminated (verify visually on the handle and green lamps; remember the gear warning horn sounds if either throttle drops below ~12 in. Hg with gear up!).
- **M — Mixtures:** **FULL RICH** (or set for high field elevation).
- **P — Propellers & Pressurization:** **Prop Sync OFF**; advance **Props to 2,500 RPM** on downwind/FAF and smoothly to **FULL FORWARD (2,700 RPM)** on short final *(tip: advancing props smoothly when MP is low prevents an obnoxious engine roar!)*. On **58P**, confirm **Cabin $\Delta P \approx 0.0\text{ psi}$** (depressurized!).
- **S — Switches, Speed & Safety:** **Landing & Taxi Lights ON**, **A/C OFF**, **Autopilot & Yaw Damper OFF**, **Cowl Flaps CLOSED** (or TRAIL on hot days for go-around readiness), **Flaps 30°** below $V_{fe}$ (**122 KIAS** 58 / **143 KIAS** 58P).

---

## Phase 8: Landing Technique — Mastering the Baron Flare

The Baron is famous for its **heavy, honest nose** (especially the 58P with twin intercooled turbochargers and pressurized nose avionics bay!). Because the center of gravity sits well forward at light cabin loads, pilots who pull power to idle too early at 50 feet will experience an abrupt sink rate and a flat, nosewheel-first bounce.

### Step 8.1: Final, Flare & Touchdown
1. **Stay Above Blue Line Until Landing Is Assured:** On a visual or instrument approach, hold **100–105 KIAS** (58) or **110–115 KIAS** (58P) until committed to the runway, then transition smoothly to **85–90 KIAS** (58) or **90–95 KIAS** (58P) crossing the threshold.
2. **Keep a Whisper of Power Into the Roundout:** Do **not** chop both throttles to idle at 50 feet! Carry **11–14 in. Hg** down to ~**20 feet AGL** so the prop wash continues energizing the wing and elevator.
3. **Smooth Roundout & Power to Idle:** At **15–20 feet AGL**, shift your eyes to the far end of the runway, smoothly bring both throttles to **IDLE**, and raise the nose progressively to a **5–7° nose-up landing attitude** (just blocking the horizon).
4. **Hold Off for a Main-Wheel Kiss:** Hold back-pressure as airspeed bleeds toward **78–86 KIAS** so the **main landing gear touches down first**—never push the nose onto the runway!
5. **Aerodynamic Braking & Rollout:** Gently lower the nosewheel onto the pavement as elevator authority fades, maintain centerline with rudder pedals, and apply **smooth, even toe braking** once all three wheels are planted.
6. **Do NOT Touch Any Switches on the Runway!** Wait until you are completely clear of the hold-short line and stopped before touching flaps or cowl flaps—a classic Beechcraft discipline born from decades of pilots accidentally grabbing the gear handle instead of flaps!

---

## Phase 9: After Landing, Turbo Cool-Down & Shutdown

### Step 9.1: After Landing & Taxi-In
Once completely clear of the runway:
1. **Strobe & Landing Lights:** **OFF** (keep Taxi Light ON).
2. **Flaps:** **UP (0°)** (physically verify your hand is on the **flap-shaped** right switch, NOT the wheel-shaped gear knob!).
3. **Cowl Flaps:** **OPEN** (for ground cooling).
4. **Pitot Heat / Anti-Ice / Weather Radar:** **OFF** (`STBY` or `OFF`).
5. **Transponder:** **STBY** (or **GND / ALT** per airport surface radar rules).
6. **Lean for Taxi:** Pull mixtures aft ~40–50% for the taxi back to the ramp (prevents plug fouling!).
7. **Start Your Turbo Cool-Down Clock (58P / 58TC):** Note your taxi-in time—the **TSIO-520-WB** turbochargers need **3–5 minutes at 1,000–1,200 RPM** before shutdown!

### Step 9.2: Shutdown & Securing
> [!WARNING]
> **Why the 58P/58TC Requires a 3–5 Minute Turbo Cool-Down (Oil Coking):**
> During climb and cruise, the Baron 58P's exhaust-driven turbocharger turbine wheels spin past **70,000–100,000 RPM** bathed in **1,550 °F** exhaust gas. The turbine shaft rides on a microscopic film of engine oil. If you pull straight into the ramp and kill the engines immediately, oil flow stops instantly while the red-hot turbine housing soaks heat into the stationary center bearing—baking the trapped oil into hard black carbon (**oil coking**) that ruins the bearings on the next flight!
1. **Parking Brake:** **SET** (at your tiedown/ramp spot).
2. **Turbocharger & Cylinder Stabilization:** Idle at **1,000–1,200 RPM** until **CHT < 300 °F**, **TIT < 1,000 °F** (58P/58TC), and total low-power cool-down time reaches **3–5 minutes**.
3. **Electrical Shedding:**
   - **Janitrol Heater & A/C:** **OFF** *(turn Janitrol heater OFF at least 1–2 minutes before shutdown with blower running so the combustion chamber cools!)*.
   - **Avionics Master:** **OFF**.
   - **All Lights** (except Beacon): **OFF**.
4. **Magneto Grounding Check (Live-Mag Test):**
   - At **1,000 RPM**, briefly click each magneto key to **OFF** for a split second and immediately back to **BOTH**. The engine must stumble/die momentarily (confirming the P-lead ground wire is intact—an ungrounded "hot mag" can kill a mechanic who bumps a prop!).
5. **Engine Shutdown:**
   - Pull **Left & Right Mixture Levers** smoothly to **IDLE CUT-OFF**.
   - Once both propellers come to a complete stop, turn **L & R Magneto Switches OFF** (remove keys).
   - *Never shut down by turning magnetos OFF with mixture rich!* Unburned fuel washes oil off cylinder walls and causes violent backfires or hydraulic risks.
6. **Master Switches & Securing:**
   - **Beacon Light:** **OFF**.
   - **L & R Alternators:** **OFF**.
   - **Battery Master:** **OFF**.
   - **Fuel Selectors:** Leave **ON** (per Beechcraft SOP, or **OFF** for extended hangar storage/maintenance).
   - **Install Chocks, Pitot Covers & Control Lock** (Baron Professional Tablet).

---

## Quick-Reference Sheet

### Power & Configuration Schedule (Baron 58 vs. Baron 58P / 58TC)

| Flight Phase | Baron 58 (IO-550-C) MP / RPM | Baron 58P / 58TC (TSIO-520-WB) MP / RPM | Mixture / Fuel Flow | Cowl Flaps | Aux Pumps / Sync | Target Airspeed |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Idle / Taxi** | 1,000–1,200 RPM | 1,000–1,200 RPM | **Leaned 40–50%** (anti-fouling) | **OPEN** | OFF / Sync OFF | ≤ 15–20 kt ground |
| **Run-Up** | 1,700 RPM *(1,500 feather chk)* | 1,700 RPM *(1,500 feather chk)* | **FULL RICH** | **OPEN** | OFF / Sync OFF | Stationary |
| **Takeoff** | **Full (WOT)** / **2,700 RPM** | **39.5 in. Hg** / **2,700 RPM** | **FULL RICH** *(58: ~25 GPH; 58P: ~31 GPH)* | **OPEN** | OFF *(LO if ≥ 90 °F)* / Sync OFF | $V_r$: **85** (58) / **90** (58P) |
| **Initial Climb** | **25.0 in. Hg** (or WOT) / **2,500 RPM** | **33–35 in. Hg** / **2,500 RPM** | 58: Lean per alt; 58P: **RICH** (~24 GPH) | **OPEN** / TRAIL | OFF / Sync ON | **105–120** (58) / **115–140** (58P) |
| **75% Cruise** | **23.0 in. Hg** (or WOT) / **2,300 RPM** | **30–31 in. Hg** / **2,300 RPM** | **50–100 °F ROP** (~15 / ~17.5 GPH/side) | **CLOSED** | OFF / Sync ON | **195–202** (58) / **225–241 KTAS** (58P) |
| **65% Cruise** | **21–22 in. Hg** / **2,300 RPM** | **28–29 in. Hg** / **2,200–2,300 RPM** | **50 °F ROP** or **25–50 °F LOP** | **CLOSED** | OFF / Sync ON | **180–188** (58) / **210–220 KTAS** (58P) |
| **Descent** | **18–22 in. Hg** / **2,300 RPM** | **22–25 in. Hg** / **2,300 RPM** | Enrichen gradually (1–2 in/min MP) | **CLOSED** | OFF / Sync ON | **160–185 KIAS** (500–800 FPM) |
| **Approach (Flaps 15°)** | **17–19 in. Hg** / **2,300 RPM** | **20–22 in. Hg** / **2,300 RPM** | **RICH** (or field DA) | **CLOSED** | OFF / Sync **OFF** | **120–130** (58) / **125–135 KIAS** (58P) |
| **Final (Gear + Flaps 30°)** | **14–16 in. Hg** / **2,700 RPM** | **16–18 in. Hg** / **2,700 RPM** | **FULL RICH** | **CLOSED** / TRAIL | OFF / Sync **OFF** | **85–90** (58) / **90–95 KIAS** (58P) over fence |
| **Cool-Down & Shutdown** | 1,000–1,200 RPM | 1,000–1,200 RPM (**3–5 min!**) | Leaned → **IDLE CUT-OFF** | **OPEN** | OFF / Sync OFF | Stationary |

### Airspeed Limitations (V-Speeds in KIAS)

| Symbol | Description | Baron 58 (IO-550-C, 5,500 lb) | Baron 58P / 58TC (TSIO-520-WB, 6,200 lb) | Operational Notes |
|:--- |:--- |:--- |:--- |:--- |
| $V_{ne}$ | Never Exceed (Red Radial) | **223 KIAS** | **235 KIAS** | 58P/58TC: **−5 KIAS per 1,000 ft above 16,000 ft** |
| $V_{no}$ | Max Structural Cruise | **195 KIAS** | **196 KIAS** | 58P/58TC: **−4 KIAS per 1,000 ft above 16,000 ft** |
| $V_a$ | Design Maneuvering (MTOW) | **156 KIAS** | **170 KIAS** | 58P/58TC: **161 KIAS** above 23,000 ft |
| $V_{lo}$ / $V_{le}$ | Max Gear Operating / Extended | **152 KIAS** | **177 KIAS** | 58P/58TC: **162 KIAS** above 21,000 ft |
| $V_{fe}$ (15°) | Max Approach Flaps (15°) | **152 KIAS** | **177 KIAS** | 58P/58TC: **162 KIAS** above 21,000 ft |
| $V_{fe}$ (30°) | Max Full Flaps (30°) | **122 KIAS** | **143 KIAS** | Landing configuration only |
| $V_y$ | Best Rate of Climb (2-Eng) | **105 KIAS** | **115 KIAS** | Cruise climb: 120 (58) / 130–140 (58P) |
| $V_x$ | Best Angle of Climb (2-Eng) | **92 KIAS** | **105 KIAS** | Obstacle clearance |
| $V_{yse}$ | **Blue Line** (1-Eng Best Rate) | **101 KIAS** | **115 KIAS** | Critical target on engine failure! |
| $V_{xse}$ | 1-Eng Best Angle of Climb | **95 KIAS** | **100 KIAS** | *(86 KIAS on early IO-520 Baron 58)* |
| $V_{sse}$ | Intentional 1-Eng Inop Speed | **86 KIAS** | **90 KIAS** | Minimum speed for training cuts |
| $V_r$ | Normal Takeoff Rotation | **85 KIAS** | **90 KIAS** | Never rotate below $V_{mc}$ |
| $V_{mc}$ | **Red Radial** (Min Control) | **84 KIAS** | **81 KIAS** | *(81 KIAS on early IO-520 Baron 58)* |
| $V_{s1}$ | Clean Stall (MTOW, 0° Bank) | **84 KIAS** | **84 KIAS** | Bottom of green arc |
| $V_{s0}$ | Landing Stall (Gear + 30°) | **75 KIAS** | **78 KIAS** | Bottom of white arc |
| **Min Icing** | Minimum Speed in Icing | **130 KIAS** | **130 KIAS** | Mandatory POH icing floor |

### Engine & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Redline | Notes |
|:--- |:--- |:--- |:--- |:--- |
| **Engine RPM** | 600–700 (idle) | 2,200–2,500 (climb/cruise) | **2,700 RPM** | Takeoff & Max Continuous |
| **Manifold Pressure (58)** | — | 18–25 in. Hg | **Full Ambient (~29.9 in. Hg SL)** | Normally aspirated IO-550-C |
| **Manifold Pressure (58P/58TC)** | — | 28–35 in. Hg | **39.5 in. Hg** | Critical altitude **22,000 ft**; avoid > 40.0 in. Hg |
| **Cylinder Head Temp (CHT)** | — | **320–380 °F** (< 400 °F climb) | **460 °F** | Keep < 380 °F for maximum cylinder life |
| **Turbine Inlet Temp (TIT, 58P/TC)** | — | **1,500–1,600 °F** | **1,650 °F** | Cool below 1,000 °F before shutdown |
| **Oil Temperature** | **75 °F** (takeoff min) | **150–200 °F** | **240 °F** | Preheat below 32 °F OAT |
| **Oil Pressure** | **10 PSI** (idle) | **30–60 PSI** (warm) | **100 PSI** (cold start only) | Must rise within 30 sec of start |
| **Cabin Differential ($\Delta P$, 58P)** | 0.0 psi (landing) | 0.0–3.9 psid | **3.9 psid** *(3.7 psid pre-1979)* | Sea level to 8,350 ft; ~11,800 ft at FL250 |
| **Electrical Bus Voltage** | 23.5 V (battery) | **28.0–28.5 V** (alternators) | 29.5 V | 24V battery / 28V dual-alternator system |
| **Instrument Air (Suction)** | 4.3 in. Hg | **5.0 in. Hg** (4.3–5.9) | 5.9 in. Hg | Dual engine-driven dry air pumps |
| **Pneumatic De-Ice Boots** | — | **15–18 PSI** (inflation) | 20 PSI | Cycle at ¼–½ in. ice; keep ≥ **130 KIAS** |
| **Propeller De-Ice (Electric / Alc.)** | — | **14–18 A** *(or 2.25–2.75 qt/hr/prop)* | 22 A | Monitor Prop Amps or alcohol reservoir |
| **Fuel Capacity (Usable)** | — | **194 gal** (58) / **166 or 190–194 gal** (58P) | — | 100LL avgas; Janitrol draws ~0.5 GPH from Left |
| **Max Takeoff / Landing Weight** | — | 58: **5,500 / 5,400 lb** | 58P: **6,200 / 6,200 lb** | 58P ZFW: **5,700 lb**; airframe limit **10,000 hr** |
