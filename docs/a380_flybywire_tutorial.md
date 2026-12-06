# Airbus A380-842 Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the FlyByWire Simulations A380X (MSFS 2020 / 2024)

Welcome to the left seat of the **Airbus A380-842** (ICAO `A388`, Wake Turbulence Category **SUPER**), powered by four **Rolls-Royce RB211 Trent 972B-84** three-shaft high-bypass turbofans—each delivering **72,000+ lbf** nominal class thrust (certified up to **356.81 kN / 80,213 lbf** static takeoff thrust flat-rated to `ISA + 10°C`, and **319.60 kN / 71,850 lbf** Maximum Continuous Thrust).

With a **79.75 m (79.8 m)** wingspan, **575-tonne** maximum takeoff weight, **22-wheel** landing gear with steerable rear body-gear axles, and an **11-tank / 323,546-liter** fuel system featuring an automated horizontal-stabilizer **Trim Tank**, the A380-842 is the largest passenger airliner ever built—and one of the most digitally sophisticated. Beneath its full-length double-deck fuselage, Airbus discarded legacy three-hydraulic-circuit plumbing in favor of a revolutionary **2H/2E architecture** (two **5,000 PSI** centralized hydraulic systems backed up by **Electro-Hydrostatic Actuators [EHAs]** and **EBHAs**), replaced legacy MCDUs with dual point-and-click **Multi-Function Displays (MFDs)** and trackball **KCCUs**, and pioneered **Onboard Airport Navigation System (OANS)** moving maps, **Brake To Vacate (BTV)**, and **Runway Overrun Prevention System (ROPS/ROW)**.

The free, open-source **FlyByWire Simulations A380X** for Microsoft Flight Simulator (2020 and 2024—including the **Native MSFS 2024 modular build** with the VRAM-saving **`No Cabin`** parallax-window variant) brings these flagship systems to life: custom Airbus Normal Law fly-by-wire, four-engine `CL / FLX-MCT / TOGA` detent logic, interactive **Electronic Checklists** on the EWD, **KCCU/MFD** FMS workflow, **Vertical Display (VD)** with **SimBridge** terrain radar, **OANS + BTV** exit selection, **soft-body dynamic wing flex**, and the **flyPadOS 3 EFB** with 4-class dynamic CG balancing, SimBrief/Navigraph sync, and GSX Pro ULD/multi-airstair integration.

This tutorial walks you from a completely **Cold & Dark** flight deck through **flyPadOS setup, MFD/FMS initialization, four-engine Trent 972B-84 start, wide-span taxi, FLEX/TOGA takeoff, managed climb and Trim-Tank cruise, energy-managed descent, stabilized approach, BTV landing rollout, and shutdown**. Every step tells you **what to click in the FlyByWire A380X cockpit** and explains **how the real A380-842 works** underneath.

---

## 0. Before You Fly: FlyByWire A380X Orientation & Setup

### Mandatory Calibration, Build Selection & Loading Rules

> [!IMPORTANT]
> **Three Non-Negotiable Setup Rules Before Powering the A380X:**
> 1. **Mandatory flyPad Throttle Detent Calibration:** Unlike conventional aircraft, Airbus thrust levers stay locked in discrete detents (`REV FULL`, `REV IDLE`, `IDLE`, `CL`, `FLX/MCT`, `TOGA`). You **must** calibrate your hardware in **flyPadOS 3 -> Settings -> Sim Options -> Calibrate** before your first flight—whether you fly with **4 levers** (e.g., dual Thrustmaster TCA), **2 levers** (e.g., single TCA or Honeycomb Bravo, mapping Levers 1+2 and 3+4), or **1 lever** (e.g., TWCS). Set your MSFS throttle axis sensitivity curves to **purely linear (0% sensitivity, 0% reactivity distortion)** first, then save detents in flyPad.
> 2. **Never Use the Default MSFS Weight & Balance Menu:** Always load passengers, ULD cargo, and fuel exclusively via **flyPadOS 3 -> Ground / Payload & Fuel** (or synced from **SimBrief** / **GSX Pro**). Using the stock MSFS slider corrupts the 11-tank distribution and breaks the 4-class dynamic Center of Gravity (`GW CG`) calculation. Also note that **SimBrief/EFB display weights in KG**, while the **A380 MFD `FUEL&LOAD` page expects metric tonnes (`1,000 kg`)**—always divide by 1,000 (e.g., `341,500 kg` = `341.5` tonnes)!
> 3. **MSFS 2024 Native Modular Build & VRAM Headroom:** Install via the **FlyByWire Installer** (the **Development** branch delivers the **Native MSFS 2024 SDK build**). If your GPU has 8–12 GB VRAM, select the **`No Cabin`** variant in the MSFS 2024 aircraft selector: it removes interior double-deck cabin geometry to save **1–2 GB of VRAM** while preserving realistic exterior depth via **parallax window textures**. For terrain radar on the ND/VD, run the companion **FlyByWire SimBridge** utility before launching the flight.

> [!TIP]
> **FlyByWire A380X Hardware, KCCU & Simulator Notes:**
> - **Four Engines, Two Reversers:** On the real A380-842—and faithfully modeled in the A380X—**only inboard Thrust Levers #2 and #3 have reverse thrust latches**. Outboard engines #1 and #4 sit at idle during reverse rollout. When calibrating a 2-lever quadrant (e.g., one TCA), bind Engine 1+2 to Axis 1 and Engine 3+4 to Axis 2 (or use FBW's 2-axis mapping in flyPad); the A380X automatically routes reverse commands exclusively to engines #2 and #3.
> - **FCU Push vs. Pull in MSFS:** In MSFS Lock/Legacy interaction mode, clicking the **upper half / UP arrow** on an FCU knob **pushes** it (*Managed Mode* — computer flies the FMS profile, dashed `---` with magenta dot), while clicking the **lower half / DOWN arrow** **pulls** it (*Selected Mode* — you override with your dialed number).
> - **KCCU Point-and-Click + Direct Keyboard:** You do not need to fumble with the 3D trackball—move your normal mouse cursor directly onto either **MFD** screen (it becomes a **yellow X with a center dot**). Click any grey input box (blue border appears), type on your physical PC keyboard, and press **`ENTER`** to confirm!
> - **OANS & BTV With or Without Navigraph:** Full airport moving-map **OANS** (at ND `ZOOM` range) requires a **Navigraph Unlimited** subscription linked in flyPad. If you do not have Navigraph Unlimited, you can still use **BTV** by selecting `ZOOM` on the ND, opening the OANS control arrow at the lower-right of the ND, switching to **`MAP DATA`**, and manually entering your desired **`BTV STOP DISTANCE`** in meters!
> - **ETACS Taxi Camera Workaround:** Because MSFS does not natively render live picture-in-picture external video onto cockpit displays, the real A380's **ETACS** (External and Taxiing Aid Camera System on the SD `VIDEO` page) is INOP; FlyByWire provides custom showcase/wingtip camera presets to check your **79.8 m** wingspan clearance on tight taxiways.
> - **A32NX Hardware Profiles:** Even though many LVars share naming conventions with the FBW A32NX, always create a **separate MSFS controller profile** for the A380X (4-engine bindings, tiller axis, and dedicated A380X throttle calibration).

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\n4 Bats, 2-4 EPUs\nAPU, ADIRS & MFD"] --> B["2. Pushback & Start\nAPU Bleed, 10s Wait\nTrent 972: 1-2 then 3-4"]
    B --> C["3. After Start & Taxi\nFlaps 2, F/CTL Check\nOANS & BWS Steering"]
    C --> D["4. Before Takeoff\nT.O CONFIG, RTO Arm\nNo Blue Memo, Lineup"]
    D --> E["5. Takeoff & Initial\n25% -> FLX/TOGA\nRotate 2-3 deg/s, CL"]
    E --> F["6. Climb & Cruise\nManaged CLB / NAV\nM0.85, Trim Tank CG"]
    F --> G["7. Descent & Approach\nTOD, VD Terrain, OANS\nBTV Exit & Flap Sched"]
    G --> H["8. Landing & Rollout\nFlare 30 ft, RETARD\nInboard Rev #2/#3, BTV"]
    H --> I["9. Cool-Down & Secure\n3-min Idle, APU/GPU\nCutoff & Cold/Dark"]
