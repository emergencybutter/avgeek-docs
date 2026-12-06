# Piper PA-46-500TP M500 (Meridian) Master Flight Tutorial (Cold & Dark to Shutdown)

### Tailored for the FSReborn FSR500 (MSFS 2020 & Native MSFS 2024 Update)

The **Piper PA-46-500TP M500** (originally introduced in 2000 as the **Malibu Meridian**) is general aviation's quintessential owner-flown single-engine turboprop — often called the **"single-engine mini-King Air."** Beneath its sleek, 43-foot high-aspect-ratio PA-46 airframe sits a **Pratt & Whitney Canada PT6A-42A** free-turbine turboprop: an **850 SHP** medium-series core (the same turbine family that powers the twin-engine Beechcraft King Air 200) **flat-rated down to 500 SHP** at **2,000 RPM**, turning a **4-blade Hartzell HC-E4N-3Q** constant-speed, full-feathering, reversible propeller (or the optional **5-blade composite Hartzell** propeller). Because the engine is flat-rated by 350 SHP, it delivers full **1,313 ft-lbs** of torque all the way into the mid-twenties before becoming temperature-limited, cruising at **250–260 KTAS** up to **FL300** inside a **5.5 psid** pressurized six-seat cabin with a **Garmin G1000 NXi** flight deck and **GFC 700** autopilot.

The **FSReborn FSR500** (for MSFS 2020 and rebuilt natively for MSFS 2024 in **v1.6.5**) is a study-level simulation of the M500 built from live G1000 telemetry recorded on real-world PA-46-500TP flights. It models a custom thermodynamic PT6A-42A with genuine **hot-start damage**, progressive **Beta/Reverse propeller pitch**, **over 90 individually functional circuit breakers** that can trip in flight or during abnormal starts, a **100+ failure and persistent wear engine** (tires, brake pads, battery charge, bulbs, oil, engine health), a **custom EFB tablet** with SimBrief/Navigraph integration, animated **fuel truck, GPU, and passenger ground operations**, dynamic cabin temperature and passenger comfort physics, and — in the **native MSFS 2024 update** — **Working Title G1000 V2** with a custom M500 EIS/Weight & Balance/Trip Planner plugin, integrated checklists, a new **standby instrument**, **3D visible passengers**, **three interior themes** (white, black, grey), **4-blade and 5-blade propeller choices**, and full **walkaround mode**.

This guide walks you step-by-step from **Cold & Dark** to **Shutdown**, pairing every switch with the real-world PA-46-500TP engineering logic and FSReborn FSR500 simulation nuances.

---

## 0. Before You Fly: FSReborn FSR500 Orientation & Setup

### Primary Airspeed Units & Flat-Rated Turbine Philosophy

> [!IMPORTANT]
> **Knots Indicated Airspeed (KIAS) & The Low $V_{MO}$ Trap:** Every airspeed tape, placard, and limitation in the Piper M500 is in **KIAS**, and the M500's maximum operating airspeed **$V_{MO}$ is 188 KIAS** — noticeably lower than the 250–266 KIAS redlines of the M600 or TBM 850. At FL280, **188 KIAS** is already over **290 KTAS**, so you will never threaten the barber pole in level cruise. **During descent, however, 188 KIAS sneaks up immediately.** Plan shallow, power-controlled descents (`500–700 ft-lbs` torque, ~1,000–1,500 fpm) and keep your airspeed at **170–180 KIAS** so turbulence never nudges you into an overspeed warning.

> [!IMPORTANT]
> **Two-Lever Normal Operations (No Prop Lever!):** Unlike a King Air or Caravan, the Piper M500 has **no propeller RPM lever** on the pedestal. Its Hartzell propeller governor is permanently locked to **2,000 RPM** for all normal flight regimes. The center pedestal carries three levers from left to right:
> 1. **Manual Override (`MOR` / `MAN OVRD`) Lever (Left, Red-Guarded):** Emergency mechanical fuel valve bypassing the pneumatic Fuel Control Unit (FCU). **Must remain FULL AFT (`OFF`) for all normal starts and flights.**
> 2. **Power Lever (Center):** Controls FCU fuel scheduling from **Flight Idle** to **Max Forward**, and lifts aft over the idle gate through **Beta** (blade pitch flattening from ~19° down to 0° and -5° to -8°) into **Max Reverse**.
> 3. **Condition Lever (Right):** Combines fuel cutoff and propeller feathering into two primary detents — **`CUT-OFF / FEATHER`** (full aft) and **`RUN`** (forward).

> [!TIP]
> **FSReborn Hardware & Throttle Calibration Notes:**
> 1. **Beta & Reverse Calibration (Crucial!):** The FSR500 implements custom progressive blade-angle Beta (`+19°` → `0°` → `-5°` to `-8°`) before transitioning into full Reverse. Open the **EFB → Settings → Throttle Calibration** (or use a hardware reverse detent / `TOGGLE THROTTLE REVERSE THRUST` button on Honeycomb Bravo / Logitech quadrants, or a native reverse axis like the Thrustmaster TCA). If you jump straight from Flight Idle to Max Reverse without moving smoothly through Beta, the PT6A will surge backward aggressively.
> 2. **Circuit Breakers & State Saving:** Persistent wear parameters (tire pressure, brake pads, engine wear, hot-start damage, oil level, light bulbs, battery voltage) save automatically across flights in the EFB. Individual circuit breakers can trip during realistic failure scenarios or electrical overload — if the starter, fuel pump, or flaps refuse to respond, **check the circuit breaker panel immediately** before blaming a bug.
> 3. **MSFS 2024 Native Update (v1.6.5+):** Select your preferred **4-blade vs. 5-blade propeller** and **interior color** (White, Black, or Grey) in the MSFS 2024 aircraft configuration screen before loading. In Walkaround Mode, physically click pitot covers, prop covers, engine inlet plugs, chocks, and doors — or toggle them from the EFB Ground Services page.
> 4. **SimBrief & Navigraph:** Enter your SimBrief Alias in **EFB → Settings** and toggle **`Send SB Plan to G1000NXi`** to **YES** so your route imports straight into the G1000 flight plan (note: you still load your SID/STAR/Approach directly in the G1000 `PROC` menu, just like the real airplane). Authenticate Navigraph via QR/code in the EFB to unlock Jeppesen charts on both the tablet and the G1000 MFD.

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nWalkaround, EFB & CBs"] --> B["2. Engine Start\n13% Ng, ITT < 1000°C"]
    B --> C["3. After Start & Taxi\n200A Gen, Beta Taxi"]
    C --> D["4. Run-Up & Line-Up\nTrims, Ice & Inertial Sep"]
    D --> E["5. Takeoff & Climb\n1,313 ft-lbs, Vr 85 kt"]
    E --> F["6. Cruise FL250-FL300\n250-260 KTAS, GFC 700"]
    F --> G["7. Descent & Approach\n< 188 KIAS, Gear 168 kt"]
    G --> H["8. Landing & Rollout\nVref 85 kt, Beta/Rev"]
    H --> I["9. Cool-Down & Shutdown\n2 Min Idle, Feather"]
