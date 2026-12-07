# Lancair Legacy RG (Standard, Turbo & StarHawk) Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the Flysimware Lancair Legacy (v0.4.9, with 3DR & SimAcoustics — MSFS 2024)

Welcome to the cockpit of the **Lancair Legacy RG** — a two-seat, vacuum-formed carbon-fiber composite rocketship introduced in **1999** by Lancair International. Powered in standard normally aspirated trim by the **Continental IO-550-N** (**310 HP @ 2,700 RPM**) and in high-altitude turbocharged trim by the twin-turbocharged, intercooled **Continental TSIO-550** (**310–350 HP @ 2,600–2,700 RPM**), the Legacy combines a diminutive **25.5 ft** natural-laminar-flow wing (**82.5 sq ft**, **26.7 lb/sq ft** wing loading at **2,200 lb** MTOW) with electro-hydraulic retractable tricycle gear, wing-mounted **Precise Flight electric speedbrakes**, and a flush forward-hinged bubble canopy. The result is a piston single that climbs like a homesick angel, cruises at **240 KTAS** normally aspirated or **280–300+ KTAS** in the flight levels on turbo boost, and demands jet-like energy management in the traffic pattern.

Built in collaboration with **3DR** (photorealistic 4K PBR interior/exterior modeling), **SimAcoustics** (real-Legacy Wwise engine and cockpit audio), and the real-world builder of the EAA Grand Champion **StarHawk (`N321TF`)**, the **Flysimware Lancair Legacy (MSFS 2024 v0.4.9)** delivers **36 total aircraft variations** across **9 panel configurations** (4 Glass + 5 Analog), native **MSFS 2024 CFD aerodynamics**, and Flysimware's **TrueSim** engine/wear/failure ecosystem — complete with custom turbocharged high-altitude mixture math, realistic temperature-dependent priming lockout, illuminated blown-fuse drawers, working push-pull circuit breakers, and an integrated in-sim hardware binding manager.

This manual walks you step by step from a completely **Cold & Dark** ramp through **walkaround inspection, cold/hot fuel-injected starts, differential-braking taxi, retuned 1,700 RPM run-up, takeoff, ROP/LOP cruise and oxygen management, G3X / AeroCruze 230 autopilot operation, speedbrake-assisted descent, high-energy landing, and thermal cool-down**. Every checklist step tells you **where the switch sits in the physical cockpit** and explains **how the real Lancair Legacy works** beneath its carbon skin.

---

## 0. Before You Fly: Flysimware v0.4.9 Orientation & Setup

### Airspeed Units, Cockpit Voltages & 36 Aircraft Variations

> [!IMPORTANT]
> **Primary Airspeed Scale is KIAS (Knots Indicated Airspeed):**
> Lancair International's official Legacy RG POH and Flysimware's G3X Touch, Garmin G5, and analog Airspeed Indicators are calibrated in **KIAS** (the G5 can be toggled between `KT` and `MPH`, and the G3X/G5 green arc ends at **$V_{NO} = 220$ KIAS**). Throughout this tutorial, speeds are listed in **KIAS** (with statute MPH equivalents in the Quick-Reference tables). Do not confuse legacy brochure cruise numbers published in MPH (e.g., 276 MPH) with knots (240 KTAS)!
>
> **Choosing From the 36 Flysimware Variations (9 Panels × 4 Mechanical Options):**
> Every one of the **9 cockpit panel layouts** below is available in **4 mechanical combinations**: **Standard (NA)**, **Turbo**, **Standard + Steering**, and **Turbo + Steering**:
>
> | Panel Family | Electrical System | Protection & Autopilot | Available Panel Configurations (9 Total) |
> | :--- | :--- | :--- | :--- |
> | **Legacy Glass (2 Panels)** | **24 V Battery / 28 V Dual Alternators** (Alt 1 primary + Alt 2 supplemental/backup) | **Illuminated Blown-Fuse Drawer** (right lower panel) · Working Title **G3X Touch** + Flysimware **G5** & **GTX 345** + GFC-style AP · Oxygen modeled | 1. Legacy Glass — G3X + PMS50 GTN 750<br>2. Legacy Glass — G3X + TDS GTN 750Xi |
> | **Legacy StarHawk `N321TF` (2 Panels)** | **24 V Battery / 28 V Dual Alternators** (calibrated ~19 A cruise load) | **Illuminated Blown-Fuse Drawer** · Flowing NASA-engineered organic cockpit · **Feathering Propeller** · Working Title **G3X Touch** + G5 · Oxygen modeled | 3. Legacy StarHawk — G3X + PMS50 GTN 750<br>4. Legacy StarHawk — G3X + TDS GTN 750Xi |
> | **Legacy Analog (5 Panels)** | **12.6 V Battery / 14 V Single Alternator** | **Push-Pull Circuit Breakers** (white stems pop out when tripped; 60 A `ALT MAIN` & `PRIMARY ALT FIELD`) · **BendixKing AeroCruze 230** touchscreen AP · **CGR-30P** engine/fuel monitor · **Davtron M303** clock/OAT · Pedestal trim LEDs (~1°/LED) | 5. Legacy Analog — PMS50 GTN 750<br>6. Legacy Analog — TDS GTN 750Xi<br>7. Legacy Analog — Working Title GNS 430<br>8. Legacy Analog — Working Title Avidyne IFD5<br>9. Legacy Analog — No GPS (Dual KX-155 + DME/ADF) |

> [!TIP]
> **Flysimware v0.4.9 Cockpit, EFB Tablet & Hardware Binding Essentials:**
> - **Free-Castering vs. Steering-Enabled Variants:** The real Lancair Legacy uses a **free-castering nosewheel** steered exclusively by **differential toe brakes** at taxi speed and rudder airflow above ~35–40 KIAS. Load a **Standard / Turbo** (free-castering) variant if you own rudder pedals with toe brakes; load a **Steering** variant if you fly with a twist-stick or lack toe brakes.
> - **MSFS 2024 Tablet App (EFB):** Open the native MSFS 2024 EFB tablet to access the Flysimware Legacy app. From here you manage **TrueSim wear & maintenance** (engine condition, oil level, magnetos, tire pressure, hydraulics, oxygen on Glass/StarHawk, exterior dirt wash), **Free Flight failures** (**MTBF**, **Speed-Based**, and **Scheduled** modes), **anywhere-on-airport fueling**, **custom GPU / Fuel Truck ground services**, and realism toggles (**Primer Active**, **Maintenance Active**, **Failures Active**, **Tank Timer** show/hide, **TUG axis reverse**).
> - **Integrated Hardware Bindings Manager (No Third-Party LVar Tool Needed):** Located directly inside the aircraft's EFB tablet (identifying actual USB device names and preserving assignments across reconnects as of v0.4.6). Only **three controls strictly require Flysimware bindings**: **Avionics**, **Flaps**, and **Spoilers (Speedbrakes)** — default MSFS spoiler bindings are intentionally blocked so the speedbrakes obey electrical bus power and failure logic. Other custom bindings (Fuel Selector, Essential Bus, Multi-Position Landing/Nav-Strobe Lights, Ram Air, Oil Cooler, Analog Cabin Heat, AeroCruze 230 UP/DOWN & Large/Small Alt Knobs, and *(Glass Only)* **Alternator 2** & **Propeller Feather** detent) are strongly recommended.
> - **Control Stick CWS Button:** A **short press** disconnects the autopilot; a **long press** engages Control Wheel Steering (CWS) and resumes autopilot tracking upon release.
> - **5° Flap Detents:** The real Legacy has a continuous-travel electric flap switch; due to simulator limits, Flysimware models **5° steps from 0° to 40°** (`0°, 5°, 10°, 15°, 20°, 25°, 30°, 35°, 40°`), stopping within ~1 second of switch release.
> - **Save-State Persistence:** Native MSFS 2024 save-state retains switch positions, climate/vent settings, CGR-30P WPT/DEST mode, and Davtron clock settings between flights.

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nWalkaround, Canopy Check\n12V or 24V Bus Setup"] --> B["2. Engine Start\nTrueSim Primer Active\nCold Prime / Hot Purge"]
    B --> C["3. Warm-Up & Taxi\nOil >= 100F, Lean Taxi\nDifferential Braking"]
    C --> D["4. Run-Up\n1700 RPM, Mags,\nProp Cycle 3x, Canopy Lock"]
    D --> E["5. Takeoff\nFull / Turbo Boost, 2700 RPM\nFlaps 10 deg, Rotate 75-80"]
    E --> F["6. Climb & Cruise\n120-140 KIAS Climb\nROP/LOP, O2 > 12500 ft\nG3X / AeroCruze 230"]
    F --> G["7. Descent & Approach\nSpeedbrakes <= 274 KIAS\nGear <= 140, Flaps <= 120"]
    G --> H["8. Landing\n95-100 Final, 85-90 Threshold\n70-75 Touchdown, No Float"]
    H --> I["9. Cool-Down & Shutdown\n1000 RPM Turbo Spool-Down\nCutoff Check & Securing"]