```

---

## Phase 1: Cold & Dark — Electrical Power, flyPadOS Dispatch, Overhead & MFD/FMS

On the A380-842, cockpit preparation follows a clean Airbus dark-cockpit philosophy ("lights out = normal"): **verify safe switches**, **establish dual external power and APU**, **align all three ADIRS**, **load the airplane via flyPadOS 3**, **sweep the overhead left-to-right / bottom-to-top**, and **program the FMS via the MFD**.

### Step 1.1: Preliminary Safety & Initial Power-Up
1. **Pedestal & Gear Safety Pre-Checks:**
   - **ENG MASTER 1, 2, 3, 4:** Verify **OFF**.
   - **ENG START Selector:** Verify **NORM**.
   - **Thrust Levers (1–4):** Verify **IDLE** (reverse latches on #2 & #3 stowed).
   - **Parking Brake:** Verify **ON** (or chocks confirmed set).
   - **Speedbrake Lever:** Verify **RETRACTED** (and disarmed).
   - **Flaps Lever:** Verify **0 (RETRACTED)**.
   - **Landing Gear Lever:** Verify **DOWN**.
   - **Wipers (Both):** Verify **OFF**.
2. **Connect Ground Power via flyPadOS 3:**
   - Power on the flyPad tablet, open **Ground Services**, verify **Chocks SET**, and connect **External Power Units (EPUs)**. The A380 requires **at least two EPUs** (prefer **EXT 2 & EXT 3**, or all four `EXT 1–4`) to supply the entire four-bus electrical network without load shedding.
3. **Batteries & External Power:**
   - Press **BAT 1**, **ESS BAT**, **BAT 2**, and **APU BAT** to **ON** (verify all four `OFF` lights extinguish).
   - Confirm green `AVAIL` lights on **EXT 2, EXT 3** (and **EXT 1, EXT 4** if connected), then press them **ON** (recommended sequence: `2, 3, 1, 4`).
   - All **eight interchangeable 15 × 20 cm LCDs** (PFDs, NDs, EWD, SD, and dual MFDs) initialize and complete their self-test.
   - Adjust cockpit dome/integral lighting as required.
4. **Radios & Fire Detection Test:**
   - Switch **RMP 1** and **RMP 2** **ON** (`STBY RAD NAV` OFF) and tune ATIS / Clearance Delivery.
   - On the upper overhead **FIRE Panel**, verify **APU FIRE** and **ENG 1, 2, 3, 4 FIRE** pushbuttons are **IN and GUARDED**, and all **AGENT** lights are OFF.
   - Press and hold **FIRE TEST**: confirm repetitive chime, flashing Master Warning, ECAM alerts (`ENG 1/2/3/4 FIRE`, `APU FIRE`, `MLG BAY FIRE`), red fire pushbuttons, `SQUIB`/`DISCH` agent lights, and red `FIRE` lights on the pedestal Engine Master panel.
5. **APU Start (Pratt & Whitney PW980A):**
   - Press **APU MASTER SW** to **ON**. Wait ~3 seconds for the air intake flap to open, then press **APU START** to **ON**.
   - Monitor the **SD `APU` page** automatically appearing: watch $N$ climb to **100%** and EGT stabilize, then **`AVAIL`** illuminates green on the pushbutton.
   - Keep **EXT PWR** connected during boarding in hot climates to reduce APU generator thermal load, or transfer electrical load to the two **120 kVA APU Generators** (`APU GEN A` & `B`) once `AVAIL`.

> [!NOTE]
> **Why It Matters — Variable-Frequency AC & Four-Bus Power:**
> Unlike older airliners that bolt heavy mechanical Constant-Speed Drives (CSDs) onto each engine to hold AC power at a rigid 400 Hz, the A380-842 uses four **150 kVA Variable-Frequency Generators (VFGs)** whose frequency floats smoothly between **360 Hz and 800 Hz** with engine RPM—dramatically cutting weight and mechanical failure points. Power is distributed across four AC buses (`AC 1–4`) using **aluminum power cables** instead of copper to save hundreds of kilograms across the aircraft's **530 km (330 miles)** of wiring. On the ground, **at least two 400 Hz EPUs** (`EXT 2` and `EXT 3`) or the **1,300 kW PW980A APU** (driving twin 120 kVA generators) are required to energize all buses and both avionics/galley networks.

### Step 1.2: flyPadOS 3 SimBrief Dispatch, 4-Class Payload & Fuel
1. **Generate an OFP in SimBrief** using the **`A388` (FlyByWire A380X)** airframe profile (in **KG**).
2. **Import OFP into flyPadOS 3:**
   - Enter your SimBrief username/ID in **flyPad Settings -> ATSU / AOC** (first-time setup).
   - On the **flyPad Dashboard**, click **From SimBrief** to pull your OFP route, passengers, cargo, and block fuel.
3. **Load 4-Class Payload & Check Dynamic CG:**
   - Open **flyPad -> Payload**. Notice the A380's signature **four-class Main Deck + Upper Deck** layout (First, Business, Premium Economy, Economy) plus lower-deck **ULD cargo bays** (Fwd, Aft, Bulk).
   - Click **Load from SimBrief** (or start real-time boarding / **GSX Pro Sync** for automated ULD loaders and multi-jetway / multi-airstair boarding).
   - Inspect the **dynamic CG envelope chart** on the right side of the Payload page: confirm both **ZFWCG** and **GW CG** stay safely inside the green envelope. Write down **ZFW**, **ZFWCG**, **PAX**, **Block Fuel**, and **GW CG** (you will enter `GW CG` into the FMS `THS FOR` field!).
4. **Load Fuel:**
   - Open **flyPad -> Fuel**, click **Load from SimBrief** (or enter required Block Fuel in kg), and start refueling (`Instant`, `Fast`, or `Real`—real-world hydrant refueling pumps up to 323,546 L across all 11 tanks!).
   - Verify the **SD `FUEL` page** distributes fuel symmetrically across the four **Feed Tanks (1–4)**, **Inner**, **Mid**, **Outer**, and (when heavy) **Trim Tank**.

### Step 1.3: Overhead Panel, Main Panel & Pedestal Scan
Scan cleanly **Left Column -> Center Column -> Right Column**, moving **bottom to top**:

1. **Overhead Left Column:**
   - **All White Pushbutton Lights:** Verify **OFF** (extinguished = normal/auto).
   - **PROBE & WINDOW HEAT:** Verify **AUTO** (light out).
   - **ADIRS (`IR 1`, `IR 2`, `IR 3`):** Rotate all three selectors from `OFF` to **`NAV`** immediately so the three ring-laser inertial units complete alignment while you program the MFD.
   - **FLT CTL (`PRIM 1–3`, `SEC 1–3`):** Verify all **ON** (no amber `FAULT` or white `OFF`).
2. **Overhead Center Column:**
   - **Exterior Lights:** **STROBE** to `AUTO`, **BEACON** `OFF`, **NAV** `ON`, **LOGO** as required.
   - **Signs:** **SEAT BELTS** `ON` (once refueling completes), **NO MOBILE** `AUTO`, **EMER EXIT LT** to **`ARM`**.
   - **AIR / Bleed Panel:** **APU BLEED** **ON** (only if no high-pressure ground air cart is connected—check `SD BLEED`), **X-BLEED** `AUTO`, **PACK 1 & PACK 2** `ON`, **AIR FLOW** `NORM` (auto-scales to FMS passenger count), **CKPT / CABIN** temp `PURS SEL` / as required.
   - **FUEL Panel:** Verify all wing/feed pumps **ON** (dark) and **TRIM TK FEED** in **`AUTO`**.
   - **HYD Panel:** Verify **GREEN** and **YELLOW** Engine-Driven Pump (EDP) switches all **ON** (dark) and `AUTO` leak/isolation logic unlit.
   - **MAINTENANCE Panel:** Verify all lights **OFF**.
3. **Overhead Right Column:**
   - **CARGO AIR COND:** As required.
   - **RMP 3:** **ON** (`STBY RAD NAV` OFF).
4. **Main Instrument Panel & Pedestal:**
   - **SWITCHING Panel:** All selectors (`ATT HDG`, `AIR DATA`, `FMS`) in **`NORM`**.
   - **ISIS (Integrated Standby Instrument System):** Check horizon erect, match baro QNH.
   - **LANDING GEAR GRAVITY EXT:** Verify **OFF** and guarded.
   - **ANTI-SKID (`A-SKID`):** Verify **ON**.
   - **CLOCK:** Check UTC time, reset ET/Chrono.

### Step 1.4: Programming the Next-Gen MFD / FMS & Surveillance
Move your mouse directly onto the **Captain MFD**—the cursor becomes a **yellow X with a center dot**. Click any grey field, type on your keyboard, and press **`ENTER`**.

1. **MFD Surveillance Page (`SURV`):**
   - Open the top-left page dropdown (`FMS1` -> **`SURV`** -> `CONTROLS`).
   - Click the **`SQWK`** field, type your ATC transponder code, press **`ENTER`**, and verify **XPDR `AUTO`**, **TCAS `TA/RA` + `NORM`**, all **TAWS** modes **ON**, and **WXR `AUTO` / `WX ON VD` ON / `PRED W/S` AUTO**.
2. **MFD FMS Initialization (`ACTIVE -> INIT`):**
   - Switch back to **`FMS1`** -> **`ACTIVE`** dropdown -> **`INIT`**.
   - **SimBrief Direct Import (Fast Method):** Click **`INIT REQUEST*`** (if SimBrief ID is linked in flyPad) to auto-populate route, `FLT NBR`, `FROM/TO/ALTN`, `CI`, and `CRZ FL`—or enter manually:
     - `FLT NBR` (e.g., `FBW388`), `FROM` / `TO` / `ALTN` (4-letter ICAO codes), `CI` (Cost Index from OFP, e.g., `30`–`85`), and `CRZ FL` (e.g., `370` for FL370).
   - Verify **IRS Align** position prompt if shown.
3. **Departure, En Route Airways & Arrival (`F-PLN`):**
   - Click **`DEPARTURE`** on `INIT` -> select departure **Runway**, **SID**, and **Transition** -> click **`TMPY F-PLN`** (yellow dashed route preview on ND in `PLAN` mode).
   - To enter airways manually: click the final SID waypoint -> **`AIRWAYS`** -> enter `VIA` (airway) and `TO` (waypoint) rows -> **`TMPY F-PLN`**.
   - Click the destination ICAO at the bottom of the flight plan -> **`ARRIVAL`** -> select planned **Runway**, **Approach** (e.g., `ILS`), **VIA**, and **STAR** -> **`TMPY F-PLN`**.
   - Scroll through the route on `ND PLAN` mode, clear any unwanted **`DISCONTINUITY`** (leave discontinuities immediately after `MANUAL` vector legs intact!), then click **`INSERT TMPY*`** to turn the route solid green!
4. **Navaids Check (`INIT -> NAVAIDS`):**
   - Confirm the FMS auto-tuned the departure runway ILS under `LS` (for runway-centerline `RWY` guidance on takeoff) and any SID VORs.
5. **Fuel & Load (`INIT -> FUEL&LOAD`):**
   - Enter values from your completed flyPad loadsheet in **METRIC TONNES** (divide kg by 1,000, rounded to 1 decimal):
     - **`ZFW`** (e.g., `341.5` for 341,500 kg)
     - **`ZFWCG`** (e.g., `35.1` % MAC)
     - **`BLOCK`** (total fuel in tonnes, e.g., `95.0`)
     - **`TAXI`** (typically `1.0`–`1.5` t for a four-engine taxi), **`PAX NBR`**, **`ALTN`**, and **`FINAL`** (30-min final reserve).
   - Confirm computed **`TOW`** is **≤ 575.0 t (MTOW)** and predicted **`LW`** at destination is **≤ 394.0 t (MLW)**.
6. **Takeoff Performance (`INIT -> T.O PERF`):**
   - Compute exact **`V1`, `VR`, `V2`, `FLEX TEMP`, and `FLAPS`** using the **SimBrief Takeoff Performance Calculator** (`A388` / `FLYBYWIRE A380X` profile) or flyPad performance tool (standard takeoff configuration is **CONF 2**; CONF 1+F or CONF 3 are also certified depending on runway length/weight).
   - Enter **`V1`**, **`VR`**, **`V2`**, select **`FLEX`** and enter assumed temperature (or select **`TOGA`** if runway-limited / contaminated), select **`FLAPS`** (`2` standard), set **`PACKS`** (`ON` normal) and **`ANTI-ICE`** (`OFF` or `ENG ONLY`), verify **`THR RED`** / **`ACCEL`** (typically 1,500 ft AGL), and set local **`TRANS ALT`**.
   - **`THS FOR` (Pitch Trim CG):** Read final **`GW CG`** from **flyPad -> Payload** (after boarding/refueling finishes!) and type it into **`THS FOR`** (e.g., `36.0`). The aircraft converts this CG into the green takeoff trim band on the PFD/FCTL page!
7. **Glareshield & FCU Setup:**
   - Set **Barometric QNH** (match Captain, FO, and ISIS).
   - Verify **FD (Flight Director)** is **ON** (`1FD2` on PFD), **NORTH REF** is `MAG`, and **SPD / HDG / V/S** windows show dashes (`---` managed).
   - Dial your **Initial Cleared Altitude** into the **FCU `ALT`** window (do not push/pull yet).
   - Verify **sliding cockpit windows** are **CLOSED and LOCKED**, and complete your **Takeoff Briefing**.

---

## Phase 2: Pushback & Four-Engine Trent 972B-84 Start

Unlike twinjets, starting four **Rolls-Royce Trent 972B-84** turbofans requires disciplined bleed-air choreography—the **PW980A APU** has plenty of pneumatic muscle to spin up two engines in quick succession, and Airbus FADEC/EEC logic automates the entire three-shaft start sequence.

### Step 2.1: Before Pushback & Start
1. **Disconnect Ground Power & Carts:**
   - Verify **APU** is running (`AVAIL`) and **APU BLEED** is **ON**.
   - Deselect **EXT PWR 1–4** on the overhead (confirm `AVAIL` returns), then disconnect all EPUs, jetways/airstairs, baggage/ULD loaders, and LP air carts via **flyPad -> Ground Services** (or GSX Pro).
2. **Cabin & Doors Verification:**
   - Check the **SD `DOOR` page**: verify all **16 passenger doors** (Main & Upper Deck) and **3 cargo doors** are **CLOSED** and slides **ARMED**.
   - Switch **BEACON** light **ON**.
3. **Electronic Before Start Checklist:**
   - Press **`C/L`** on the **ECAM Control Panel (ECP)** to summon the interactive **Before Start Checklist** on the EWD.
   - Notice that sensed items (like Beacon, Doors, Thrust Levers Idle) auto-check in green! Use ECP **`UP`/`DOWN`** and the **checkmark** button to clear remaining items until `CHECKLIST COMPLETE`.
4. **Pushback:**
   - Obtain ATC pushback and start clearance.
   - Connect the pushback tug via **flyPad -> Ground Services -> Call Tug** (or GSX Pro), confirm **Parking Brake OFF** when tug is attached (`NW STRG DISC` memo appears in amber/green on EWD), and push onto the taxiway.

### Step 2.2: Starting Engines 1 & 2, Then 3 & 4
1. **Set Ignition Mode:**
   - Rotate **ENG START** selector from `NORM` to **`IGN START`**.
   - The **SD `ENG` page** automatically appears, showing all four engines' `THR`, $N_1$, **EGT**, $N_2$, $N_3$, Fuel Flow, and Oil Pressure.
   - **Wait 10 seconds** before moving any Engine Master switch so the dual-channel EECs complete their pre-start internal valve and pressure self-tests.
2. **Start Engines 1 & 2 (Simultaneous Pair):**
   - Announce *"Starting Engines 1 and 2"* and flip **ENG MASTER 1** then **ENG MASTER 2** to **ON**.
   - Watch the pneumatic starter spin the **IP spool ($N_2$)** first (on Rolls-Royce three-shaft engines, the starter drives the IP gearbox!), followed by $N_3$ (HP) and the giant 2.95 m fan ($N_1$).
   - Verify **Oil Pressure** rises into the green (**≥ 25 PSI** minimum; normal 40–90 PSI), fuel ignites smoothly, **EGT** rises cleanly well below the **700°C ground-start limit**, starter cuts out around **58.4% $N_2$**, and **`AVAIL`** illuminates green on both engines.
   - Confirm stabilized ground idle parameters on **SD `ENG`**:
     - `THR`: **~4.2%** | **$N_1$**: **~21%** | **EGT**: **~367°C** | **$N_2$**: **~63.8%** | **$N_3$**: **~63.1%** | **FF**: **~670 kg/h** per engine.
3. **Start Engines 3 & 4 (Simultaneous Pair):**
   - Announce *"Starting Engines 3 and 4"* and flip **ENG MASTER 3** then **ENG MASTER 4** to **ON**.
   - Monitor $N_2$, $N_3$, $N_1$, Oil Pressure, and EGT (< **700°C**) until both show green **`AVAIL`** and stabilize at identical idle parameters.

> [!WARNING]
> **Three-Shaft Starter & Tailwind Caveats:**
> - **Starter Duty Cycle:** On the real Trent 972B-84, starter engagement is inhibited if **$N_2 > 25\%$** (never re-engage a starter on a fast-spinning IP spool!). Allow a 1-minute cooldown per minute of cranking after an aborted start, up to 3 cycles of 5 minutes max.
> - **Tailwind Starts:** High tailwinds (> **25 kt**) blowing up the tailpipe can cause negative fan windmilling and hot starts—reposition the nose into the wind before cranking.
> - **Two-Engine Taxi Option:** On long congested taxiways, airlines sometimes start only symmetrical pairs (**ENG 2 & 3**—preferred in tight turns to reduce outboard FOD ingestion—or **ENG 1 & 4**), delaying the remaining two starts and the `AFTER START` checklist until approaching the runway. Remember to allow at least **3–5 minutes of warm-up** after starting cold engines (> 90 min shutdown) before applying takeoff power!

---

## Phase 3: After Start, Flight Controls Check & Wide-Span Taxi

With four **150 kVA VFGs** online and both **5,000 PSI** hydraulic circuits pressurized (**Engines 1 & 2 -> GREEN**, **Engines 3 & 4 -> YELLOW**), you are ready to clean up the APU, set takeoff configuration, test all 20+ primary control surfaces, and steer 575 tonnes onto the taxiway.

### Step 3.1: After Start Flow
1. **ENG START Selector:** Rotate back to **`NORM`**.
2. **APU Bleed & APU Shutdown:**
   - Switch **APU BLEED** **OFF** (engine IP/HP bleeds take over `PACK 1 & 2`).
   - Switch **ENG ANTI-ICE (1–4)** **ON** if OAT ≤ **10°C** with visible moisture, fog, rain, or standing water/slush/snow on the taxiway (note: Engine Anti-Ice raises ground idle thrust!).
   - Switch **APU MASTER SW** **OFF** (APU runs a brief cool-down cycle automatically before shutting down).
3. **Configuration:**
   - **GROUND SPOILERS:** Pull up to **ARM**.
   - **RUDDER TRIM:** Verify **`0.0`**.
   - **FLAPS:** Move Flap Lever to your calculated takeoff setting (**`2`** standard -> confirms `CONF 2` on PFD/EWD).
   - **PITCH TRIM:** Verify the **THS pitch trim** on the PFD/FCTL aligns inside the green takeoff band matching your `THS FOR` CG entry (adjust via the pedestal `PITCH TRIM` rocker switches if needed).
4. **ECAM Status & Disconnect Tug:**
   - Press **`STS`** on the ECP to confirm `NORMAL` (no unexpected INOP systems).
   - Release the pushback tug in **flyPad -> Ground Services** (or GSX) and confirm **`NW STRG DISC`** disappears from the EWD.
5. **Flight Controls Check:**
   - Open the **SD `F/CTL` page** (or it auto-displays on stick movement).
   - Hold the sidestick gently to each stop long enough for the 5,000 PSI hydraulic actuators to reach full travel: **Full Up -> Full Down -> Neutral -> Full Left -> Full Right -> Neutral** (watch all four elevators, six ailerons—inboard, mid, outboard per wing—and roll spoilers respond smoothly!).
   - Press and hold the **`PEDAL DISC`** button on the steering tiller (to avoid wrenching the nosewheel while stationary), then press **Full Left Rudder -> Full Right Rudder -> Neutral** (watch both upper and lower rudder panels deflect).
6. **Electronic After Start Checklist:** Press **`C/L`** on the ECP and complete the **After Start Checklist**.

### Step 3.2: Taxiing a 79.8-Meter Giant
1. **OANS & Lights:**
   - Rotate the **ND Range selector** all the way counter-clockwise to **`ZOOM`** to activate the **Onboard Airport Navigation System (OANS)** airport moving map (requires Navigraph Unlimited; displays taxiways, gates, and **Approaching Runway Advisories** whenever ground speed is < 40 kt and a runway enters the 7-second projected wingspan box!).
   - Switch **NOSE** light to **`TAXI`** and **RWY TURN OFF** lights **ON**.
2. **Release Brakes & Breakaway Thrust:**
   - Obtain ATC taxi clearance (verify you are assigned **Code F** A380-approved taxiways!).
   - Release **Parking Brake**. At light-to-medium weights, idle thrust may start the aircraft rolling; at heavy weights or uphill slopes, smoothly nudge thrust to **no more than ~10% `THR`**. If extra thrust is needed for a tight breakaway turn, favor **inboard engines #2 & #3** (or symmetrical minimal power) so outboard #1/#4 blast does not damage taxiway edge signs or ingest shoulder FOD!
   - Smoothly tap the toe brakes straight ahead to verify **Brakes Check** (pressure rises, aircraft decelerates cleanly; never perform a brake check mid-turn).
3. **Steering, Centerline & Body Wheel Steering (BWS) Technique:**
   - **Taxi Speed Limits:** **10–20 kt** on straight taxiways; **8–10 kt** in sharp turns. If speed creeps above 20 kt, brake smoothly back down to 10 kt and release—never "ride" the carbon brakes continuously, as carbon brakes wear by *number of applications* and heat up rapidly!
   - **Centerline Sight Picture:** Keep the painted yellow taxiway centerline aligned with the **vertical grey post between your PFD and ND**.
   - **Over-Steering Long-Wheelbase Turns:** Because you sit high and far ahead of the **22-wheel** main gear—and the **rear axles of both 6-wheel Body Landing Gear bogies automatically steer via Yellow-hydraulic Body Wheel Steering (BWS)** proportional to your ±70° tiller angle—keep the nosewheel **slightly past ("over-steered" beyond) the painted yellow turn line** so the wide wing bogies stay safely on the concrete! Use an external wingtip view to check clearance past terminals and aircraft.

> [!NOTE]
> **Why It Matters — 22 Wheels, 16 Brakes & Body Wheel Steering:**
> A 575-tonne airliner would crush ordinary runways if it sat on a standard 10-wheel undercarriage. Airbus spread the A380's weight across **five gear struts and 22 wheels**: a 2-wheel **Nose Gear** (Green hyd), two 4-wheel **Wing Gear** bogies (Green hyd, all 8 wheels braked), and two massive 6-wheel **Body Gear** bogies (Yellow hyd, forward 4 wheels per bogie = 8 wheels braked, totaling **16 carbon brakes**). That spreads ground footprint pressure so gently that the A380 lands on standard **Boeing 747 runways without pavement reinforcement**. Even better, whenever the tiller cranks tight at the gate, **BWS** pivots the rear axle of each 6-wheel body truck in the opposite direction so the tires roll around the arc instead of scrubbing rubber off the asphalt!

---

## Phase 4: Before Takeoff & Line-Up

At the runway holding point, complete the Taxi/Before Takeoff verification and verify the A380's signature **`T.O MEMO`** is completely free of blue lines.

### Step 4.1: Before Takeoff Verification
1. **Confirm FMS & FCU Data:**
   - Verify assigned runway, SID, `V1 / VR / V2`, `FLEX` temperature, and **FCU Initial Cleared Altitude** match your latest ATC clearance.
   - Verify **FD ON**, **PFD/ND** clean (no amber flags), and **Brake Temps** on **SD `WHEEL`** are **< 300°C** (never take off with brake temperatures above 300°C!).
2. **Arm Systems & Press `T.O CONFIG`:**
   - **GROUND SPOILERS:** Confirm **ARMED**.
   - **FLAPS:** Confirm **T.O** setting (`CONF 2` standard).
   - **AUTOBRAKE:** Rotate/press selector to **`RTO`** (Rejected Takeoff—automatically commands maximum braking if takeoff is aborted above 72 kt).
   - **CABIN READY:** Verify cabin crew ready (in FBW A380X, press **`ALL`** / **`CABIN`** call button or confirm `CABIN READY` green on EWD).
   - Press **`T.O CONFIG`** pushbutton on the ECP: verify the **EWD `T.O MEMO`** shows **ALL GREEN (ZERO BLUE LINES)**:
     - `AUTO BRK... RTO`
     - `SIGNS... ON`
     - `SPLRS... ARM`
     - `FLAPS... T.O`
     - `T.O CONFIG... NORMAL`
3. **Electronic Before Takeoff Checklist (Down to the Line):** Complete via ECP `C/L`.

### Step 4.2: Line-Up Flow
Once cleared by Tower to **Line Up and Wait** or **Cleared for Takeoff** (remember to append **"Super"** to your callsign on initial ATC contact so controllers enforce **5–8 NM SUPER wake turbulence separation** behind you!):
1. **Exterior Lights:** **STROBE** `ON`, **LANDING** lights `ON`, **NOSE** light to **`T.O`**, **RWY TURN OFF** `ON`.
2. **Packs:** Keep **PACK 1 & 2 ON** (unless performance calculation specifically calls for Packs OFF / APU Bleed).
3. **ND / EFIS Setup:**
   - Switch **ND Range** out of `ZOOM` (OANS) to **10 NM or 20 NM** (`ARC` mode) so you see the departure runway and first SID waypoint.
   - Enable **`TRAF`** (TCAS traffic) and **`TERR`** (SimBridge Terrain Radar on the Pilot Monitoring ND/VD).
4. **TCAS *(MFD `SURV`)*:** Confirm **`TA/RA`** active.
5. **Sliding Table:** Stowed.
6. **Before Takeoff Checklist (Below the Line):** Complete via ECP `C/L`.
7. Visually verify the final approach path is clear, release brakes, roll smoothly onto the runway centerline, and align straight down the runway.

---

## Phase 5: Takeoff & Initial Climb

Accelerating 500+ tonnes with 300,000+ pounds of combined thrust is smooth, quiet, and majestic—the A380-842 is famous for feeling far more docile than its size suggests, provided you respect its **rotational pitch rate** and **Airbus thrust-detent choreography**.

### Step 5.1: Takeoff Roll & Rotation
1. **Stabilize at 25% THR:**
   - Release Parking Brake (hold toe brakes momentarily if doing a standing takeoff, or execute a rolling takeoff).
   - Smoothly advance all four thrust levers to **~25% `THR`** (or ~50% $N_1$) and pause 2–3 seconds to verify all four Trent 972B-84s spool symmetrically with normal oil pressure and EGT.
   - *(Why? Below 32.5–60 kt, the Trent 900 EEC also enforces a **64%–72% $N_1$ Ground Keep-Out Zone** and Modified Takeoff Thrust logic—never linger in mid-range power while stationary in a crosswind!)*
2. **Set Takeoff Thrust (`FLX/MCT` or `TOGA`):**
   - Release toe brakes, start the **Chronometer**, and smoothly push all four thrust levers forward into the **`FLX/MCT`** detent (for FLEX reduced-thrust takeoff) or all the way to **`TOGA`** (for max thrust).
   - Scan the **PFD Flight Mode Annunciator (FMA)** immediately and announce:
     - **`MAN FLX +XX`** (or **`MAN TOGA`**) | **`SRS`** (green) / **`CLB`** (blue) | **`RWY`** (green) / **`NAV`** (blue) | **`A/THR`** (armed in cyan/blue) | **`1FD2`**.
   - Check that all four engines match the blue thrust target donut and stay well within **900°C EGT** (5-min TO/GA limit).
3. **Directional Control & Sidestick:**
   - Keep **half-forward sidestick** gently until 80 kt to maintain nosewheel authority (gradually releasing to neutral by 100 kt), and track the centerline using **rudder pedals** (never touch the steering tiller above taxi speed!).
   - Keep your throttle hand on the thrust levers until **`V1`** (cyan `1` on the PFD speed tape). At **`V1`**, remove your hand from the thrust levers—you are committed to fly!
4. **Rotate at `VR`:**
   - At **`VR`** (cyan circle `o` on speed tape, typically **130–160 KIAS** depending on weight), smoothly pull back on the sidestick for a deliberate pitch rate of **2° to 3° per second** (counting *"one-one-thousand, two-one-thousand..."* over ~5 seconds) to an initial pitch attitude of **12.5°**—never yank abruptly, as the 72.72 m fuselage requires disciplined tail-strike awareness!
   - Once airborne, smoothly follow the **SRS** Flight Director pitch bar (typically **14°–16°** nose up, holding $V_2 + 10$ kt with all four engines running).
5. **Positive Climb & Gear Up:**
   - Confirm positive rate of climb on both the Vertical Speed tape and Radio Altimeter, then move **Landing Gear Lever UP** (retract well below **$V_{LO}$ 250 KIAS**).

### Step 5.2: Thrust Reduction, Autothrust & Flap Retraction
1. **Thrust Reduction Altitude (~1,500 ft AGL):**
   - Watch the FMA flash **`LVR CLB`** in white.
   - Retard all four thrust levers **back one detent into `CL` (Climb)**.
   - Confirm FMA transitions to **`THR CLB`** (green) and **`A/THR`** turns **white (ACTIVE)**.
   - **Leave all four thrust levers in the `CL` detent for the entire remainder of the flight until the `RETARD` callout at 20 feet over the destination runway!**
2. **Engage Autopilot:**
   - Once safely stabilized on the Flight Director bars (minimum engagement height **100 ft AGL**, typically 400–1,000 ft AGL), press **`AP1`** (or **`AP2`**) on the FCU. Confirm **`AP1`** in white on the FMA.
3. **Acceleration & Flap Cleanup:**
   - At **Acceleration Altitude**, SRS transitions to **`CLB`** (managed climb) or **`OP CLB`**, and the nose lowers to accelerate toward **250 KIAS** (below 10,000 ft).
   - Retract flaps **strictly one step at a time** on the PFD speed tape markers with a positive speed trend:
     - Passing green **`F`** speed (from `CONF 2` or `3`): select **FLAPS `1`** (aircraft transitions to `CONF 1+F`, then auto-retracts flaps to `CONF 1` slats-only as speed approaches ~212–222 kt).
     - Passing green **`S`** speed (in `CONF 1` / `1+F`): select **FLAPS `0`** (clean wing, accelerating smoothly past **Green Dot** best-L/D speed).
4. **After Takeoff Flow:**
   - **GROUND SPOILERS:** Push down to **DISARM**.
   - **EXTERIOR LIGHTS:** Switch **NOSE** and **RWY TURN OFF** lights **OFF** (they auto-extinguish with gear up, but return switches to OFF). Keep **LANDING** lights ON until 10,000 ft.
   - Verify **APU** is **OFF** and **PACK 1 & 2** are **ON**.
   - Press **`C/L`** on the ECP and complete the **After Takeoff Checklist**.

> [!IMPORTANT]
> **Understanding Airbus Autothrust (`A/THR`) — Levers Never Move!**
> Unlike Boeing autothrottles that physically drive the throttle handles forward and back, Airbus thrust levers are **non-motorized thrust limiters**. In normal flight, parking all four levers in the **`CL`** detent tells the FADEC/FMGC: *"You have full authority to modulate thrust anywhere between Idle and Maximum Climb Thrust."* Pull a lever slightly below `CL` and you artificially cap maximum thrust (FMA flashes amber `LVR ASYM` or `THR LK`); push past `CL` into `FLX/MCT` and `A/THR` pauses into manual override (`MAN THR`).

---

## Phase 6: Climb, Cruise, Fuel Trim-Tank Management & Autopilot Modes

Climbing an A380-842 toward its **FL431 (43,100 ft)** service ceiling—and cruising 14+ hours at **Mach 0.85**—is a masterclass in managed automation and invisible center-of-gravity optimization.

### Step 6.1: Climb, 10,000 ft & Transition Altitude
1. **Managed vs. Selected FCU Mastery:**
   - **Push `ALT` knob (UP click):** Engages **`CLB`** (Managed Climb)—follows all SID altitude and speed constraints in the FMS.
   - **Pull `ALT` knob (DOWN click):** Engages **`OP CLB`** (Open Climb)—ignores intermediate FMS altitude constraints and climbs directly to your dialed FCU altitude at `THR CLB`, pitching for target speed.
   - **Push `HDG` knob:** Engages **`NAV`** (tracks green FMS route). **Pull `HDG` knob:** Engages **`HDG`** (flies your dialed heading bug for ATC vectors).
   - **Push `SPD` knob:** Engages **Managed Speed** (magenta triangle, dashed `---` window). **Pull `SPD` knob:** Engages **Selected Speed** (cyan triangle, numeric speed in FCU window).
   - *Avoid climbing with **`V/S`** at high altitude*: `V/S` prioritizes vertical rate over airspeed, risking a sluggish bleed toward Alpha Prot if you demand too steep a climb at heavy weight!
2. **At Transition Altitude:** Pull the Captain & FO **Baro QNH knobs** (DOWN click) to set **`STD` (1013 hPa / 29.92 inHg)**; press `STD` on the ISIS.
3. **Passing 10,000 ft MSL:**
   - Switch **LANDING** lights **OFF** (retracting/extinguishing reduces drag and extends lamp life).
   - Switch **SEAT BELTS** **OFF** when smooth air permits.
   - Managed climb speed accelerates from **250 KIAS** to your Cost-Index ECON climb speed (typically **300–320 KIAS**, transitioning smoothly to **Mach 0.82–0.85** around FL280–FL300—always below **$V_{MO}$ 340 KIAS / $M_{MO}$ 0.89**).

### Step 6.2: Cruise, Step Climbs & The 11-Tank Trim Tank System
1. **Cruise Regime:**
   - At heavy takeoff weights (500–575 t), start cruise lower (**FL330–FL350**) and execute **Step Climbs** of 2,000 ft every few hours as fuel burns off, stepping up to **FL370 -> FL390 -> FL410** (certified ceiling **FL431**).
   - Typical ECON cruise speed is **Mach 0.85** (~488–490 KTAS; long-range cruise M0.84–0.86, **$M_{MO}$ 0.89**).
   - Cabin pressurization holds an ultra-comfortable **~5,000–6,000 ft cabin altitude** even at FL410–FL430 (max positive differential **9.0 PSI**).
2. **Monitoring the 11-Tank Fuel & Trim Tank System *(SD `FUEL`)*:**
   - Press **`FUEL`** on the ECP periodically during cruise to watch Airbus's **Fuel Quantity Management System (FQMS)** at work across **11 integral tanks** (**323,546 L / ~254 t** usable):
     - **4 Feed Tanks (`FEED 1, 2, 3, 4`)** with collector cells directly supply Engines 1–4.
     - **6 Wing Storage Tanks (`L/R INNER`, `L/R MID`, `L/R OUTER`)** keep fuel distributed spanwise for **wing-root bending relief** (note the **soft-body wing flex** bending upward in cruise!).
     - **1 Horizontal Stabilizer Trim Tank (`TRIM`, 23,698 L / 18,958 kg)** sits **64 meters aft of the nose** inside the tailplane!
   - **Automatic Aft CG Transfer:** Once climbing past ~FL245–FL255, FQMS automatically pumps fuel aft into the **Trim Tank** to shift CG rearward toward **~39%–41% MAC**. Moving CG aft reduces the downward tail force needed to balance the nose, shrinking induced trim drag and saving tonnes of kerosene on ultra-long-haul routes!
   - **Automatic Burn Sequence:** `INNER -> FEED` -> `MID -> FEED` -> `TRIM -> FEED` (forward transfer automatically empties the Trim Tank before descent so CG returns safely forward for landing) -> `OUTER -> FEED` (last, preserving wing-bending relief as long as possible!).
   - Monitor **Fuel Temperature** on `SD FUEL` during polar/long-haul flights: Jet A-1 freezes at **−47°C** (Jet A **−40°C**). If outer-tank fuel approaches freezing, FQMS circulates warmer fuel or you can descend / increase Mach to raise ram-air Total Air Temperature (TAT).
3. **Cruise Checklist & Periodic Scans:**
   - Every 30–60 minutes, cycle through **`SD ENG`** (check $N_1$/$N_2$/$N_3$, EGT < 850°C MCT, Oil Temp 50–155°C, Oil Press 40–90 PSI), **`SD HYD`** (Green & Yellow steady at **5,000 PSI**), **`SD ELEC`** (four 150 kVA VFGs balanced), and **`SD FUEL`** (check `FOB` vs. SimBrief OFP `EFOB` and zero abnormal lateral imbalance).

> [!NOTE]
> **Why It Matters — 2H/2E Flight Controls & Airbus Normal Law:**
> Beneath the floorboards and wing spars, **Green (5,000 PSI)** and **Yellow (5,000 PSI)** hydraulics drive conventional servocontrols—while every critical primary surface is also backed up by an **EHA (Electro-Hydrostatic Actuator)** or **EBHA (Electrical Backup Hydraulic Actuator)** powered by the two segregated electrical networks (`E1` and `E2`). Each EHA is a miniature, self-contained hydraulic factory with its own electric motor, reversible pump, and closed oil loop bolted directly to the control surface—no vulnerable central hydraulic pipes required! Meanwhile, **Airbus Normal Law** makes the sidestick a **G-load demand controller** (`−1.0g` to `+2.5g` clean; `0g` to `+2.0g` flaps extended) with continuous **Autotrim**, bank limits (±33° neutral / ±67° max), pitch limits (+30° / −15°), **High-Speed Protection**, and **Alpha Floor** automatic `TOGA` thrust if angle of attack ever approaches stall.

---

## Phase 7: Descent, Energy Management, OANS/BTV Setup & Approach

The A380-842 is astonishingly slippery—an **845 m²** wing carrying **350–394 tonnes** of landing mass holds immense kinetic energy. You cannot "slam on the brakes" at 10 miles out; successful A380 approaches are won **150 NM before the runway** with early Top of Descent planning, Vertical Display monitoring, and disciplined speed/configuration gates.

### Step 7.1: Arrival Preparation, Vertical Display & BTV Setup
Perform these steps **15–20 minutes prior to Top of Descent (TOD)** (white descent hockey-stick arrow on ND):
1. **Destination Weather & Performance:**
   - Retrieve destination ATIS/METAR via flyPadOS 3 or VATSIM/ATC.
   - Check landing weight against **MLW (394.0 t)** and verify wind limits (**max 35 kt crosswind dry**, **15 kt tailwind ≤ 8,000 ft PA**).
2. **MFD Arrival & `PERF -> APPR` Page:**
   - Verify your assigned runway, STAR, and approach on **`F-PLN`**, and confirm the arrival **ILS frequency & course** auto-tuned properly on **`NAVAIDS`** (auto-tunes within 250 NM).
   - Open **`PERF -> APPR`** on the MFD:
     - Enter destination **`QNH`**, **`TEMP`**, and surface **`MAG WIND`**.
     - Enter **`TRANS FL`** (Transition Level) and your chart minimums (**`BARO`** for CAT I / NPA, **`RADIO`** for CAT II/III).
     - Select Landing Flaps (**`CONF FULL`** standard; `CONF 3` optional for gusty/engine-out/short-turnaround ops—note `CONF 3` is restricted in tailwinds > 10 kt on certain engine variants).
     - Confirm computed **`VAPP`** (typically **135–145 KIAS** depending on landing weight—impressively slow for a 390-tonne giant thanks to the 845 m² wing!).
3. **Configure Brake To Vacate (BTV) on OANS:**
   - **With Navigraph Unlimited:** Briefly turn the ND range selector to **`ZOOM`** (or open the destination airport on OANS via the ND lower-right menu -> `AIRPORT SEL`), click your **landing runway**, then click your **target high-speed exit taxiway** (`SET AS BTV EXIT`). Confirm the **green DRY** and **magenta WET** predicted stopping bars fit comfortably before the exit! Return ND range to `40–80 NM` (`ARC`) for descent.
   - **Without Navigraph Unlimited:** Turn ND to `ZOOM`, click the lower-right OANS arrow -> **`MAP DATA`** -> verify landing runway -> type your desired **`BTV STOP DISTANCE`** (meters) and press `ENTER`.
   - Confirm **`BTV`** arms cleanly on the **Autobrake selector** (or select conventional `LO / 2 / 3 / HI` if you prefer fixed deceleration rates).
4. **Vertical Display (VD) & SimBridge Terrain:**
   - Ensure the **Vertical Display (VD)** below your ND is active and **`TERR`** is enabled via **SimBridge** so you see your live altitude profile, FMS altitude constraints, and rising terrain ahead in cross-section!

### Step 7.2: Descent Execution
1. **Top of Descent (TOD):**
   - Rule-of-thumb sanity check: $\text{TOD Distance (NM)} \approx 3 \times \Delta\text{Altitude (in thousands of ft)} + 10\text{–}15\text{ NM}$ deceleration buffer (e.g., from FL390 to sea level = $3 \times 39 + 15 \approx 132\text{ NM}$).
   - Dial your ATC-cleared lower altitude into the **FCU `ALT`** window.
   - **Push `ALT` (UP click)** for **`DES`** (Managed Descent—follows the FMS vertical profile and constraints on the VD) or **Pull `ALT` (DOWN click)** for **`OP DES`** (Idle Open Descent).
   - Confirm FMA reads **`THR IDLE`** | **`DES`** (or **`OP DES`**).
2. **Managing Energy & Speedbrakes:**
   - If tailwinds or ATC shortcuts push you high above the green descent profile (`MORE DRAG` on PFD/EWD), smoothly extend **Speedbrakes**—avoid exceeding **½ Speedbrake** when `AP` is engaged if smooth passenger comfort is desired, and remember speedbrakes auto-retract if you ever go to `TOGA` or hit Alpha Floor.
   - Below **FL100 (10,000 ft MSL):** Speed reduces automatically to **250 KIAS** (or earlier if constrained). Switch **LANDING** lights **ON** and **SEAT BELTS** **ON**.
   - Passing **Transition Level:** Push Captain & FO **Baro QNH** knobs (UP click) and dial local **QNH**; verify ISIS matches.
   - Verify **Trim Tank** has automatically finished transferring forward to the wing tanks on `SD FUEL`.

### Step 7.3: Approach & Flap Extension Configuration Schedule
Because the A380's massive inertia makes late deceleration difficult (especially with any tailwind!), follow Airbus's **Decelerated Approach** schedule—and remember to **select `CONF 2` before the Final Descent Point (FDP)** whenever glideslope interception is below **2,500 ft AGL** (about 1 dot below glideslope on an ILS!). Always observe the amber **`=`** (`VFE NEXT`) indicator on the PFD speed tape before moving the flap lever.

| Approach Segment / Gate | Target Speed (KIAS) | Flap / Slat Config | $V_{FE}$ / $V_{LE}$ Limit | Gear & Spoilers | Thrust / FMA Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **Initial Arrival (< 10,000 ft)** | **250 KIAS** -> **Green Dot** (~215–230 kt) | **CONF 0 (Clean)** | **340 KIAS** ($V_{MO}$) | UP / Retracted | `THR IDLE` or `SPEED`; activate `APPR PHASE` at `DECEL` pseudo-waypoint |
| **Base / ~15 NM Out** | **Green Dot** -> **`S` Speed** (~180–195 kt) | **CONF 1** (Slats 20°, Flaps 0°) | **263 KIAS** | UP / Retracted | Select `CONF 1` below 263 kt (at Green Dot); press **`LS`** on EFIS CP |
| **LOC Capture / 1 Dot Below G/S (~10–12 NM)** | **`S` Speed** -> **`F` Speed** (~155–170 kt) | **CONF 2** (Slats 20°, Flaps 17°) | **220 KIAS** | UP / Retracted | Press **`APPR`** on FCU when cleared; arm **`AP1 + AP2`** for dual-channel ILS |
| **2,500–2,000 ft AGL (~6–7 NM)** | **`F` Speed** (~150–160 kt) | **CONF 2** -> **GEAR DOWN** | **250 KIAS** ($V_{LE}/V_{LO}$) | **GEAR DOWN**; **Spoilers ARM** | Massive gear drag helps kill energy; turn **NOSE `T.O`** & **RWY TURN OFF `ON`** |
| **~5–6 NM (Below `VFE` 196 kt)** | **`F` Speed** -> ~145–155 kt | **CONF 3** (Slats 23°, Flaps 26°) | **196 KIAS** | DOWN (3 Green) / ARMED | Select `CONF 3` once gear is down and speed < 196 kt |
| **Stabilized Gate (≥ 1,000 ft AGL / ~4 NM)** | **`VAPP`** (**~135–145 KIAS**) | **CONF FULL** (Slats 23°, Flaps 33°) | **182 KIAS** | DOWN / ARMED; **BTV ARMED** | Must be fully configured, on profile, `SPEED` spooled up (~35–45% `THR`), **Landing Checklist Complete** |

### Step 7.4: Before Landing Checklist & Missed Approach Setup
1. **Activate Approach Phase:** Confirm the FMS automatically switched to **`APPR`** passing the magenta `(DECEL)` pseudo-waypoint (or manually click **`ACTIVATE APPR PHASE`** on MFD `PERF`).
2. **Capture ILS & Arm Both Autopilots:**
   - Verify **`LS`** pushbutton is **ON** on the EFIS CP (magenta localizer & glideslope diamonds visible on PFD).
   - Press **`APPR`** on the FCU -> FMA arms **`LOC`** and **`G/S`** in blue, then captures **`LOC*` -> `LOC`** and **`G/S*` -> `G/S`** in green.
   - Once `APPR` is armed, press **`AP2`** so **`AP1 + AP2`** engages for full dual-channel redundancy (`LAND 3 DUAL` / `CAT 3 DUAL` capability).
   - Once established on the glideslope, dial the **Missed Approach Altitude** into the FCU `ALT` window!
3. **Final Check (`LDG MEMO` — Zero Blue Lines):**
   - Confirm **EWD `LDG MEMO`** is **ALL GREEN**:
     - `LDG GEAR... DN`
     - `SIGNS... ON`
     - `SPLRS... ARM`
     - `FLAPS... FULL` (or `CONF 3` if selected in `PERF APPR`)
     - `AUTO BRK... BTV` (or selected mode)
   - Complete the interactive **Landing Checklist** via ECP `C/L` before **1,000 ft AGL** (stabilized gate).

---

## Phase 8: Landing Technique, Flare, Inboard Reverse & Brake To Vacate (BTV)

Landing the A380-842 is a revelation: despite sitting **nearly 8 meters (26 ft) above the asphalt** on a deck between the main and upper passenger floors, its **845 m² wing** cushions into ground effect with velvet precision at just **135–145 KIAS**. Watch out for one classic Airbus trap: **Flare Law** deliberately introduces a subtle nose-down bias below **50 ft RA** so the airplane demands a real, tactile flare pull—never push forward or float endlessly trying to "grease" it!

### Step 8.1: Manual Disconnect or Autoland
- **For Manual Landing:** Disconnect the autopilot by clicking the red sidestick takeover pushbutton (or pressing `AP1` off) cleanly by **500–1,000 ft AGL** (silence the cavalry charge chime with a second press). Leave **`A/THR` ACTIVE** (levers in `CL`)—Airbus's **Ground Speed Mini** automatically pads airspeed during gusty headwind shears!
- **For CAT III Autoland:** Keep **`AP1 + AP2`** engaged, monitor `LAND` (400 ft) -> `FLARE` (~50 ft) -> `ROLL OUT` on the FMA, and retard all four thrust levers to **`IDLE`** on the **`RETARD`** callout!

### Step 8.2: Step-by-Step Touchdown & Rollout
1. **Monitor ROW (Runway Overrun Warning):**
   - On short final, Airbus's **ROPS/ROW** continuously computes live dry and wet stopping distances. If you are too high, too fast, or floating dangerously, a red **`RWY TOO SHORT`** warning flashes on the PFD—execute an immediate **Go-Around (`TOGA`)**!
2. **Initiate the Flare (~30–40 ft RA):**
   - At **50 ft RA**, Normal Law shifts smoothly into **Flare Law** (memorizing pitch attitude and adding gentle nose-down stability below 30 ft).
   - At **30–40 ft RA**, shift your eyes to the far end of the runway and apply a smooth, progressive **back-pressure on the sidestick** to raise the nose by **~2°–3°** (arresting descent rate without ballooning).
3. **`RETARD` Callout (~20 ft RA):**
   - When the synthetic voice calls **"RETARD, RETARD"**, smoothly pull **all four thrust levers back from `CL` to `IDLE`**. This disengages `A/THR` cleanly as the **20 main wheels** (two 6-wheel body bogies + two 4-wheel wing bogies) kiss the runway.
4. **Derotation, Auto-Spoilers & Inboard Reverse (#2 & #3 ONLY!):**
   - Do **not** hold the nose high for aerodynamic braking—smoothly lower the 2-wheel nose gear onto the centerline (remember: **BTV** activates once both main AND nose wheels are on the ground!).
   - Confirm **Ground Spoilers** deploy automatically (green arrows on `SD F/CTL`) and **`BTV`** annunciates active in green on the FMA.
   - Immediately pull **Reverse Thrust Levers #2 and #3 ONLY** into **`REV IDLE` -> `REV FULL`** (or `REV IDLE` on long dry runways for noise abatement). Confirm **`REV`** illuminates green on **Engines 2 & 3** on the EWD while **Engines 1 & 4 remain cleanly at forward IDLE**.
5. **Trusting BTV Braking & Disarming:**
   - **Do not panic if BTV feels quiet at first!** Unlike legacy autobrakes that clamp hard immediately at 135 kt, **BTV waits to apply heavy braking until late in the rollout**, letting aerodynamic drag and inboard reverse #2/#3 bleed off high-speed kinetic energy first. Watch the **green stopping bar** on OANS track straight to your chosen exit taxiway—this slashes carbon brake peak temperatures so the A380 can turn around without waiting an hour for hot brakes!
   - If the runway is slipperier than expected, **ROP (Runway Overrun Protection)** triggers **`MAX BRAKING`** / **`MAX REVERSE`** alerts—stomp full manual toe brakes immediately if commanded.
   - Passing **70 kt ground speed**, smoothly stow **Reverse #2 & #3** back to `IDLE` (to prevent FOD re-ingestion at low speed).
   - To disarm BTV cleanly approaching your exit (normally around **70 kt** or before turning off—otherwise BTV slows all the way to **10 kt** at the exit), press the **A/THR instinctive disconnect pushbutton** on the outside of the thrust levers (or apply firm manual pedal braking / rotate selector to `DISARM`).
   - Vacate onto the high-speed taxiway at **≤ 15–20 kt** (or **8–10 kt** for 90° exits).

> [!WARNING]
> **Why Only Inboard Engines #2 & #3 Reverse:**
> On a standard **45-meter (148-foot)** wide runway, the A380's outboard engines (#1 and #4) hang **25.4 meters (83 feet)** out from the centerline—meaning they hover **directly over the unpaved dirt/gravel runway shoulders**! Installing reversers on #1 and #4 would blast forward across the grass and gravel, hurling rocks into those **2.95-meter titanium fans**, while adding over a tonne of nacelle weight and creating severe asymmetric-yaw risk on icy runways. Instead, Airbus fitted electrically actuated Thrust Reverser Units (TRUs) solely to inboard **#2 and #3** and lightweight Fixed Fan Ducts (FFDs) to **#1 and #4**.

---

## Phase 9: After Landing, Cool-Down, Gate Arrival & Securing

You have safely brought half a million kilograms back to earth. Now cool the four three-shaft turbofans, power up the PW980A APU for gate handoff, check those 16 carbon brakes, and put the giant cleanly to sleep.

### Step 9.1: After Landing Flow (Once Clear of Active Runway)
1. **Stop or Roll Clear of the Hold-Short Bar**, then perform the clean-up sweep:
   - **GROUND SPOILERS:** Push down to **DISARM** (retracts spoilers).
   - **FLAPS:** Retract smoothly to **`0` (UP)**.
   - **EXTERIOR LIGHTS:** **STROBE** to `AUTO`, **LANDING** lights `OFF`, **NOSE** light to **`TAXI`**, keep **RWY TURN OFF** `ON` at night.
   - **APU:** Press **APU MASTER SW `ON`**, wait ~3 seconds, then press **APU START `ON`** so the PW980A is online before you reach the gate.
   - **ND Range:** Rotate back to **`ZOOM`** to bring up the **OANS** moving map for taxi-in to your Code F gate.
   - **MFD `SURV`:** Set **Weather Radar `OFF`** / **PRED W/S `OFF`** (leave XPDR on `AUTO` until parked).
   - **ANTI-ICE:** **OFF** unless taxiing in active freezing precipitation.
   - **SD `WHEEL` Page:** Check all 16 **Brake Temperatures** (verify below **300°C**; if hot, avoid setting the parking brake once chocks are in place!).
   - **Cool-Down Timer:** Note landing time—all four Trent 972B-84s require **at least 3 minutes at idle** (or reverse-stowed low taxi power) to thermally stabilize the HP/IP turbine casings and bearing housings before shutdown.
2. **Electronic After Landing Checklist:** Complete via ECP `C/L`.

### Step 9.2: Gate Parking & Engine Shutdown
1. **Approaching the Gate:**
   - Switch **NOSE** and **RWY TURN OFF** lights **OFF** before turning onto the stand so you do not blind the marshaller or VDGS optical sensors.
   - Stop gently on the **A380 stop bar**, set **PARKING BRAKE `ON`**, and connect **Chocks** via **flyPad -> Ground Services** (if brakes are hot > 300°C, release Parking Brake once Chocks are confirmed set to maximize brake cooling!).
2. **Transfer Power & Bleed:**
   - Verify **APU `AVAIL`** (or connect **EXT PWR 2 & 3** via flyPad and press **ON**).
   - Switch **APU BLEED `ON`** (unless connecting LP ground air cart).
3. **Shut Down All Four Engines:**
   - Confirm the **3-minute idle cool-down** has elapsed and **Thrust Levers** are at **IDLE**.
   - Switch **ENG MASTER 1, 2, 3, 4** to **OFF**.
   - Watch $N_1$, $N_2$, $N_3$, and EGT spool smoothly down on `SD ENG`. Once $N_1$ decays safely (< 10%), switch **BEACON** light **OFF** to signal ground crews it is safe to approach the nacelles.
4. **Disembarkation & Parking Checklist:**
   - Switch **SEAT BELTS** **OFF**.
   - Open Main Deck + Upper Deck jetways/airstairs and cargo doors via **flyPad -> Ground Services** (or GSX Pro).
   - Verify **Fuel Remaining** on `SD FUEL` matches your flight-plan predictions, and complete the **Parking Checklist** via ECP `C/L`.

### Step 9.3: Securing the Aircraft (Cold & Dark)
If this is the last flight of the day and no onward crew is taking over:
1. **Overhead Left Column:** Rotate **ADIRS `IR 1`, `IR 2`, `IR 3`** to **`OFF`**.
2. **Overhead Center Column:**
   - **EMER EXIT LT:** Switch **OFF**.
   - **NO MOBILE / SIGNS:** Switch **OFF**.
   - **NAV & LOGO Lights:** Switch **OFF**.
   - **APU BLEED:** Switch **OFF**.
   - **APU MASTER SW:** Switch **OFF** *(wait ~2 minutes for the APU to complete its automatic cool-down cycle and close its intake flap before killing battery power!)*.
3. **Complete Securing Checklist:** Run **Securing the Aircraft Checklist** via ECP `C/L`.
4. **Electrical Power-Down:**
   - Deselect **EXT PWR 1–4** (if connected) and disconnect EPUs in **flyPad -> Ground Services**.
   - Once the APU intake flap is closed (`SD APU` flap closed / `AVAIL` out), press **BAT 1**, **ESS BAT**, **BAT 2**, and **APU BAT** to **OFF**.
   - All eight glass screens fade to dark. The 575-tonne Queen of the Skies is secured.

---

## Quick-Reference Sheet — Airbus A380-842 (Rolls-Royce Trent 972B-84)

### 1. Power, Thrust Detent & Configuration Schedule

| Flight Phase | Thrust Lever Detent | Typical THR / $N_1$ | EGT (TGT) Target | Flap / Slat Config | Gear / Spoilers | Target Airspeed / Mach |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Ground Idle / Warm-Up** | `IDLE` | ~4.2% THR / ~21% $N_1$ | ~367°C (< 700°C start) | `CONF 0` | DOWN / Disarmed | 0 kt (3–5 min warm-up if cold) |
| **Taxi (Straight / Turn)** | `IDLE` to ≤ 10% THR | ~21–32% $N_1$ | ~370–450°C | `CONF 2` (set after start) | DOWN / ARMED | 10–20 kt straight / 8–10 kt turns |
| **Takeoff Roll** | `FLX/MCT` or `TOGA` | 85–100% THR / 85–99% $N_1$ | ≤ 900°C (5-min limit) | `CONF 2` (or `1+F`/`3`) | DOWN / ARMED (`RTO`) | $V_1$ / $V_R$ (~130–160 KIAS) -> $V_2 + 10$ |
| **Initial Climb (> THR RED)** | `CL` (`A/THR` Active) | `THR CLB` (~80–92% $N_1$) | ≤ 850°C | Retract at `F` -> `1`, `S` -> `0` | UP / Disarmed | 250 KIAS (< 10,000 ft) |
| **En Route Climb** | `CL` (`A/THR` Active) | `THR CLB` | ≤ 850°C | `CONF 0` (Clean) | UP / Disarmed | 300–320 KIAS / M0.82–0.85 |
| **Normal Cruise (FL330–431)** | `CL` (`A/THR` Active) | `MACH` (~76–86% $N_1$) | ~580–720°C | `CONF 0` (Trim Tank Active) | UP / Disarmed | **M0.85** (~488–490 KTAS) |
| **Descent (TOD -> 10,000 ft)** | `CL` (`A/THR` Active) | `THR IDLE` (~25–35% $N_1$) | ~380–480°C | `CONF 0` (Spdbrk as req) | UP / Retracted | M0.84 -> 300–310 KIAS -> 250 KIAS |
| **Intermediate Approach** | `CL` (`A/THR` Active) | `SPEED` (~30–50% $N_1$) | ~400–550°C | `CONF 1` -> `CONF 2` | UP -> DOWN (at 2,500 ft) | Green Dot -> `S` -> `F` Speed |
| **Final Approach (Stabilized)** | `CL` (`A/THR` Active) | `SPEED` (~35–50% $N_1$) | ~450–580°C | `CONF FULL` (or `CONF 3`) | DOWN / ARMED (`BTV`) | **$V_{APP}$ (~135–145 KIAS)** |
| **Flare & Rollout** | `IDLE` -> **`REV` (#2 & #3 ONLY)** | Idle (#1/#4) / Rev (#2/#3) | ≤ 850°C | `CONF FULL` | Auto-Spoilers + `BTV` | Stow Rev at 70 kt; vacate ≤ 15–20 kt |
| **Gate Cool-Down & Cutoff** | `IDLE` -> `MASTER OFF` | ~4.2% THR / ~21% $N_1$ | ~367°C | `CONF 0` | Chocks / Park Brk | Min **3 min** idle before cutoff |

---

### 2. Airspeed, Flap, Wind & Structural Limitations

| Limitation / Parameter | Primary Limit (KIAS / Mach) | Operational / Engineering Notes |
|:--- |:--- |:--- |
| **$V_{MO}$ / $M_{MO}$** (Max Operating Speed) | **340 KIAS / Mach 0.89** | Clean configuration; design dive $V_D / M_D$: 375 KIAS / Mach 0.96 |
| **$V_{FE}$ — CONF 1** (Slats 20°, Flaps 0°) | **263 KIAS** | Approach slats-only holding/initial deceleration |
| **$V_{FE}$ — CONF 1+F** (Slats 20°, Flaps 8°) | **222 KIAS** | Takeoff position; flaps auto-retract to `CONF 1` near 212–222 kt |
| **$V_{FE}$ — CONF 2** (Slats 20°, Flaps 17°) | **220 KIAS** | Standard takeoff config & glideslope-intercept approach config |
| **$V_{FE}$ — CONF 3** (Slats 23°, Flaps 26°) | **196 KIAS** | Intermediate landing config (or alternate landing flap) |
| **$V_{FE}$ — CONF FULL** (Slats 23°, Flaps 33°) | **182 KIAS** | Standard landing configuration |
| **$V_{LE}$ / $M_{LE}$** (Max Gear Extended) | **250 KIAS / Mach 0.55** | Maximum flight speed with 22-wheel gear down |
| **$V_{LO}$** (Max Gear Operating — Ext & Ret) | **250 KIAS / Mach 0.55** | Normal Green/Yellow hydraulic cycle speed |
| **Gravity Gear Extension Max Speed** | **220 KIAS / Mach 0.48** | Free-fall alternate extension limit |
| **Max Tire Ground Speed** | **204 kt (235 mph)** | Across all 22 main & nose tires |
| **Max Windshield Wiper Speed** | **230 KIAS** | Structural wiper arm limit |
| **Max Altitude (Clean / Slats-Flaps Ext)** | **FL431 (43,100 ft) / FL200 (20,000 ft)** | Certified service ceiling / max high-lift altitude |
| **Flight Maneuvering Load Factor** | **−1.0g to +2.5g** (Clean) / **0g to +2.0g** (Flaps) | Enforced automatically by Airbus Normal Law |
| **Max Crosswind (Dry, incl. Gusts)** | **35 kt** operational (Demo: 39G51 TO / 42G56 LDG) | Autoland max headwind **38 kt**; cabin doors max **40 kt** (close < 60 kt) |
| **Max Tailwind (Takeoff / Landing)** | **15 kt** TO / **15 kt** LDG (≤ 8,000 ft PA) | Landing tailwind reduces to **10 kt** above 8,000 ft PA |
| **Wake Turbulence Separation (Behind `SUPER`)** | **4 NM** Super / **5–6 NM** Heavy / **7 NM** Med / **8 NM** Light | ICAO / FAA SUPER (`J`) wake vortex category |

---

### 3. Weights, Fuel, Engine & Systems Operating Limits

| System / Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **Max Ramp / Taxi Weight (MRW)** | — | Per OFP | **577,000 kg (577.0 t / 1,272,067 lb)** |
| **Max Takeoff Weight (MTOW — WV012)** | — | Per OFP | **575,000 kg (575.0 t / 1,267,658 lb)** |
| **Max Landing Weight (MLW)** | — | Per OFP | **394,000 kg (394.0 t / 868,621 lb)** |
| **Max Zero Fuel Weight (MZFW)** | — | Per OFP (OEW ~277 t) | **373,000 kg (373.0 t / 822,324 lb)** |
| **Total Usable Fuel (11 Tanks)** | Final Res (30 min) | 10 Wing + 1 Trim Tank | **323,546 L (85,472 US gal / ~254 t)** |
| **Horizontal Stabilizer Trim Tank** | 0 kg | Auto CG ~39–41% MAC in cruise | **23,698 L (18,958 kg)** |
| **Fuel Temperature (Jet A-1 / Jet A)** | **−47°C** (Jet A-1) / **−40°C** (Jet A) | −35°C to +35°C | **+54°C** |
| **Trent 972B-84 Static Thrust** | ~4.2% THR (Idle) | `CL` / `FLX` / **71,850 lbf** (MCT) | **356.81 kN (80,213 lbf)** (5-min TO/GA, flat-rated ISA+10°C) |
| **Rotor Speeds ($N_1$ / $N_2$ / $N_3$)** | ~21% / 63.8% / 63.1% (Idle) | Ref 100%: 2,900 / 8,300 / 12,200 RPM | **100.5% $N_1$ / 98.7% $N_2$ / 97.8% $N_3$** *(99.5% $N_2$ 20-sec)* |
| **Ground Keep-Out Zone (< 60 kt)** | — | Pass rapidly through band | Avoid stabilized **64%–72% $N_1$** on ground |
| **EGT (Trimmed TGT)** | ~367°C (Idle) | 400°C – 850°C (**850°C** MCT max) | **700°C** Ground Start / **900°C** TO/GA (5-min; **920°C** 20-sec) |
| **Engine Oil Pressure** | **25 PSI (172 kPa)** (Idle–70% $N_3$) | **40 – 90 PSI** | Regulated by EEC / scavenge loop |
| **Engine Oil Temperature** | **−40°C** start / **+10°C** before TO | **50°C – 155°C** | **175°C** continuous / **190°C** transient (15 min) |
| **Hydraulic Pressure (GREEN & YELLOW)** | 3,000 PSI (low-press caution) | **5,000 PSI (350 bar)** | 2H/2E: EHA / EBHA / LEHGS electrical backup |
| **Electrical Power (4× VFG / 2× APU / RAT)** | 28V DC (`BAT 1/ESS/2/APU`) | **4× 150 kVA VFG** (360–800 Hz) | **2× 120 kVA** APU Gen (PW980A) / **70 kVA** RAT |
| **Cabin Pressurization Differential** | **−1.0 PSI** (Max Negative) | ~5,000–6,000 ft cabin at FL410–430 | **+9.0 PSI** (Max Positive) |
| **Carbon Brake Temperature (16 Brakes)** | Ambient | < 300°C before takeoff | **300°C** Takeoff Limit (cool with chocks, park brk OFF) |
