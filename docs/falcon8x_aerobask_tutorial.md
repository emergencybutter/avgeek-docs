# Dassault Falcon 8X Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the Aerobask Dassault Falcon 8X (X-Plane 12)

Welcome to the left seat of Dassault Aviation's ultra-long-range flagship, the **Dassault Falcon 8X** — powered by three **Pratt & Whitney Canada PW307D** dual-spool, medium-bypass turbofans flat-rated at **6,722 lbf (29.90 kN)** each at sea level up to **ISA + 17 °C** (20,166 lbf / 89.70 kN combined).

Unlike conventional business jets or traditional airliners, the Falcon 8X combines four rare engineering worlds inside a single airframe: a **three-engine S-duct trijet layout** capable of **6,450 NM** oceanic missions at up to **FL510** and **Mach 0.90**; a **Rafale-derived, path-stable Digital Flight Control System (DFCS/PFCS)** where you fly a *trajectory* rather than an attitude and never touch a manual trim switch in Normal Law; a **Honeywell Primus Epic / EASy III** flight deck driven by ergonomic **trackball Cursor Control Devices (CCDs)** instead of legacy airline CDUs; and **steep-approach certification (4.5°–6.0°)** enabling operations into short, obstacle-hemmed runways like **London City (EGLC)**, **Lugano (LSZA)**, **Aspen (KASE)**, and **La Môle–St-Tropez (LFTZ)**.

The **Aerobask Dassault Falcon 8X** for **X-Plane 12** — developed under an **official license from Dassault Aviation** and flight-tested with a real-world Dassault Falcon pilot and instructor — simulates this architecture from the ground up. It replaces X-Plane's default autopilot and flight controls with a custom **PFCS**, custom **AFCS/autothrottle**, custom **ARINC 424 EASy III FMS** with **I-NAV**, **VSD**, and full system synoptics, **FalconEye-style dual HUDs with conformal synthetic vision**, **SimBrief**, **Navigraph**, and **Hoppie CPDLC/DCL/OCL** integration, full **walk-around covers/pins/GPU**, and **FMOD 2 headset acoustics**.

This tutorial walks you from a completely **Cold & Dark** ramp state through **walk-around prep, APU and tri-engine start, EASy III flight planning, takeoff, climb, Mach 0.80–0.85 oceanic cruise, VNAV descent, standard and 5.5° steep approach, landing with single-engine #2 reverse thrust, and cool-down shutdown**. Every procedure explains both **what to click in the Aerobask cockpit** and **how the real Falcon 8X systems work** beneath the glass.

---

## 0. Before You Fly: Aerobask Orientation & Setup

### Speed, Automation & Airbrake Traps to Know Before Takeoff
> [!IMPORTANT]
> The Falcon 8X displays primary airspeed in **Knots Indicated Airspeed (KIAS)** below crossover (~FL290–FL300) and **Mach** above crossover — no MPH conversion trap here. Instead, four **Falcon-specific operational traps** catch airline and GA pilots off guard:
> 1. **Autothrottle (AT) Prohibition:** Per the real Falcon 8X AFM, the **Autothrottle must NOT be engaged for takeoff, go-around, or landing**. Fly takeoff, go-around, and the landing flare manually on the thrust levers (disconnect AT before the flare).
> 2. **Airbrake `AB2` & High-Altitude Limits:** **Never select Airbrake `AB2` while the Autopilot is engaged**, and **never deploy airbrakes above FL250 (25,000 ft) below 250 KIAS**.
> 3. **Release the Sidestick!** In Normal Law, the DFCS is **path-stable** with **100% automatic pitch trim** (there is no trim switch on the sidestick). Point the Flight Path Vector (FPV / "bird") where you want the jet to go, then **let go of the stick**. Constantly pumping the stick fights the closed-loop flight control laws.
> 4. **Single Thrust Reverser:** **Only Center Engine #2** has a thrust reverser (clamshell/target doors driven by Hydraulic System B). Wing/fuselage Engines #1 and #3 have **no reversers**.

> [!TIP]
> **Aerobask Falcon 8X (X-Plane 12) Simulator & Hardware Notes:**
> - **Touchscreen & Pop-Out Convenience:** While the real 8X uses the trackball **CCDs** and **MKBs** exclusively, Aerobask lets you click directly on the **PDU**, **MDU**, and **EFB** screens as virtual touchscreens *and* detach 2D pop-out windows for easier legibility on single-monitor setups. Look for the lit mouse-wheel ring on interactive EASy fields, or click to enter text via the 3D MKB or your physical keyboard.
> - **Custom PFCS / AFCS Bindings:** Aerobask bypasses X-Plane's stock autopilot and FBW completely. Map **Autopilot Disconnect / Priority (`AP/PTY`)**, **Touch Control Steering (`TCS`)**, **TOGA**, and **Autothrottle Disconnect** to Aerobask's custom Falcon 8X commands in X-Plane's Joystick settings — default X-Plane autopilot commands may behave inconsistently.
> - **Throttle Axis & Single Reverser:** If you own a 2-lever or 3-lever quadrant, map **Engine #2 Reverse** to a dedicated toggle/hold command or reverse detent; Engines #1 and #3 have no reversers.
> - **Headset Acoustics:** Click the cockpit **headset** (left/right side console) to put on simulated noise-attenuating earcups — FMOD 2 muffles engine and airflow noise realistically while piping ATC radios and aural alerts clearly into your ears.
> - **Release Scope (v1.0x):** Full normal flight operations from Cold & Dark to Shutdown are modeled. **VR is not supported** in v1.0x; the Pedestal Emergency Panel, Ram Air Turbine (RAT), and custom failure injection are slated for later updates.

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nWalk-Around, GPU, EFB\nEASy III & SimBrief"] --> B["2. APU & Engine Start\nHoneywell 36-150\nPW307D #2 -> #1 -> #3"]
    B --> C["3. After Start & Taxi\nHyd A/B/C 3000 PSI\nSF1 Auto-Trim & Tiller"]
    C --> D["4. Before Takeoff\nDFCS Check, Lights\nAuto Speeds & Brakes"]
    D --> E["5. Takeoff & Climb\nManual Max TO Thrust\nRotate, FPV Path Hold"]
    E --> F["6. Cruise (FL410-FL510)\nM0.80-0.85, Auto CG\nAT/VNAV & CPDLC"]
    F --> G["7. Descent & Approach\nVPATH / FalconEye HUD\nSF1->SF2->Gear->SF3"]
    G --> H["8. Landing & Rollout\nAT Off, Flare 50 ft\nAuto-AB & #2 Reverse"]
    H --> I["9. Shutdown\n2-3 min Cool-Down\nAPU Cool-Down, Secure"]
