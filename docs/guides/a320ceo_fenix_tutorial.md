# Airbus A320ceo Family (A319 / A320 / A321) Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the Fenix Simulations A320 Base & A319/A321 Expansion (V3 / MSFS 2020 & 2024)

Welcome to the left seat of the **Airbus A320ceo Family**—spanning the baseline **A320-200** (`A320`), the short-fuselage high-agility **A319-100** (`A319`), and the heavy stretched **A321-200** (`A321`), each offered with both classic **Wingtip Fences (`WTF`)** and **2.4-meter Sharklets (`SL`)**, and powered by your choice of **CFM International CFM56-5B** ($N_1$-controlled, 22,000–33,000 lbf) or **International Aero Engines IAE V2500-A5** (EPR-controlled, 23,500–33,000 lbf) high-bypass turbofans.

One of Airbus's greatest operational triumphs is the **Common Type Rating**: a pilot walks off an **A319**, strolls across the concourse into an **A321** nearly **11 meters longer and 18 tonnes heavier**, and sees the exact same sidestick, six-LCD flight deck, FCU, and dark overhead panel. Yet beneath that shared glass live **critical mechanical, aerodynamic, and procedural differences**—from **CFM $N_1$ vs. IAE EPR** thrust management and completely different EGT/oil limits, to the **A321's double-slotted Fowler flaps**, **higher $V_{FE}$ limits**, **jet-pump 3-tank + ACT fuel architecture** (no outer wing tanks!), **27.5-meter tail-swing turning radius**, and razor-thin **9.7° compressed tailstrike pitch limit**.

The study-level **Fenix Simulations A320 Base & A319/A321 Expansion** (including the native **MSFS 2024 Modular SimObjects** build and **Version 3** overhaul) models these systems outside the core simulator via the external Fenix app: full MSFS 2024 **inertia-tensor** physics and custom ground-effect handling, independent per-engine **CFM56-5B** and **IAE V2500-A5** FADECs (with **AutoTOGA** and `TOS1` takeoff config validation), **0 / 1 / 2 ACTs** on the A321, over **200 working circuit breakers**, binaural audio with **Active Noise Cancellation (ANC)** headset toggle, an interactive **Enhanced Flight Attendant Panel (FAP)** with **Virtual Purser** (tracking cabin lighting, lavatory locks, and even passenger water/waste weight shifts!), and a rich **Fenix EFB** with **SimBrief**, **Navigraph**, and automatic **GSX Pro** orchestration.

This tutorial takes you from a completely **Cold & Dark** flight deck to **Shutdown**, giving you exact **Fenix cockpit clicks**, clear **CFM56 vs. IAE V2500** callouts, and explicit **A319 vs. A320 vs. A321** operational differences at every phase of flight.

---

## 0. Before You Fly: Fenix Simulations Orientation & Setup

### Mandatory Calibration, External App & Loading Rules

> [!IMPORTANT]
> **Three Non-Negotiable Setup Rules Before Powering the Fenix A320 Family:**
> 1. **Throttle Calibration Lives in the MCDU (NOT the EFB!):** Unlike the FlyByWire A32NX, Fenix throttle detents (`REV FULL`, `REV IDLE`, `IDLE`, `CL`, `FLX/MCT`, `TOGA`) are calibrated inside the cockpit **MCDU**: first set your MSFS throttle axis sensitivity curves to **0% (purely linear)** with **100% reactivity**, then open **`MCDU MENU -> CONFIG -> CONTROL CONFIG`** and step through each detent! Save your profile so `A/THR` engages cleanly in `CL` and `AutoTOGA` never triggers unexpectedly.
> 2. **Run the External Fenix App & Use the Fenix EFB Exclusively for Loading:** Because Fenix runs its avionics, FADECs, and hydraulic/electrical simulation in an external desktop process, confirm the **Fenix App** is running and connected (you can choose CPU vs. GPU display rendering in the Fenix App settings). **Never** use the stock MSFS Weight & Balance slider—always load PAX, cargo, fuel, and A321 **ACTs** through the **Fenix EFB -> Mass & Balance** (synced directly with **SimBrief** and **GSX Pro**). Watch units: EFB/SimBrief can display KG or LBS, while the **MCDU `INIT B`** page takes **metric tonnes** (e.g., `58.5` for 58,500 kg—divide kg by 1,000!).
> 3. **Select the Matching SimBrief Airframe Profile (6 Core Combinations):** Always pick the exact Fenix SimBrief profile matching both your **airframe** (`A319`, `A320`, `A321` + `0/1/2 ACT` and `WTF` vs. `SL`) and your **engine** (`CFM` vs. `IAE`)—the A321's double-slotted flaps, higher weights, and fuel burn differ dramatically from the A319!

> [!TIP]
> **Fenix V3 / BFU Cockpit, Hardware & Simulator Quirks:**
> - **External Web EFB & FAP:** You can open the Fenix EFB—and the **Enhanced Flight Attendant Panel (FAP)**—in any web browser on a tablet, phone, or second monitor using the local URL shown in the Fenix App (`localhost:8083`).
> - **Active Noise Cancellation (ANC) Headset:** Click the **headset** hanging on the cockpit side pocket to put it on or stow it—Fenix V3 dynamically shifts the binaural cockpit soundscape with realistic ANC frequency attenuation!
> - **Virtual Purser & `CABIN READY`:** Under V3's CIDS simulation, the **Virtual Purser** automatically manages cabin doors, lighting, and `CABIN READY` status (you can customize `CABIN READY` mode—none, checklist, or memo—and cabin-ready call timing in **Fenix EFB -> Sim Settings**). If the purser calls on the intercom (`ATT` flashing), answer on the **ACP (`CAB`)** or press `FWD CALL` as prompted!
> - **MSFS 2024 Walkaround Entry & `PEDAL DISC`:** In MSFS 2024, press **`Shift + C`** (Take Control of Character) to step from exterior walkaround into the flight deck. You can bind the tiller's **`PEDAL DISC`** button to MSFS's **`Water Rudder Toggle`** key event for hands-free Flight Controls rudder checks!
> - **FCU Push vs. Pull:** Clicking the **top half / UP arrow** of an FCU knob **pushes** it (*Managed Mode*, dashed `---` + white dot); clicking the **bottom half / DOWN arrow** **pulls** it (*Selected Mode*, explicit dialed number).
> - **Update Navdata & Liveries Properly:** In Fenix V3, update AIRAC navigation data via the in-sim Navigraph workflow (or Fenix Installer), and install official 450+ liveries (including Sharklets and A321 ACT variants) via the **Fenix Livery Manager**.

---

## Family Comparison Overview: A319ceo vs. A320ceo vs. A321ceo

Before flipping a single switch, lock in the **six engineering differences** that separate the three siblings sharing your type rating:

| Engineering / Operational Feature | Airbus A319-100 (`A319`) | Airbus A320-200 (`A320`) | Airbus A321-200 (`A321`) |
|:--- |:--- |:--- |:--- |
| **Fuselage Length** | **33.84 m** (−3.73 m vs. A320) | **37.57 m** (baseline) | **44.51 m** (+6.94 m: +4.27 m fwd, +2.67 m aft) |
| **Wing Area & Flap Design** | **122.6 m²** — Single-slotted Fowler | **122.6 m²** — Single-slotted Fowler | **128.0 m²** — **Double-slotted Fowler** (higher $C_{L,\max}$, higher $V_{FE}$) |
| **Exits (per side)** | 2 doors + **1 overwing exit** (2 on >145-seat) | 2 doors + **2 overwing exits** | **4 full-size cabin doors** (NO overwing exits) |
| **Typical MTOW / MLW / MZFW** | **75.5 t** / **62.5 t** / **58.5 t** | **77.0–78.0 t** / **66.0 t** / **62.5 t** | **89.0–93.5 t** / **77.8 t** / **73.8 t** |
| **Fuel System Architecture** | **5 tanks** (Ctr + 2 Inner + 2 Outer; 750 kg gravity transfer) | **5 tanks** (Ctr + 2 Inner + 2 Outer; 750 kg gravity transfer) | **3 integral tanks (NO Outer Tanks!)** + **Center Jet-Pump Transfer** + **0 / 1 / 2 ACTs** |
| **Tailstrike Limit (Comp / Ext)** | **13.9°** / **15.5°** *(generous)* | **11.7°** / **13.5°** | **9.7°** / **11.2°** *(critical—shallow flare!)* |
| **Min Turning Radius** | **20.5 m** *(wingtip-limited)* | **~22.0 m** *(wingtip-limited)* | **27.5 m** *(tail-swing-limited!)* |
| **Engine Thrust Class (CFM / IAE)** | 22–23.5k lbf (`5B5/5B6`) / 23.5–24.8k (`V2524`) | 27,000 lbf (`5B4/P`) / 26,600 lbf (`V2527`) | 32–33,000 lbf (`5B3/P`) / 31.6–33,000 lbf (`V2533`) |

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nBats, EXT PWR, APU\nADIRS, Fenix EFB & MCDU"] --> B["2. Pushback & Start\nAPU Bleed, IGN START\nCFM N1 or IAE EPR"]
    B --> C["3. After Start & Taxi\nPTU Test, F/CTL Check\nA321 Tail Swing & Brakes"]
    C --> D["4. Before Takeoff\nT.O CONFIG, AUTO BRK MAX\nNo Blue Memo, Lineup"]
    D --> E["5. Takeoff & Initial\n50% N1 / 1.05 EPR -> FLX\nWatch A321 9.7 deg Limit"]
    E --> F["6. Climb & Cruise\nManaged CLB / NAV\n5-Tank vs A321 ACT Fuel"]
    F --> G["7. Descent & Approach\nTOD, DES, APPR PERF\nA320 vs A321 Flap Sched"]
    G --> H["8. Landing & Rollout\nFlare 30 ft, RETARD\nA321 Shallow Flare & Rev"]
    H --> I["9. Cool-Down & Secure\n3-min Idle, APU/GPU\nCutoff & Cold/Dark"]