```

---

## Phase 1: Cold & Dark — Walkaround, Mechanical Safety & Electrical Prep

### Step 1.1: Exterior Walkaround & MSFS 2024 Tablet App Setup
1. **MSFS 2024 Walkaround & Static Elements:** Walk around the composite airframe (in v0.3.5+ you can walk directly onto the wing root before boarding). Independently remove **wheel chocks**, **pitot cover**, and **engine inlet plugs**, and inspect **control surfaces**, **tires** (check for visible sidewall bulging indicating low tire pressure in TrueSim), **fuel caps**, **oil access door**, and the **removable engine nacelles** if inspecting the Continental 550. *(Note: As of v0.4.6, removing chocks no longer auto-closes open inspection doors or caps — close them manually or note they auto-secure only when releasing the parking brake or starting the engine.)*
2. **TrueSim Maintenance & Fluid Check *(MSFS 2024 Tablet App)*:** Open the Maintenance page and verify **Engine Health**, **Oil Quantity** (**8 US quarts** full on IO-550-N/TSIO-550), **Magnetos**, **Hydraulic Fluid**, **Tire Pressure**, and — on Glass/StarHawk variants — **Oxygen Bottle Pressure** (verify full if climbing above 12,500 ft; marked `INOP` on non-oxygen Analog variants). Service any worn items or wash exterior dirt/bugs off the laminar-flow wing leading edges!
3. **Ground Power Unit (GPU) *(Optional)*:** For extended avionics flight-plan loading or cold-weather starts, connect the custom GPU via the **MSFS 2024 Tablet App** *or* click the **GPU plug hotspot directly inside the engine compartment**.
4. **Weight, Balance & Fuel Check *(MSFS 2024 Tablet App)*:** Verify total takeoff weight is **≤ 2,200 lb** (MTOW; Maximum Zero Fuel Weight **1,900 lb**; Baggage **≤ 75 lb** POH limit / 11 cu ft bay) and CG sits within envelope. Fuel via the Tablet's Fuel page (works from any ramp position) up to **64–66 US gallons total** (**32 US gal usable per wing tank = 64 US gal standard POH usable**; **100LL Avgas**).

> [!WARNING]
> **Keep the Laminar-Flow Wing Clean & Respect the 2,200 lb MTOW:**
> The Legacy's **Cole GC10 / GC11** natural-laminar-flow airfoil achieves its astonishing cruise speed by holding an ultra-smooth boundary layer across the forward wing skin. Heavy bug accumulation, frost, or exterior grime trips the boundary layer early into turbulence, increasing drag and raising stall speed. Likewise, because **82.5 sq ft** of wing carries **26.7 lb/sq ft** at **2,200 lb** MTOW, never fly overweight or into known icing (strictly prohibited).

### Step 1.2: Cockpit Mechanical, Fuel & Safety Setup
1. **Parking Brake *(Center Console / Lower Panel)*:** Verify **SET**.
2. **Landing Gear Selector *(Instrument Panel)*:** Verify **DOWN**.
3. **Emergency Gear Dump Valve *(Center Console / Lower Panel)*:** Verify **CLOSED** and safety-wired/stowed.
4. **Flap Switch *(Center Console / Instrument Panel)*:** Verify **UP (`0°`)**.
5. **Speedbrake Switch *(Control Stick / Instrument Panel)*:** Verify **RETRACTED**.
6. **Circuit Protection Check:**
   - **Glass & StarHawk Variants *(Right Lower Panel — Fuse Drawer)*:** Pull open the **Fuse Drawer** and verify no blown-fuse indicator LEDs are illuminated, then close securely.
   - **Analog Variants *(Circuit Breaker Subpanel)*:** Visually and physically scan all push-pull breakers — verify no **white stems** are popped out (especially `ALT MAIN` 60 A, `PRIMARY ALT FIELD`, `GEAR`, `FLAPS`, and `FUEL PUMP`).
7. **Electrical & Avionics Switches *(Instrument Panel)*:** Verify **Avionics Master**, **Air Conditioning**, **Pitot Heat**, and **Exterior Lights** are **OFF**.
8. **Engine Cooling & Induction Levers *(Lower Instrument Panel / Center Console)*:**
   - **Oil Cooler Door Lever:** **PULL OUT / FULL OPEN** (pulling opens the oil cooler door in v0.4.1+ for maximum ground cooling).
   - **Ram Air Lever:** **CLOSED / FILTERED** (never open unfiltered Ram Air on the ground — it bypasses the air filter and ingests runway grit!).
9. **Fuel Tank Selector Valve *(Center Console)*:** Rotate to the fuller wing tank — **`LEFT`** or **`RIGHT`**. *(Confirm it clicks cleanly into detent; there is NO `BOTH` position.)*
10. **Oxygen Valve *(Glass / StarHawk Center Console / Sidewall, if flying > 12,500 ft)*:** Verify pressure normal; keep cabin delivery **OFF** on the ground to conserve supply.
11. **Flight Controls & Canopy:** Check free and correct movement of the side/center control stick and rudder pedals. Leave the canopy slightly cracked for ground ventilation if hot (taxi-open permitted up to **25 KIAS**), OR lower and latch prior to engine start in cold/windy conditions.

> [!NOTE]
> **Why the Legacy Fuel Selector Has Only `LEFT`, `RIGHT`, and `OFF`:**
> The Legacy carries all its fuel in integral **wet wing tanks** (32 US gal usable per wing, 64–66 gal total capacity) equipped with internal **slosh bays** to prevent pickup unporting during slips. Because Continental's continuous-flow fuel injection circulates surplus fuel and vapor back to the active wing tank through a **vapor-return line**, joining both tanks in a "BOTH" position could pump fuel out of one wing and vent it overboard from the other. Always select **`LEFT`** or **`RIGHT`** and plan to switch tanks every **30 minutes** (use the optional **Tank Timer** gauge via the Tablet).

### Step 1.3: Electrical Power-Up & Pre-Start Checks
1. **Battery Master Switch (`BAT`):** **ON**.
2. **Alternator Switches:**
   - **Glass / StarHawk:** Switch **`ALT 1` ON** and **`ALT 2` ON** (backup/supplemental alternator armed).
   - **Analog:** Switch **`ALT` ON**.
3. **Essential Bus *(Glass / StarHawk)*:** Verify normal/armed per panel placard.
4. **Bus Voltage Check:**
   - **Glass / StarHawk (24 V System):** Verify **≥ 24.0 V** on battery (~28.0 V if GPU connected).
   - **Analog (12 V System):** Verify **≥ 12.4 V** on the 12.6 V battery indicator (green LED; ~14.0 V on GPU).
5. **Landing Gear Position Lights *(Upper Instrument Panel — Triangular Cluster)*:** Verify **3 GREEN** safe lights illuminated (nose above mains) and amber **Hydraulic Pump Running** light **OFF**.
6. **Fuel Quantity & Engine Monitor *(G3X Engine Strip or CGR-30P)*:** Confirm Left and Right tank levels match your preflight plan; confirm CGR-30P fuel-remaining/WPT-DEST setup if flying Analog.
7. **Strobe / Beacon (Nav/Strobe Switch):** Set **Beacon / Anti-Collision ON** to warn ramp personnel before cranking.

---

## Phase 2: Engine Start (Continental 550 Fuel Injection & TrueSim Priming)

Both the normally aspirated **Continental IO-550-N** and the twin-turbocharged **TSIO-550** use **continuous-flow fuel injection** (no carburetor, no carburetor heat). With Flysimware's **Primer Active** realism option enabled in the EFB (renamed from *Realistic Prime Start* in v0.4.9), TrueSim enforces realistic priming logic based on engine temperature: if you skip priming on a cold engine, the engine will crank without firing even though fuel pressure gauges read normally.

### Step 2.1: Cold Engine Start (Oil / CHT Ambient — Normal First Flight)
1. **Propeller Lever *(Center Console)*:** **FULL FORWARD** (High RPM / Fine Pitch — verify out of Feather detent on StarHawk!).
2. **Mixture Lever *(Center Console)*:** **FULL RICH** (full forward).
3. **Throttle Lever *(Center Console)*:** **OPEN ~1/4 inch** (approx. 1,000–1,200 RPM idle setting).
4. **Electric Fuel Boost Pump *(Instrument Panel — OFF / LOW / HIGH)*:**
   - Switch to **`HIGH`** for **3–5 seconds** (longer — up to **6–8 seconds** — in sub-freezing ambient temperatures) while watching **Fuel Flow** rise to **~4–6 GPH** (fuel pressure into the green) to charge the fuel manifold ("spider") and cylinders.
   - Switch Electric Fuel Boost Pump back to **`OFF`** (or **`LOW`** if high ambient heat / high density altitude).
5. **Throttle:** Retard to **1/4 inch open** (if you opened it further to prime).
6. **Propeller Area:** Visually clear outside the canopy — call *"CLEAR PROP!"*
7. **Ignition / Magneto Key or Switches *(Instrument Panel)*:** Turn to **`START`** (or engage Starter Pushbutton with `L` & `R` Mag switches ON).
   - Limit starter cranking to **10–15 seconds** maximum, followed by at least **30–60 seconds** cool-down to protect the starter motor and battery.
8. **Engine Catch & Stabilization:**
   - Immediately upon firing, release **`START`** to **`BOTH`** and smoothly adjust **Throttle** for **1,000–1,200 RPM** (note: in Flysimware v0.2.8+, the green fuel-flow range begins at **1.8 GPH** at 1,000+ RPM).
   - **CRITICAL — Oil Pressure Check:** Confirm **Oil Pressure** rises into the green (**≥ 30 PSI**; cold start up to **100 PSI** max permitted) within **30 seconds**. If zero pressure after 30 seconds, **shut down immediately** (Mixture Idle Cutoff).
   - **Disconnect GPU** (via Tablet or engine-compartment hotspot) once the engine is running smoothly and alternator charging is confirmed.

### Step 2.2: Hot Engine Start (Vapor-Lock Purge — Warm Shutdown < 90 Minutes)
On a hot-soaked Continental IO-550/TSIO-550 sitting under a tight carbon cowling, residual exhaust heat boils 100LL avgas inside the spider and steel injector lines into vapor bubbles (**vapor lock**).
1. **Mixture Lever:** **IDLE CUTOFF** (full aft).
2. **Throttle Lever:** **FULL OPEN** (or 1/2 open).
3. **Electric Fuel Boost Pump:** **`HIGH`** for **10–15 seconds** — this forces cool liquid avgas from the wing tank through the pump and vapor-return loop back to the tank, flushing vapor pockets out of the supply lines without flooding the cylinders (because Mixture is in Cutoff!).
4. **Electric Fuel Boost Pump:** **`OFF`** (or **`LOW`**).
5. **Throttle:** Set to **1/2 open**; keep **Mixture in IDLE CUTOFF**.
6. **Ignition / Starter:** Engage **`START`**. As the engine cranks and begins to sputter/catch on residual fuel, **smoothly advance Mixture toward FULL RICH** while retarding **Throttle** to catch **1,000–1,200 RPM**.

> [!CAUTION]
> **Avoid Flooded-Engine Fires & Cold Oil Pressure Spikes:**
> Never run the `HIGH` boost pump for an extended period with the **Mixture FULL RICH** and engine stopped — liquid 100LL will pool inside the intake manifold and drip down into the lower cowling, creating an immediate exhaust-pipe fire hazard on cranking. If an induction fire occurs during start: pull **Mixture IDLE CUTOFF**, **Throttle FULL OPEN**, **Fuel Boost Pump OFF**, and **continue cranking** to suck the flame back into the intake manifold before shutting down and exiting.

---

## Phase 3: After Start, Warm-Up & Differential-Braking Taxi

### Step 3.1: After Start, Avionics & Electrical Verification
1. **Alternator & Voltage Check:**
   - **Glass / StarHawk (28 V Bus):** Confirm bus voltage reads **28.0–28.5 V**, battery charge positive, and cruise-baseline load healthy (calibrated to **~19 A** without pitot heat in v0.4.1). Verify **ALT 1** is carrying the bus and **ALT 2 ACTIVE** caution is **OFF**.
   - **Analog (14 V Bus):** Confirm bus voltage reads **14.0–14.4 V** and battery indicator LED is green.
2. **Avionics Master Switch *(Instrument Panel)*:** **ON**.
   - Allow **G3X Touch / G5 / GTN 750 / GTN 750Xi / GNS 430 / Avidyne IFD5** (or dual KX-155 + AeroCruze 230) to complete boot and self-test.
   - Authenticate **Navigraph Charts** on G3X (`Cht` page) or GTN if flying IFR with electronic charts.
3. **Lean for Ground Taxi:** Pull **Mixture** smoothly aft until RPM rises slightly (~25–50 RPM) and then drops just perceptibly, then nudge slightly rich of that point (**~1–2 inches aft** at sea level; further at high-elevation fields). This prevents lead fouling of the lower spark plugs during extended ground idling!
4. **Transponder (`GTX 345` or panel unit):** Set squawk code, verify `ALT` / `GND` per airport procedures.
5. **Altimeter, Heading Bug & Comm Radios:** Obtain ATIS/AWOS, set local barometric altimeter on G3X/G5 or analog altimeter, verify standby/primary agreement, and check **Vacuum Pressure** (**4.8–5.2 in. Hg** on Analog variants).
6. **Warm-Up Target:** Hold **1,000–1,200 RPM** until **Oil Temperature reaches ≥ 100°F (38°C)** and **Oil Pressure** settles comfortably inside **30–60 PSI** before applying high run-up or takeoff power.
7. **Cabin Climate & Ventilation *(Center Console / Instrument Panel)*:** Rotate **Eyeball Vent** outer rings counterclockwise to open (clockwise to close) and aim as desired. Adjust **Cabin Heat / AC / Fan** (leave AC **OFF** for takeoff performance if climbing out heavy/hot).

> [!NOTE]
> **How Alternator 2 Works on Glass & StarHawk Variants (v0.2.8 / v0.3.1):**
> The secondary alternator (**ALT 2**) is both a **backup** and a **supplemental** alternator — it stays off if its switch is `OFF`, and illuminates the **`ALT 2 ACTIVE`** caution whenever `ALT 1` voltage drops too low. Because `ALT 2` is physically smaller, it may not cover full avionics load below **~1,900 RPM** (allowing slight battery discharge at idle), but supports the electrical bus cleanly above **1,900 RPM**.

### Step 3.2: Taxiing the Free-Castering Nosewheel
1. **Taxi Light:** **ON** (day/night ramp visibility).
2. **Parking Brake:** **RELEASE**.
3. **Brake Check:** Roll forward a few feet and immediately tap **both left and right toe brakes** to verify positive, symmetrical stopping power.
4. **Differential-Braking Technique *(Free-Castering Variants)*:**
   - The Legacy's nosewheel swivels freely like a shopping-cart caster (minimum turning radius **17 ft 5 in**).
   - Keep taxi speed conservative (**≤ 10–12 knots**). Use **gentle, brief taps** of the left or right toe brake to point the nose, rather than dragging a brake continuously (which overheats the compact composite-faired Cleveland/Matco brake pads).
   - Do **not** hold full rudder expecting low-speed nose steering on free-castering variants — propwash over the rudder only gives subtle steering help at low RPM, becoming effective above ~30–40 KIAS on the takeoff roll.
   - *(On **Steering-Enabled** variants, normal rudder-pedal/twist inputs steer the nosewheel directly.)*
5. **Canopy Taxi Limit:** In Flysimware v0.3.4+, you may taxi with the canopy slightly cracked below **25 KIAS**; above 25 KIAS slipstream forces it shut. Close and positively latch it before entering the runway!

---

## Phase 4: Engine Run-Up & Before-Takeoff Checks

Position the aircraft nose into the wind on the run-up pad, hold brakes firmly (or set Parking Brake), and confirm **Oil Temperature ≥ 100°F (38°C)**.

### Step 4.1: Engine Run-Up (1,700 RPM)
1. **Mixture Lever:** **FULL RICH** *(at high-density-altitude airports above ~4,000–5,000 ft on the NA IO-550-N, lean for peak RPM / smooth max power during run-up and note fuel flow; TSIO-550 stays FULL RICH)*.
2. **Throttle:** Advance smoothly to **1,700 RPM**.
3. **Magneto Check *(Instrument Panel)*:**
   - Switch from **`BOTH`** to **`L`**: verify RPM drop **≤ 150 RPM** (typically 50–100 RPM), engine runs smoothly. Return to **`BOTH`**.
   - Switch from **`BOTH`** to **`R`**: verify RPM drop **≤ 150 RPM** and **L–R differential ≤ 50 RPM**. Return to **`BOTH`**.
   - *(If an ignition drop is rough or excessive due to plug fouling, lean aggressively at 1,800–2,000 RPM for 20–30 seconds to burn off lead deposits, then re-test.)*
4. **Propeller Governor Check (Retuned in Flysimware v0.2.8+):**
   - At **1,700 RPM**, pull the **Propeller Lever** smoothly aft until RPM drops by **~200–300 RPM** (watch **Manifold Pressure** rise slightly and **Oil Pressure** dip briefly as blades coarsen), then smoothly push **FULL FORWARD** to recover 1,700 RPM.
   - **Cycle the propeller lever 3 times** (`3×`) to flush cold oil out of the hub and circulate warm engine oil through the governor and pitch-change piston.
   - *(StarHawk variant: stop strictly at the low-RPM governor stop during run-up — do **not** pull through the **Feather** detent on the ground!)*
5. **Idle Check:** Retard **Throttle** smoothly to **IDLE** — confirm engine idles cleanly at **650–800 RPM** without stumbling, then reset **1,000 RPM**.
6. **Engine & System Gauges:** Verify **Oil Pressure 30–60 PSI**, **Oil Temp 100°–200°F**, **CHT < 380°F**, **Bus Voltage** in green (**28 V** Glass / **14 V** Analog), and **Vacuum 4.8–5.2 in. Hg** (Analog).

### Step 4.2: Critical Before-Takeoff Checklist
1. **CANOPY — CLOSED, LATCHED & SEALED (KILLER ITEM!):**
   - Lower the forward-hinged bubble canopy completely flush onto the sill.
   - Pull the **mechanical canopy latch handle *(between the seat backs)*** firmly **DOWN** into its over-center **LOCKED** position.
   - **Inflatable Canopy Seal:** Switch **ON / INFLATE** (if equipped).
   - **Physical Push-Up Test:** Press firmly **UPWARD** on the canopy bow/frame with your hand to verify the aft latching pawls are mechanically engaged!

> [!CAUTION]
> **NEVER Skip the Physical Canopy Push-Up Test:**
> The Lancair Legacy's flush canopy sits completely flat on the fuselage sill even when **unlatched**, and activating the inflatable seal holds it down tightly enough to look and sound locked during taxi. Real-world fatal accidents (including ATSB investigation AO-2013-158) happened when pilots rolled onto the runway with the rear handle still up: at rotation, low static pressure over the curved canopy sucks it open 15°–30°, violently disrupting elevator airflow and forward visibility. If a canopy ever unlatches in flight, **fly the airplane first, slow to ~85 KIAS**, attempt to relock, and land as soon as practical.

2. **Flight Controls:** Free and correct full travel (ailerons, elevator, rudder).
3. **Flaps *(Center Console / Instrument Panel)*:** Set **10°** (two 5° clicks from `0°` — matches Flysimware's v0.4.1 runway-spawn takeoff default).
4. **Speedbrakes:** Verify **RETRACTED** (indicator off).
5. **Trim *(Center Pedestal / Stick Hat)*:**
   - **Elevator Trim:** Set **Neutral / Takeoff** mark.
   - **Rudder Trim:** Set **2°–3° RIGHT** (approx. 2–3 LEDs right on the Analog pedestal trim bar) to counter the 310+ HP P-factor and spiraling slipstream!
   - **Aileron Trim:** **Neutral**.
6. **Fuel Selector:** Verify on the **FULLER WING TANK** (`LEFT` or `RIGHT`), and start/reset your **30-minute Tank Timer**.
7. **Electric Fuel Boost Pump:** **`LOW`** (vapor suppression & backup pressure for takeoff).
8. **Engine Cooling & Induction:**
   - **Oil Cooler Door:** **OPEN** (for climb cooling).
   - **Ram Air:** **CLOSED** (filtered air until clear of runway dust/altitude climb).
9. **Autopilot / Flight Director:** Verify **OFF** (pre-select initial heading bug & assigned altitude on G3X or AeroCruze 230).
10. **Exterior Lights & Pitot Heat:** **Landing Light ON**, **Nav/Strobe ON**, **Pitot Heat ON** if entering IMC or OAT ≤ 40°F (4°C).
11. **Transponder:** **`ALT`** (Mode C / ADS-B).

---

## Phase 5: Takeoff & Initial Climb

The Lancair Legacy packs **310–350 HP** into a **2,200 lb** carbon airframe (**7.1 lb/hp** — better power-to-weight than many vintage fighters!). Acceleration is ferocious, torque/P-factor pulls strongly left, and rotation speed arrives in roughly **800–1,000 feet**.

### Step 5.1: Takeoff Roll & Rotation
1. **Line Up:** Align straight down the runway centerline so the **free-castering nosewheel** tracks straight before applying power. Hold brakes briefly only if performing a short-field takeoff.
2. **Smooth Power Application (3–4 Seconds):**
   - **Never slam the throttle open!** Advance smoothly over 3–4 seconds while feeding in steady **right rudder** (and brief right toe-brake taps below ~35 KIAS on free-castering variants until the rudder gains aerodynamic bite).
   - **Standard NA (`IO-550-N`):** **FULL THROTTLE** (ambient ~29.5–29.9 in. Hg SL), **2,700 RPM**, **Fuel Flow ~25–26.7 GPH**.
   - **Turbo (`TSIO-550`):** Smoothly advance to rated takeoff boost (**35–38 in. Hg** — do **not** overboost past panel redline!), **2,700 RPM**, **Fuel Flow ~30–34 GPH**.
3. **Engine & Airspeed Crosscheck:** Confirm green oil pressure, **2,700 RPM**, expected takeoff fuel flow, and **"Airspeed Alive"** early in the roll.
4. **Rotation ($V_R$ = 75–80 KIAS):**
   - At **75–80 KIAS** (with **10° flaps**), apply smooth, light back-pressure on the control stick — the Legacy has crisp pitch authority; avoid over-rotating, which invites a tail strike or high-AOA left wing drop.
   - Maintain centerline with right rudder as the nosewheel lifts off.

### Step 5.2: Initial Climb & Cleanup
1. **Positive Rate of Climb:** Verify positive VSI and rising altimeter, tap toe brakes momentarily if desired, and move **Landing Gear Selector → UP** (must be retracted **≤ 140 KIAS** [$V_{LO}$] — note the Legacy's **airspeed safety switch** inhibits retraction below ~80–90 KIAS, so wait until cleanly above **90 KIAS**!). Watch the **3 GREEN** lights extinguish and amber **Hydraulic Pump** light extinguish once up-pressure hits **1,000–1,200 PSI**.
2. **Accelerate & Retract Flaps:** Passing **100–110 KIAS** and safe obstacle clearance (≥ 400–500 ft AGL), retract **Flaps 10° → 0°** (two 5° steps). Expect a mild nose-down pitch trim change and rapid acceleration.
3. **Climb Profile Selection:**
   - **Obstacle Clearance ($V_X$):** **102 KIAS** (short duration only — high nose attitude limits forward visibility and cylinder cooling!).
   - **Best Rate of Climb ($V_Y$):** **120 KIAS** (**2,000–2,200+ fpm** at MTOW, up to **3,000 fpm** solo!).
   - **Recommended Cruise Climb:** **135–145 KIAS** — dramatically improves over-the-nose visibility and keeps **CHTs ≤ 380°–400°F** while still climbing at **1,200–1,600+ fpm**!
4. **Climb Power & Cleanup (≥ 1,000 ft AGL):**
   - **Power Change Order Rule:** Always **reduce Throttle (MP) FIRST, then Propeller (RPM)** when reducing power; always **advance Mixture, then Prop (RPM), then Throttle (MP)** when increasing power.
   - **Standard NA (`IO-550-N`):** Keep **Full Throttle** (29 in. Hg decaying with altitude) and **2,500–2,600 RPM** (or leave 2,700 RPM for max climb); **Mixture FULL RICH** below 5,000 ft, then lean gradually to hold target climb EGT (~1,300°F) and **CHTs < 380°–400°F**.
   - **Turbo (`TSIO-550`):** Set **30–33 in. Hg** and **2,500–2,600 RPM**, **Mixture FULL RICH** (or rich-of-peak keeping **TIT ≤ 1,550°–1,600°F** and **CHT ≤ 380°–400°F**).
   - **Electric Fuel Boost Pump:** **`OFF`** once safely established in climb (keep **`LOW`** if climbing above 12,000–15,000 ft on hot fuel to suppress vapor lock!).
   - **Ram Air:** **OPEN** once clear of runway/low-level dust to gain **+0.5 to +1.0 in. Hg** of free manifold pressure on the NA engine (verify **CLOSED** in visible moisture/icing or dusty air).
   - **Landing Light:** **OFF** passing 1,000 ft AGL (or 10,000 ft per airspace preference).

---

## Phase 6: Climb, Cruise, Engine Leaning, Oxygen & Autopilot

### Step 6.1: High-Altitude Oxygen Rules (Unpressurized Cabin!)
The Lancair Legacy is **unpressurized**. Especially in the **Turbo (`TSIO-550`)** variant cruising at **FL180–FL250**, hypoxia is silent and rapid.
- **FAR 91.211 Oxygen Thresholds:**
  - **12,500–14,000 ft MSL:** Pilot must use supplemental oxygen for any portion of flight exceeding **30 minutes**.
  - **Above 14,000 ft MSL:** Pilot must use supplemental oxygen **continuously**.
  - **Above 15,000 ft MSL:** Supplemental oxygen must be provided to **every occupant**.
- **In Flysimware (Glass & StarHawk Variants):** Open the **Oxygen Valve** passing **10,000–12,000 ft MSL** and monitor remaining bottle pressure on the panel/Tablet so you never run dry at FL220! *(Night flights: best practice is oxygen above 5,000–8,000 ft for sharp night vision.)*

### Step 6.2: Level-Off & Cruise Power / Mixture Management (ROP vs. LOP)
Level off smoothly and let the extraordinarily low-drag carbon airframe accelerate toward cruise speed **before** pulling power back (the Legacy takes 1–2 minutes to finish accelerating to full cruise TAS). Remember: stay **≤ 220 KIAS ($V_{NO}$)** in any turbulence!

1. **Adjust Oil Cooler Door:** Partially close the **Oil Cooler Door** lever as needed to maintain **Oil Temperature 170°–195°F** (never below 140°F or above 200°F steady cruise).
2. **Set Cruise Power:**
   - **Standard NA (`IO-550-N`, optimal 8,000–12,000 ft):**
     - **High-Speed Cruise (~75% Power):** **Full Throttle** (~22–23 in. Hg @ 8,000 ft), **2,500 RPM** → **235–245 KTAS** (270–282 MPH).
     - **Economy / Long-Range Cruise (~60–65% Power):** **Full Throttle** (or 20–21 in. Hg), **2,300–2,400 RPM** → **215–225 KTAS** (247–259 MPH) at **11.5–13.0 GPH** (> **1,000 NM** range with reserves!).
   - **Turbo (`TSIO-550`, optimal 16,000–25,000 ft):**
     - **High-Speed Cruise (~75% Power):** **28–31 in. Hg**, **2,500 RPM** → **280–300+ KTAS** (322–345+ MPH) at FL200–FL250 (watch **IAS stays ≤ 220 KIAS** in bumps and **≤ 274 KIAS** redline!).
     - **Economy LOP Cruise (~65% Power):** **26–28 in. Hg**, **2,400–2,500 RPM** → **260–275 KTAS** at **12.5–14.0 GPH**.
3. **Leaning the Continental 550 (Stay Out of the "Red Box"!)**
   - **Option A — Rich of Peak (ROP — Max Speed):** Slowly lean **Mixture** until the **first cylinder EGT (or TIT on Turbo) peaks**, then **enrichen 75°–100°F Rich of Peak** (approx. **15.0–18.7 GPH** NA; **17–20 GPH** Turbo). Verify **all CHTs ≤ 380°F** and **TIT ≤ 1,600°F** (redline **1,650°F**).
   - **Option B — Lean of Peak (LOP — Best Efficiency & Engine Longevity):** Because the IO-550-N and TSIO-550 have tuned, balanced fuel injection, LOP cruise cuts fuel burn ~20% for only ~5% airspeed loss while dropping CHTs dramatically! Perform the **"Big Mixture Pull"**: swiftly pull **Mixture** aft through peak straight to the lean side until you feel/hear a gentle power dip and CHTs drop, then fine-tune to **25°–50°F Lean of Peak** (typically **11.5–13.5 GPH** NA; **12.5–14.5 GPH** Turbo), verifying **all CHTs ≤ 350°–380°F** and **TIT ≤ 1,550°–1,600°F**.

> [!WARNING]
> **Respect the "Red Box" & TrueSim Turbo Mixture Logic:**
> Above ~65% power, never linger between **peak EGT and ~60°F Rich of Peak** — that "Red Box" produces maximum internal cylinder pressure (ICP), detonation risk, and punishing CHTs (> 400°F). On Flysimware's **Turbo** variants, TrueSim models high-altitude turbo mixture sensitivity: you **must** actively lean as you climb and cruise, and **never exceed 1,650°F TIT** or **460°F CHT**!

4. **Fuel Management (Every 30 Minutes):** Watch your **Tank Timer** (or CGR-30P fuel balance) and swap **Fuel Selector `LEFT` ↔ `RIGHT`** every **30 minutes** to keep wing fuel imbalance **< 5–8 US gallons** (the Legacy's short, agile wing shows lateral fuel imbalance quickly in roll trim!). Switch **LOW Boost Pump ON** briefly during tank switches at high altitude if fuel pressure flickers.

### Step 6.3: Autopilot Operation (Glass vs. Analog Suites)

#### A. Glass Cockpit & StarHawk — Working Title G3X Touch Autopilot (GFC-Style)
1. **Pre-Engage:** Trim the aircraft roughly level, verify CDI navigation source (`GPS`, `VOR1`, or `LOC`) on the **G3X Touch** / **GTN 750 / 750Xi**, and dial your target altitude on the **ALT SEL** bug.
2. **Engage:** Press **`AP`** (and **`FD`** if using Flight Director cues).
3. **Lateral Modes:**
   - **`HDG`:** Tracks selected heading bug.
   - **`NAV`:** Arms/tracks active GPS flight plan or VOR/LOC course.
   - **`APR`:** Arms lateral and vertical glideslope/glidepath guidance (ILS / RNAV LPV).
4. **Vertical Modes:**
   - **`IAS` (FLC):** Holds selected airspeed by pitching — **best mode for climbs** (set **135–140 KIAS**; autopilot protects you from stalling if power decays with altitude!).
   - **`VS`:** Holds selected vertical speed in fpm — **best mode for gentle, planned descents** (e.g., −500 to −1,000 fpm).
   - **`ALT`:** Captures and holds selected altitude automatically when armed.
   - **`LVL`:** Emergency wings-level recovery button.
5. **Control Stick CWS / Disconnect:** **Hold** the stick **CWS** button to hand-fly a pitch/roll adjustment and release to resume; **short-press** CWS to disconnect cleanly.

#### B. Analog Cockpit — BendixKing AeroCruze 230 Touchscreen Autopilot (Added in v0.4.1)
Flysimware replaced the legacy KAP 140 in v0.4.1 with the modern **BendixKing AeroCruze 230** touchscreen digital autopilot:
1. **Altitude Preselect:** Use the outer **Large Altitude Knob** (**1,000 ft** increments) and inner **Small Altitude Knob** (**100 ft** increments) — both bindable via Flysimware's EFB Hardware Bindings Manager (v0.4.4+).
2. **Engage & Modes:** Tap **`AP`** to engage. Select **`HDG`**, **`NAV`** (GPS/VOR), or **`APR`** (ILS/LPV). *(Note: On **TDS GTN 750Xi** Analog variants, `NAV`/`APR` annunciate active immediately per legacy TDS autopilot logic; on PMS50/GNS 430/IFD5/No-GPS, normal CDI capture arming applies.)*
3. **Vertical Control (`VS` / `IAS` / `PIT`):** Tap **`UP` / `DOWN`** buttons on the touchscreen (or EFB custom UP/DOWN binding) to step **Vertical Speed in 100 fpm increments** (fixed in v0.4.5), or adjust pitch/IAS reference.
4. **Level Mode (`LVL`):** Commands wings level and a **−0.1° pitch reference** (tuned in v0.4.3) for near-zero vertical speed recovery.
5. **Analog Fuel Computer (`CGR-30P`):** Press the CGR-30P selector knob on the `EST AT WPT / EST AT DEST` page and rotate to toggle between active waypoint and destination fuel/time projections (saved between flights in v0.3.6+).

---

## Phase 7: Descent & Approach — Taming a 240-Knot Slippery Wing

The Lancair Legacy's greatest engineering triumph — its razor-low parasitic drag — becomes your biggest operational challenge 60 miles from the destination. You **cannot** just chop the throttle at 10 miles out and expect the Legacy to slow down: pulling power to idle at 220 KIAS will rapidly **shock-cool** your hot aluminum cylinder heads while the slick airframe still refuses to descend below 160 KIAS!

### Step 7.1: Top of Descent (TOD) Planning & Shock-Cooling Protection
1. **Plan Early (3.5–4 NM per 1,000 ft to lose):** Because you are covering **4 to 5 nautical miles every minute**, begin descending **35–45 NM out** from 10,000 ft (or **75–90 NM out** from FL240 in the Turbo!).
2. **Keep the Engine Warm — Use the Speedbrakes!**
   - Maintain **18–22 in. Hg** (NA) or **20–24 in. Hg** (Turbo) during the cruise descent, reducing MP gradually (**~1–2 in. Hg per minute**) and keeping **CHT cooling rate ≤ 50°F per minute**.
   - **Deploy Precise Flight Speedbrakes:** Approved at **any speed below $V_{NE}$ (274 KIAS)**! Deploying speedbrakes roughly **doubles total aircraft drag** and **doubles your descent rate** (from ~500 fpm to **1,000–1,500+ fpm**) while allowing you to keep cruise-descent engine power on so the cylinders stay warm and happy!
3. **Enrichen Gradually:** As air density increases during descent, smoothly advance **Mixture** to keep EGTs/CHTs stable and prepare **FULL RICH** (or field-elevation appropriate) before entering the terminal area.
4. **Close Ram Air *(Below ~3,000 ft AGL)*:** **CLOSED** (filtered intake before dusty low-altitude air and landing).
5. **Cabin Heat / Defrost:** If descending through moist cool air, crack **Defrost** to keep canopy fog/ice at bay.

> [!TIP]
> **Speedbrake Limitation in MSFS 2024 (Flysimware v0.3.2):**
> Operate the speedbrakes via the **cockpit switch** or **Flysimware's EFB Hardware Binding** (default MSFS spoiler axes/keys are blocked). Remember to **retract speedbrakes prior to touchdown / go-around** — landing with speedbrakes deployed is permissible in calm winds to kill float, *but* leaving them out during a sudden go-around cuts your climb rate dramatically!

### Step 7.2: Approach & Traffic Pattern Configuration Schedule

Think of the Legacy's traffic pattern like a light business jet: **140 KIAS** on downwind, **110 KIAS** on base, **95–100 KIAS** on final, **85–90 KIAS** over the numbers!

| Approach Phase | Target Airspeed | Power (MP / RPM) | Speedbrakes | Landing Gear | Flaps | Key Actions & Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Cruise Descent** | **180–210 KIAS** (≤ 220 $V_{NO}$) | **18–22 in. Hg** (NA)<br>**20–24 in. Hg** (Turbo)<br>2,400–2,500 RPM | **AS REQ** (≤ 274 KIAS) | **UP** | **0°** | Enrichen gradually; keep CHT cooling ≤ 50°F/min; Ram Air CLOSED < 3,000 ft AGL |
| **Terminal / Pattern Entry** | **150–160 KIAS** | **16–18 in. Hg** / 2,500 RPM | **DEPLOY** to slow | **UP** | **0°–10°** (≤ 170 KIAS) | Complete ATIS, altimeter, fuel on fuller tank, LOW Boost Pump ON |
| **Downwind (Abeam Numbers)** | **130–140 KIAS** | **14–16 in. Hg** / 2,500 RPM | **IN** (or as req) | **DOWN** (≤ 140 KIAS) | **10°** (≤ 170 KIAS) | Confirm **3 GREEN** gear lights; trim nose-up as gear drops |
| **Base Turn** | **110–115 KIAS** | **12–15 in. Hg** / 2,600 RPM | **RETRACTED** | **DOWN (3 GREEN)** | **20°–30°** (≤ 120 KIAS) | Watch **AOA indicator** (v0.3.6 recalibrated); keep turns coordinated (no skidding!) |
| **Final Approach (1–2 NM)** | **95–100 KIAS** | **12–15 in. Hg** / **2,700 RPM** | **RETRACTED** | **DOWN (3 GREEN)** | **40° FULL** (≤ 120 KIAS) | Prop **FULL FORWARD**, Mixture **FULL RICH** (SL), GUMPS final check |
| **Short Final / Threshold** | **85–90 KIAS** | Smoothly reduce to **IDLE** | **RETRACTED** | **DOWN (3 GREEN)** | **40° FULL** | Fly centered AOA cue; do **not** drop below 85 KIAS before flare |
| **Flare & Touchdown** | **70–75 KIAS** | **IDLE** | **RETRACTED** | **DOWN (3 GREEN)** | **40° FULL** | Gently arrest sink; main wheels touch first as stall horn chirps ($V_{S0} = 56$ KIAS) |
| **Go-Around (Missed)** | **100 → 120 KIAS** | **FULL / MAX BOOST** / **2,700 RPM** | **RETRACT IMMEDIATELY** | **UP** (pos. rate) | **40° → 10° → 0°** | **Right rudder!** Retract speedbrakes first, then flaps to 10°, gear UP, flaps 0° > 105 KIAS |

### Step 7.3: Before-Landing Checklist (`G-U-M-P-S`)
1. **G — Gas:** Fuel selector on **FULLER WING TANK** (`LEFT` or `RIGHT`); Electric Fuel Boost Pump **`LOW`**.
2. **U — Undercarriage:** Slow **≤ 140 KIAS ($V_{LO}$)**, select **Gear DOWN**, confirm **3 GREEN** lights & amber hydraulic pump light **OFF** (down pressure ~600 PSI).
3. **M — Mixture:** **FULL RICH** (or set for high-elevation airport density altitude).
4. **P — Propeller & Power:** Advance **Propeller Lever FULL FORWARD** (`2,700 RPM`) on final so full thrust is instantly available for a go-around; verify **Oil Cooler OPEN**, **Ram Air CLOSED**, **Air Conditioning OFF**.
5. **S — Switches, Speedbrakes & Seatbelts:** **Landing Light ON**, **Speedbrakes RETRACTED** (unless deliberately held for steep obstacle approach), **Autopilot OFF**, seatbelts tight, canopy still locked.

> [!NOTE]
> **Emergency Landing Gear Extension (Hydraulic/Electrical Failure):**
> If the electric hydraulic pump fails to extend the gear, slow to **≤ 90 KIAS**, pull the **Gear Circuit Breaker & Relay OUT** (or Fuse Drawer on Glass), place **Gear Switch DOWN**, and open the **3-Way Gear Dump Valve** *(Center Console / Lower Panel)*. Gravity will extend the legs while excess rod-volume fluid vents cleanly back to the reservoir. Confirm **3 GREEN** lights (yaw gently if needed to snap the over-center downlocks home), then **CLOSE** the Gear Dump Valve!

---

## Phase 8: Landing Technique — High Wing Loading & Energy Discipline

The Lancair Legacy lands nothing like a floaty, low-wing-loading trainer. At **26.7 lb/sq ft** wing loading, the wing carries tremendous kinetic energy when fast — and develops a **very high sink rate** the instant you get slow behind the power curve!

### Step 8.1: Why You Fly Speed & AOA Strictly on Final
1. **Too Fast (> 100 KIAS over the fence):** Ground effect under the sleek low wing will make the Legacy float thousands of feet down the runway. Never try to force a fast Legacy onto the asphalt — pushing the nose down plants the fragile free-castering nosewheel first, triggering violent **porpoising** and potential nose-gear collapse.
2. **Too Slow (< 80 KIAS on final):** Below best-L/D with 40° flaps, induced drag skyrockets and sink rate climbs past 1,000+ fpm. Furthermore, the Cole natural-laminar-flow wing has a crisp, low-warning stall break if banked uncoordinated near the ground. **Fly 95–100 KIAS on final**, **85–90 KIAS over the threshold**, and cross-check Flysimware's recalibrated **AOA Indicator** (v0.3.6).

### Step 8.2: Step-by-Step Touchdown & Rollout
1. **Stabilized Final (95–100 KIAS, Flaps 40°):** Hold the aim point steady with pitch (airspeed) and throttle (glidepath). Keep the ball dead-center — never skid the base-to-final turn!
2. **Threshold Crossing (85–90 KIAS):** As the runway threshold passes under the nose, smoothly walk **Throttle to IDLE** while transitioning your eyes to the far end of the runway.
3. **The Round-Out & Flare:**
   - Begin a gentle, progressive flare ~10–15 ft above the asphalt.
   - As speed bleeds through **80 → 75 KIAS**, raise the nose just enough to arrest the sink rate without ballooning.
   - Hold the Legacy inches off the concrete as airspeed decays into **70–75 KIAS**; let the **main wheels kiss down first** right as the SimAcoustics stall horn gives a brief chirp.
4. **Nosewheel Lowering & Rollout:**
   - Hold slight back-pressure to keep weight off the nosewheel as speed decays through **60 → 45 KIAS**, then lower the nosewheel gently onto the runway.
   - Track centerline smoothly with **rudder** while airspeed is above ~40 KIAS, transitioning smoothly to **gentle, symmetrical toe braking** below 40 KIAS (avoid locking a tire — TrueSim models tire wear/deflation!).
   - Do **not** touch the Landing Gear switch while rolling out — wait until completely clear of the active runway!

---

## Phase 9: After Landing, Cool-Down & Shutdown

### Step 9.1: Clearing the Runway & Taxi-In
1. **Clear of Active Runway (Complete Stop):**
   - **Flaps:** Retract **40° → 0°** (visually verify flaps coming up — double-check you grabbed the Flap switch, NOT the Gear handle!).
   - **Speedbrakes:** Verify **RETRACTED**.
   - **Electric Fuel Boost Pump:** **`OFF`**.
   - **Pitot Heat:** **`OFF`**.
   - **Landing & Strobe Lights:** **`OFF`** (leave **Nav** & **Taxi** lights ON as required).
   - **Transponder:** **`STBY`** or **`GND`** per airport rules.
   - **Mixture:** **Lean aggressively for taxi** (same ~1–2 inches aft as pre-takeoff to keep plugs spotless).
   - **Oil Cooler Door:** Verify **FULL OPEN**.
   - **Canopy *(Optional below 25 KIAS)*:** May be unlatched and cracked slightly during hot-ramp taxi for ventilation.

### Step 9.2: Thermal Stabilization, Turbo Spool-Down & Diagnostic Shutdown
1. **Park & Set Parking Brake:** Align on the tiedown spot, set **Parking Brake**, and keep **Throttle at 1,000 RPM**.
2. **Turbocharger Spool-Down & Thermal Stabilization *(CRITICAL on TSIO-550!)*:**
   - **Standard NA (`IO-550-N`):** Allow **1–2 minutes** at **1,000 RPM** for CHTs and oil temp to stabilize evenly.
   - **Turbo (`TSIO-550`):** Allow **2–5 minutes** at **1,000 RPM** (or until **TIT stabilizes below ~800°–900°F** and **CHT < 350°F**). Shutting down a glowing-hot twin-turbo engine immediately cuts pressurized oil flow to the turbocharger center bearings, cooking oil into solid carbon deposits (**coking**) that destroy turbo bearings!
3. **Avionics, Climate & Non-Essential Loads:** Switch **Air Conditioning OFF**, **Avionics Master OFF**, **Exterior Lights OFF** (except Beacon until prop stops).
4. **Diagnostic Ignition ("Live Mag") Check:** At **1,000 RPM**, momentarily switch Magnetos **`BOTH` → `OFF` → `BOTH`** (a quick ½-second click). Confirm the engine momentarily cuts out cleanly, proving the magneto P-leads are grounded and the propeller will not be "hot" on the ramp!
5. **Engine Shutdown & Idle Cutoff Check:**
   - Pull **Mixture smoothly to IDLE CUTOFF** (full aft).
   - Observe a brief **25–50 RPM rise** just before the engine stops cleanly (confirming healthy idle mixture calibration).
   - Leave **Throttle** at idle; wait for the 3-blade propeller to come to a **complete stop**.
6. **Securing the Cockpit:**
   - **Magnetos / Ignition:** **`OFF`** (remove key).
   - **Beacon / Remaining Lights:** **`OFF`**.
   - **Oxygen Valve *(Glass / StarHawk)*:** **`OFF`**.
   - **Fuel Tank Selector Valve:** **`OFF`** (optional per local hangar SOP, or leave on selected tank).
   - **Alternator Switches (`ALT 1` / `ALT 2` or `ALT`) & Battery Master (`BAT`):** **`OFF`**.
   - **Canopy Seal:** **DEFLATE / OFF**; raise canopy latch handle **UP** and open the bubble canopy smoothly on its gas struts to exit.
7. **Post-Flight Securing *(MSFS 2024 Tablet App)*:** Install **wheel chocks**, **pitot cover**, and **engine inlet plugs**, inspect **TrueSim wear & oil consumption**, and wash bug splatter off the laminar-flow wings before your next mission!

---

## Quick-Reference Sheet — Lancair Legacy RG (Standard, Turbo & StarHawk)

### 1. Power & Configuration Schedule

| Flight Phase | Manifold Pressure (NA / Turbo) | Prop RPM | Mixture / Fuel Flow | Flaps / Speedbrakes | Boost Pump / Cooling | Target Airspeed |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Idle / Warm-Up / Taxi** | Idle (~10–12 in. Hg) | **1,000–1,200 RPM** | Lean for taxi (**≥ 1.8 GPH** green floor) | Flaps 0° / SB IN | Pump OFF / Oil Cooler OPEN / Ram Air CLOSED | ≤ 10–12 kt ground |
| **Engine Run-Up** | ~16–18 in. Hg | **1,700 RPM** (Prop cycle 3×) | Full Rich (lean > 5,000 ft DA NA) | Flaps 0° / SB IN | Pump OFF / Oil Cooler OPEN / Ram Air CLOSED | Stationary (brakes set) |
| **Takeoff** | **Full** (NA) / **35–38 in. Hg** (Turbo) | **2,700 RPM** | Full Rich (**25–26.7 GPH** NA / **30–34 GPH** Turbo) | **Flaps 10°** / SB IN | **LOW Boost** / Oil Cooler OPEN / Ram Air CLOSED | **$V_R$ 75–80 KIAS** |
| **Initial / Best-Rate Climb** | Full (NA) / **30–33 in. Hg** (Turbo) | **2,500–2,700 RPM** | Full Rich < 5,000 ft; lean CHT < 400°F | **Flaps 0°** / SB IN | Pump OFF (LOW > 12k hot) / Oil Cooler OPEN | **$V_Y$ 120 KIAS** (Cruise Climb **135–145 KIAS**) |
| **High-Speed Cruise (ROP)** | Full ~22–23 in. (NA @ 8k)<br>**28–31 in. Hg** (Turbo @ FL200+) | **2,500 RPM** | **75°–100°F ROP** (**15.0–18.7 GPH** NA / **17–20 GPH** Turbo) | Flaps 0° / SB IN | Pump OFF (LOW > 15k if req) / Oil Cooler Adj / Ram Air OPEN (NA) | **235–245 KTAS** (NA)<br>**280–300+ KTAS** (Turbo) |
| **Economy Cruise (LOP)** | Full ~20–21 in. (NA)<br>**26–28 in. Hg** (Turbo) | **2,300–2,500 RPM** | **25°–50°F LOP** (**11.5–13.5 GPH** NA / **12.5–14.5 GPH** Turbo) | Flaps 0° / SB IN | Pump OFF / Oil Cooler Adj / Ram Air OPEN (NA) | **215–225 KTAS** (NA)<br>**260–275 KTAS** (Turbo) |
| **Cruise Descent** | **18–22 in. Hg** (NA)<br>**20–24 in. Hg** (Turbo) | **2,400–2,500 RPM** | Enrichen smoothly; CHT cool ≤ 50°F/min | Flaps 0° / **SB AS REQ** (≤ 274 KIAS) | Pump OFF / Ram Air CLOSED < 3,000 ft AGL | **180–210 KIAS** (≤ 220 $V_{NO}$) |
| **Downwind / Base** | **12–16 in. Hg** | **2,500–2,600 RPM** | Rich for field elevation | **Gear DOWN ≤ 140**; **Flaps 10° → 30°** / SB IN | **LOW Boost** / Oil Cooler OPEN | **130–140** DW → **110–115** Base |
| **Final / Threshold / Touchdown** | **12–15 in. Hg** → **IDLE** | **2,700 RPM** (Full Fwd) | **FULL RICH** (field appropriate) | **Gear 3 GREEN**; **Flaps 40°** / SB IN | **LOW Boost** / Oil Cooler OPEN / AC OFF | **95–100** Final → **85–90** Threshold → **70–75** Touch |
| **Cool-Down & Shutdown** | Idle | **1,000 RPM** (2–5 min Turbo) | **IDLE CUTOFF** (after live-mag check) | Flaps 0° / SB IN | Pump OFF / Oil Cooler OPEN | Stationary |

---

### 2. Airspeed Limitations ($V$-Speeds at 2,200 lb MTOW)

| Symbol | Meaning | KIAS (Primary) | Statute MPH (Approx.) | Operational Notes |
| :--- | :--- | :--- | :--- | :--- |
| **$V_{NE}$** | Never Exceed Speed (Red Line) | **274 KIAS** | 315 MPH | Structural / flutter limit — never exceed in any flight condition |
| **$V_{SB}$** | Speedbrake Max Operating Speed | **274 KIAS** | 315 MPH | Deployable up to $V_{NE}$ on standard wing (175 KIAS only if tip-tank equipped) |
| **$V_{NO}$** | Max Structural Cruising (Top of Green Arc) | **220 KIAS** | 253 MPH | Yellow caution arc 220–274 KIAS (smooth air only) |
| **$V_{A}$** | Maneuvering Speed | **170 KIAS** | 196 MPH | At 2,200 lb MTOW (**158 KIAS** @ 1,900 lb; **140 KIAS** @ 1,500 lb) |
| **$V_{FE10}$** | Max Flap Speed (≤ 10° Flaps) | **170 KIAS** | 196 MPH | Approach/takeoff notch (10° = two 5° steps) |
| **$V_{LE}$** | Max Landing Gear Extended | **150 KIAS** | 173 MPH | Maximum speed with gear down & locked |
| **$V_{LO}$** | Max Landing Gear Operating | **140 KIAS** | 161 MPH | Maximum speed for extending or retracting gear (airspeed switch locks out UP < 80–90 KIAS) |
| **$V_{FE40}$** | Max Full Flaps (40°, Top of White Arc) | **120 KIAS** | 138 MPH | Maximum speed for flaps > 10° through full 40° |
| **$V_{Y}$** | Best Rate of Climb (Clean) | **120 KIAS** | 138 MPH | 2,000–2,200 fpm MTOW (use **135–145 KIAS** cruise climb for cooling & visibility) |
| **$V_{G}$** | Best Glide Speed (Clean, Low RPM / Feathered) | **120 KIAS** | 138 MPH | ~2 NM per 1,000 ft AGL (~12:1 glide; **110 KIAS** power-off gear down) |
| **$V_{X}$** | Best Angle of Climb (Clean) | **102 KIAS** | 117 MPH | Short-field obstacle clearance only — monitor CHT closely |
| **$V_{LO\text{-EMER}}$** | Emergency Gear Dump Valve Max Speed | **90 KIAS** | 104 MPH | Pull Gear CB & Relay, Gear Switch DOWN, open 3-way Dump Valve, confirm 3 GREEN |
| **$V_{R}$** | Takeoff Rotation Speed (10° Flaps) | **75–80 KIAS** | 86–92 MPH | Smooth, light stick back-pressure — avoid over-rotation |
| **$V_{S1}$** | Stall Speed — Clean (Gear & Flaps UP) | **68 KIAS** | 78 MPH | Crisp laminar-flow break at 2,200 lb MTOW |
| **$V_{S0}$** | Stall Speed — Landing (Gear DOWN, Flaps 40°) | **56 KIAS** | 65 MPH | Bottom of white arc at 2,200 lb MTOW |

---

### 3. Engine & Systems Operating Limits

| Parameter | Minimum | Normal Operating Range | Maximum / Redline Limit |
| :--- | :--- | :--- | :--- |
| **Engine RPM (IO-550-N & TSIO-550)** | 650–800 RPM (idle) | 2,300–2,550 RPM (cruise) | **2,700 RPM** (max continuous) |
| **Manifold Pressure** | — | 18–25 in. Hg (NA) / 24–31 in. Hg (Turbo) | **Ambient** (NA) / **35–38 in. Hg** (Turbo — observe gauge redline) |
| **Cylinder Head Temperature (CHT)** | 200°F (warm-up) | **320°–380°F** (rec. max cruise **380°F**) | **460°F (238°C)** short-term limit (keep climb ≤ 410°F) |
| **Turbine Inlet Temp (TIT — Turbo Only)** | — | **≤ 1,550°–1,600°F** (cruise) | **1,650°F (899°C)** absolute redline |
| **Oil Temperature** | **100°F (38°C)** min takeoff | **140°–200°F** (green 140°–190°F, yellow 200°–240°F) | **240°F (115°C)** redline |
| **Oil Pressure** | **10 PSI** (idle) | **30–60 PSI** | **100 PSI** (cold start max) |
| **Oil Capacity (Continental 550)** | 6 US qt (min dispatch) | **7–8 US qt** | **8 US qt** full sump |
| **Fuel Flow (100LL Avgas)** | **1.8 GPH** green floor (≥ 1,000 RPM) | **11.5–13.5 GPH** (LOP) / **15.0–18.7 GPH** (ROP) | **26.7 GPH** (NA) / **30–34 GPH** (Turbo takeoff) |
| **Usable Fuel Capacity** | — | **32.0 US gal / wing** (**64–66 US gal** total) | Switch `LEFT` ↔ `RIGHT` every **30 min** (no `BOTH`) |
| **Hydraulic Gear Pressure** | — | **~600 PSI** (Gear Down) / **1,000–1,200 PSI** (Gear Up) | Pump cycles automatically to maintain up-pressure |
| **Electrical Bus (Glass / StarHawk 24 V)** | **24.0 V** battery min | **28.0–28.5 V** (~19 A calibrated cruise load) | Alt 2 supplemental/backup requires **≥ 1,900 RPM** for full bus |
| **Electrical Bus (Analog 12 V)** | **12.4 V** battery min | **14.0–14.4 V** (`ALT MAIN` 60 A breaker) | White breaker stems pop out when tripped |
| **Vacuum Pressure (Analog Gyros)** | 4.5 in. Hg | **4.8–5.2 in. Hg** | 5.5 in. Hg |
| **Weight & Load Factor Limits** | 1,450–1,500 lb empty | MTOW / MLW **2,200 lb** · MZFW **1,900 lb** · Bag **75 lb** | **+4.4g / −2.2g** Flaps Up · **+2.0g / 0g** Flaps Down (< 2 s zero-G) |
| **Oxygen (Unpressurized Cabin)** | 400 PSI min usable | Required > **12,500 ft** (> 30 min), > **14,000 ft** (pilot), > **15,000 ft** (all) | Service ceiling **18,000 ft** (NA) / **FL250** (Turbo) |