```

---

## Phase 1: Cold & Dark — Walk-Around, Power-Up & EASy III Setup

Before flipping a single switch on the overhead panel, clear the exterior hardware and bring the electrical and avionics backbone online cleanly.

### Step 1.1: Exterior Walk-Around & Ground Prep
1. **Open the Pilot EFB → Ground / Walk-Around Page** (or walk outside around the aircraft):
   - Remove **Engine Inlet & Exhaust Covers** on all three PW307D engines (in Aerobask's FMOD/3D simulation, engines will only windmill freely in the breeze once the covers are removed!).
   - Remove **Pitot / Static / AOA Probe Covers**.
   - Remove **Landing Gear Safety Pins** (nose and main struts).
   - Keep **Wheel Chocks** IN until ready for pushback/taxi.
   - Connect the **28V DC Ground Power Unit (GPU)** if available (you will hear the GPU pitch respond dynamically as electrical loads come online).
2. **Fuel & Payload Loading *(EFB or 3D Exterior Refueling Panel)*:**
   - Import your **SimBrief OFP** via the EFB Network/Flight page (or enter ZFW and fuel manually).
   - Load passengers, baggage (max **4,900 lb** payload; max **MZFW 41,000 lb**), and fuel (max **35,141 lb / 5,245 US gal**; ensure Ramp Weight ≤ **73,200 lb** and Takeoff Weight ≤ **73,000 lb**).
   - Verify the **Aft Baggage Door** and external servicing hatches (fuel, GPU, air cart) are closed and latched before departure.

> [!NOTE]
> **Why It Matters — Structural Efficiency & Tankering Margins:**
> The Falcon 8X's Basic Operating Weight (**~36,800 lb**) is roughly **half** of its **73,000 lb** MTOW — an extraordinary structural ratio made possible by solid milled-aluminum wing skins that shaved **600 lb** compared to the Falcon 7X. Even better, its **Maximum Landing Weight (62,400 lb)** is **85.5% of MTOW**, allowing crews to take off heavy, make a short repositioning hop (such as Washington to New York), and depart immediately on a 4,500+ NM oceanic leg without refueling.

### Step 1.2: Initial Cockpit Safety & Electrical Power-Up
1. **Parking / Emergency Brake Handle:** Verify **SET** (pulled/locked).
2. **Landing Gear Lever:** Verify **DOWN**.
3. **Slats/Flaps Handle:** Verify **SF0 (Clean)** and **Airbrake Handle:** **AB0 (Retracted)**.
4. **Throttle Levers (1, 2, 3):** Verify **IDLE** and **Engine #2 Reverse Lever:** **STOWED**.
5. **Engine Fuel Control Switches (1, 2, 3):** Verify **OFF**.
6. **Overhead Electrical Panel:**
   - **`BAT 1` & `BAT 2`:** Push **ON** (verify ≥ 23.5–24.0 V on `ELEC` synoptic).
   - **`EXT PWR` (GPU):** Verify `AVAIL` illuminated, then press **ON** to power the 28V DC main buses without draining onboard batteries.
   - **`GEN 1`, `GEN 2`, `GEN 3`:** Verify **ON** (armed; dark/normal overhead philosophy — Dassault uses a **"dark cockpit"** overhead where lights are extinguished in normal operating configuration).
   - **`NAV` Lights:** **ON** (and Cabin/Cockpit interior lighting as needed).
   - **`EMER LIGHTS`:** **ARM**.
7. **Display Boot-Up & Electronic Checklist:**
   - Wait for all four 14-inch Honeywell Primus Epic displays (**Left PDU, Right PDU, Upper MDU, Lower MDU**) to initialize.
   - Open the **Electronic Checklist (ECL)** on the Lower MDU (or open the official **Do-Lists** on the Pilot EFB) and run **Cockpit Preparation**.
8. **IRS Alignment & Air Data:**
   - Verify all three **IRS (Inertial Reference Systems)** are aligning (`IRS 1/2/3` in `NAV`; takes several minutes — confirm present position on the FMS `INIT` page).
   - Put on your **Headset** if desired for authentic earcup attenuation and crisp radio/alert audio.

> [!NOTE]
> **Why It Matters — The 28V DC Electrical Backbone:**
> Unlike big airliners built around 115V AC 400 Hz buses, the Falcon 8X is a **28V DC primary aircraft** fed by **six electrical sources**: three **12 kW (400 A)** engine-driven starter-generators, two onboard **24V/28V batteries**, and a **9 kW Ram Air Turbine (RAT)** that powers essential flight-control and avionics buses in flight down to **140 KIAS** solo (and shared with batteries down to **98 KIAS**, certified up to **3 hr 45 min**). On the ground, the Honeywell 36-150 APU drives its own **400 A** generator, and individual fuel boost pumps contain local **28V DC → 115V AC** inverters inside explosion-proof housings.

### Step 1.3: EASy III FMS Programming, SimBrief Import & Auto Speeds
The EASy III flight deck has **no airline CDU/MCDU**. Use the trackball **CCD** + **MKB** or click directly on the Upper/Lower MDU tabs:

1. **Synchronize FMS:** Confirm **FMS 1/2/3** are in **SYNC** mode (changes made on one display synchronize across the common workspace).
2. **Load Route (SimBrief or Manual):**
   - On the **Pilot EFB**, import your **SimBrief OFP** and send it to the FMS, *or* open the Upper MDU **FMS → Flight Plan (`FPLN`)** window and enter Origin, Destination, Alternate, Cruise Altitude (up to **FL510**), and Cost Index / Cruise Mach (**M0.80** long-range or **M0.85** normal fast cruise).
   - Enter **SID**, enroute airways/waypoints (or **NAT** North Atlantic Tracks on the I-NAV layer), and anticipated **STAR / Approach**. Resolve any route discontinuities directly on the waypoint list or graphically on the **I-NAV** map.
3. **Weight, Balance & TOLD (Takeoff/Landing Data):**
   - Open the **FMS `INIT` / `PERF`** tabs and verify **Zero Fuel Weight (ZFW)**, **Fuel On Board (FOB)**, and **Gross Weight (GW)** match the EFB and `FUEL` synoptic.
   - Select **Takeoff Configuration**: **`SF1`** (slats + 9° flaps, standard) or **`SF2`** (slats + 20° flaps, short-field / MTOW).
   - Confirm computed takeoff **V-speeds** ($V_1$, $V_R$, $V_2$, $V_{FT}$) and send/accept them so they bug automatically on the PDU airspeed tape.
4. **Configure `AUTO SPEEDS` *(Upper/Lower MDU)*:**
   - Open the **`Auto Speeds`** page and verify climb/cruise/descent speed schedules (e.g., **250 KIAS** below 10,000 ft, **280–300 KIAS / M0.80** climb, **M0.80–M0.85** cruise, **M0.80 / 300 KIAS** descent).
5. **CPDLC / DCL & Navigraph Charts *(Optional Online Flying)*:**
   - Open **`DTLK MGR`** on the MDU to log onto the **Hoppie** network for **DCL (Departure Clearance)**, **OCL (Oceanic Clearance)**, **D-ATIS**, or **CPDLC** (FANS 1/A).
   - Load departure and airport taxi charts via **Navigraph** on the EFB/MDU.
6. **Guidance Panel Pre-Setup:**
   - **Initial Cleared Altitude (`ASEL`):** Dial your ATC initial climb clearance (e.g., `5,000 ft` or `FL100`).
   - **Heading/Track Bug:** Align to runway heading.
   - **Barometric Altimeter (`BARO`):** Set local QNH / altimeter setting on both PDUs and Standby Display.
   - **FalconEye HUD:** Lower the combiner glass, switch **HUD ON**, and adjust **Symbology** and **SVS (Synthetic Vision)** brightness knobs independently.

---

## Phase 2: APU & Tri-Engine Start (Honeywell 36-150 & PW307D)

### Step 2.1: Starting the Honeywell 36-150[FN] APU
Before starting the main engines, bring up the tail-mounted APU for pneumatic start bleed air and autonomous 28V DC power:

1. **Fire Protection Test *(Overhead / `TEST` Synoptic)*:** Verify Engine 1/2/3 and APU fire detection loops test normal.
2. **Fuel Synoptic Check *(MDU `FUEL` Synoptic)*:** Confirm **TANK 2 (Center)** has sufficient fuel — **TANK 2 exclusively feeds both Engine #2 and the APU**. Verify Fuel Boost Pumps are set to **AUTO / ON** as called by the ECL.
3. **APU Panel *(Overhead)*:**
   - Press **`APU MASTER`** **ON** (opens the APU intake flap and fuel shutoff valve; monitor the `ENG` or `ELEC`/`BLD` synoptic).
   - Wait 2–3 seconds for the APU door to open and self-test to clear, then press **`APU START/STOP`**.
   - Monitor APU RPM rising to **100%** and EGT stabilizing smoothly (transient limit **975 °C** for 1 s / **820 °C** for 4 s; normal steady EGT ~500–650 °C).
4. **Transfer Electrical & Bleed Air:**
   - Verify **`APU GEN`** comes online (400 A / 28V DC) on the `ELEC` synoptic.
   - Press **`EXT PWR`** **OFF** and disconnect the **GPU** via the Pilot EFB (remove chocks only after parking brake is verified set and ready for pushback/taxi).
   - Open **`APU BLEED`** **ON** (and verify `ECS` packs cool/heat the cabin; packs will automatically modulate/shed during engine start to maximize starter duct pressure).
5. **Close Main Airstair Door:** Confirm the main cabin door is closed, locked, and green on the synoptic; confirm **NO SMOKING / FASTEN SEAT BELTS** signs **ON** and **Anti-Collision (`BEACON`)** light **ON**.

### Step 2.2: PW307D Engine Start Sequence (`#2 → #1 → #3`)
The Falcon 8X starts its three PW307D turbofans using **pneumatic air-turbine starters** driven by APU bleed air, fully supervised by dual-channel **FADEC (EEC)** computers.