```

---

## Phase 1: Cold & Dark — Preflight, Safety & Electrical Setup

### Step 1.1: External Walkaround, EFB Setup & Ground Operations

1. **Walkaround / Ground Equipment:** In MSFS 2024 Walkaround Mode (or via **EFB → Ground Services**), remove the **engine inlet covers**, **exhaust plugs**, **propeller ties/covers**, **pitot tube covers**, **safety cones**, and **wheel chocks** (keep chocks in until after boarding/refueling if preferred).
2. **Maintenance & Tire/Brake Check (`EFB → Maintenance`):** Inspect **engine health**, **starter condition**, **oil level** (12 qt capacity), **battery charge** (should be ≥ 24.0 V for a crisp start), **brake pad wear**, and **tire pressures** (standard POH values: **50 psi nose**, **55 psi mains**). If you suffered a previous hot start or popped a bulb, repair it here before dispatch.
3. **Flight Plan, Payload & Refueling (`EFB → Flight Plan / Load & Fuel`):**
   - Import your SimBrief OFP via the EFB and verify your **Weight & Balance**:
     - **Max Ramp Weight:** **5,135 lb**
     - **Max Takeoff Weight (MTOW):** **5,092 lb**
     - **Max Landing Weight (MLW):** **4,850 lb**
     - **Max Zero Fuel Weight (MZFW):** **4,850 lb**
     - **Max Aft Baggage:** **100 lb**
     - **Usable Fuel Capacity:** **170 US gal (1,139 lb)** Jet-A (173 gal total; 85 gal usable per wing).
   - Call the **Fuel Truck** and **Passenger Vehicle** (SUV/limo) from the EFB if you enjoy realistic turnaround timing, or instant-load.
   - Connect the **GPU (Ground Power Unit)** via the EFB if you plan a lengthy avionics setup, or if your battery is weak in cold weather.
4. **Cabin Door:** After passengers board (visible in 3D in MSFS 2024 native!), close and latch both the lower airstair and upper clamshell door securely. Verify no `CABIN DOOR` CAS warning remains once powered up.

> [!WARNING]
> **Full Fuel vs. Full Seats Trade-Off:** At a typical equipped empty weight (~3,450–3,550 lb), filling all **170 US gal (1,139 lb)** leaves roughly **500–550 lb** of cabin payload before hitting the **5,092 lb MTOW** — enough for two or three adults plus light bags. Carrying 5–6 people means off-loading fuel to stay under both **MTOW (5,092 lb)** and **MZFW (4,850 lb)**. Also remember **MLW is 4,850 lb** (242 lb below MTOW), so on very short hops, never depart at 5,092 lb if you will burn less than 242 lb (~36 gal) before landing!

### Step 1.2: Cockpit Mechanical, Lever & Circuit Breaker Check

1. **Parking Brake:** **SET** (pulled out and locked).
2. **Circuit Breakers:** Scan both left and right sidewall breaker panels — verify **all 90+ circuit breakers are pushed IN** (no white rings exposed).
3. **Pedestal Levers:**
   - **`MOR` (Manual Override) Lever (Left):** **FULL AFT (`OFF`)** and guarded.
   - **Power Lever (Center):** **FLIGHT IDLE** (at the idle stop, NOT in Beta/Reverse).
   - **Condition Lever (Right):** **`CUT-OFF / FEATHER`** (full aft).
   - **Flap Lever:** **`0°` (UP)** — verify physical flap position matches.
4. **Landing Gear Handle:** **DOWN** (confirm before energizing electrical buses so the gear cannot inadvertently try to retract on the ramp).
5. **Inertial Separator:** **`ON` (BYPASS)** — always keep the bypass door open on the ground to shield the PT6A compressor intake screen from tarmac grit, pebbles, slush, and FOD.

> [!CAUTION]
> **Never Move the Power Lever Aft of Idle With the Engine Shut Down:** Moving the Power Lever into Beta/Reverse without hydraulic oil pressure strains the beta feedback linkage. Equally critical: confirm the **`MOR` lever is FULL AFT (`OFF`)** before starting — an open `MOR` valve dumps unmetered fuel directly into the combustor during light-off and guarantees a catastrophic **hot start (> 1,000°C ITT)**.

### Step 1.3: Electrical Power & Overhead Initialization

1. **Overhead Panel:** Verify all switches are `OFF` / `NORM` prior to battery engagement:
   - `GEN` (Starter-Generator): **OFF**
   - `ALT` (Backup Alternator): **OFF**
   - `IGNITION`: **OFF**
   - `FUEL PUMPS`: **OFF** (or **AUTO** once ready for start)
   - `BLEED AIR` / `ECS` / `AIR COND`: **OFF** (reduces electrical & pneumatic load during engine start)
   - All Ice Protection (`PITOT/STALL`, `PROP`, `WINDSHIELD`, `BOOTS`): **OFF**
2. **Battery Master:** Switch **ON** (and `EXT PWR` **ON** if GPU is connected).
3. **G1000 NXi Power-Up:**
   - Press the **`ENT`** key on the MFD to acknowledge the startup screen.
   - Check **Battery Voltage** on the EIS strip: **≥ 24.0 V** required for a battery start (28.0 V on GPU). Below 24.0 V, a sluggish starter will fail to accelerate $N_g$ briskly, driving start ITT toward redline.
   - Verify **3 GREEN** landing gear lights and no red `DOOR` CAS alert.
   - Check **Fuel Quantity** on the EIS: confirm Left and Right tanks match your flight plan and are balanced within **50 lb**.
4. **Fuel System Setup:**
   - **Fuel Tank Selector:** Confirm **`AUTO`** (Piper's automatic fuel balancer automatically alternates left and right wing tanks in flight to keep imbalance well inside the **50 lb** limit).
   - **Fuel Pumps:** Set to **`AUTO`** (or **`MAN`** during start to verify positive fuel pressure and listen for the electric boost pump hum, then confirm `AUTO` after start).
5. **Exterior Lighting:**
   - **NAV Lights:** **ON**
   - **BEACON / ANTI-COLLISION Light:** **ON** (universal ramp signal that the turbine is about to spool).
6. **Avionics & Flight Plan:**
   - Verify the SimBrief flight plan populated into the G1000 `FPL` page (or enter manually), load your departure runway/SID via `PROC`, set your initial cleared altitude in the `ALT` bug, and tune ATIS/Clearance Delivery on `COM 1`.
   - Set **Pressurization Landing Field Elevation (`LDG ELEV`)** on the MFD / pressurization controller to your destination airport elevation (or verify automatic FMS sync in G1000 NXi).

---

## Phase 2: Engine Start — Waking the PT6A-42A

### Step 2.1: Pre-Start Thermal & Mechanical Verification

Before touching the starter, check four critical items:
1. **Residual ITT:** Must be below **150°C** (ideally ambient) prior to fuel introduction. If the engine was recently shut down and ITT is still high, perform a **dry motoring run** (Condition Lever in `CUT-OFF/FEATHER`, Ignition `OFF`, Starter `ON` for 10–15 seconds) to pull cool air through the hot section.
2. **Starter Duty Cycle Ready:** Memorize the PT6A-42A starter duty cycle: **30 seconds ON / 1 minute OFF**, **30 seconds ON / 1 minute OFF**, **30 seconds ON / 30 minutes OFF**. Exceeding this in the FSR500 will overheat and blow the starter motor or trip the starter breaker!
3. **Prop Area Clear:** Visually confirm the ramp ahead of the 4-blade (or 5-blade) Hartzell prop is clear.
4. **Levers Verified:** `MOR` **FULL AFT (`OFF`)**, Power Lever **FLIGHT IDLE**, Condition Lever **`CUT-OFF / FEATHER`**.

### Step 2.2: Normal Start Sequence

1. **Ignition:** Set to **`MAN`** (Manual — ensures continuous high-energy spark from both igniter plugs throughout the start sequence).
2. **Fuel Pumps:** Confirm **`AUTO`** (or **`MAN`**) and check positive fuel flow readiness (no `FUEL PRESS` caution once cranking).
3. **Starter:** Engage **`STARTER`** to **ON** (start your mental 30-second timer!).
4. **Monitor $N_g$ Acceleration:** Watch the **$N_g$** gauge climb smoothly:
   - **Wait until $N_g$ reaches at least 13%** (13%–15% is the sweet spot — waiting a second or two past 13% ensures crisp airflow through the compressor before lighting the fire!).
   - Verify **Oil Pressure** begins to rise (or shows positive movement as the engine spools).
5. **Introduce Fuel:** Smoothly advance the **Condition Lever** from **`CUT-OFF / FEATHER`** forward to **`RUN`**.
6. **Guard the ITT Like a Hawk:**
   - Watch **Fuel Flow** jump (~90–120 pph) and listen for the soft *whoosh* of light-off within **5–10 seconds**.
   - **ITT Limit During Start:** Peak ITT normally settles around **650–850°C**, then drops back toward **550–640°C** as $N_g$ accelerates.
   - **Hard Redline:** **1,000°C for a maximum of 5 seconds**. If ITT rockets past **900°C** and shows no sign of arresting, or if $N_g$ stagnates (hung start), **immediately snap the Condition Lever back to `CUT-OFF / FEATHER`** while keeping the starter motoring for 10–15 seconds to purge raw fuel and cool the turbine!
7. **Starter Cutoff:** Once **$N_g$ passes 56%**, disengage the **`STARTER`** (or verify automatic starter cutout and confirm the `START ENGAGED` CAS extinguishes).
8. **Stabilize at Minimum Idle:**
   - **$N_g$:** Stabilizes at **63–64%** (minimum idle).
   - **ITT:** Stabilizes below **750°C** (typically **550–640°C**).
   - **$N_p$ (Prop RPM):** Unfeathers and stabilizes around **1,100–1,400 RPM** at ground idle.
   - **Oil Pressure:** Minimum **60 psig** at idle (normally 85–100+ psig; cold oil may transiently spike up to **200 psig**).
9. **Ignition:** Switch from **`MAN`** to **`OFF`** (leave `MAN` on and you will rapidly wear out the igniter plugs in the FSR500; use `AUTO` in flight during rain, icing, or takeoff/approach when desired).

> [!WARNING]
> **Why `MAN` Instead of `AUTO` for Start?** In `AUTO` ignition mode, the M500 energizes the igniters whenever torque is **≤ 275 ft-lbs** and de-energizes them above **375 ft-lbs** — designed to prevent flameouts during low-power descents in heavy rain or ice. While `AUTO` *can* light the engine on the ground, Piper POH procedure mandates **`MAN`** for starting to guarantee uninterrupted ignition voltage without relying on the torque switch, followed by switching to **`OFF`** once stabilized at 63–64% $N_g$.

> [!CAUTION]
> **FSR500 Hot-Start Lockout:** If you introduce fuel below **13% $N_g$**, start with a weak battery (< 24 V), or forget the `MOR` lever forward, ITT will spike past **1,000°C**. In the FSReborn FSR500, a hot start permanently damages the hot section — **the engine will refuse to start again** until you open the EFB Maintenance tab and pay for/perform an engine repair!

---

## Phase 3: After Start, Avionics Initialization & Taxi

### Step 3.1: Electrical Transition & Systems Online

1. **Disconnect GPU:** If External Power was used, switch `EXT PWR` **OFF** and disconnect the GPU in the EFB Ground Services page.
2. **Starter-Generator:** Switch **`GEN`** **ON**. Watch the MFD EIS bus voltage jump to **28.0 V** and generator load stabilize (charging amps will spike briefly after the battery start, then taper down below 100 A).
3. **Backup Alternator:** Switch **`ALT`** (135A belt-driven standby alternator) **ON** (remains online in standby to pick up essential buses seamlessly if the 200A starter-generator trips).
4. **Avionics & Pitot/ECS:**
   - Switch **Avionics Master** (if applicable) **ON** and verify all three G1000 displays plus the **standby instrument** are aligned with zero red Xs.
   - **Bleed Air / Environmental Control System (`ECS` / `BLEED AIR`):** Switch **ON** (select `AUTO` temperature and comfortable cabin target — roughly **21–22°C / 70–72°F**). Remember: the FSR500 simulates real cabin thermodynamics and passenger mood! Leaving the cabin baking at 35°C or freezing at 5°C will make your passengers miserable in the EFB monitor.
   - **Pressurization:** Confirm Cabin Dump / Bleed switches in **`NORM`**, Landing Elevation verified on MFD.
   - **Fuel Pumps:** Confirm **`AUTO`** and Fuel Selector **`AUTO`**.
   - **Inertial Separator:** Confirm **`ON` (BYPASS)** for taxi.
   - **Transponder:** Set `ALT` (or `GND` per airport SOP) and enter your squawk code.
5. **Remove Chocks:** Ensure wheel chocks and cones are removed via EFB Ground Services.

### Step 3.2: Taxiing in Beta Range

1. **Exterior Lights:** **TAXI Light** **ON**.
2. **Release Parking Brake:** Push/twist the parking brake handle in, and perform a gentle toe-brake check as soon as the aircraft rolls.
3. **Speed Control — Use Beta, Not Your Brakes!:**
   - At Flight Idle (`63–64% Ng`), the 500 SHP PT6A-42A spinning a 4- or 5-blade Hartzell prop generates substantial residual thrust — the M500 will quickly accelerate past 20–25 knots if you leave the Power Lever at Flight Idle.
   - **Do NOT ride the wheel brakes!** In the FSR500, riding the brakes overheats the brake pads and discs rapidly, causing severe **brake fade** and accelerated pad wear in the maintenance module.
   - Instead, gently lift the Power Lever aft over the idle detent into the **Beta range** (blade angle flattens from `+19°` toward `0°` and slightly negative). Modulating smoothly between **Flight Idle** and shallow **Beta** lets you taxi at a crisp **10–15 knots** using aerodynamic prop drag without touching the toe brakes except for tight turns and full stops.
   - Keep nosewheel steering inputs smooth and wide; check your heading bug and turn coordinator during taxi turns.

> [!TIP]
> **Why Taxi With Inertial Separator ON?** A low-slung PT6A intake sits barely a few feet above the ramp, and reverse/beta propwash kicks up gravel, grass, sand, and slush straight toward the cowling chin scoop. With the **Inertial Separator (`BYPASS`)** open, incoming air must make a tight turn to enter the compressor plenum while heavier debris shoots straight out the bypass exit duct behind the cowling.

---

## Phase 4: Engine Run-Up & Before Takeoff Checks

### Step 4.1: Flight Controls, Trims & Autopilot Pre-Flight Test

Hold short of the departure runway with the parking brake set (or firmly on toe brakes) and run a disciplined turbine before-takeoff check:

1. **Flight Controls:** Full and free movement of ailerons, elevator, and rudder — confirm correct deflection direction and no binding.
2. **Trims (Pedestal & MFD EIS):**
   - **Pitch Trim:** Set cleanly inside the **green `TO` takeoff band** on the MFD trim indicator.
   - **Rudder Trim:** Set **right rudder trim** into the green takeoff mark (crucial! A 500 SHP clockwise-turning prop generates strong P-factor and spiraling slipstream yawing left at low speed/high torque).
   - **Electric Trim & Autopilot Disconnect Test:** Exercise the yoke trim switch and press the red AP Disconnect button to confirm clean chime and disconnect.
3. **Flaps:**
   - Standard paved runway takeoff: **`0°` (UP)** (standard POH normal takeoff).
   - Short-field / soft-field takeoff: **`10°`** (reduces $V_R$ toward 80 KIAS and trims ground roll).
4. **Flight Instruments & G1000 Bugging:**
   - Confirm local altimeter (`BARO`) set on **both PFDs and Standby Instrument**.
   - **Heading Bug:** Sync to runway heading.
   - **Altitude Preselect (`ALT`):** Set to initial cleared altitude / SID top altitude.
   - **Flight Director (`FD`):** Optional — press `TO/GA` or `FD` + `HDG` + `FLC` (**125 KIAS**) ready for smooth post-takeoff engagement above 400 ft AGL.
   - **CAS Window:** Confirm **ZERO red warnings** and **ZERO unexpected amber cautions** (only advisory `INERT SEP` / `BYPASS` if currently open).

### Step 4.2: Engine, Oil, Fuel & Final Line-Up

1. **Oil Temperature:** Confirm **≥ 0°C** (ideally **> 20°C**) before applying takeoff torque, and Oil Pressure in the green (**100–135 psig** above 72% $N_g$).
2. **Fuel Balance:** Confirm Left and Right tanks within **50 lb**, Fuel Selector **`AUTO`**, Fuel Pumps **`AUTO`**.
3. **Ice Protection:**
   - **`PITOT / STALL` Heat:** **ON** (always on for flight — prevents pitot-static icing and stall-vane freeze).
   - **`IGNITION`:** Set to **`AUTO`** if departing into visible moisture, standing water, heavy rain, or icing conditions (stays **`OFF`** in dry VMC).
   - **`INERTIAL SEPARATOR`:** Keep **`ON` (BYPASS)** if runway is wet, slushy, unpaved, or if entering visible moisture below **+5°C OAT**; otherwise **`OFF` (NORM)** for maximum takeoff climb performance on dry runways (or close once clear of runway/FOD at 400–1,000 ft AGL).
   - **`PROP HEAT` / `WINDSHIELD HEAT`:** **ON** if OAT ≤ +5°C with visible moisture.
4. **Final Line-Up:**
   - **STROBE Lights:** **ON**
   - **LANDING / RECOG Lights:** **ON**
   - **Transponder:** **`ALT`** mode confirmed.

---

## Phase 5: Takeoff & Initial Climb

### Step 5.1: Takeoff Roll & Rotation

1. **Line Up & Static Power Set:** Align with the centerline, hold the brakes briefly (or begin a smooth rolling takeoff), and advance the **Power Lever smoothly** while watching the **Torque** gauge on the MFD EIS:
   - **Target Static Torque:** Set **~1,250–1,280 ft-lbs** initially — **do NOT slam the lever straight to 1,313 ft-lbs at 0 knots!** As the M500 accelerates down the runway, **ram-air recovery** into the intake naturally boosts engine torque by **30–60 ft-lbs**, bringing you cleanly up to the **1,313 ft-lbs (500 SHP)** maximum limit without over-torquing the gearbox.
   - **Verify Limits During Roll:**
     - **Torque:** **≤ 1,313 ft-lbs**
     - **$N_p$ (Prop RPM):** **2,000 RPM**
     - **ITT:** **≤ 800°C** (5-minute Takeoff limit; typically 650–730°C at sea level due to flat-rating!)
     - **$N_g$:** **≤ 101.6%**
2. **Directional Control:** Maintain centerline with smooth right rudder input (less footwork needed if you properly set right rudder trim in Phase 4).
3. **Rotation ($V_R$):**
   - At **$V_R$ = 85 KIAS** (flaps `0°` normal MTOW; **80 KIAS** with `10°` short-field flaps or light weight), apply smooth, steady back-pressure to pitch to approximately **+8° to +10° nose-up**.
   - Avoid abrupt over-rotation: the PA-46 sits long and sleek; a steady pitch rate lifts off cleanly without risking a tail strike.

> [!NOTE]
> **The 500 SHP Flat-Rating Miracle:** Because the PT6A-42A is an **850 SHP** core flat-rated to **500 SHP** (`1,313 ft-lbs × 2,000 RPM ÷ 5,252 = 500.0 SHP`), sea-level takeoff power barely stresses the hot section. On a standard day at sea level, you will hit the **1,313 ft-lbs** mechanical torque redline while ITT cruises lazily around **680–720°C** — nearly 100°C below the 800°C takeoff limit! That huge thermal reserve is why the M500 climbs out of high, hot mountain airports like Aspen or Telluride with ease.

### Step 5.2: Initial Climb & Cleanup

1. **Positive Rate & Gear Retraction:**
   - Confirm **Positive Rate of Climb** on the VSI and altimeter, with no usable runway remaining.
   - Retract the **Landing Gear (`UP`)** — **strictly below $V_{LO}$ (Retract) = 129 KIAS!**
   - *(Notice the asymmetry: you can extend the gear up to 168 KIAS, but you must retract it below **129 KIAS** to prevent airloads from binding the hydraulic gear doors and actuators.)*
2. **Flap Retraction (if `10°` used):** Above **100 KIAS** and clear of obstacles (≥ 400 ft AGL), retract flaps to **`0°` (UP)** and re-trim.
3. **Initial Climb Speeds:**
   - **$V_X$ (Best Angle of Climb / Obstacle Clearance):** **95 KIAS**
   - **$V_Y$ (Best Rate of Climb):** **125 KIAS** (delivers ~1,500–1,700 fpm at MTOW sea level; ~90 fpm stronger with the optional **5-blade Hartzell** prop!)
4. **Transition to Enroute Climb (`1,000 ft AGL`):**
   - Verify **ITT ≤ 770°C** (Max Continuous limit) — remember **800°C** is strictly limited to **5 minutes** for takeoff.
   - **Inertial Separator:** Close to **`OFF` (NORM)** once above 1,000 ft AGL and clear of precipitation/icing (watch torque rise slightly and ITT drop 20–30°C as full ram pressure returns to the compressor!).
   - **Landing / Taxi Lights:** **OFF** (passing 10,000 ft MSL, or after clearing terminal traffic per SOP).
   - Pitch smoothly for a comfortable **Cruise-Climb of 130–140 KIAS** (or hold **$V_Y$ = 125 KIAS** to reach cruise altitude quickly in thin air).

---

## Phase 6: Climb, Cruise, Fuel/Systems Management & GFC 700 Autopilot

### Step 6.1: Operating the Garmin G1000 NXi & GFC 700 Autopilot

Above **400 ft AGL** (minimum autopilot engagement height), the three-axis **Garmin GFC 700** digital autopilot takes over seamlessly:

1. **Lateral Modes:**
   - **`HDG`:** Tracks the cyan Heading Bug (press the `HDG` knob to sync to current heading).
   - **`NAV`:** Tracks active GPS (`MAGENTA`) flight plan leg or `VOR/LOC` (`GREEN`) needle (select source with the **`CDI`** softkey on the PFD).
2. **Vertical Modes:**
   - **`FLC` (Flight Level Change — Recommended for Climb):** Press `FLC`, then scroll the `NOSE UP / NOSE DN` wheel to set **125 KIAS** ($V_Y$) or **130–140 KIAS** (cruise-climb). The GFC 700 pitches to hold your exact indicated airspeed while you manage power — preventing an accidental stall as air thins out at high altitude!
   - **`VS` (Vertical Speed — Recommended for Smooth Descents):** Press `VS` and dial `-1,000` to `-1,500 fpm`, managing speed with the Power Lever to stay safely below **$V_{MO}$ = 188 KIAS**.
   - **`VNV` (VNAV):** Arm within 5 minutes of Top of Descent (with a lower altitude preselected in the `ALT` box!) to automatically capture and fly published RNAV/STAR crossing restrictions.
3. **Yaw Damper (`YD`):** Engages automatically with `AP` (or toggle independently). Keep **`YD` ON** throughout climb, cruise, and descent to damp Dutch roll and keep passengers comfortable in turbulence.
4. **M500 Safety Envelope Protection (`ESP`, `USP`, `LVL`, `EDM`):**
   - **Electronic Stability & Protection (`ESP`):** Even when hand-flying with the autopilot `OFF`, ESP passively nudges the controls back inside safe bank (±45°) and pitch limits and guards against over/underspeed excursions.
   - **Underspeed Protection (`USP`):** If airspeed decays toward stall with the autopilot engaged (e.g., if you forget to add power during a `VS` climb), the GFC 700 lowers the nose automatically to maintain a safe margin above stall — and supports **coupled go-arounds** (`TO/GA`).
   - **Blue `LVL` Button:** One press instantly engages the autopilot to roll wings level and hold zero vertical speed if you become spatially disoriented.
   - **Emergency Descent Mode (`EDM`):** In the real M500's Hypoxia Recognition System, if the pilot stops interacting at high altitude during a cabin pressurization loss, the autopilot automatically initiates a descent to a breathable altitude (~15,000 ft) and levels off.

### Step 6.2: Climbing Through the Transition & Cruise Management (FL250 – FL300)

1. **Torque-Limited → ITT-Limited Transition (~FL240–FL250):**
   - From sea level up through the low twenties, keep nudging the Power Lever forward every few thousand feet to hold **1,313 ft-lbs** (or ~1,200–1,250 ft-lbs for a gentler climb) while ITT climbs steadily.
   - Around **FL240–FL250** (lower on hot ISA+ days, higher on cold ISA− days), **ITT will reach 770°C** (Max Continuous) *before* torque reaches 1,313 ft-lbs. From this altitude up to **FL300**, you are **ITT-limited** — adjust the Power Lever to hold **750–770°C ITT** (never exceeding 770°C continuous) and let torque naturally taper down with altitude.
2. **Altimeter Standard (`FL180` in North America):** Press **`STD BARO`** on the PFD (`29.92 inHg` / `1013 hPa`) and sync the standby altimeter.
3. **Pressurization Monitoring (MFD EIS):**
   - Check the **CABIN ALT**, **DIFF ($\Delta P$)**, and **CLIMB/RATE** readout on the MFD EIS every 15 minutes.
   - Maximum normal differential pressure is **5.5 psid**:
     - At **FL250**, cabin altitude sits at a comfortable **~8,000 ft**.
     - At **FL280** (max non-RVSM altitude), cabin altitude is **~9,300 ft**.
     - At **FL300** (certified ceiling), cabin altitude is **~10,000 ft**.
   - Confirm **`CABIN DIFF`** never exceeds **5.5 psid** (safety relief opens ~5.6–5.8 psid).
4. **Level-Off & Cruise Power Schedules:**
   - **Optimal Cruise Altitudes:** **FL250 – FL280** (highest true airspeed and range efficiency without needing RVSM certification; FL290–FL300 requires RVSM approval in RVSM airspace).
   - **High-Speed Cruise:** Set Power Lever to **Max Continuous ITT (740–770°C)** or **≤ 1,313 ft-lbs** (typically **~1,000–1,150 ft-lbs** at FL280, **2,000 RPM**). Expect **250–260 KTAS** burning **~37 GPH (~248 pph)** for ~850–900 nm NBAA IFR range (up to ~1,000 nm with standard 45-min reserve).
   - **Long-Range / Economy Cruise:** Pull torque back to **~850–950 ft-lbs** (**~680–720°C ITT**). Expect **220–235 KTAS** burning **~28–31 GPH (~190–210 pph)**, stretching range cleanly past **1,000 nm**.
5. **Fuel & Icing Vigilance:**
   - **Fuel Auto-Balancer:** Verify Left and Right fuel quantities stay within **50 lb** of each other (the automatic selector switches sides periodically to maintain balance). If the auto-balancer ever trips or you select manually, switch tanks every 15–20 minutes so imbalance never reaches **50 lb**.
   - **Icing Conditions (FIKI Certified):** When entering visible moisture with **OAT ≤ +5°C**:
     1. **`INERTIAL SEPARATOR`:** **ON (BYPASS)** *(expect a modest torque drop / 20–30°C ITT rise — adjust Power Lever so ITT stays ≤ 770°C)*.
     2. **`IGNITION`:** **`AUTO`** (auto-fires if torque drops ≤ 275 ft-lbs).
     3. **`PITOT/STALL`**, **`PROP HEAT`**, **`WINDSHIELD HEAT`:** **ON**.
     4. **Pneumatic De-Ice Boots:** Cycle **`SURFACE DE-ICE`** as soon as **¼ to ½ inch** of ice accumulates on the leading edges (do not cycle prematurely on dry wings, and avoid continuous icing climbs below ~130 KIAS).
   - **FSR500 Passenger Comfort:** Check the EFB passenger monitor in cruise — keep cabin temperature pleasant and serve snacks/drinks if desired to maintain high passenger satisfaction!

---

## Phase 7: Descent & Approach

### Step 7.1: Top of Descent (TOD) & Protecting $V_{MO}$

Because the M500 has a **188 KIAS $V_{MO}$** and a slippery, high-aspect-ratio wing (10.1 aspect ratio!), it **does not like going down and slowing down at the same time**. Plan your descent conservatively:

1. **TOD Rule of Thumb:** Multiply altitude to lose (in thousands of feet) by **3** for a standard 3° descent, then **add 10–15 nm** for deceleration buffer (e.g., descending 25,000 ft → $25 \times 3 + 10 = 85 \text{ nm}$ out).
2. **Pressurization Verification:** Confirm destination **Landing Field Elevation (`LDG ELEV`)** is properly dialed in so the cabin descends smoothly at **~300–500 fpm** and arrives depressurized at field elevation prior to touchdown.
3. **Initiating Descent:**
   - Dial your target crossing/approach altitude into the `ALT` preselect.
   - Smoothly reduce the **Power Lever** to **500–700 ft-lbs** torque (never chop straight to Flight Idle from high cruise — leaving 500+ ft-lbs keeps bleed air warm for pressurization/cabin heat, prevents rapid thermal cycling of the turbine, and gives instant response if ATC levels you off).
   - Engage **`VS` (-1,000 to -1,500 fpm)** or **`VNV`**, watching the airspeed tape carefully: **target 170–180 KIAS** — keep a firm 8–18 knot buffer below **$V_{MO}$ = 188 KIAS**!
   - *(Real-world Meridian instructor mantra: **"500 pounds of torque for 1,000 feet per minute"** — smooth, pressurized, and safely inside $V_{MO}$ even in moderate bumps.)*
4. **Transition Level & Below 10,000 ft MSL:**
   - Set local **QNH / Altimeter** on both PFDs and standby instrument passing FL180 (or local transition level).
   - **Landing / Recog Lights:** **ON** passing 10,000 ft MSL.
   - **Inertial Separator:** **ON (BYPASS)** before descending through clouds/precipitation below +5°C and always **ON** prior to final approach/landing.
   - **Ignition:** **`AUTO`** when descending through rain, clouds, or icing.

### Step 7.2: Approach & Pattern Configuration Schedule

> [!IMPORTANT]
> **Configure Early — The M500 Floats If You Are Fast:** Because the M500's clean, long-span wing has low parasitic drag and the PT6A produces notable residual idle thrust, trying to shed 60 knots on a 4-mile final is a recipe for floating halfway down the runway. **Use the gear and `10°` flaps as your speedbrakes — both share an unusually generous 168 KIAS limit!**

| Segment | Torque (ft-lbs) | $N_p$ (RPM) | Configuration | Target Airspeed | Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **Enroute Descent** | **500–700** | 2,000 | Clean (Gear UP, Flaps 0°) | **170–180 KIAS** | Stay well below $V_{MO}$ (188 KIAS) |
| **Terminal / Pattern Entry** | **450–550** | 2,000 | Clean → **Flaps 10°** (< 168 KIAS) | **140 → 120 KIAS** | Level off or slow early; 168 kt $V_{FE10}$ is your best friend |
| **Downwind / FAF (~5–6 nm)** | **400–500** | 2,000 | **Gear DOWN** (< 168 KIAS), **Flaps 10°** | **120 KIAS** | Confirm **3 GREEN**; gear extension cleanly anchors the glideslope |
| **Base / Glideslope Capture** | **350–450** | 2,000 | Gear DOWN, **Flaps 20°** (< 135 KIAS) | **100–110 KIAS** | Smoothly re-trim nose-down for flap pitch change |
| **Final Approach (1,000 ft AGL)** | **250–350** | 2,000 | Gear DOWN, **Flaps 36° Full** (< 118 KIAS) | **$V_{REF}$ = 85 KIAS** | Stabilized by 500 ft AGL (VFR) / 1,000 ft AGL (IFR) |
| **Over the Threshold (50 ft)** | **~150–200 → Idle** | 2,000 | Gear DOWN, Flaps 36° | **80–85 KIAS** | Smoothly bleed power into Flight Idle in the flare |

### Step 7.3: Before Landing Checklist

Complete by the Final Approach Fix (IFR) or abeam the numbers on downwind (VFR):
1. **Landing Gear:** **DOWN** — verify **3 GREEN** lights and zero red transit light.
2. **Flaps:** **`10°`** → **`20°`** → **`36°` (Full)** as airspeed passes below `168 / 135 / 118 KIAS`.
3. **Inertial Separator:** **`ON` (BYPASS)** (protects compressor from runway debris during rollout and reverse).
4. **Fuel Selector & Pumps:** Confirm **`AUTO`** and wing balance within **50 lb**.
5. **Cabin Pressurization:** Confirm **Cabin Differential ($\Delta P$) = 0.0 psid** (fully depressurized before touchdown!).
6. **Autopilot & Yaw Damper:** Disconnect **`AP`** and **`YD`** prior to flare (or at minimums on an ILS/RNAV approach — press the red yoke disconnect button once and confirm both `AP` and `YD` clear on the PFD scoreboard).
7. **Brakes & Parking Brake:** Confirm Parking Brake **OFF** and toe pedals feel firm.
8. **Go-Around Brief:** If a missed approach is required: smoothly advance Power Lever to **≤ 1,313 ft-lbs** (watch **800°C ITT**), pitch to **+8–10°**, retract flaps immediately from `36°` → **`20°`** → **`10°`**, establish positive rate, retract **Gear UP** (< 129 KIAS), and clean up to `0°` flaps accelerating through **100–125 KIAS** ($V_Y$).

---

## Phase 8: Landing Technique & Rollout

### Step 8.1: Stabilized Final, Flare & Touchdown

> [!NOTE]
> **Why Speed Discipline Matters in the PA-46:** The M500 lands much like a crisp, responsive heavy piston single — *if* you cross the threshold on speed (**80–85 KIAS**). Arriving 10 knots fast (95+ KIAS) with that long 43-foot wing in ground effect will float you 1,500 feet down the runway. Conversely, chopping power to Flight Idle too early on short final causes the huge 4- or 5-blade propeller disk to act like a flat barn door, rapidly steepening your sink rate. **Fly the power lever all the way down to the round-out.**

1. **Final Approach (`85 KIAS`):** Hold **85 KIAS** down a 3° visual or ILS/RNAV path with **36° full flaps** and roughly **250–350 ft-lbs** of torque. Trim smoothly so yoke pressures stay light.
2. **Threshold & Flare (`80–85 KIAS`):**
   - Cross the threshold at **80–85 KIAS** (add half the gust factor up to +10 kt in gusty winds; max demonstrated crosswind is **17 kt**).
   - At **15–20 feet AGL**, begin a gentle round-out while **smoothly retarding the Power Lever to Flight Idle** — never pull past the Flight Idle stop while airborne!
   - Hold the aircraft just off the pavement as speed bleeds off, letting the **main wheels touch down first** at ~70–75 KIAS with the nose slightly elevated.
3. **Nosewheel Lowering & Beta / Reverse Rollout:**
   - Gently lower the nosewheel onto the runway (avoid slamming it down — nose gear shimmy and tire wear are modeled in the FSR500!).
   - Once all three wheels are firmly planted, lift the Power Lever aft over the gate smoothly into **Beta** (flat pitch) — for most runways over 3,500 ft, **Beta alone** slows the M500 dramatically with zero brake wear.
   - For shorter strips, pull further aft into **Reverse** (limit: **≤ 360 ft-lbs torque**, **≤ 1,900 RPM**, **≤ 770°C ITT**). Keep the wings level and track centerline with rudder.
   - **CRITICAL — Exit Reverse by 40 KIAS:** Smoothly return the Power Lever forward to **Beta / Flight Idle** as speed passes through **40 KIAS**. Leaving high reverse thrust on at slow taxi speeds blows hot exhaust gas and gravel forward into the propeller tips and engine intake!
   - Apply gentle, progressive toe braking only after aerodynamic/Beta deceleration has scrubbed off the bulk of your energy (remember: overheating the brakes in the FSR500 triggers severe fade and rapid pad wear).

> [!CAUTION]
> **NEVER Select Beta or Reverse in Flight!** Selecting Beta below Flight Idle while airborne flattens the propeller blades into a massive aerodynamic wall right ahead of the tail, causing sudden nose-down pitching, uncontrollable sink rates, and potential loss of control. The real aircraft has a mechanical gate and an amber `BETA` caution annunciator if Beta is ever triggered aloft — keep the lever strictly at or forward of Flight Idle until the main wheels are on the asphalt.

---

## Phase 9: After Landing, Cool-Down & Shutdown

### Step 9.1: Clearing the Runway

Once clear of the active runway hold-short line:
1. **Flaps:** Retract to **`0°` (UP)**.
2. **Ice Protection:** Switch **`PITOT/STALL`**, **`PROP HEAT`**, **`WINDSHIELD HEAT`**, and **`SURFACE DE-ICE`** **OFF**.
3. **Ignition:** Switch **`OFF`** (if `AUTO` was used for approach).
4. **Exterior Lights:** **`STROBE`** and **`LANDING`** **OFF**; **`TAXI`** **ON**.
5. **Inertial Separator:** Confirm **`ON` (BYPASS)** for taxi to the ramp.
6. **Transponder:** `GND` / `STBY` per local airport procedure.
7. **Taxi to Parking:** Modulate speed smoothly in **Beta** (save those brake pads!), pull onto your stand, and **SET the Parking Brake**.

### Step 9.2: Thermal Stabilization & Engine Shutdown

1. **Two-Minute Turbine Cool-Down:**
   - With Power Lever at **Ground Idle** (`63–64% Ng`) and `BLEED AIR / ECS / AIR COND` switched **OFF** (reduces load on the hot section), let the PT6A-42A idle for **at least 2 minutes** (taxi time at idle counts, provided you stabilize at the ramp for ~1 minute) until **ITT stabilizes at its lowest steady reading** (typically **< 600°C**, well below the 750°C idle limit).
   - *Why?* Shutting down a scorching hot turbine core immediately after high-power reverse or climb causes uneven thermal contraction ("coking" oil in the bearings and warping turbine tip clearances).
2. **Electrical Unload:**
   - Switch **`ALT`** (Backup Alternator) **OFF**.
   - Switch **`GEN`** (Starter-Generator) **OFF**.
   - Switch **Avionics Master** (if fitted) and **ECS/Bleed** **OFF**.
   - Switch **`FUEL PUMPS`** **OFF**.
3. **Fuel Cutoff & Propeller Feather:**
   - Move the **Condition Lever** smoothly aft to **`CUT-OFF / FEATHER`**.
   - **Watch the Propeller Stop Time:** As oil pressure dumps from the governor dome, internal counterweights and the feathering spring drive the Hartzell blades into full feather (~82°). Per the PA-46-500TP POH, **the propeller should come to a complete stop within 20 to 30 seconds** in feathered pitch.
   - Verify **ITT** drops smoothly and **$N_g$** coasts quietly down to **0%**.
4. **Securing the Aircraft:**
   - Switch **`BEACON`** **OFF** once the propeller has completely stopped.
   - Switch **`NAV`**, **`TAXI`**, and interior lights **OFF**.
   - Switch **`BATTERY MASTER`** **OFF**.
   - Open the **EFB → Ground Services**: set **Wheel Chocks**, **Safety Cones**, **Pitot/Inlet/Prop Covers**, and open the **Airstair Door** to deplane your passengers (and check their flight comfort report!).
   - Inspect **EFB → Maintenance** to review tire pressure, brake pad life, oil consumption, and engine health after your flight.

---

## Quick-Reference Sheet (Piper PA-46-500TP M500 — FSReborn FSR500)

### Power & Configuration Schedule

| Phase | Torque (ft-lbs) | $N_p$ (RPM) | ITT (°C) | $N_g$ (%) | Condition Lever | Flaps / Gear / Inertial Sep | Target Airspeed |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Ground Idle / Taxi** | ~80–150 | ~1,100–1,400 (Beta modulates) | ≤ 750 (typ. 550–640) | 63–64% min idle | **RUN** | Flaps 0° / Inertial Sep **ON (BYPASS)** | Taxi ≤ 15 kt (modulate with Beta) |
| **Takeoff (5 min max)** | **1,313 max** (set ~1,250–1,280 static for ram rise) | **2,000** | **800 max** | ≤ 101.6% | **RUN** | Flaps 0° (or 10° short-field) / Inertial Sep **ON** if wet/FOD | $V_R$ **80–85 KIAS** |
| **Initial Climb** | ≤ 1,313 | **2,000** | ≤ 770 (cont.) | ≤ 101.6% | **RUN** | Gear **UP** (< 129 KIAS) / Flaps **UP** | $V_Y$ **125 KIAS** (or $V_X$ 95 KIAS) |
| **Enroute Climb** | **1,313** (torque-limited) → **ITT-limited** above ~FL240 | **2,000** | **≤ 770** | ≤ 101.6% | **RUN** | Clean / Inertial Sep **OFF** (unless icing) | **130–140 KIAS** (125 KIAS best rate) |
| **High-Speed Cruise (FL250–FL280)** | **≤ 1,313** (typ. 1,000–1,150 @ FL280) | **2,000** | **740–770** (≤ 770 max cont.) | ~95–100% | **RUN** | Clean / Fuel Selector **AUTO** | **250–260 KTAS** (~37 GPH / ~248 pph) |
| **Economy / Long-Range Cruise** | **~850–950** | **2,000** | **~680–720** | ~90–94% | **RUN** | Clean / Fuel Selector **AUTO** | **220–235 KTAS** (~28–31 GPH / ~190–210 pph) |
| **Enroute Descent** | **500–700** | **2,000** | ~550–620 | ~80–86% | **RUN** | Clean / Inertial Sep **ON** in clouds/ice | **170–180 KIAS** (well below $V_{MO}$ 188) |
| **Initial Approach / Downwind** | **400–500** | **2,000** | ~520–580 | ~76–80% | **RUN** | Flaps **10°** (< 168 KIAS) / Gear **DOWN** (< 168 KIAS) | **120–130 KIAS** |
| **Base / Glideslope Intercept** | **350–450** | **2,000** | ~500–560 | ~74–78% | **RUN** | Flaps **20°** (< 135 KIAS) / Gear **DOWN** | **100–110 KIAS** |
| **Final Approach** | **250–350** (as req. for 3°) | **2,000** | ~480–540 | ~72–75% | **RUN** | Flaps **36° (Full)** (< 118 KIAS) / Gear **DOWN** / Inertial Sep **ON** | $V_{REF}$ **85 KIAS** (80–85 KIAS over threshold) |
| **Touchdown & Rollout** | **Flight Idle → Beta → Reverse** (≤ 360 ft-lbs rev) | **≤ 1,900** in Max Rev | ≤ 770 | Idle → ≤ 85% rev | **RUN** | Full Flaps → Retract after clearing runway | Exit Beta/Rev by **40 KIAS** to avoid FOD |
| **Cool-Down & Shutdown** | **Ground Idle** (min 2 min stabilization) | ~1,100–1,400 | **Stabilized & ≤ 750** (typ. < 600°C) | **63–64%** | **CUT-OFF/FEATHER** | Inertial Sep **ON**; prop stops in **20–30 s** | Static (Parking Brake SET / Chocks) |

### Airspeed Limitations (Primary Cockpit Unit: KIAS)

| Designation | Airspeed (KIAS) | Definition & Operational Notes |
|:--- |:--- |:--- |
| **$V_{MO}$** | **188 KIAS** | Maximum Operating Airspeed (barber pole / redline — guard closely during descents!) |
| **$V_{LE}$** | **168 KIAS** | Maximum Landing Gear Extended speed |
| **$V_{LO}$ (Extend)** | **168 KIAS** | Maximum Landing Gear Operating speed (Extension) |
| **$V_{LO}$ (Retract)** | **129 KIAS** | Maximum Landing Gear Operating speed (Retraction — lower due to hydraulic/door airloads) |
| **$V_{FE}$ (10°)** | **168 KIAS** | Maximum Flaps Extended — Approach / Takeoff (10°) |
| **$V_{FE}$ (20°)** | **135 KIAS** | Maximum Flaps Extended — Intermediate (20°) |
| **$V_{FE}$ (36° Full)** | **118 KIAS** | Maximum Flaps Extended — Full Landing Flaps (36°) |
| **$V_A$ / $V_O$** | **127 KIAS** | Design / Operating Maneuvering Speed at MTOW (5,092 lb); lower at lighter weights |
| **$V_Y$** | **125 KIAS** | Best Rate of Climb speed (clean; cruise-climb 130–140 KIAS) |
| **$V_X$** | **95 KIAS** | Best Angle of Climb speed (obstacle clearance) |
| **$V_{BG}$** | **95 KIAS** | Best Glide Speed (clean, prop feathered, MTOW) |
| **$V_R$** | **80–85 KIAS** | Rotation speed (80 KIAS light/10° flaps; 85 KIAS normal MTOW clean) |
| **$V_{REF}$** | **85 KIAS** | Reference Final Approach Speed (36° full flaps; 80–85 KIAS over threshold) |
| **$V_{S1}$** | **79 KIAS** | Stall speed, clean configuration (gear up, flaps 0°, MTOW) |
| **$V_{S0}$** | **69 KIAS** | Stall speed, landing configuration (gear down, flaps 36°, MTOW) |
| **Max Demonstrated Crosswind** | **17 kt** | Maximum demonstrated 90° crosswind component |

### Engine & Systems Operating Limits (PT6A-42A / Piper M500)

| Parameter | Minimum | Normal Operating | Maximum / Redline |
|:--- |:--- |:--- |:--- |
| **Shaft Horsepower (Flat-Rated)** | — | Up to 500 SHP (850 SHP core) | **500 SHP** |
| **Torque** | — | 0 – 1,313 ft-lbs (1,600–2,000 RPM) | **1,313 ft-lbs** (1,100 ft-lbs below 1,600 RPM) |
| **Propeller Speed ($N_p$)** | — | **2,000 RPM** (flight) | **2,000 RPM** cont. / **2,205 RPM** transient (10 s) / **1,900 RPM** max reverse |
| **Gas Generator ($N_g$)** | **13%** min for fuel intro / **63–64%** min idle | 63 – 101.6% | **101.6%** cont. / **104.1%** transient (10 s) |
| **ITT — Takeoff (5 min)** | — | 650 – 800°C | **800°C** (5 min max) |
| **ITT — Max Continuous** | — | 650 – 770°C | **770°C** |
| **ITT — Minimum Idle** | — | 520 – 650°C | **750°C** |
| **ITT — Starting** | — | Peak 650 – 850°C | **1,000°C** (5 sec max; abort immediately if trending > 1,000°C) |
| **ITT — Transient** | — | — | **850°C** (20 s) / **880°C** (5 s) |
| **Oil Pressure** | **60 psig** (idle / emergency ≤ 1,100 ft-lbs) / **85 psig** normal low | **100 – 135 psig** (above 72% $N_g$) | **200 psig** (cold start transient) |
| **Oil Temperature** | **-40°C** min start / **0°C** min takeoff | **10 – 99°C** (typ. 60–80°C) | **99°C** cont. / **104°C** transient (10 min) |
| **Starter Duty Cycle** | — | 24V DC Starter-Generator (200A gen) | **30 s ON / 1 min OFF**, **30 s ON / 1 min OFF**, **30 s ON / 30 min OFF** |
| **Electrical System** | **24.0 V** min battery for start | **28.0 V** bus (200A Gen + 135A Backup Alt) | **200 A** Starter-Gen (170 A flight limit) / **135 A** Standby Alt |
| **Usable Fuel (Jet-A / Jet-A1)** | — | **170 US gal** (173 gal total / 1,139 lb) | **50 lb** max left-to-right wing imbalance |
| **Cabin Pressurization ($\Delta P$)** | 0.0 psid | Automatic schedule (max **5.5 psid**) | **5.5 psid** normal max (relief ~5.6–5.8 psid) / **FL300** ceiling (FL280 non-RVSM) |
| **Weights** | — | MTOW **5,092 lb** / MLW **4,850 lb** / MZFW **4,850 lb** | Max Ramp **5,135 lb** / Aft Baggage **100 lb** |
| **Tire Pressure (FSR500 EFB)** | Check EFB Maintenance | Nose **50 psi** / Mains **55 psi** | Overheat/wear degrades braking in FSR500 |