```

---

## Phase 1: Cold & Dark — Electrical Power, Fenix EFB Dispatch, Overhead & MCDU

Airbus flight decks follow the **dark-cockpit philosophy** ("lights out = normal"): **verify safety switches**, **energize AC power**, **align ADIRS**, **dispatch via the Fenix EFB**, **sweep the overhead left-to-right / bottom-to-top**, and **program the MCDU using `DIFRIP`**.

### Step 1.1: Preliminary Safety & Initial Power-Up
1. **Pedestal & Gear Safety Pre-Checks:**
   - **ENG MASTER 1 & 2:** Verify **OFF**.
   - **ENG MODE Selector:** Verify **NORM**.
   - **Thrust Levers (1 & 2):** Verify **IDLE** (reverse levers stowed).
   - **Parking Brake:** Verify **ON** (check triple indicator `ACCU PRESS` in green band; if low, run **YELLOW ELEC PUMP** briefly to recharge).
   - **Speedbrake Lever:** Verify **RETRACTED** and **DISARMED**.
   - **Flaps Lever:** Verify **`0` (UP)**.
   - **Landing Gear Lever:** Verify **DOWN**.
   - **Weather Radar (`SYS`) & Wipers:** Verify **OFF**.
   - **Circuit Breakers (Overhead `49VU` & Rear `121VU`/`122VU`):** Quick scan—confirm no unexpected popped breakers (Fenix models 200+ functional breakers!).
2. **Batteries & External Power:**
   - On the overhead **ELEC Panel**, press **BAT 1** and **BAT 2 `ON`** (confirm both white `OFF` lights extinguish and voltage > **25.5 V**).
   - Connect GPU via **Fenix EFB -> Ground Services -> GPU** if green `AVAIL` isn't already illuminated, then press **EXT PWR `ON`** (turns blue `ON`).
   - All **six LCDs** and dual MCDUs boot cleanly with realistic electrical transient flicker in Fenix V3. Adjust display brightness and panel flood/integral lighting.
3. **Fire Detection Tests & Honeywell 131-9(A) APU Start:**
   - On the upper overhead **FIRE Panel**, confirm **ENG 1, APU, and ENG 2 FIRE** pushbuttons are **IN and GUARDED**.
   - Press and hold **APU FIRE TEST**, then **ENG 1 TEST** and **ENG 2 TEST**—verify Master Warning, chimes, ECAM fire messages, red fire pushbuttons, `SQUIB`/`DISCH` lights, and pedestal `FIRE` lights.
   - **Start the APU:** Press **APU MASTER SW `ON`**, **wait ~3 seconds** for the classic **Honeywell 131-9(A)** air intake flap to open (`FLAP OPEN` green on Lower ECAM `APU`), then press **APU START `ON`**.
   - Watch $N$ climb to **100%** (EGT well below **1,090°C** start limit; normal running < **675°C**) and **`AVAIL`** illuminate green. Switch **APU BLEED `ON`** (provided no ground air-conditioning cart is connected) and confirm **PACK 1 & 2 `ON`**.

> [!NOTE]
> **Why It Matters — Classic Honeywell 131-9(A) APU vs. NEO APS3200:**
> Most A320ceo airframes (and the Fenix fleet) fly with the **Honeywell 131-9(A)** APU delivering **90 kVA** of 115V / 400 Hz electrical power and high-pressure bleed air up to **20,000 ft** for engine starting or single-pack ops (never use APU bleed for Wing Anti-Ice!). Unlike newer APS3200 units that latch a start command immediately, waiting ~3 seconds after `APU MASTER SW ON` ensures the self-test finishes and the intake flap opens cleanly before cranking.

### Step 1.2: Fenix EFB SimBrief Dispatch, Mass & Balance, GSX & Performance
1. **Generate an OFP in SimBrief** using the exact **Fenix SimBrief airframe profile** (`A319`/`A320`/`A321`, `CFM`/`IAE`, `WTF`/`SL`, and `0/1/2 ACT` for A321).
2. **Import OFP on Fenix EFB:**
   - Open **Fenix EFB -> Fenix App** -> click **Import From SimBrief**.
   - Open **Mass & Balance**: click **Load Aircraft** (`Instant`, `Fast`, `Real-Time`, or **GSX Pro Integrated Boarding/Refueling**—Fenix automatically sequences GSX jetways, catering, baggage, refueling, and passenger boarding, plus V3's **Virtual Purser** updates cabin water/waste weights automatically!).
   - **A321 ACT Fuel Note:** On a Fenix **A321 with 1 or 2 Additional Center Tanks (ACTs)**, verify ACT fuel quantities populate cleanly in the EFB and inspect **Lower ECAM `FUEL`**—note there are **no outer wing tanks**, only Left Wing, Right Wing, Center Tank, and `ACT 1`/`ACT 2`!
3. **Compute Takeoff Performance on Fenix EFB:**
   - Open **Fenix EFB -> Departure Performance**, click **Sync Loadsheet** and **Sync Weather (METAR)**, choose Runway, Surface (`DRY`/`WET`), Flaps (`OPTIMUM` or `1+F`/`2`/`3`), Packs (`ON`/`OFF`), and Anti-Ice (`OFF`/`ENG`/`ENG+WING`).
   - Click **Calculate**—write down **`V1`**, **`VR`**, **`V2`**, **`FLAPS/THS`**, and **`FLEX TEMP`** (or **`TOGA`**). Notice Fenix EFB accounts for **runway slope**, **Sharklet aerodynamics**, **A321 double-slotted flaps**, and **CFM vs. IAE flat-rated thrust curves**!

### Step 1.3: Overhead Panel, Main Panel & Pedestal Scan
Sweep cleanly **Left -> Center -> Right**, **bottom to top**:
1. **Overhead Left Column:**
   - **ADIRS (`IR 1`, `IR 2`, `IR 3`):** Rotate all three from `OFF` to **`NAV`** immediately (realistic alignment ~7–10 min, adjustable in EFB Sim Settings).
   - **FLT CTL (`ELAC 1`, `SEC 1`, `FAC 1`):** Verify all **ON** (dark).
   - **OXYGEN (`CREW SUPPLY`):** Press **ON** (white `OFF` light out; confirm green `OXY` pressure on `SD DOOR`).
2. **Overhead Center Column:**
   - **Exterior Lights:** **STROBE `AUTO`**, **BEACON `OFF`**, **WING `OFF`**, **NAV & LOGO `1`** (or `2`), **RWY TURN OFF `OFF`**, **LAND `RETRACT`**, **NOSE `OFF`**. *(Note: On Fenix Sharklet aircraft, exterior lights are crisp **LEDs**, while the red Beacon remains classic halogen!)*
   - **Signs:** **SEAT BELTS `ON`** *(only after refueling finishes!)*, **NO SMOKING `AUTO`**, **EMER EXIT LT `ARM`**.
   - **CABIN PRESS / AIR COND:** **MODE SEL `AUTO`**, **LDG ELEV `AUTO`**, **PACK FLOW `NORM`** (`HI` in hot weather / full A321!), **PACK 1 & 2 `ON`**, **ENG 1 & 2 BLEED `ON`**, **X BLEED `AUTO`**, **HOT AIR `ON`**.
   - **ANTI-ICE / PROBE HEAT:** **WING / ENG 1 / ENG 2 `OFF`**, **PROBE/WINDOW HEAT `AUTO`**.
   - **FUEL Panel:**
     - **A319 / A320:** Switch all six fuel pumps **ON** (**L TK 1 & 2**, **CTR TK 1 & 2**, **R TK 1 & 2**; `MODE SEL AUTO`, `X FEED OFF`).
     - **A321:** Switch **L TK 1 & 2** and **R TK 1 & 2 `ON`**; verify **CTR TK `MODE SEL AUTO`**, **`L & R XFR` pushbuttons `AUTO`** (dark—these control the A321's **center-tank jet-pump transfer valves**, since the A321 has no electric center-tank booster pumps feeding engines directly!), and on **ACT-equipped A321s**, verify **`ACT FWD XFR` / `MODE SEL AUTO`** are dark!
   - **HYD Panel:** **ENG 1 & 2 PUMPS `ON`**, **BLUE ELEC PUMP `AUTO`**, **PTU `AUTO`** (all dark), **YELLOW ELEC PUMP `OFF`**.
3. **Overhead Right Column & Main/Pedestal:**
   - **FLT CTL (`ELAC 2`, `SEC 2`, `SEC 3`, `FAC 2`) ON**, **SWITCHING Panel `NORM`**, **ISIS** horizon/QNH synced (or analog standby instruments on classic frames), **A/SKID & N/W STRG `ON`**, **RMP 1 & 2 `ON`**, **ATC/TCAS `STBY` + `ALT RPTG ON`** with squawk dialed.

### Step 1.4: Programming the MCDU (`DIFRIP` Flow)
1. **`DATA` -> `A/C STATUS`:** Verify exact variant (`A319`/`A320`/`A321`), engine model (**CFM56-5B** or **V2500-A5**), and AIRAC cycle.
2. **`INIT` (Page A):** Click **`INIT REQUEST*`** to import your SimBrief route, `FROM/TO`, `ALTN`, `FLT NBR`, `CI`, and `CRZ FL` -> press **`ALIGN IRS*`** -> press **`WIND* -> WIND REQUEST*`**.
3. **`F-PLN`:** Enter **`DEPARTURE`** (Runway/SID/Trans), verify en route airways, enter planned **`ARRIVAL`** (Runway/Approach/STAR), step through in **`ND PLAN`** mode, and `CLR` unwanted discontinuities (keep discontinuities after `MANUAL` vector legs).
4. **`RAD NAV`:** Confirm departure ILS / SID VORs auto-tuned.
5. **`INIT B` (Right Arrow, engines OFF):** Press **`ZFW / ZFWCG`** (`LSK 1R`) twice (or type in **metric tonnes**, e.g., `58.5/28.4` on A320, `50.2/26.5` on A319, or `68.4/31.2` on A321) and enter **`BLOCK`** fuel in tonnes (`LSK 2R`). Confirm **`TOW` ≤ MTOW** and **`LW` ≤ MLW** for your exact variant!
6. **`PERF TAKE OFF`:** Enter **`V1`**, **`VR`**, **`V2`**, **`TRANS ALT`**, **`THR RED / ACC`**, **`FLAPS/THS`**, and **`FLX TO TEMP`** directly from your Fenix EFB Departure Performance calculation (you can also uplink directly via `AOC`!).
   - *A321 Flap Choice Tip:* While the A319 and A320 almost always depart in **`CONF 1+F`**, heavy **A321** departures frequently use **`CONF 2`** (or **`CONF 3`** on shorter runways) to lower $V_R$ and gain extra tailstrike clearance!
7. **Glareshield & FCU:** Match **QNH** across Captain, FO, and ISIS; confirm **FD ON (`1FD2`)**, managed dashes (`---`) on SPD/HDG/V/S, dial **Initial Cleared Altitude** into **`ALT`**, verify cockpit sliding windows **CLOSED/LOCKED**, and brief the departure (explicitly briefing **tailstrike pitch limit** if flying the A321!).

---

## Phase 2: Pushback & Engine Start — CFM56-5B vs. IAE V2500-A5

Starting the **CFM56-5B** and the **IAE V2500-A5** uses the exact same cockpit switches—but the engine gauges, light-up choreography, soundscape, and redlines underneath are completely different!

### Step 2.1: Before Pushback & Start
1. Confirm boarding/refueling complete and all doors **CLOSED / SLIDES ARMED** on `SD DOOR` (notice **4 main doors per side** on the A321!).
2. Confirm **APU `AVAIL`** and **APU BLEED `ON`**. Deselect **EXT PWR** and disconnect GPU/jetway/chocks via **Fenix EFB** (or GSX Pro).
3. Switch **BEACON `ON`** and **SEAT BELTS `ON`**.
4. Connect pushback tug (GSX Pro or Fenix EFB pushback), wait for **`NW STRG DISC`**, release **Parking Brake**, and push back.

### Step 2.2: Engine Start Sequence (Engine 2 First, Then Engine 1)
1. Rotate **`ENG MODE`** from `NORM` to **`IGN/START`** (packs close automatically; `SD ENG` appears; verify bleed duct pressure **30–40 PSI**).
2. **Start Engine 2 First** (pressurizes **Yellow hydraulics** for parking/alternate brakes) by flipping **ENG MASTER 2 `ON`**, then once stabilized at `AVAIL`, flip **ENG MASTER 1 `ON`** (listen for the **PTU barking-dog self-test** beneath the cabin floor as Engine 1 begins spinning!).
3. **Monitor Engine-Specific Parameters Closely:**
   - **If Flying CFM56-5B ($N_1$ Primary Gauge):**
     - Starter spins $N_2$; at **~16% $N_2$**, one igniter (alternating A/B) fires and fuel introduces (~100–250 kg/h).
     - Watch **EGT** rise smoothly well below the **725°C ground-start limit**, **Oil Pressure ≥ 13 PSI**, and starter cut out at **50% $N_2$**.
     - Stabilized ISA ground idle (`AVAIL` green): **$N_1$ ~19–21%** | **$N_2$ ~59–63%** | **EGT ~400–450°C** | **FF ~240–300 kg/h**.
   - **If Flying IAE V2500-A5 (EPR Primary Gauge):**
     - Starter spins $N_2$; fuel and ignition engage smoothly around **~15–22% $N_2$**, accompanied by a deeper, slightly slower spool-up.
     - Watch **EGT** rise cleanly well below the **635°C ground-start limit** *(far lower than CFM56 because the V2500 measures EGT downstream of the 5-stage LP turbine!)*, **Oil Pressure ≥ 60 PSI** *(red warning below 60 PSI—nearly 5× higher than CFM56!)*, and starter cut out around **43–50% $N_2$**.
     - Stabilized ISA ground idle (`AVAIL` green): **EPR ~1.01** | **$N_1$ ~22–24%** | **$N_2$ ~58–62%** | **EGT ~380–430°C** | **FF ~280–340 kg/h**.

> [!WARNING]
> **CFM56-5B vs. IAE V2500-A5 Starter & Warm-Up Rules:**
> - **CFM56-5B Starter Duty Cycle:** Max 4 consecutive cycles of **2 minutes ON** (20-second pause between attempts; 15-minute cooldown after 4 cycles). Do not engage starter above **20% $N_2$**.
> - **IAE V2500-A5 Starter Duty Cycle:** Max **2 minutes ON** per cycle (20-second pause; 15-minute cooldown after 3 cycles). Never exceed **635°C** EGT during start!
> - **Warm-Up:** Allow **2–3 minutes** at idle after a cold start before applying takeoff thrust (wait until oil temperature is positive / in the green range).

---

## Phase 3: After Start, Flight Controls Check & Variant-Aware Taxi

### Step 3.1: After Start Flow
1. Rotate **`ENG MODE`** back to **`NORM`** (packs reopen).
2. Switch **`APU BLEED OFF`**, set **ENG ANTI-ICE (1 & 2) `ON`** if OAT ≤ 10°C with visible moisture/contaminated ramp, and switch **`APU MASTER SW OFF`**.
3. Pull **GROUND SPOILERS** up to **ARM**, press **RUDDER TRIM `RESET` (`0.0`)**, set **FLAPS** to your takeoff setting (**`1+F`** typical A319/A320; **`1+F` or `2`** typical A321), and roll the **Pitch Trim Wheel** to match `PERF TAKE OFF` `THS` inside the green band.
4. Check **`SD STS`** (`NORMAL`), disconnect pushback tug (`NW STRG DISC` gone), and run your **Flight Controls Check (`SD F/CTL`)**: hold Full Up / Down / Left / Right on the sidestick, then hold **`PEDAL DISC`** (or your `Water Rudder Toggle` binding) while sweeping Full Left and Full Right Rudder.

### Step 3.2: Taxi — Engine Idle Differences & A321 Tail Swing!
1. Turn **NOSE `TAXI`** and **RWY TURN OFF `ON`**, release **Parking Brake**, and perform an immediate **Brakes Check** (confirm triple indicator `BRAKE PRESS` drops to zero = Green normal brakes active).
2. **Engine Taxi Feel:**
   - **IAE V2500** engines produce noticeably higher idle residual thrust than **CFM56** engines—on a light A319/A320 IAE, the jet accelerates eagerly at idle! Conversely, a heavy **93-tonne A321** needs a smooth breakaway nudge (~25–30% $N_1$ / ~1.03–1.05 EPR) before pulling back to idle.
3. **Variant Turning Geometry (Crucial on the A321!):**
   - **A319 (20.5 m min turn radius):** Nimble and tight—its wingtip is the outermost point; anything the wings clear, the tail clears easily.
   - **A320 (~22.0 m min turn radius):** Track the yellow centerline along the **vertical grey post between PFD and ND**; modest over-steering around 90° turns keeps main gear centered.
   - **A321 (27.5 m min turn radius — 44.51 m length!):** Because Airbus stretched the fuselage **4.27 m ahead of the wing** and **2.67 m behind**, **you sit much farther ahead of the main gear** AND **the A321's tail swings wider than its wingtips in tight turns**! Deliberately **over-steer** taxiway intersections (wait until the centerline passes underneath your seat before turning sharply) and keep turns slow (**8–10 kt**; max **20 kt** in turns above 76 t).
4. **Carbon Brake Care:** Never drag the brakes—let straight taxi speed build toward **25–30 kt**, make **one firm smooth application down to ~10 kt**, and release. Monitor `SD WHEEL` (**< 300°C** before takeoff; use `BRAKE FAN` if needed, then switch `BRAKE FAN OFF` before entering the runway).

---

## Phase 4: Before Takeoff & Line-Up

1. **Holding Point Checks:**
   - Arm **`AUTO BRK MAX`** (arms RTO automatic full braking above **72 kt**).
   - Verify **Flaps**, **Pitch Trim**, **FCU Initial Altitude**, **`V1 / VR / V2`**, **`FLEX TEMP`**, **`FD ON` (`1FD2`)**, and **Brake Temps < 300°C** (`BRAKE FAN OFF`).
   - Confirm **`CABIN READY`** green on E/WD (automated via Fenix V3 Virtual Purser once cabin secure, or per your EFB setting).
   - Press **`T.O CONFIG`** on ECP and verify **E/WD `T.O MEMO` is ALL GREEN, ZERO BLUE** (`AUTO BRK MAX`, `SIGNS ON`, `CABIN READY`, `SPLRS ARM`, `FLAPS T.O`, `T.O CONFIG NORMAL`). *(Fenix V3 enforces full **`TOS1`** takeoff configuration validation—mismatching flap lever vs. MCDU `PERF` triggers an immediate amber warning!)*
2. **Line-Up Clearance:**
   - Radar **`SYS 1`** and **`PWS AUTO`**; **TCAS `TA/RA` (`ABV`)** and **XPDR `AUTO`/`ON`**.
   - **STROBE `ON`**, **LANDING `ON`**, **NOSE `T.O`**, **RWY TURN OFF `ON`**, **PACKS** per EFB Takeoff Calc (`ON` normal).
   - ND **`ARC` 10–20 NM**, **`CSTR`** on, check final clear, and taxi onto centerline.

---

## Phase 5: Takeoff & Initial Climb — CFM vs. IAE & A321 Tailstrike Discipline

### Step 5.1: Takeoff Roll & Rotation
1. **Chrono & Engine Stabilization:**
   - Start **`CHR`**, push sidestick **half-forward**, and smoothly stabilize both engines:
     - **CFM56-5B:** Stabilize at **~50% $N_1$** for ~2 seconds.
     - **IAE V2500-A5:** Stabilize at **~1.05 EPR** (~50% $N_1$) for ~2 seconds.
2. **Set Takeoff Thrust (`FLX/MCT` or `TOGA`):**
   - Push smoothly into **`FLX/MCT`** (or **`TOGA`**).
   - **Verify FMA:** `MAN FLX +XX` *(or `MAN TOGA`)* | `SRS` / `CLB` | `RWY` / `NAV` | `A/THR` (blue) | `1FD2`.
   - *(Fenix V3 **AutoTOGA** Note: If you accidentally leave an invalid FLEX temp entered or conditions violate FLEX rules, Fenix V3's FADEC automatically escalates thrust to `TOGA` just like the real service bulletin!)*
   - Monitor limits:
     - **CFM56-5B:** EGT ≤ **950°C** (5-min TO/GA), $N_1 \le 104\%$, $N_2 \le 105\%$.
     - **IAE V2500-A5:** EGT ≤ **635°C** (5-min TO/GA), $N_1 \le 100\%$, $N_2 \le 100\%$, Oil Press ≥ **60 PSI**.
3. **80–100 kt & $V_1$:** Steer strictly with rudder pedals; smoothly release forward stick between **80 kt and 100 kt**; remove your hand from the thrust levers at **`V1`** (reject below 100 kt for any major fault; between 100 kt and $V_1$ only for fire, engine failure, reverser unlock, sudden thrust loss, red ECAM warning, or unflyable aircraft).
4. **Variant-Specific Rotation at $V_R$:**
   - **A319 ("Pocket Rocket"):** Rotate smoothly at **~3°/s** toward SRS (~15°–18°). With a **13.9° compressed / 15.5° extended** tailstrike margin and huge thrust-to-weight ratio, the A319 leaps off the pavement and climbs like a business jet!
   - **A320 (Baseline):** Rotate smoothly at **~3°/s** to **~15°** (tailstrike limit **11.7° compressed / 13.5° extended**), tracking the green SRS bar ($V_2 + 10$ kt).
   - **A321 (Tailstrike Critical!):** Rotate deliberately and smoothly at **2° to 2.5°/s**—**never snatch the sidestick!** With **2.67 meters** of extra fuselage behind the wing, the A321's tail scrapes the runway at just **9.7° with struts compressed** (**11.2° struts extended**)! Pause smoothly around **10°** until the main wheels lift clear of the pavement, then continue up to the SRS Flight Director bar (~15°)!
5. **Positive Climb & Gear Up:** Verify positive climb and select **GEAR UP** well below **$V_{LO}$ retraction (220 KIAS / M0.54)**.

### Step 5.2: `LVR CLB` -> `CL` Detent & Flap Cleanup
1. Passing **Thrust Reduction Altitude (~1,500 ft AGL)**, FMA flashes **`LVR CLB`**. Pull both thrust levers back into **`CL`** -> FMA displays **`THR CLB`** and **`A/THR`** turns solid white. Engage **`AP1`** above 100 ft AGL (typically 400–1,000 ft).
2. Passing Acceleration Altitude, retract flaps strictly on the speed tape:
   - From `CONF 2`/`3`: passing green **`F`** -> **`FLAPS 1`** (`CONF 1+F`; remember auto-retract to `CONF 1` triggers at **210 KIAS** on all three variants!).
   - Passing green **`S`** -> **`FLAPS 0`** (clean wing).
3. Disarm **GROUND SPOILERS**, turn **NOSE** and **RWY TURN OFF `OFF`**, and verify **PACK 1 & 2 `ON`**.

---

## Phase 6: Climb, Cruise, Autoflight & Variant Fuel Architectures

### Step 6.1: Climb & Cruise Profile
1. Climb using **Managed `CLB`** (push `ALT` UP), **Open `OP CLB`** (pull `ALT` DOWN), or **`EXPED`** (best rate at Green Dot—never climb at high altitude in `V/S`).
2. Pull Baro to **`STD`** at Transition Altitude; passing **10,000 ft**, retract **LANDING** lights, release **SEAT BELTS** in smooth air, and accelerate to **290–300 KIAS / Mach 0.78** (safely beneath **$V_{MO}$ 350 KIAS / $M_{MO}$ 0.82**). Use **ENG ANTI-ICE** when TAT ≤ +10°C and SAT > −40°C in visible moisture (add **WING ANTI-ICE** if ice accretes).
3. **Cruise Altitude by Variant:**
   - **A319:** Light wing loading lets it climb briskly straight to **FL370–FL390** (ceiling **FL398**; **FL410** on mod-certified frames).
   - **A320:** Typically **FL340–FL380** (ceiling **FL398**), cruising at **Mach 0.78** (~445–455 KTAS; ~2,400–2,650 kg/h combined burn).
   - **A321 (Heavy):** When departing near 89–93.5 t, start cruise lower (**FL300–FL340**; check `MCDU PROG` **`OPT`** & **`REC MAX`**!) and step-climb toward FL360–FL380 as fuel burns off.

### Step 6.2: Fuel System Differences — A319/A320 5-Tank vs. A321 Jet-Pump & ACTs
Press **`FUEL`** on the ECP and compare the two completely different plumbing worlds:
- **A319 & A320 (5 Integral Tanks — ~23,724 L / ~18.7 t):**
  - **Center Tank** burns first (either via direct electric Center Tank pumps on older A320ceos, or transfer jet pumps on post-2014 production mods—pausing when slats are extended on takeoff).
  - **2× Inner Wing Tanks** feed the engines second.
  - **2× Outer Wing Tanks** stay full for **wing-root bending relief** until **either Inner Tank drops to 750 kg**, when all four transfer valves latch open automatically to gravity-drain both outer cells inward. *(Note: Hot IDG-cooling return fuel also recirculates to the outer tanks!)*
- **A321 (3 Integral Tanks + 0 / 1 / 2 ACTs — up to 30,030 L / ~23.7 t):**
  - **NO Outer Wing Tanks!** Each wing is a single unified wing tank feeding its engine directly via two electric booster pumps.
  - **Center Tank Jet Pumps:** The A321's center tank has **no electric fuel pumps feeding the engines directly**—instead, motive fuel tapped off the running wing pumps drives **Venturi jet pumps** (`L XFR` / `R XFR` valves) that siphon Center Tank fuel into the Left and Right Wing Tanks automatically!
  - **Additional Center Tanks (`ACT 1` & `ACT 2`, ~2,992 L each):** Removable fuselage tanks tucked inside the aft cargo hold! They never feed engines directly—using cabin/bleed air pressurization and transfer valves, **ACTs transfer automatically into the Center Tank first**, which then jet-pumps into the Wing Tanks (`ACT -> Center -> Wings`)! Monitor **`SD FUEL`** to confirm balanced transfer and fuel temp > **−47°C** (Jet A-1) / **−40°C** (Jet A).

> [!NOTE]
> **Why It Matters — IAE V2500 EPR Mode vs. `N1 MODE` Fallback:**
> On IAE V2500-powered Fenix jets, FADEC regulates thrust via **Engine Pressure Ratio (`EPR` = Turbine Exhaust Total Pressure $P_{t5}$ divided by Intake Total Pressure $P_{t2}$)**, which directly reflects true mass-flow thrust across altitude and temperature changes. If a freezing rainstorm blocks the $P_2/T_2$ intake sensor probe (or you fail it in Fenix Failures), the FADEC drops out of EPR mode into **`N1 RATED`** or **`N1 UNRATED`** backup mode (overhead **`ENG N1 MODE`** pushbuttons)—and you must fly $N_1$ limits carefully until clear!

---

## Phase 7: Descent Planning, Energy Management & Variant Approach Schedules

### Step 7.1: Descent Preparation (10–15 Minutes Before TOD)
1. Pull destination weather on **Fenix EFB** (or MCDU `AOC`), open **Fenix EFB -> Arrival Performance** to verify stopping distance and autobrake (`LO` dry long runway; `MED` short/wet runway—especially important on a heavy **77-tonne A321**!), and check **LW ≤ MLW** (**62.5 t** A319 / **66.0 t** A320 / **77.8 t** A321).
2. Verify arrival STAR/Approach on **`F-PLN`** and ILS frequency/course on **`RAD NAV`**.
3. Complete **`PERF -> APPR`**: enter `QNH`, `TEMP`, `MAG WIND`, `TRANS FL`, chart minimums (`BARO` or `RADIO`), and landing config (**`CONF FULL`** standard; **`CONF 3`** in gusty winds/windshear—press overhead **`GPWS -> LDG FLAP 3`**!).
   - *A321 `CONF 3` Warning:* Because the A321 already has a faster $V_{APP}$ (**140–155 KIAS**) and a tight **9.7°** tailstrike limit, landing **`CONF 3`** raises touchdown pitch attitude by ~1.5°–2°—only use `CONF 3` on the A321 when specifically warranted (gusts/windshear/abnormal), and fly the flare with extra precision!

### Step 7.2: TOD & Managed Descent
1. Cross-check `(T/D)` against:
   $$\text{Descent Distance (NM)} \approx \frac{\text{Altitude to Lose (ft)}}{1{,}000} \times 3 + 10\text{ NM}$$
2. Dial lower altitude into `ALT` and **Push `ALT` UP** for **Managed Descent (`DES`)** (`THR IDLE` | `DES` | `NAV`), monitoring the green `VDEV` yo-yo dot (or **Pull `ALT` DOWN** for unrestricted **`OP DES`**).
3. Use **Speedbrakes up to ½ (`HALF`)** if high on profile (remember **IAE V2500** engines and **Sharklet** wings are slipperier to slow down than classic CFM56 Wingtip-Fence airframes! Never use speedbrakes in `CONF FULL`—inhibited automatically—or below 1,000 ft AGL).
4. Passing **Transition Level**: push Baro (`UP`) to local **QNH**. Passing **10,000 ft**: **LANDING `ON`**, **SEAT BELTS `ON`**, press **`LS`** on EFIS for ILS approaches (leave `LS` **OFF** for RNAV/RNP **`FINAL APP`**!), decel to **250 KIAS**, set **TCAS `BLW`**.

### Step 7.3: Stabilized Approach Configuration Schedule (A319/A320 vs. A321 Double-Slotted Flaps)
Passing the **`(D)` Decel Point** (~15–20 NM out), verify `APPR PHASE` activates and decelerate cleanly down the ladder—**paying close attention to the A321's higher $V_{FE}$ limits and double-slotted flap angles**:

| Approach Gate / Distance | Target Speed | Flap Lever | A319 / A320 (Single-Slotted) | A321ceo (Double-Slotted) | Gear / Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **~15–20 NM (`(D)` Point)** | **Green Dot** (~200–225 kt) | `0` (Clean) | Slats 0° / Flaps 0° | Slats 0° / Flaps 0° | Verify `APPR PHASE`; **`LS` ON** (ILS); arm **`LOC`** |
| **~10–12 NM (LOC Intercept)** | **Decel to `S` Speed** | **`1`** (`CONF 1`) | Slats 18° / Flaps 0° (**max 230 kt**) | Slats 18° / Flaps 0° (**max 235 kt**) | Press **`APPR`** once cleared (`G/S` + `LOC` armed) |
| **~7–8 NM (1 dot below G/S)** | **Decel to `F` Speed** | **`2`** (`CONF 2`) | Slats 22° / Flaps 15° (**max 200 kt**) | Slats 22° / Flaps 14° (**max 215 kt**) | `G/S` capture; engage **`AP1 + AP2`** for CAT II/III |
| **~5–6 NM (2,000–2,500 ft)** | **≤ 180–190 KIAS** | **GEAR DOWN** | Max **250 kt** ext | Max **250 kt** ext | Arm **SPOILERS**; **NOSE `T.O`**, **RWY TURN OFF `ON`** |
| **~4–5 NM (~1,800 ft AGL)** | **Decel toward $V_{APP}$** | **`3`** (`CONF 3`) | Slats 22° / Flaps 20° (**max 185 kt**) | Slats 22° / Flaps 21° (**max 195 kt**) | Alternate landing config (press `LDG FLAP 3` if used) |
| **≥ 1,000 ft IMC / 500 VMC** | **$V_{APP}$** | **`FULL`** | Slats 27° / Flaps 40° (**max 177 kt**) | Slats 27° / Flaps 25° (**max 190 kt**) | **Stabilized!** Set **Missed Approach Alt** on FCU |

Verify **E/WD `LDG MEMO` is ALL GREEN, ZERO BLUE** (`LDG GEAR DN`, `SIGNS ON`, `CABIN READY`, `SPLRS ARM`, `FLAPS FULL`).

---

## Phase 8: Landing Technique — Flare Law & The A319 vs. A321 Touchdown Contrast

### Step 8.1: Manual Landing & Variant Flare Discipline
1. **Disconnect Autopilot** at **500–1,000 ft AGL** (double-tap red sidestick disconnect button), **leaving `A/THR` engaged in `CL`** so **Ground Speed Mini** automatically protects your approach energy in gusts.
2. **Flare Law Transitions at 50 ft & 30 ft RA:** At **50 ft RA**, the ELACs freeze autotrim and memorize approach pitch; at **30 ft RA**, they introduce a subtle **−2° nose-down bias** over 8 seconds so your hand naturally pulls back to flare.
3. **Variant-Specific Flare & Touchdown:**
   - **A319:** Light, crisp, and forgiving (~122–135 KIAS $V_{APP}$, **13.9°** compressed tailstrike limit). Flare gently around **25–30 ft RA**, pull thrust levers to **`IDLE`** at the **20 ft `RETARD`** callout, and touch down cleanly at ~5°–7° pitch.
   - **A320:** Classic balanced Airbus feel (~130–142 KIAS $V_{APP}$, **11.7°** compressed limit). Shift gaze down the runway at **30 ft RA**, add ~3°–4° pitch (total ~5°–7°), pull levers to **`IDLE`** at **20 ft `RETARD`**.
   - **A321 (Shallow Flare, Zero Float!):** Heavy inertia, **140–155 KIAS** $V_{APP}$, stronger ground-effect cushion, and a **9.7° compressed tailstrike limit** (normal A321 touchdown pitch is just **4.5°–5.5°**—never let pitch climb past **7.5°**, and heed any **`PITCH PITCH`** aural warning!). Begin a gentle, measured flare at **30 ft RA**, pull thrust levers cleanly to **`IDLE`** at **20–30 ft** *(do NOT carry residual power over the threshold or the A321 will float endlessly!)*, and **never pull aft stick to "try to grease" a bounced touchdown**—hold pitch steady and fly it cleanly onto the runway (or execute an immediate `TOGA` go-around from a high bounce!).
4. **Rollout, Spoilers & Reverse Thrust:**
   - Main wheel touchdown with levers at `IDLE` deploys **Ground Spoilers** automatically and activates **Autobrake (`LO` or `MED`)**.
   - Lower the nosewheel gently onto the runway (never hold the nose high!), pull levers into **`REV MAX`** (green **`REV`** on E/WD; note the IAE V2500 translating cowls and deeper reverse roar!), and track centerline strictly with rudder pedals.
   - Stow reversers back to **`REV IDLE`** at **70 kt** and full **`IDLE`** by **60 kt**, tap manual toe brakes to disengage Autobrake, and vacate cleanly (**≤ 15 kt** high-speed exit; **≤ 8–10 kt** 90° turn—remember **A321 tail swing**!).

### Step 8.2: CAT III Dual-Autopilot Autoland
With **`AP1 + AP2`** active (`CAT 3 DUAL`), **`LS` ON**, and winds inside **30 kt HW / 20 kt XW / 10 kt TW**, monitor **`LAND`** (< 400 ft RA) -> **`FLARE`** (~40 ft RA) -> pull thrust levers to **`IDLE`** at the **10 ft `RETARD`** callout -> **`ROLL OUT`** (disconnect AP when ready to brake manually and vacate).

---

## Phase 9: After Landing, Cool-Down & Securing (Cold & Dark)

### Step 9.1: Runway Vacated
1. **GROUND SPOILERS `DISARM`**, **FLAPS `0` (UP)**, **STROBE `AUTO`**, **LANDING `RETRACT`**, **NOSE `TAXI`**, **Weather Radar `SYS OFF` / `PWS OFF`**, **TCAS `STBY`**, **ANTI-ICE `OFF`**.
2. **Start Honeywell 131-9(A) APU:** Press **APU MASTER SW `ON`**, wait **~3 seconds** for flap open, then press **APU START `ON`**.
3. Check **`SD WHEEL` Brake Temperatures** (turn **`BRAKE FAN ON`** if approaching/above **300°C**—especially after a heavy A321 landing!).
4. **3-Minute Cool-Down Timer:** Allow **at least 3 minutes** at idle/low taxi thrust after stowing reversers before engine cutoff so turbine casings stabilize thermally.

### Step 9.2: Gate Parking, Engine Shutdown & Securing
1. Extinguish **NOSE** and **RWY TURN OFF** lights before turning onto the stand; stop precisely on your variant stop bar (**A319 / A320 / A321** marks differ significantly along the lead-in line!).
2. Set **PARKING BRAKE `ON`** and place **Chocks** via Fenix EFB / GSX (if any brake is **> 500°C**, release Parking Brake once Chocks are set!).
3. Confirm **APU `AVAIL`** (or **EXT PWR `ON`**), switch **APU BLEED `ON`**, verify **3-minute cool-down** complete, and flip **ENG MASTER 1 & 2 `OFF`**.
4. Once $N_1 < 10\%$, switch **BEACON `OFF`**, **SEAT BELTS `OFF`**, turn all wing/center **FUEL PUMPS `OFF`**, turn **BRAKE FAN `OFF`** once cooled (< 150°C), and open doors / initiate GSX deboarding via Fenix EFB.
5. **Securing (Cold & Dark):** Rotate **ADIRS `IR 1–3` `OFF`**, **CREW OXYGEN `OFF`**, **EMER EXIT LT `OFF`**, **NO SMOKING `OFF`**, **NAV & LOGO / Exterior Lights `OFF`**, **APU BLEED `OFF`**, **APU MASTER SW `OFF`** *(wait ~2 minutes for APU cool-down and flap closure!)*, deselect/disconnect **EXT PWR**, and press **BAT 1 & BAT 2 `OFF`**.

---

## Quick-Reference Sheet — Airbus A320ceo Family (A319 / A320 / A321 — CFM56-5B & IAE V2500-A5)

### 1. Power, Thrust Detent & Configuration Schedule

| Flight Phase | Thrust Lever Detent | CFM56-5B ($N_1$) / IAE V2500 (EPR) | EGT Target (CFM / IAE) | Flap / Slat Config | Gear / Spoilers | Target Airspeed / Mach |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Ground Idle / Warm-Up** | `IDLE` | ~20% $N_1$ / ~1.01 EPR (~23% $N_1$) | ~420°C / ~400°C | `CONF 0` | DOWN / Disarmed | 0 kt (2–3 min warm-up if cold) |
| **Taxi (Straight / Turn)** | `IDLE` (≤ 30% breakaway) | ~20–30% $N_1$ / ~1.01–1.05 EPR | ~430–500°C / ~400–450°C | `1+F` (A319/320) or `1+F`/`2` (A321) | DOWN / ARMED | ≤ 30 kt straight / 8–10 kt turns |
| **Takeoff Roll** | `FLX/MCT` or `TOGA` | 85–104% $N_1$ / 1.35–1.60 EPR | ≤ **950°C** / ≤ **635°C** (5-min) | `1+F` / `2` / `3` | DOWN / ARMED (`MAX`) | $V_1$ / $V_R$ -> $V_2 + 10$ |
| **Initial Climb (> THR RED)** | `CL` (`A/THR` Active) | `THR CLB` (~84–94% $N_1$) | ≤ 880°C / ≤ 590°C | Retract at `F` -> `1`, `S` -> `0` | UP / Disarmed | 250 KIAS (< 10,000 ft) |
| **En Route Climb** | `CL` (`A/THR` Active) | `THR CLB` | ≤ 880°C / ≤ 590°C | `CONF 0` (Clean) | UP / Disarmed | 290–300 KIAS / M0.78 |
| **Normal Cruise (FL300–398)** | `CL` (`A/THR` Active) | `MACH` (~80–88% $N_1$) | ~650–800°C / ~460–550°C | `CONF 0` (Clean) | UP / Disarmed | **M0.78** (~445–455 KTAS) |
| **Descent (TOD -> 10,000 ft)** | `CL` (`A/THR` Active) | `THR IDLE` (~24–35% $N_1$) | ~400–520°C / ~360–440°C | `CONF 0` (Spdbrk ≤ ½) | UP / Retracted | M0.78 -> 280–300 KIAS -> 250 KIAS |
| **Intermediate Approach** | `CL` (`A/THR` Active) | `SPEED` (~35–55% $N_1$) | ~460–600°C / ~390–470°C | `CONF 1` -> `CONF 2` | UP -> DOWN (2,000–2,500 ft) | Green Dot -> `S` -> `F` Speed |
| **Final Approach (Stabilized)** | `CL` (`A/THR` Active) | `SPEED` (~45–60% $N_1$) | ~500–650°C / ~420–500°C | `CONF FULL` (or `CONF 3`) | DOWN / ARMED (`LO`/`MED`) | **$V_{APP}$** (~122–135 A319 / ~130–142 A320 / ~140–155 A321) |
| **Flare & Rollout** | `IDLE` (20 ft) -> `REV` | Idle -> Reverse | ≤ 850°C / ≤ 590°C | `CONF FULL` | Auto-Spoilers + Autobrk | Stow Rev 60–70 kt; vacate ≤ 15 kt |
| **Gate Cool-Down & Cutoff** | `IDLE` -> `MASTER OFF` | ~20% $N_1$ / ~1.01 EPR | ~420°C / ~400°C | `CONF 0` | Chocks / Park Brk | Min **3 min** idle before cutoff |

---

### 2. Airspeed, Flap, Tailstrike & Structural Limitations (A319 / A320 / A321ceo)

| Limitation / Parameter | A319 / A320ceo Limit | A321ceo Limit | Operational / Engineering Notes |
|:--- |:--- |:--- |:--- |
| **$V_{MO}$ / $M_{MO}$** (Max Operating) | **350 KIAS / Mach 0.82** | **350 KIAS / Mach 0.82** | Clean configuration; crossover near FL245 ISA |
| **$V_{FE}$ — CONF 1** (Slats Only) | **230 KIAS** (18° / 0°) | **235 KIAS** (18° / 0°) | Holding & initial approach |
| **$V_{FE}$ — CONF 1+F** (Takeoff) | **215 KIAS** (18° / 10°) | **225 KIAS** (18° / 10°) | Flaps auto-retract to `CONF 1` at **210 KIAS** on all variants |
| **$V_{FE}$ — CONF 2** | **200 KIAS** (22° / 15°) | **215 KIAS** (22° / 14°) | A321 uses **double-slotted** Fowler flaps |
| **$V_{FE}$ — CONF 3** | **185 KIAS** (22° / 20°) | **195 KIAS** (22° / 21°) | Intermediate approach / alternate landing config |
| **$V_{FE}$ — CONF FULL** | **177 KIAS** (27° / 40°) | **190 KIAS** (27° / 25°) | Speedbrakes inhibited in `CONF FULL` |
| **$V_{LO}$** (Gear Ext / Ret) | **250 kt (M0.60)** / **220 kt (M0.54)** | **250 kt (M0.60)** / **220 kt (M0.54)** | Retraction lower due to gear-door airloads |
| **$V_{LE}$ / $M_{LE}$** (Gear Extended) | **280 KIAS / Mach 0.67** | **280 KIAS / Mach 0.67** | Maximum flight speed with gear locked down |
| **Max Tire / Wiper / Window Speed** | **195 kt** / **230 kt** / **200 kt** | **195 kt** / **230 kt** / **200 kt** | Tire ground speed / windshield wiper / open sliding window |
| **Max Operating Altitude** | **FL398** clean / **FL200** flaps | **FL398** clean / **FL200** flaps | Legacy FM FL391; mod-certified A319 up to FL410 |
| **Maneuver Load Factor (Normal Law)** | **−1.0g to +2.5g** clean / **0 to +2.0g** flaps | **−1.0g to +2.5g** clean / **0 to +2.0g** flaps | Automatically enforced by ELAC/SEC computers |
| **Tailstrike Pitch Limit (Comp / Ext)** | **A319: 13.9° / 15.5°** · **A320: 11.7° / 13.5°** | **A321: 9.7° / 11.2°** | A321 normal touchdown pitch is **4.5°–5.5°** (never > 7.5°) |
| **Crosswind / Tailwind / Autoland** | **38 kt** XW (35 TO) / **10 kt** TW | **38 kt** XW (35 TO) / **10 kt** TW | Autoland: **30 kt HW / 20 kt XW / 10 kt TW** |
| **Nosewheel Steering / Turn Radius** | **±75°** Tiller · **20.5 m** (319) / **~22 m** (320) | **±75°** Tiller · **27.5 m** (tail-swing!) | Rudder pedals ±6°; taxi ≤ 30 kt straight / ≤ 20 kt turns > 76 t |

---

### 3. Weights, Fuel, Engine & Systems Operating Limits

| System / Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **A319 Weights (MTOW / MLW / MZFW)** | — | OEW ~40.8–44.2 t | **75.5 t** / **62.5 t** / **58.5 t** *(MRW 75.9 t)* |
| **A320 Weights (MTOW / MLW / MZFW)** | — | OEW ~42.6–45.0 t | **77.0–78.0 t** / **66.0 t** / **62.5 t** *(MRW 77.4–78.4 t)* |
| **A321 Weights (MTOW / MLW / MZFW)** | — | OEW ~48.5–51.5 t | **89.0–93.5 t** / **77.8 t** / **73.8 t** *(MRW 89.4–93.9 t)* |
| **Usable Fuel (A319/320 vs. A321)** | Final Res (30 min) | 5 tanks (319/320) vs. 3 tanks + 0–2 ACTs (321) | **~23,724 L (~18.7 t)** (319/320) · **~30,030 L (~23.7 t)** (A321 w/ 2 ACTs) |
| **Fuel Temperature (Jet A-1 / Jet A)** | **−47°C** (Jet A-1) / **−40°C** (Jet A) | −35°C to +35°C | **+54°C** |
| **CFM56-5B Rotor & EGT Limits** | Idle: ~20% $N_1$ / ~61% $N_2$ | MCT EGT **915°C** | **104% $N_1$ / 105% $N_2$** · EGT: **725°C** Start / **950°C** TOGA (5m; 10m OEI) |
| **CFM56-5B Oil Pressure & Temp** | **13 PSI** min | 25–65 PSI / 50°C–130°C | **140°C** continuous / **155°C** transient (15 min) |
| **IAE V2500-A5 Rotor & EGT Limits** | Idle: ~1.01 EPR / ~23% $N_1$ | MCT EGT **610°C** *(5,650 / 14,950 RPM)* | **100% $N_1$ / 100% $N_2$** · EGT: **635°C** Start / **635°C** TOGA (5m; 10m OEI) |
| **IAE V2500-A5 Oil Pressure & Temp** | **60 PSI** min *(red warning!)* | 65–145 PSI / 50°C–145°C | **155°C** continuous / **165°C** transient (15 min) |
| **Hydraulic Pressure (GREEN / BLUE / YELLOW)** | Low-press < 1,450 PSI | **3,000 PSI (±200 PSI)** | **3,200 PSI** max; PTU triggers at **> 500 PSI** ΔP |
| **Electrical Power (2× IDG / 131-9A APU / RAT)** | 25.5 V DC min (`BAT 1 & 2`) | **2× 90 kVA** IDGs (115V / 400 Hz) | **90 kVA** APU Gen / **200 A** per TR / **5 kVA** RAT |
| **Cabin Pressurization Differential** | **−1.0 PSI** (Max Negative) | ~6,000–7,400 ft cabin at FL370–390 | **+8.6 PSI** Safety Relief Valve (+8.06 PSI normal max) |
| **Carbon Brake Temperature (4 Main Brakes)** | Ambient | < 300°C before takeoff | **300°C** Takeoff Limit (no park brk > **500°C** w/ chocks) |