**Recommended Start Order: Engine #2 (Center) → Engine #1 (Left) → Engine #3 (Right).**

1. **Select `ENG` and `HYD` Synoptics:** Monitor $N_1$, $N_2$, ITT, Fuel Flow, Oil Pressure, Oil Temp, and Hydraulic A/B/C pressures.
2. **Check Minimum Start Oil Temp:** Verify oil temperature is above **-40 °C** (minimum takeoff ambient temp **-31 °C**).
3. **Start Engine #2 (Center S-Duct Engine):**
   - On the Pedestal, verify **Throttle #2** is at **IDLE**.
   - Move **Engine #2 Fuel Control Switch** to **ON** (or select `START` per panel sequence — in the Falcon 8X start logic, turn the engine start selector to **`START`** and set **Fuel ON**).
   - **Hands Off — Monitor FADEC Start:**
     - Pneumatic starter spins up **$N_2$** (high-pressure core spool).
     - Ignition and fuel light off automatically around ~15–20% $N_2$.
     - Confirm **ITT** rises smoothly and peaks well below the start limit (watch for hung start or hot start; FADEC protects against ground start over-temp).
     - Confirm **Oil Pressure** rises into the green arc.
     - Starter cuts out automatically (~45–50% $N_2$); engine stabilizes at ground idle (**~$N_1$ 20–24%**, **$N_2$ 54–58%**, **ITT ~420–480 °C**).
   - **Verify Systems Coming Online:** On the `HYD` synoptic, **System B** (via EDP B2) and **System C** (via EDP C2) immediately pressurize to **3,000 ± 50 PSI**! On `ELEC`, **GEN 2** comes online.
4. **Start Engine #1 (Left):**
   - Repeat the same FADEC start sequence for **Engine #1**.
   - Verify **$N_1$, $N_2$, ITT, Oil Pressure** stabilize normally.
   - Verify **Hydraulic System A** (via EDP A1) pressurizes to **3,000 ± 50 PSI**, and **GEN 1** comes online.
   - Verify **Fuel Tank Pressurization** automatically regulates to **2.9 PSI** (bleed from Engine #1 / #3).
5. **Start Engine #3 (Right):**
   - Repeat the start sequence for **Engine #3**.
   - Verify **GEN 3** comes online and **EDP A3** and **EDP B3** add full dual-pump redundancy to Systems A and B (**3,000 ± 50 PSI** across all three systems A, B, and C!).

> [!NOTE]
> **Why It Matters — Starting Engine #2 First & Automatic EDP Depressurization:**
> - **Why `#2 → #1 → #3`?** Center Engine #2 sits directly above the tailcone and drives **two** hydraulic pumps — **EDP B2** (System B, which charges the **Parking/Emergency Brake Accumulator**, flaps, and Engine #2 thrust reverser) and **EDP C2** (System C, dedicated to primary flight controls). Lighting Engine #2 first immediately brings up two of the three hydraulic systems and full braking redundancy before you light the outboard engines — and keeps ramp personnel away from the side nacelles during initial pressurization.
> - **Smart Start-Load Shedding:** During engine cranking, the EEC automatically commands an electrical **depressurization valve** on System A and B engine-driven pumps (dropping pump load below 1,000 PSI during cranking) to reduce starter drag torque. Once the engine reaches idle, full **3,000 PSI** restores seamlessly!
> - **S-Duct Physics:** Engine #2 breathes through the dorsal intake at the base of the vertical fin, curving down a sculpted **S-duct** into the fan face. While the S-duct keeps Engine #2 high off the tarmac (reducing FOD risk compared to low-slung engines), be mindful of strong tailwinds during ground start and keep the area directly behind the tail cone clear.

---

## Phase 3: After Start, Warm-Up & Taxi

### Step 3.1: After-Start Configuration & APU Shutdown
1. **Bleed Air & ECS *(Overhead)*:**
   - Verify **Engine Bleeds 1, 2, 3** are **ON** (normal dark overhead) and **`APU BLEED`** is **OFF**.
   - Verify cabin packs and pressurization controller are in **AUTO** (check `ECS` and `BLD` synoptics).
2. **Shut Down the APU *(Overhead — Aerobask & Real-World Quirk!)*:**
   - Perform a **long push** on **`APU START/STOP`**.
   - Watch the **`APU MASTER`** button: it will **flash rapidly** while the Honeywell 36-150 executes its automatic unloaded **cool-down cycle**.
   - Wait until the **`APU MASTER`** light transitions to a **slow flash** (cool-down complete), *then* press **`APU MASTER` OFF** to shut down and close the APU intake door.
3. **Engine Anti-Ice / Wing Anti-Ice *(If OAT ≤ 10 °C with visible moisture)*:**
   - Select **`ENG 1/2/3` Anti-Ice ON** and wait **at least 20 seconds** to confirm no amber CAS caution appears (note: Engine #2 also heats the **S-duct** intake lip). Select **`WING` Anti-Ice** as required for icing conditions.
4. **Select Takeoff Slats/Flaps:**
   - Move the Slats/Flaps handle to **`SF1`** (all 6 leading-edge slats + **9°** trailing-edge flaps) — or **`SF2`** (slats + **20°** flaps) if departing from a short runway or near MTOW.
   - **Watch the `FCS` Synoptic:** Selecting **`SF1`/`SF2`** triggers the DFCS to **automatically set the horizontal stabilizer takeoff pitch trim** for your exact loaded weight and Center of Gravity!
5. **Engine Warm-Up Stabilization:**
   - Allow **3–4 minutes** of ground idle/taxi stabilization so PW307D oil temperatures and turbine cases equalize before demanding takeoff thrust.

### Step 3.2: Flight Control Check & Taxi
1. **Remove Wheel Chocks** via Pilot EFB (if still installed) and confirm ground clearance.
2. **Flight Control Check *(MDU `FCS` Synoptic)*:**
   - Deflect the sidestick full Left, full Right, full Aft, full Forward, and apply full Left and Right rudder pedals.
   - Confirm full, smooth surface travel on the `FCS` synoptic across ailerons, elevators, rudder, and multi-function roll spoilers, with **Normal Law** active and zero amber/red CAS faults.
   - Briefly test **Airbrakes** (`AB1` → `AB2` → `AB0`) and verify symmetrical panel deployment/retraction on `FCS`.
3. **Lights:** Turn **`TAXI`** lights **ON** (keep `LANDING` and `STROBE` OFF until entering the runway).
4. **Release Parking Brake:** Push/stow the Parking/Emergency Brake handle.
5. **Taxi Technique:**
   - The Falcon 8X carries **20,166 lbf** of installed thrust — at mid/light weights, **idle thrust alone** is frequently enough to maintain taxi speed! Break away with a brief nudge of throttles, then return to idle.
   - Use the **Nosewheel Steering Tiller** for tight ramp turns and smooth rudder-pedal steering on straight taxiways.
   - Perform a gentle **brake check** right after rolling: verify symmetrical deceleration from the dual-channel **Brake Control Unit (BCU / EBCM 1 on Hyd A + EBCM 2 on Hyd B)** and note that **anti-skid automatically disables below 10 knots**.
   - **Brake Cooling:** Remember the 8X's three-rotor carbon brakes warm quickly if you ride them continuously — use brief, firm brake applications rather than dragging the pedals, and check brake temperatures on the synoptic before takeoff.

> [!NOTE]
> **Why It Matters — Chined Nose Tires & Dual-Channel Braking:**
> Look closely at the Falcon 8X's dual nose tires during walk-around: the AFM mandates **chined tires** (tires molded with raised lateral rubber ridges along the outer shoulders). Why? Because Engines #1 and #3 are mounted on the aft fuselage! Without chines to deflect standing runway water and slush *outward* away from the fuselage, nosewheel spray would shoot straight into the side intakes during wet takeoffs and cause compressor stalls or flameouts.

---

## Phase 4: Before Takeoff & Line-Up

Perform these final verifications holding short of the runway:

1. **ECL — Before Takeoff Checklist:**
   - **Slats/Flaps:** Confirm **`SF1`** (or **`SF2`** for short-field/MTOW) matches the FMS takeoff performance entry.
   - **Airbrakes:** Confirm **`AB0` (Retracted)** and automatic ground extension armed (no `AB` amber alert).
   - **Pitch Trim:** Confirm green takeoff band on the `FCS` synoptic (automatically set by DFCS).
   - **Fuel Synoptic *(MDU `FUEL` Synoptic)*:** Confirm **TANK 1, TANK 2, TANK 3** balanced, boost pumps in **AUTO/ON**, `X-BP` and `X-TK` **CLOSED/AUTO**, and fuel quantity matches flight plan.
   - **Hydraulic Synoptic *(MDU `HYD` Synoptic)*:** Confirm **Systems A, B, and C** at **3,000 ± 50 PSI**, temperatures normal, and **Backup Pump (BUHP)** armed to **System B**.
   - **CAS Window:** **Clear of all red/amber warnings** (no `NO TAKEOFF` configuration alert).
2. **Avionics & Guidance Panel:**
   - **Flight Director (`FD`):** **ON**.
   - **Press `TOGA` Button** (on throttle grip): Confirm **`TO` / `TO`** pitch and roll flight director bars appear on both PDUs and the FalconEye HUD.
   - **Lateral Mode:** Arm **`LNAV`** (or `HDG` if flying ATC radar vectors off the runway).
   - **Vertical Mode:** Confirm **`ASEL`** armed to initial cleared altitude and **`VNAV`** armed (if flying a SID with altitude constraints).
   - **Autothrottle (`AT`):** Verify **DISENGAGED (OFF)** — **never engage AT for takeoff**.
   - **Speed Target:** Verify **`FMS` (Auto Speeds)** magenta speed bug selected (or manual $V_2$ bug per departure procedure).
   - **Transponder:** **`TA/RA` (ALT ON)** and **Weather Radar (`RDR-4000`)** ON/Standby as needed for weather.
3. **Line-Up & Exterior Lights:**
   - **`LANDING` Lights:** **ON**
   - **`STROBE` Lights:** **ON**
   - **`TAXI` Light:** **OFF** (or per SOP)
   - **Cabin Announcement:** Advise cabin crew for departure (triggers authentic FMOD announcement if enabled).

---

## Phase 5: Takeoff & Initial Climb

### Step 5.1: Takeoff Roll & Rotation
1. **Brake Release & Thrust Application:**
   - Hold brakes or roll smoothly onto centerline; advance all three **Throttle Levers** smoothly to **~50% $N_1$**, verify all three PW307Ds spool symmetrically (especially checking Center Engine #2 behind the S-duct for clean airflow and matched acceleration), then advance smoothly to **Takeoff Thrust** (FADEC governs maximum takeoff rating — **6,722 lbf** per engine; max **$N_1$ ≤ 101.0%**, max **$N_2$ ≤ 100.0%**, max **ITT ≤ 920 °C [5-minute limit]**).
   - **Manual Thrust Only:** Keep your hand on the thrust levers through $V_1$ — Autothrottle remains **OFF**.
2. **Directional Control:**
   - Track runway centerline with rudder pedals (the rudder becomes crisply authoritative by ~60–80 KIAS; max demonstrated crosswind **30 kt steady / 40 kt gusts**).
3. **Rotation ($V_R$, typically ~118–132 KIAS depending on weight):**
   - At **$V_R$**, pull smoothly aft on the sidestick at **~3°/second** to pitch up toward the **`TO` Flight Director pitch cue (~12°–15° nose-up)**, targeting **$V_2 + 10$ KIAS** (at MTOW, $V_2$ ≈ **138 KIAS**).
   - **Trust the Path-Stable DFCS:** Once you establish the initial climb flight path angle on the **FPV ("bird")**, **relax pressure and release the sidestick to neutral**! The DFCS automatically locks that flight path and trims the stabilizer as you climb away.

> [!WARNING]
> **Don't "Pump" the Falcon Sidestick on Rotation:**
> Pilots transitioning from yokes or conventional jets often hold constant back-pressure after liftoff. In the Falcon 8X's **Rafale-derived path-stable Normal Law**, holding aft stick keeps commanding an *increasing* upward flight path rate! Rotate smoothly to place the Flight Path Vector on your desired climb angle, pause one beat, and **let the stick center**. The jet will stay nailed to that exact path like it is riding on rails — even as the gear folds up and the flaps retract.

### Step 5.2: Initial Climb & Clean-Up
1. **Positive Rate of Climb:**
   - Call "Positive rate" and raise the **Landing Gear Lever UP** — must be below **$V_{LO}$ = 200 KIAS** (the BCU automatically brakes and spins down the main wheels during retraction!).
2. **Acceleration Altitude (typically 1,000–1,500 ft AGL or per noise abatement):**
   - Lower the **FPV** smoothly (or engage **Autopilot `AP`** above minimum engagement height) to accelerate toward clean climb speed.
   - **Engage Autothrottle (`AT`)** once safely airborne and stabilized in climb (per AFM, after takeoff phase is complete) — or manually reduce throttles from Takeoff Thrust (5-minute limit) to **MAX CLB** as required.
   - Verify **`FMS` Auto Speeds** commands **250 KIAS** below 10,000 ft.
3. **Slats/Flaps Retraction:**
   - If departing in **`SF2`**: retract to **`SF1`** passing $V_2$ + 10–15 KIAS (below $V_{FE}$ **190 KIAS**).
   - Retract from **`SF1`** to **`SF0` (Clean)** passing minimum clean retraction speed ($V_{FT}$, typically **~160–175 KIAS**, well below $V_{FE}$ **200 KIAS**).
   - Notice that you **never need to re-trim** as the slats and flaps come in — the DFCS compensates for the pitching moment automatically in **12.5 milliseconds**.
4. **After-Takeoff Checks *(MDU ECL)*:**
   - Confirm Gear UP and doors closed, Slats/Flaps `SF0`, Airbrakes `AB0`, `LANDING` lights OFF passing 10,000 ft, and pressurization climbing smoothly on the `ECS` synoptic.

---

## Phase 6: Climb, Cruise, Fuel/CG Management & EASy III Avionics

### Step 6.1: Climb Profile (Sea Level to FL410–FL510)
1. **Passing 10,000 ft MSL:**
   - **`LANDING` Lights:** **OFF**; Passenger Seat Belt signs as conditions allow.
   - **Auto Speeds** transitions from **250 KIAS** to **280–300 KIAS** (typical high-performance climb: **300 KIAS** until Mach crossover around **FL290–FL300**, then **Mach 0.80** to cruise altitude).
   - Expect to pass **FL370 in ~20 minutes** even at heavy weights, with an initial cruise capability of **FL410–FL430** at MTOW and step-climbs up to **FL470–FL510** as fuel burns off.
2. **Transition Altitude:**
   - Press the **`STD`** center button on the baro knob to set **29.92 inHg / 1013 hPa**.
3. **Passing FL400 (40,000 ft) — Operational Limitation:**
   - **Verify the Aft Baggage Compartment Door is closed and latched.** Per the AFM, **access to the baggage compartment is strictly prohibited above 40,000 ft**.
4. **Using `TCS` (Touch Control Steering) in Climb/Cruise:**
   - Need to temporarily adjust heading, bank, or climb path without disconnecting the autopilot? **Press and hold the sidestick `TCS` button**, hand-fly the new trajectory with the DFCS path-stable law, and **release `TCS`**. The autopilot smoothly resumes control locked onto your new parameters!

### Step 6.2: Cruise Flight — Speeds, Ceiling & Pressurization
Select your cruise Mach on the **FMS / `Auto Speeds`** page (or manually via the Guidance Panel speed knob):

| Cruise Regime | Target Mach | Typical KTAS (FL430–FL450) | Typical Total Fuel Burn | Best Mission Profile |
|:--- |:--- |:--- |:--- |:--- |
| **Long-Range Cruise (LRC)** | **Mach 0.80** | ~459–463 KTAS | ~2,050–2,200 lb/hr | Ultra-long-range **6,450 NM** / 14-hr nonstop missions |
| **Normal Cruise** | **Mach 0.85** | ~485–488 KTAS | ~2,300–2,450 lb/hr | Standard transcontinental & transatlantic speed/efficiency sweet spot |
| **High-Speed Cruise** | **Mach 0.87–0.88** | ~492–497 KTAS | ~2,600–2,850 lb/hr | Time-critical legs (stay safely below **$M_{MO}$ = 0.90**) |

- **Pressurization Monitoring *(MDU `ECS` Synoptic)*:**
  - Maximum cabin differential pressure is **10.2 psi**, holding a **sea-level cabin all the way to 30,300 ft** and a remarkably fresh **3,900 ft cabin altitude at FL410** (never exceeding ~6,000 ft even at **FL510**).
- **Oceanic & Polar Operations *(I-NAV / `DTLK MGR`)*:**
  - Enable the **NAT (North Atlantic Tracks)** layer on the **I-NAV** moving map and manage **OCL / CPDLC** position reports via **`DTLK MGR`** over Hoppie.
  - Because the Falcon 8X is a **trijet**, it is exempt from twin-engine ETOPS diversion-ring detours, allowing direct great-circle tracks across the Pacific, North Atlantic, and Arctic.
  - **Polar Limit:** Certified to **85° N / 85° S** — switch the HSI reference to **`TRUE`** when crossing **73° N** northbound or **60° S** southbound.

### Step 6.3: Fuel System, Center of Gravity (CG) & Systems Monitoring *(MDU `FUEL` Synoptic)*
Open the **`FUEL`** synoptic periodically during long cruise legs:

1. **Three-Group Independence:**
   - **TANK 1 (Left wing + left fwd fuselage)** feeds **Engine #1**.
   - **TANK 2 (Center fuselage — front tank, rear tank, central feeder)** feeds **Engine #2** (and APU).
   - **TANK 3 (Right wing + right fwd fuselage)** feeds **Engine #3**.
2. **Automatic CG & Emptying Sequence:**
   - The dual-channel **Fuel Quantity Management Computer (FQMC)** automatically sequences fuel burn from wing and fuselage sub-cells to maintain an efficient **aft-biased cruise CG**, minimizing horizontal stabilizer trim drag across a 14-hour flight.
   - **Lateral Balance:** While the AFM has **no fuel imbalance limitation** in normal flight, keep Tanks 1 and 3 symmetrical using the overhead **`FUEL BALANCE`** switchlight (or `X-TK` / `X-BP` crossfeed) if a drift develops.
   - **Fuel Temperature Check:** Verify tank fuel temperature remains above **-40 °C** (and at least **+3 °C** above Jet A / Jet A-1 freeze point) at FL450–FL510.
   - **Booster Pump Failure Altitude Limit:** If dual booster pumps fail *without* `X-BP` crossfeed, descend to **FL250 (25,000 ft)** or below.
3. **Step Climbs:**
   - Use the FMS **`Step Climb`** and **`What If`** pages on the Upper MDU to plan optimal step-climbs (e.g., FL410 → FL430 → FL450 → FL470 → FL490) as fuel burns off.

> [!NOTE]
> **Why It Matters — Why High-Altitude Fuel Tanks Are Pressurized to 2.9 PSI:**
> At **FL510**, outside ambient air pressure drops to just **1.6 psi** — barely 11% of sea-level atmosphere. At that near-vacuum pressure, warm kerosene returning from engine fuel-oil heat exchangers can boil and form vapor bubbles inside fuel lines (**vapor lock**), starving the pumps! The Falcon 8X automatically bleeds regulated air into the fuel tanks whenever Engine #1 or #3 is running, holding **2.9 psi** of positive tank pressure so liquid Jet A stays solid all the way to the edge of the stratosphere.

---

## Phase 7: Descent, Approach & Steep-Approach Operations

### Step 7.1: Descent Planning & VNAV (`VPATH`)
1. **Pre-Descent Setup (10–15 minutes before TOD):**
   - Load and verify the **STAR** and **Instrument Approach** (ILS, LPV, or VGP RNAV) on the Upper MDU **FMS**.
   - **Check Minimums Alert:** Per the Falcon AFM, **inserting or activating a new approach or flight plan resets your Minimums selection** — always re-enter and verify `DA`/`MDA` (BARO or RA) after any approach change!
   - **Verify VGP Angle:** For FMS/VNAV approaches, cross-check the system-proposed **VGP** descent angle against the published Navigraph chart angle.
   - **Landing Performance (`TOLD`):** Compute $V_{REF}$ (typically **~107 KIAS** at typical landing weight, ranging ~102–118 KIAS from light to **62,400 lb MLW**) and landing distance on the FMS/EFB. Verify **Landing Weight ≤ 62,400 lb**!
   - **Set `ASEL` Altitude:** Dial your cleared descent altitude on the Guidance Panel *before* reaching the **Top of Descent (TOD)** green circle on the I-NAV and **VSD (Vertical Situation Display)**.
   - **Verify `VNAV` Armed / Engaged:** At TOD, EASy III transitions automatically into **`VPATH`** geometric descent, with **Auto Speeds** scheduling deceleration smoothly ahead of speed constraints (**250 KIAS** below 10,000 ft).
2. **Using Airbrakes in Descent (`AB1` vs. `AB2`):**
   - The Falcon 8X is aerodynamically slick — if ATC gives you a late descent or shortcut, deploy **`AB1`** smoothly to increase descent rate.
   - **Respect the Two Hard Airbrake Limits:**
     - **NEVER use `AB2` while the Autopilot is engaged!**
     - **NEVER use airbrakes above FL250 when airspeed is below 250 KIAS.**
3. **Transition Level:**
   - Press `BARO` out of `STD` and set local destination QNH on both PDUs and Standby Display.
   - At **10,000 ft**: **`LANDING` Lights ON**, **Seat Belt Signs ON**, check **Engine/Wing Anti-Ice** if descending through freezing clouds/moisture.

> [!CAUTION]
> **FMS / VNAV Approach Discontinuation Triggers:**
> On any FMS-guided (LPV / RNP / VGP) approach, per the Falcon AFM, you **must immediately discontinue the approach** if any of the following three conditions occur:
> 1. **`UNABLE RNP`** appears in the FMS message window on I-NAV;
> 2. Green **`APPR`** is **not** displayed on the PDU ADI prior to the Final Approach Fix (FAF); or
> 3. Amber **`DGR`** (Degraded) is displayed on the HSI.
> Also avoid executing a **Vertical Direct-To (`VDTO`)** directly to an altitude-constrained FAF, which can trigger late capture and steep flight paths up to **-10°**.

### Step 7.2: Standard Approach Configuration Schedule
Never extend slats/flaps above **20,000 ft**. Follow this stabilized schedule so you are fully configured and on speed by **1,000 ft AGL (IMC)** or **500 ft AGL (VMC)**:

| Segment | Target Airspeed | Slats / Flaps | Landing Gear | Airbrakes | Thrust / Guidance Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **Terminal / Initial** | **210–200 KIAS** | `SF0` (Clean) | UP | `AB0` | Arm `APP` on Guidance Panel; verify ILS auto-tuned / course set |
| **Base / Prior to IAF** | **≤ 190 KIAS** | **`SF1`** (Slats + 9°; $V_{FE}$ 200) | UP | `AB0` | DFCS auto-trims smoothly; select `FalconEye` HUD **SVS + Conformal Runway** |
| **LOC Intercept / 10 NM** | **≤ 170 KIAS** | **`SF2`** (Slats + 20°; $V_{FE}$ 190) | UP | `AB0` | Verify localizer/LNAV alive & captured; green `APPR` armed |
| **1 Dot Below GS / 6 NM** | **≤ 150 KIAS** | `SF2` | **DOWN** ($V_{LO}$ 200 / $V_{LE}$ 245) | `AB0` | Verify **3 Green** & main gear doors status; arm auto-airbrake ground deploy |
| **GS Capture / FAF (5 NM)** | **$V_{APP}$ ($V_{REF}$ + 5–10)** | **`SF3`** (Slats + 40°; $V_{FE}$ 180) | DOWN | `AB0` *(Standard 3°)* | Typical $V_{REF}$ **~107 KIAS**; **Conformal Synthetic Runway** appears on HUD below 1,200 ft & 5 NM |
| **Steep Approach (5.5° EGLC)** | **$V_{APP}$ (~112–117 KIAS)** | **`SF3`** (Full 40°) | DOWN | **`AB2` (Manual AP OFF)** | Configured *before* FAF; ~1,050–1,150 fpm descent; engines stay spooled up for instant go-around! |
| **Short Final (500 ft AGL)** | **$V_{REF}$ to $V_{APP}$** | `SF3` | DOWN | `AB0` *(or Steep `AB2`)* | **Disconnect Autothrottle (`AT` OFF)** before flare; hand-fly via **FPV ("bird")** on HUD! |

### Step 7.3: Flying the London City (EGLC) 5.5° Steep Approach
The Falcon 8X is certified for **4.5° to 6.0° steep approaches**, including **London City Airport (EGLC — 5.5° glidepath, 4,948 ft total runway / 4,327 ft landing distance available)**:
1. **Configure Early:** Select **`SF3` (40° flaps)** and **Landing Gear DOWN** *before* intercepting the 5.5° glideslope — never try to slow down and configure simultaneously on a 5.5° slope.
2. **Disconnect Autopilot & Deploy Airbrakes:** Because **`AB2` is prohibited with the Autopilot engaged**, fly the steep final **manually** (using the rock-steady DFCS path-stable law and the **FalconEye HUD** Flight Path Vector!) with **Airbrakes extended to `AB2`** as called for in the steep-approach schedule.
3. **Why Airbrakes on Final?** On a 5.5° glidepath, gravity tries to accelerate the jet past $V_{APP}$ even at flight idle. Extending drag via **`SF3` + `AB2`** forces you to carry **higher engine $N_1$ (~45–55%)** to hold $V_{APP}$ — which keeps all three PW307Ds spooled up out of sluggish idle so you get instantaneous thrust if you have to execute a **go-around**!
4. **Energy & Sight Picture:** Expect roughly **double** a normal vertical speed (**~1,050–1,150 fpm** at 110–115 KTAS). Keep the **HUD Flight Path Vector ("bird")** pinned directly onto the conformal aiming-point bars, and prepare for a slightly firmer, decisively timed flare starting around **50–60 ft AGL**.

### Step 7.4: Before Landing Checklist
1. **Landing Gear:** **DOWN — 3 Green**.
2. **Slats/Flaps:** **`SF3`** (or `SF2` if abnormal/high crosswind SOP).
3. **Airbrakes:** **`AB0` (Armed for automatic ground deployment)** on standard 3° approaches (or steep-approach setting as briefed).
4. **Autothrottle (`AT`):** **DISENGAGED (OFF)** prior to landing.
5. **FalconEye HUD:** Verify conformal synthetic runway aligned with visual runway threshold (appears below **1,200 ft AGL** and **5 NM**, with 20 NM extended centerline already visible).
6. **Go-Around Briefing:** Confirm missed-approach altitude dialed into `ASEL` once glideslope/VGP is captured, and remember: on a go-around, **push `TOGA` + manually advance throttles to Max TO/GA** (AT remains OFF), retract airbrakes to `AB0`, pitch to `TO/GA` cue, retract to `SF2`/`SF1`, and Gear UP on positive rate.

---

## Phase 8: Landing Technique & Single-Reverser Rollout

Flying the Falcon 8X onto the runway is one of the purest joys in business aviation — especially through the **FalconEye HUD**.

### Step 8.1: Final Approach & Flare
1. **Disconnect Autopilot & Autothrottle:**
   - Press the red **`AP/PTY`** thumb button on the sidestick to hand-fly (or disconnect by minimums), and confirm **`AT` is OFF** well before the flare.
2. **Fly the "Bird" (FPV) to the Aiming Point:**
   - Place the **HUD Flight Path Vector** squarely on the runway aiming markers (1,000 ft bars) and use subtle, smooth sidestick nudges — releasing to neutral between corrections so the DFCS holds your exact glidepath through gusts and shear.
   - Modulate airspeed gently with the three thrust levers so you cross the threshold right on **$V_{REF}$** (~107 KIAS typical).
3. **Flare at 50 ft AGL:**
   - Passing **50 ft Radio Altimeter**, smoothly pull aft on the sidestick to raise the nose and reduce the descent flight path angle from **-3.0° to roughly -1.0° / -1.5°** while smoothly retarding all three **Throttle Levers to IDLE** passing **30–20 ft AGL**.
   - **Touch Down Firmly on the Main Wheels:** Do not float trying to grease a zero-fpm kiss down a short runway — plant the mains cleanly in the touchdown zone.

### Step 8.2: Automatic De-Rotation, Auto-Airbrakes & Engine #2 Reverse Thrust
1. **Automatic De-Rotation (Normal Law):**
   - The moment the main wheels compress (Weight-on-Wheels), the DFCS in **Normal Law** gently commands **automatic de-rotation** to lower the nosewheel onto the pavement smoothly! *(Note: In Direct Law, there is NO automatic de-rotation — the pilot must fly the nosewheel down manually.)*
2. **Automatic Ground Airbrakes:**
   - Upon main-wheel spin-up / WOW with throttles at idle, the **BCU** automatically pops all wing airbrake/spoiler panels to full ground lift-dump, dumping residual wing lift onto the main tires so the carbon brakes bite immediately.
3. **Deploy Center Engine #2 Thrust Reverser:**
   - Once the nosewheel is on the runway, lift the **Engine #2 Reverse Lever** (piggyback on Throttle #2) to **IDLE REVERSE**, confirm **`REV`** deploys cleanly on the `ENG` synoptic (green), then pull smoothly into **MAX REVERSE** as needed for runway length.
   - **AFM Limits on #2 Reverse:**
     - **Only Engine #2** has a thrust reverser — so reverse thrust is **100% symmetrical down the centerline** with zero asymmetric yaw pull!
     - Continuous **Max Reverse Thrust** is limited to **30 seconds**.
     - Smoothly reduce to **Idle Reverse** by **60 KIAS** and **stow the reverser completely** before taxi speed to prevent hot exhaust re-ingestion and FOD through the rear fuselage.
4. **Wheel Braking:**
   - Apply smooth, progressive toe braking — the dual-channel **BCU** modulates **anti-skid** automatically down to **10 knots** (below 10 kt, anti-skid disengages).
   - At typical landing weight, the Falcon 8X easily stops in **2,220 ft (677 m)** — and can halt in under **1,700 ft** on short alpine or city strips!

> [!NOTE]
> **Why It Matters — Why Only Center Engine #2 Has a Thrust Reverser:**
> Installing three thrust reversers adds hundreds of pounds of hydraulic actuators, clamshell doors, and structural reinforcement right at the tail — hurting CG and cutting hundreds of nautical miles off range. By fitting **one clamshell reverser exclusively on Center Engine #2**, Dassault gets **perfectly symmetrical centerline braking thrust** (zero yaw torque on slick runways!), keeps the side nacelles sleek and light, and relies on full-wing auto-spoilers plus high-energy carbon brakes to stop in just **2,220 ft**.

---

## Phase 9: After Landing, Cool-Down & Shutdown

### Step 9.1: Clearing the Runway & Taxi-In
1. **Once Clear of the Active Runway:**
   - **Airbrakes:** Verify **`AB0` (Retracted)**.
   - **Slats/Flaps:** Retract to **`SF0` (Clean)**.
   - **Lights:** **`LANDING` & `STROBE` Lights OFF**; **`TAXI` Light ON**.
   - **Weather Radar:** **OFF / STBY**; **Transponder:** **STBY / GND** (per airport SOP).
   - **Anti-Ice (`ENG` / `WING`):** **OFF**.
   - **Start the Honeywell 36-150 APU** during taxi-in (`APU MASTER` ON → `APU START/STOP`) so electrical power and cabin air conditioning transfer seamlessly when you shut down the main engines at the ramp.
2. **Engine Thermal Cool-Down:**
   - Operate all three PW307Ds at **ground idle for at least 2–3 minutes** after high-power reverse/landing loads (normal taxi-in time usually satisfies this) so hot-section turbine disks and bearings cool evenly and prevent oil coking.

### Step 9.2: Parking, Engine Shutdown & Securing
1. **Set Parking Brake:** Come to a full stop, set **Parking / Emergency Brake** (verify **System B** brake accumulator pressure normal), and place **Wheel Chocks** via the Pilot EFB.
2. **Transfer Power to APU (or GPU):**
   - Confirm **`APU GEN`** online (or connect **GPU** and select `EXT PWR` ON) and turn **`APU BLEED`** ON if passengers are still deplaning.
3. **Shut Down Engines #1, #2, #3:**
   - Verify all three Throttle Levers are at **IDLE**.
   - Move **Engine Fuel Control Switches 1, 2, 3** to **OFF** (watch $N_1$, $N_2$, and ITT spool down cleanly; check for zero residual fire/smoke alerts).
   - Turn **`BEACON` (Anti-Collision)** light **OFF** once $N_1$ spools down safely.
   - Turn **Passenger Signs** (`SEAT BELTS`) **OFF** and open the **Main Airstair Door** via EFB/cabin controls.
4. **Securing the Aircraft (Cold & Dark):**
   - Turn **`TAXI`**, **`NAV`**, and exterior lights **OFF**; **`EMER LIGHTS`** **OFF**.
   - Switch **FalconEye HUDs** **OFF** and stow combiners; remove **Headset**.
   - **Shut Down the APU Properly:**
     - Turn **`APU BLEED` OFF**.
     - Perform a **long push** on **`APU START/STOP`** — wait as the **`APU MASTER`** button **flashes fast** (automatic cool-down) until it shifts to a **slow flash**, then press **`APU MASTER` OFF**.
   - Disconnect **GPU** (`EXT PWR` OFF) if leaving the jet cold.
   - Switch **`BAT 1` & `BAT 2` OFF**.
   - **Walk-Around Securing *(EFB)*:** Re-install **engine inlet/exhaust covers**, **pitot covers**, and **landing gear pins** so the flagship is protected for its next 6,450 NM mission.

---

## Quick-Reference Sheet

### Power & Configuration Schedule (3 × P&WC PW307D)

| Flight Phase | Thrust / Power Setting | Slats / Flaps | Airbrakes | Autothrottle (`AT`) | Target Airspeed / Mach | Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Ground Idle / Taxi** | Idle (~20–24% $N_1$, 54–58% $N_2$) | `SF0` → `SF1`/`SF2` | `AB0` | OFF | ≤ 15–20 kt GS | Idle often sustains taxi; 3–4 min warm-up before takeoff |
| **Takeoff (5-min limit)** | **Max TO** (6,722 lbf ea; ITT ≤ 920 °C) | **`SF1`** (9°) or **`SF2`** (20°) | `AB0` | **OFF (Prohibited)** | $V_R$ ~118–132 / $V_2$ ~138 KIAS | Manual thrust; DFCS auto-trims pitch on `SF1`/`SF2` selection |
| **Initial Climb (< 10,000 ft)** | **MAX CLB** (FADEC) | Clean (`SF0`) above $V_{FT}$ | `AB0` | ON (after TO) | **250 KIAS** | Gear UP < 200 KIAS; retract `SF1` → `SF0` passing $V_{FT}$ |
| **Enroute Climb** | **MAX CLB** | `SF0` | `AB0` | ON (`FMS`) | **300 KIAS / M0.80** | Crossover ~FL290–FL300; FL370 in ~20 min |
| **Long-Range Cruise (LRC)** | Cruise (AT / FMS) | `SF0` | `AB0` | ON (`FMS`) | **Mach 0.80** (~463 KTAS) | **6,450 NM** max range; ~2,150 lb/hr total burn |
| **Normal Cruise** | Cruise (AT / FMS) | `SF0` | `AB0` | ON (`FMS`) | **Mach 0.85** (~485 KTAS) | ~2,350 lb/hr (~347 gph); FL410–FL490 typical |
| **High-Speed Cruise** | High Cruise | `SF0` | `AB0` | ON (`FMS` / `MAN`) | **Mach 0.87–0.88** (~492 KTAS) | Stay clear of **$M_{MO}$ 0.90** |
| **Descent** | Idle / `VPATH` | `SF0` | `AB0` or `AB1` | ON (`VPATH`) | **M0.80 / 300 KIAS** → **250 < 10k** | **NO `AB2` with AP ON**; no AB > FL250 below 250 KIAS |
| **Approach (Standard 3°)** | Modulated (~45–60% $N_1$) | `SF1` → `SF2` → **`SF3`** (40°) | `AB0` (Auto Armed) | ON → **OFF before flare** | $V_{REF}$ **~107 KIAS** (+5–10 gust) | Gear DOWN ≤ 200 KIAS; stabilized by 1,000 ft IMC |
| **Steep Approach (5.5° EGLC)** | Modulated (~45–55% $N_1$) | **`SF3`** (40°) | **`AB2` (Manual, AP OFF)** | **OFF** | $V_{APP}$ **~112–117 KIAS** | ~1,050–1,150 fpm; configured prior to FAF |
| **Landing & Rollout** | Idle → **#2 Reverse** (≤ 30 s) | `SF3` | **Auto Ground Deploy** | **OFF** | Touchdown ~$V_{REF}$; stow Rev **60 KIAS** | Auto de-rotation (Normal Law); typical stop **2,220 ft** |
| **Cool-Down & Shutdown** | Ground Idle (2–3 min) → Cutoff | `SF0` | `AB0` | OFF | 0 kt | Long-push APU Stop → wait fast-to-slow flash → Master OFF |

---

### Airspeed, Weight & Structural Limitations

| Limitation | Value | Operational Notes |
|:--- |:--- |:--- |
| **$V_{MO}$ (Max Operating Speed)** | **370 KIAS** | Normal Law (reduced limits in Alternate/Direct Law) |
| **$M_{MO}$ (Max Operating Mach)** | **Mach 0.90** | Never deliberately exceed in climb, cruise, or descent |
| **$V_A$ (Maneuvering Speed — Alt/Direct)** | **218 KIAS** | Normal Law protects full single-axis input at any speed; avoid simultaneous multi-axis full inputs |
| **$V_{FE}$ — `SF1` (Slats + 9° Flaps)** | **200 KIAS** | Max altitude with slats/flaps extended: **FL200 (20,000 ft)** |
| **$V_{FE}$ — `SF2` (Slats + 20° Flaps)** | **190 KIAS** | Standard short-field / MTOW takeoff & intermediate approach |
| **$V_{FE}$ — `SF3` (Slats + 40° Flaps)** | **180 KIAS** | Standard landing & steep-approach configuration |
| **$V_{LO}$ / $M_{LO}$ (Gear Operating)** | **200 KIAS / M0.70** | Max speed to extend or retract landing gear |
| **$V_{LE}$ / $M_{LE}$ (Gear Extended)** | **245 KIAS / M0.75** | Max speed with gear down & locked and main doors closed |
| **Max Certified Ceiling** | **51,000 ft (FL510)** | Baggage door access prohibited above **40,000 ft** |
| **Airport Elevation Envelope** | **-1,000 ft to +14,000 ft** | Paved, hard-surfaced runway; chined nose tires required |
| **Max Demonstrated Crosswind** | **30 kt (40 kt gusts)** | Takeoff and landing |
| **Maneuvering Load Factors** | **+2.5g to -1.0g** (Clean) | **+2.0g to 0.0g** with Slats/Flaps extended |
| **Weights (MRW / MTOW / MLW / MZFW)** | **73,200 / 73,000 / 62,400 / 41,000 lb** | Max Usable Fuel: **35,141 lb (5,245 US gal)**; Typical BOW: **36,800 lb** |

---

### Engine & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **PW307D $N_1$ (LP Spool)** | ~20% (Ground Idle) | 60–96% | **101.0%** (11,110 rpm; 100% = 11,000 rpm) |
| **PW307D $N_2$ (HP Spool)** | **60.0%** Flight Idle (17,100 rpm) | 60–98% | **100.0%** (28,500 rpm) |
| **PW307D ITT (Takeoff — 5 min)** | — | 650–860 °C (Climb/Cruise) | **920 °C (1,688 °F)** (5-minute takeoff limit) |
| **PW307D Start Oil Temp** | **-40 °C** | Stabilized green arc | Per `ENG` synoptic redline (min TO ambient **-31 °C**) |
| **Engine #2 Max Reverse Thrust** | — | Idle to Max Reverse | **30 seconds** continuous; stow by **60 KIAS** |
| **Honeywell 36-150 APU EGT** | — | ~500–650 °C steady | **820 °C** (4 s) / **975 °C** (1 s transient) |
| **Hydraulic Pressure (Sys A, B, C)** | — | **3,000 ± 50 PSI** (207 bar) | Backup Electric Pump (BUHP): **2,900 PSI** (limit > 15,000 ft) |
| **Hydraulic EDP Thermal Shed** | — | Normal < 90 °C | **92 °C** (EDP A3 / B2 auto-depressurizes if partner running) |
| **Electrical System (Main DC)** | 23.5 V (Bat) | **28V DC** (3 × 12 kW / 400 A) | **400 A** per Gen / APU Gen; RAT **9 kW** (down to 140 KIAS solo / 98 KIAS w/ Bat; max 3 hr 45 min) |
| **Fuel Tank Pressurization** | — | **2.9 PSI** (auto from Eng 1/3) | Dual boost-pump failure w/o `X-BP`: max **FL250** |
| **Fuel Tank Temperature** | **-40 °C** (and +3 °C above freeze pt) | -20 °C to +30 °C | Low-level alert at **1,000 lb** per tank group |
| **Cabin Pressurization Differential** | -0.5 psi | Up to **10.2 psi** | Sea-level cabin to **30,300 ft**; **3,900 ft** cabin at **FL410** |
| **Polar Operations** | — | Magnetic Heading | **85° N / 85° S** (`TRUE` ref passing **73° N** / **60° S**) |
