# "Wait — Why Does This Airbus Have a Yoke, Moving Throttles, and Five Tonnes of Fuel in Its Tail?"
### The Physics, Quirks, and Engineering Story of Flying the Airbus A300-600R / A300-600RF (iniBuilds A300-600R Airliner, MSFS 2020 & MSFS 2024)

> *Anyone can click six switches on an overhead panel and push a throttle forward because a checklist told them to. It is an entirely different thrill to understand why a 170-tonne twinjet demands six mechanical flight-control levers before its autopilot wakes up, why two engines hanging on the exact same wing disagree by 310°C on their exhaust redlines, and why pumping kerosene twenty-five meters aft into its tailplane makes the whole airplane slice cleaner through the stratosphere.*

---

## Prologue: Walking Under the Twinjet That Wasn't Supposed to Exist

Before you climb the airstairs (and if you are flying the **MSFS 2024 Premium Edition**, you can literally stroll up the passenger or freighter stairs in walkaround mode!), pause out on the concrete ramp and walk slowly around the nose of the **Airbus A300-600R** — or its windowless overnight-express twin, the **A300-600RF** freighter.

Measure it with your eyes. The fuselage is **5.64 meters (222 inches)** in external diameter — wide enough for **2-4-2** passenger seating upstairs, or **two standard LD3 containers sitting side by side** in the belly, or **21 to 22 towering 96-inch cargo pallets** down the reinforced main deck of a freighter. From nose cone to tailcone it stretches **54.08 meters (177 ft 5 in)**; from wingtip fence to wingtip fence it spans **44.84 meters (147 ft 1 in)**, supporting **260 square meters (2,800 sq ft)** of thick supercritical wing.

Now step back and count the engines.

One on the left. One on the right. *That's it.*

Today a twin-engine widebody looks completely ordinary — the 777, 787, A330, and A350 own the planet's skies. In 1970, putting **only two engines** underneath a 250-to-300-seat widebody fuselage sounded borderline lunatic. Every established American giant — Boeing's 747, McDonnell Douglas's DC-10, Lockheed's L-1011 TriStar — carried **three or four** engines. Airlines swore nobody would buy a big widebody twin. Yet out of a scrappy four-nation European consortium came an airplane that not only proved the skeptics dead wrong, but quietly birthed one of the two aerospace superpowers on Earth.

> **Historical Detour — October 28, 1972, & The Free-Trial Gamble That Saved Airbus**
>
> On **October 28, 1972**, test pilot Max Fischl lifted the prototype **Airbus A300B1 (`F-WUAB`)** off the runway at **Toulouse-Blagnac**, making aviation history as the **world's first twin-engine widebody airliner**. Air France put the type into revenue service on **May 30, 1974**, and the physics was immediately undeniable: dropping a third engine out of the tail saved tonnes of dead structural weight, drag, and maintenance hours on dense short-to-medium routes.
>
> Yet by 1977, Airbus was staring into an abyss. Orders had dried to a trickle, **not a single U.S. airline** had bought an A300, and four freshly built, unsold **"white-tail"** airframes sat gathering dust on the Toulouse tarmac. Desperate to crack America, Airbus made one of the boldest sales bets in industrial history. When **Eastern Air Lines** — led by former **Apollo 8 commander Frank Borman** — evaluated new widebodies, Airbus offered those four completed white-tails on a **no-cost, six-month "try before you buy" trial lease**.
>
> Eastern put the first A300 into revenue service on **December 13, 1977** along the busy New York–Miami corridor. Fuel burn and dispatch reliability crushed Eastern's three-engine L-1011s so decisively that on **April 6, 1978**, Borman signed a landmark order for **23 A300s** plus options. The backlash in Washington was ferocious: Congressional hearings erupted, and McDonnell Douglas VP Charles Forsyth reportedly telephoned Borman to accuse the former astronaut of being "unpatriotic." Borman calmly asked Forsyth what brand of luxury car he drove — knowing it wasn't American — and reminded critics that the A300's most expensive single components, its **General Electric CF6** turbofans, were built right in the United States. That single Eastern deal broke the American monopoly and saved Airbus Industrie from extinction.

Now walk back to the engine nacelle — and if you are in the **GE CF6-80C2A5** variant in MSFS 2024 Premium, unlatch and swing open the **fan cowling** to peek at the plumbing! Look at the squat, muscular **93-inch (GE)** or **94-inch (PW)** fan staring back at you, then stroll aft beneath the horizontal stabilizer. Tap the underside of the tailplane. It sounds hollow — because inside that tailplane sits a **6,150-liter (4,920 kg)** fuel tank!

Let's climb the stairs, step into the **Forward-Facing Crew Cockpit**, and see how all this 1980s iron-and-CRT genius actually flies.

---

## Chapter 0: Getting Your Bearings in the iniBuilds A300-600R Airliner

Step across the threshold into the cockpit and pause for three seconds. If you normally fly modern Airbuses (A320, A330, A350, A380), your brain will immediately throw a polite warning flag:
- **There is a massive Control Yoke right between your knees** — no sidestick, and **no Airbus Normal Law fly-by-wire**!
- **There are NO `CL` / `FLX` / `TOGA` detents on the throttle quadrant** — the **autothrottle physically drives the levers forward and aft** via electric servos, just like a Boeing!
- **Beside the two early-generation CRT ECAM screens**, a vertical stack of **classic round-dial engine gauges** stares right at you!

The **iniBuilds A300-600R Airliner** (for **MSFS 2020** and **MSFS 2024** — available as the free **Compatible Edition** and the native **MSFS 2024 Premium Edition v1.0.5–v1.0.7+**) models both **Passenger (`A300-600R`)** and **Freighter (`A300-600RF`)** variants across both **GE CF6-80C2A5** (`A300-605R`) and **Pratt & Whitney PW4158** (`A300-622R`) engines.

Before you touch the battery switches, lock in **four simulation essentials**:

1. **Mandatory EFB Throttle Calibration (Continuous Moving Axis, NOT Detents):** Open **EFB -> Settings -> Throttle Calibration**. First set **`REVERSE ON AXIS`** to **`YES`** (if your hardware quadrant pulls aft into a reverse axis range) or **`NO`** (if you trigger reverse via a button/detent switch). Click **`START CALIBRATION`**, set your hardware levers to physical idle and press **`SET IDLE POSITION`**, push full forward and press **`SET TOGA POSITION`**, and confirm the green **`THROTTLE CALIBRATION IS SAVED`** bar. *(If calibration ever misbehaves, toggle `REVERSE ON AXIS` between `YES`/`NO` to reset, or delete `ThrottleData.ini` inside the aircraft's `WASM/work` folder.)*
2. **Never Touch the Default MSFS Weight & Balance Menu:** Always load passengers, freighter **ULDs** (Unit Load Devices), and fuel exclusively through the **EFB -> Weight & Balance** pages (ideally via **SimBrief** import). Stock MSFS sliders corrupt the four-zone tank distribution (Outer, Inner, Center, and Tail Trim Tank) and ruin your live CG calculation.
3. **Sync Weight Units (`KG` vs. `LBS`):** European/Asian passenger fleets fly **kilograms**, while U.S. express freighter fleets (FedEx, UPS) fly **pounds**. Match **EFB -> Settings**, **SimBrief**, and the **MCDU** — and remember that the MCDU `INIT B` page expects weights in **thousands** (metric tonnes or thousands of pounds: `122,400 kg` = `122.4`).
4. **Pick Your Avionics & QoL Options in the EFB Before Preflight:**
   - **Classic Radio Stack vs. Modern IDC (Integrated Display Control):** Swap the **Center Pedestal** between the original 1980s dual VHF/HF rotary radios and the modernized **IDC** retrofit (combining radio tuning, transponder/TCAS, and **CPDLC** via Hoppie / BeyondATC / SayIntentions).
   - **Charts, Curved Path & Pause at TOD:** View **Navigraph** or **LIDO** charts (added in v1.0.5+) right on the EFB, enable **Curved Path** LNAV turn rendering, and toggle **Pause at TOD** (v1.0.7+) if you want the sim to auto-pause before Top of Descent during long overnight cargo runs.
   - **MSFS 2024 Premium Extras:** Toggle **Engine Covers, Pitot Covers & Chocks** from the EFB (you can also disable covers by default on Cold & Dark spawns), watch **dynamic nitrogen-pressure tire deformation** squat realistically as cargo pallets load aboard, and check **EFB -> Maintenance** regularly because iniBuilds persists **brake wear, tire wear, oil consumption, hydraulic fluid, and APU wear** across flights!
   - **Hardware Bindings:** Bind a **Nosewheel Steering / Tiller axis** (or enable rudder-linked steering in the EFB), **Electric Pitch Trim** on your yoke hat switch, **Autopilot Disconnect**, **Autothrottle Disconnect**, and note that the A300 has **five flap detents** (`0/0`, `15/0`, `15/15`, `15/20`, `30/40`).

---

## Chapter 1: Cold & Dark — How Airbus Fired the Flight Engineer (and Kept Six Iron Levers)

Sit in the quiet, dark flight deck. Before energizing **115 V / 400 Hz** across the airframe, verify every mechanical lever on the **Center Pedestal** and **Main Instrument Panel** is in its safe home: **FUEL Control Levers (1 & 2) OFF**, **Thrust Levers IDLE** (reversers stowed), **Parking Brake ON** (check pressure on the triple gauge), **Speedbrake RET**, **Slats/Flaps `0/0`**, **Landing Gear DOWN**, **Wipers OFF**, **Weather Radar OFF**.

Open the **EFB -> Ground Equipment**, verify **Wheel Chocks SET**, remove **Engine & Pitot Covers** (if attached), check **EFB -> Maintenance** for healthy tires, brakes, oil, and hydraulic fluid, and plug in the **GPU**.

Now reach up to the center of the **Overhead Panel** (`ELEC PWR`):
1. Press **BAT 1**, **BAT 2**, and **BAT 3** to **ON / AUTO** (confirm ≥ **25.5 V** on `ELEC IND`).
2. See green **`AVAIL`** on **EXT PWR**? Press it **ON** (`AVAIL` out, blue `ON` illuminated). Six cathode-ray tubes — Captain & FO **PFDs** and **NDs**, plus the Upper **ECAM `E/WD`** and Lower **ECAM `SD`** — glow to life!
3. Check **APU FIRE**, **ENG 1 FIRE**, and **ENG 2 FIRE** handles IN and guarded, then run **FIRE TESTS** (confirm chime, Master Warning, red handles, `SQUIB`/`DISCH` lights, and ECAM fire warnings).
4. Start the **Garrett/Honeywell GTCP331-250F APU**: press **APU MASTER SW ON**, wait ~3 seconds for the air intake flap to open on Lower **ECAM `APU`**, then press **APU START ON**. Watch $N$ climb to **100%** while EGT stays comfortably below its **585°C** max continuous limit until green **`AVAIL`** illuminates. Leave **APU GEN ON** (dark/auto).

Wait a second — look up at the **Overhead Panel** you are about to scan, then glance down at those two **ECAM** CRTs sitting right next to the classic round engine dials. *Why is this cockpit laid out so differently from the earlier 1974 A300B4 — and why does it look half-analog, half-A320?*

> **Historical Detour — 1982–1984: The Forward-Facing Crew Cockpit (FFCC) Revolution**
>
> The original 1974 **A300B2 / B4** carried a **three-person crew**: Captain, First Officer, and a sideways-facing **Flight Engineer** staring at a wall of 300+ switches, gauges, and circuit breakers. When Airbus developed the shortened **A310** and modernized **A300-600** (entering service in **1984**), European and U.S. pilot unions fought fiercely over whether a giant widebody could safely be flown by **two pilots**.
>
> Airbus's answer was the **Forward-Facing Crew Cockpit (FFCC)** — the blueprint for every commercial airliner built since. By automating electrical bus switching, bleed-air regulation, and fuel sequencing onto a dark-cockpit overhead ("lights out = normal") and inventing the **Electronic Centralized Aircraft Monitor (ECAM)** to automatically pop up the exact system schematic and checklist whenever something failed, Airbus proved two pilots had *lower* workload than three! Yet 1980s CRT reliability rules still kept **dedicated round-dial primary engine gauges** ($N_1$/EPR, EGT, $N_2$, Fuel Flow) bolted directly into the center instrument panel beside the two ECAM tubes — giving the A300-600R its unforgettable "cyberpunk-classic" aesthetic.

### Loading the Jet, Aligning the Lasers & The Six Sacred Overhead Levers
5. **EFB SimBrief Import & Weight/Balance:** Pull your **SimBrief OFP** on the **EFB Dashboard** (and open **Navigraph** or **LIDO** charts). Load passengers + lower-deck **LD3s** (or up to **21–22 main-deck 96-in ULDs** on the **A300-600RF** — watch CG closely with dense cargo!) and Block Fuel (max **68,150 L / 54,520 kg** @ 0.80 kg/L or **53,505 kg** @ 0.785 kg/L across Outer, Inner, Center, and Trim Tank). Verify **MZFW ≤ 130,000 kg**, **MTOW ≤ 170,500 kg** (optional high-gross **171,700 kg**), and planned **MLW ≤ 140,000 kg** (optional **140,600 kg**). Run the **EFB Takeoff Calculator** for **$V_1$, $V_R$, $V_2$**, **FLEX Temp**, and **Takeoff Stabilizer Trim (THS)**.
6. **Overhead Scan (Left -> Center -> Right, Bottom -> Top):**
   - **Left Column:** Twist **`IR 1`, `IR 2`, `IR 3`** straight from `OFF` to **`NAV`** — three ring-laser gyroscopes immediately start measuring **Earth's 15°/hour rotation** via the optical Sagnac effect to find True North! Verify **OXYGEN CREW SUPPLY ON**, **HYD PWR** engine-driven pumps **ON** (dark; electric pumps OFF), **SERVO CTL** all **ON**, **FLT RCDR `GND CTL` ON**, and **EXT LIGHTS** (`NAV ON`, `LOGO` as req, rest `OFF`).
   - **Center Column — STOP AND ENGAGE THE SIX FLIGHT CONTROL LEVERS!**
     - **PITCH TRIM 1 & PITCH TRIM 2:** **ON**.
     - **YAW DAMPER 1 & YAW DAMPER 2:** **ON**.
     - **ATS 1 & ATS 2 (Auto-Thrust System):** **ON**.
     - *Why on earth are those six big mechanical levers sitting right over your head instead of hidden inside a computer?* Because on a **hydro-mechanical** airliner, computers do not fly the flight controls directly — electric and hydraulic actuators **clutch into** mechanical linkages! Those six switches physically engage the servo clutches driven by the dual **Flight Augmentation Computers (FACs)** and **Thrust Control Computers (TCCs)**. Leave `PITCH TRIM 1/2` OFF and your yoke trim hat does nothing; leave `YAW DAMPER 1/2` OFF and Dutch roll creeps in; leave `ATS 1/2` OFF and the moving autothrottle refuses to wake up!
   - Finish **Center & Right Columns:** Check **ELEC PWR** dark/auto, **ENG** EEC/PMC **ON** & **IGNITION OFF**, **FUEL** **TRIM TANK `AUTO`** + all wing pumps **ON** once fueled (Center Tank pumps ON only if Center Tank has fuel > 500 kg), **CABIN PRESS `AUTO`** + `LDG ELEV AUTO`, **WINDOW HEAT & PROBE HEAT ON**, **NO SMOKING `AUTO`**, **SEAT BELTS ON**, **EMER EXIT LT `ARM`**, test **CARGO SMOKE DET** (including Main Deck on Freighter!), verify **ENG BLEEDS ON**, **X-BLEED `AUTO`**, press **APU BLEED ON** (~30–40 PSI on Lower ECAM `BLEED`), **PACK 1 & 2 ON**, **AVIONICS VENT `AUTO`**.
7. **MCDU / FMS (`DIFRIP`), TRP & Glare Shield:**
   - Program the **Center Pedestal MCDU**: verify `DATA`, run **`INIT A`** (`INIT REQUEST*`, `FROM/TO`, `ALTN`, `CI`, `CRZ FL` ≤ FL400, **`ALIGN IRS*`**), enter **`F-PLN`** (SID, route, STAR/Approach — step through on `ND PLAN` to clear discontinuities), check **`RAD NAV`**, enter **`INIT B`** (`ZFW/ZFWCG`, `BLOCK` fuel in tonnes or 1,000s of lb — must be done *before* engine start!), and populate **`TO / APPR`** (`V1`, `VR`, `V2`, `FLAP/SLAT`, `FLEX TO`, `THR RED` 1,500 ft, `ACCEL` 1,500–3,000 ft, `TRANS ALT`).
   - On the **Thrust Rating Panel (TRP)** (**Main Instrument Panel**, upper center), press **`TO`** or **`FLEX`** and dial your **FLEX Temp** so the amber thrust bugs slew onto the **$N_1$** (GE) or **EPR** (PW) gauges!
   - On the **Glare Shield (FCU & EFIS)**: set local **QNH** (Capt/FO/Standby), **`FD 1 & 2` ON**, dial **`V2`** in `SPD`, **Runway Heading** in `HDG` (arm **`NAV`** if departing RNAV SID), and **Initial Cleared Altitude** in `ALT`. Tune radios/Squawk on the **Classic Stack** or **Modern IDC** (`XPDR STBY`), lock cockpit windows, and verify all doors closed on Lower **ECAM `DOOR`**.

---

## Chapter 2: Pushback & Waking Two Titans — Why GE and Pratt Disagree by 310°C

Disconnect **EXT PWR** (`OFF` on Overhead), remove **GPU, Airstairs/Cargo Loaders, and Wheel Chocks** via **EFB -> Ground Equipment**, flip the red **BEACON ON**, switch **Transponder** to **`XPDR`** (`TCAS STBY`), verify slides armed / main-deck cargo door locked on `SD DOOR`, and call the pushback tug (`NW STRG DISC` appears on ECAM; release **Parking Brake**).

Now switch **PACK 1** and **PACK 2** **OFF** on the **Overhead Panel** (verifying **APU BLEED ON** and ≥ **30 PSI** duct pressure on `SD BLEED`) so every gram of compressed APU air drives the pneumatic air-turbine starter.

### Starting Engine #2 First, Then Engine #1
1. Rotate **IGNITION** (**Overhead Panel**) to **`A`** (Captain PF) or **`B`** (First Officer PF) to share igniter wear.
2. Press **`ENG 2 START`** (**Overhead Panel**) — blue `ON` lights up and the pneumatic start valve cracks open! Start your **Chronograph** (max **5 min** continuous starter duty; cool-down after 2 cycles on CF6 or 3 on PW).
3. Watch the **$N_2$** dial climb smoothly — **do NOT introduce fuel early!** Wait until **$N_2$ reaches 18–20%** (minimum **15–16%** max motoring), then lift and move **Engine #2 FUEL Control Lever** (**Center Pedestal**) to **`ON`**.
   - *Why wait until 18–20% $N_2$ instead of tossing fuel in at 10%?* Because inside a jet combustor, **75% of the compressor airflow doesn't burn at all — it acts as a cooling blanket** around the flame tube and high-pressure turbine blades! Introduce Jet A-1 at too low an $N_2$ and you get a fuel-rich fireball with too little cooling air mass flow: a classic **hot start** that can melt first-stage turbine blades in seconds!
4. Within 10–15 seconds, watch **Fuel Flow**, **EGT**, and **$N_1$** come alive — and notice something wild depending on which engine is bolted to your pylon:
   - **GE CF6-80C2A5 (`A300-605R`):** Ground-start EGT redline is **750°C** (Takeoff **960°C**, MCT **925°C**, Transient **965°C**). Starter cuts out at **50% $N_2$** (never re-engage above **30% $N_2$**!). Stabilized idle: $N_1$ ~**20–23%**, EGT ~**380–440°C**, $N_2$ ~**61–64%**, FF ~**450–550 kg/h**, Oil Pressure **15–30 psid** (min **10 psid**).
   - **Pratt & Whitney PW4158 (`A300-622R`):** Ground-start EGT redline is **535°C** (Takeoff & Air-Start **650°C**, MCT **625°C** / early **610°C**). Starter cuts out at **45% $N_2$**. Stabilized idle: EPR ~**1.01–1.02**, $N_1$ ~**21–24%**, EGT ~**320–380°C**, $N_2$ ~**60–63%**, FF ~**550–650 kg/h**, Oil Pressure ≥ **70 psid**!

*Hold on a second!* Both engines burn the exact same Jet A-1 kerosene and produce almost the exact same thrust (**61,500 lbf** vs. **58,000 lbf**). **Why on earth is the GE's takeoff EGT redline 960°C while the Pratt's is 650°C — a whopping 310°C lower?!**

Because **neither engine can measure peak combustor flame temperature** (~1,600°C would vaporize any thermocouple!), so each manufacturer bolts its chromel-alumel temperature probes at a **different axial station** along the turbine! GE places its EGT harness right between the High-Pressure and Low-Pressure turbines (**Station 49.5** — scorching hot, right after only two HPT stages). Pratt & Whitney places its probes further downstream inside the Low-Pressure turbine (**Station 4.95** — after additional turbine stages have already extracted hundreds of degrees of thermal energy as shaft work!). Same fiery physics inside the combustor; completely different thermometer addresses!

And why does **GE measure thrust by $N_1$ (fan speed %)** while **Pratt & Whitney measures EPR (Engine Pressure Ratio, $P_{t7}/P_{t2}$)**?
- **EPR** divides total exhaust pressure behind the turbine ($P_{t7}$) by total inlet pressure ahead of the fan ($P_{t2}$): by Newton's Second Law, thrust is directly proportional to that pressure jump across the engine, even as the core ages!
- **$N_1$** measures the rotational speed of the giant 93-inch fan — which moves over **80% of the total air mass** (bypass ratio **5.1–5.3:1**) — using simple, rock-solid magnetic speed pickups that can never ice over like a nose-cone $P_{t2}$ pressure probe!

Immediately pull the **FUEL Control Lever to `OFF`** (and dry-crank 30 seconds) if no EGT appears within 20 seconds, EGT races toward **750°C (GE) / 535°C (PW)**, $N_2$ hangs, or oil pressure stays dead. Once #2 stabilizes (**Green & Yellow hydraulics at 3,000 PSI**, `GEN 2` online), repeat for **Engine #1** (**Blue hydraulics at 3,000 PSI**, `GEN 1` online).

---

## Chapter 3: Three Hydraulic Circuits, PTUs & Steering 170 Tonnes

Rotate **IGNITION OFF**, switch **APU BLEED OFF**, wait 5 seconds, turn **PACK 1 & 2 ON** (now fed by Engine Bleeds on `SD BLEED`), and switch **APU MASTER SW OFF** (unless departing Packs-Off / APU-Bleed). Turn **ENG ANTI-ICE ON** only if OAT ≤ **10°C** in visible moisture.

Now look at Lower **ECAM `HYD`** as you configure for taxi: **Green**, **Yellow**, and **Blue** are all rock-steady at **3,000 PSI**. *How are they backed up if an engine quits?*
- **Green** is the heavy lifter (landing gear, normal brakes, slats/flaps, primary flight controls), fed by **TWO Engine-Driven Pumps** (one on Engine #1, one on Engine #2) plus an electric backup pump!
- **Yellow** (Eng #2 EDP + electric pump + alternate brakes + 2 Brake Accumulators holding **7 full applications**) and **Blue** (Eng #1 EDP + emergency **Ram Air Turbine [RAT]**) each connect to **Green** via a **Power Transfer Unit (PTU)** rated at **2,500 PSI**.
- *Crucial physics:* A PTU is a **hydraulic motor bolted shaft-to-shaft to a hydraulic pump** — it transfers **mechanical torque** from Green to Yellow or Blue with **zero fluid mixing**, so a ruptured Yellow line can never bleed Green dry!

Complete your **After-Start & Flight Controls Setup**:
1. Set **Slats/Flaps** to your briefed takeoff detent (**`15/0`** or **`15/15`**, occasionally **`15/20`** for short fields) — confirm symmetrical movement on the **Main Instrument Panel** indicator.
2. Trim **Pitch Trim (THS)** via your yoke switches into the exact **Green Band** matching your EFB **TOW CG** (typically **+1.5° to +4.5° NOSE UP**), verify **Rudder Trim `0.0`**, pull the **Speedbrake Lever UP to `ARM`** (white collar visible), and press **Autobrake `MAX`** on the **Main Instrument Panel** (arming **RTO**!).
3. Open Lower **ECAM `F/CTL`** and sweep the **Control Yoke** slowly to Full Up/Down/Left/Right and **Rudder Pedals** Full Left/Right once tug-clear (`NW STRG DISC` gone). Confirm ≥ **3 minutes** of idle/taxi oil warm-up (5 minutes cold-soaked).

Switch **NOSE Light `TAXI`** and **RWY TURN OFF ON**, release **Parking Brake**, nudge thrust to **~28–32% $N_1$** (GE) or **~1.05 EPR** (PW) to roll (avoid high thrust near unpaved edges — those 93–94 inch intakes are giant vacuum cleaners!), and tap toe brakes once moving to test feel and watch **Lower ECAM `WHEEL`**.

Steering geometry matters on a **54-meter** jet: your **Nosewheel Tiller** swings the nosegear **±65°**, while **Rudder Pedals** give only **±6°** for high-speed tracking (tow limit **±95°**). Because you sit forward of the nose wheel with **23 meters** of fuselage and main-gear trucks trailing behind, **oversteer slightly past 90° turn centerlines** before rolling the tiller smoothly. Respect taxi speed discipline (**≤ 30 kt** straight, **≤ 15 kt** apron, **≤ 10 kt** sharp turns) and use **single firm brake taps** rather than dragging your feet — carbon-composite brakes actually suffer *less* oxidation wear per stop when moderately warm than when cold, yet dragging them builds heat soak fast!

---

## Chapter 4: The 300°C Brake Trap & Pressing `T.O CONFIG`

Approaching the runway hold-short line, glance down at Lower **ECAM `WHEEL`**. Every brake temperature must be **below 300°C** — or **below 150°C** if **Brake Fans** are running!

*Wait — why does turning the cooling fans ON cut the legal takeoff temperature limit in HALF?!*

Thermodynamics and sensor placement! The brake temperature thermocouple sits near the outer surface of the brake assembly, right in the fan's cooling airstream. Turn the **Brake Fan** on and the surface sensor cools rapidly down to 140°C while the **interior carbon brake disks** are still glowing near **300°C**! If you take off and retract a 300°C heat sink into an unventilated main-gear wheel well packed with 3,000 PSI hydraulic hoses, a tiny hydraulic mist leak can trigger an uncontrollable wheel-well fire! Always turn **BRK FAN OFF** before takeoff and confirm temps stay safely below limits.

Run your **Before Takeoff Final Flow**:
1. Press **`T.O CONFIG`** on the **ECAM Control Panel** (**Center Pedestal**): verify **zero red/amber warnings** and an all-green **Takeoff Memo** (`SLATS/FLAPS`, `SPLRS ARMED`, `PITCH TRIM`, `AUTOBRAKE MAX`, `PARKING BRAKE OFF` on lineup).
2. Confirm **TRP** (`TO` or `FLEX` with yellow $N_1$/EPR target bugs active), **FCU** (`FD 1/2 ON`, `V2`, Runway `HDG` or `NAV` armed, Initial Cleared `ALT`), and overhead **`ATS 1 & 2` ON**.
3. Entering the runway: **STROBE ON**, **LANDING Lights ON**, **NOSE `T.O`**, **Weather Radar ON** (tilt `+2° to +5°` up), **Transponder/TCAS `TA/RA`** (`ABV`), **PACKS** as calculated, **Anti-Ice** as required.

---

## Chapter 5: Rolling Thrust, Moving Levers & Hydro-Mechanical Feel

Line up straight on the centerline, release brakes, start the **Chronograph**, and advance both thrust levers smoothly to **~40–50% $N_1$ (GE)** or **~1.10 EPR (PW)** for **2–3 seconds**. Why pause halfway? Turbofan compressors accelerate slowly at low RPM and explosively above 60% — if one engine lags half a second behind the other on an icy runway, 61,500 pounds of asymmetric thrust hanging seven meters off the centerline will try to shove you into the runway lights before the rudder wakes up!

Once symmetrical, press the **`TOGA` / `GO-LEVER` paddle** (or advance smoothly to match the TRP bug). Watch the magic of the A300-600R's **moving autothrottle**: electric servo motors physically drive the cockpit levers forward to exact `TO` or `FLEX` power (`THR`, `SRS`, `RWY` on the FMA)! *(Sim tip: push your stationary desktop hardware levers forward near takeoff right after pressing `TOGA` so they stay synced if you ever disconnect `ATS`!)*

At **80 knots**, cross-check both airspeed tapes — the autothrottle locks into **`CLAMP`** (`THR HOLD`) so a computer glitch cannot chop power mid-roll. Passing **$V_1$**, pull your hand off the levers: you are going flying.

At **$V_R$** (~135–160 kt), smoothly pull the yoke back at **2.5–3° per second** toward **~14–16° nose-up**, tracking the **`SRS`** flight director bar (mind the **~12.5–13°** tailstrike margin while the main struts are still compressed!). Positive climb -> **Landing Gear UP** (strictly below **$V_{LO}$ Retraction = 240 KIAS / M 0.53**!), disarm **Ground Spoilers**, and feel the genuine, honest control-column weight of hydro-mechanical elevators as you climb at **$V_2 + 10$ kt**.

*One vital physics note about flying a hydro-mechanical widebody:* Look up the real **FAA A300-600 AFM Caution** printed right beneath maneuvering speed ($V_A \approx 270$ KIAS): **rapid, large, alternating control inputs** — especially full opposite rudder reversals — can generate aerodynamic tail loads exceeding structural limits *even below $V_A$*, because a sudden reversal catches the tailplane already swinging at peak sideslip angle! The A300-600's **Flight Augmentation Computers (FACs)** progressively restrict rudder deflection as airspeed climbs (**variable-ratio rudder travel limiter**), and smooth, single-direction inputs keep every aerodynamic load effortlessly inside the structural envelope.

Above **400 ft AGL** (certified minimum 100 ft), engage **Autopilot `CMD` (`AP 1` or `AP 2`)** whenever ready. At **Thrust Reduction Altitude** (typically **1,500 ft AGL**), press **`CL`** on the **TRP** (or verify automatic `CL` transition — honoring the **5-minute all-engine takeoff thrust limit**, or **10 minutes** OEI). At **Acceleration Altitude** (**1,500–3,000 ft AGL**), engage **`PROFILE`** or **`LVL/CH`** on the **FCU**, accelerate toward **250 KIAS**, and retract cleanly on the PFD speed tape bugs:
- Passing **`F`**: retract **`15/20`** or **`15/15`** -> **`15/0`**.
- Passing **`S`**: retract **`15/0`** -> **`0/0` (CLEAN)**.

Verify **PACK 1 & 2 ON**, **NOSE / RWY TURN OFF Lights OFF**, **Autobrake disarmed**, and **APU OFF**.

---

## Chapter 6: `PROFILE` Climb, Cruise Mach & The Genius of Pumping Fuel Into Your Tail

Passing **10,000 ft**, switch **LANDING Lights OFF**, check **SEAT BELTS**, and accelerate to **300–310 KIAS** transitioning to **M 0.78–0.80** (staying comfortably inside **$V_{MO}$ = 335 KIAS / $M_{MO}$ = 0.82** — note the aural clacker sounds at $V_{MO}+6$ / $M_{MO}+0.01$!). Passing **Transition Altitude**, set **`STD` (1013 hPa / 29.92 inHg)** on all three altimeters. Use **ENG ANTI-ICE** in visible moisture whenever **TAT ≤ +10°C** and **SAT > -40°C**; below **-40°C SAT**, moisture is dry ice crystals that bounce harmlessly off warm inlet lips.

Take a moment to appreciate the **Glare Shield FCU** modes while you climb:
- **`PROFILE`** is early-Airbus managed VNAV (obeys FMS altitude & speed constraints while never busting your dialed FCU `ALT` window).
- **`LVL/CH`** is pure open climb/descent (pitches for dialed `SPD/MACH` with `CL` or `IDLE` thrust, ignoring intermediate constraints).
- **`V/S`** holds a dialed climb/descent rate while `ATS` modulates thrust.
- **`CWS` (Control Wheel Steering)** turns the autopilot into an electric attitude-hold hand: bank 20° or pitch +5° with the yoke, let go, and the A300 holds that exact attitude cleanly.

Now open Lower **ECAM `FUEL`** as your altimeter crosses **FL255** — and watch one of commercial aviation's cleverest pieces of applied physics happen live on screen!

With **TRIM TANK** in **`AUTO`**, crossing **FL255** wakes up the **Center of Gravity Control Computer (CGCC)**. Valves snap open, pumps hum, and up to **4,920 kg (6,150 L)** of Jet A-1 begins flowing **aft down a pipeline running the entire length of the fuselage straight into the horizontal stabilizer**!

*Wait a second — why on earth would you pump five tonnes of explosive jet fuel all the way to the tail of an airplane?!*

Grab a napkin and draw a free-body diagram of any statically stable airliner in level flight:
- To remain naturally stable (nose drops if a gust pitches you up), the **Center of Gravity ($CG$)** must sit **forward** of the wing's **Center of Lift ($CL$)**.
- That creates a constant **nose-down pitching torque**. To keep the airplane level, the horizontal stabilizer at the tail has to act like an **upside-down wing**, pushing **DOWNWARD** with force $|L_{\text{tail}}|$!
- Now sum the vertical forces:
  $$L_{\text{wing}} = W + |L_{\text{tail}}|$$
- Notice the brutal double penalty! Not only does the tail itself create induced drag while pushing down, the **main wing has to generate EXTRA lift equal to $|L_{\text{tail}}|$** just to hold the plane up — and because **induced drag grows with the square of lift** ($D_i \propto L_{\text{wing}}^2$), that extra tail downforce acts like dragging an invisible parachute across the sky for six straight hours!
- Pump **4.9 tonnes of fuel** twenty-five meters aft into the horizontal stabilizer, and the CG slides rearward toward the optimal cruise target (**~30–33% MAC**). The lever arm between $CG$ and $CL$ shrinks, $|L_{\text{tail}}|$ drops sharply, $L_{\text{wing}}$ drops, induced drag falls, and the A300-600R burns **1–2% less fuel every single hour** — completely for free!

> **Historical Detour — 1985–1988: Borrowing Concorde's Trick for the A300-600R**
>
> The only airliner that had ever pumped fuel into its tail for trim before Airbus was the Mach 2 **Concorde**, which had to move its CG violently aft just to survive the supersonic center-of-pressure shift. In 1985 on the A310-300 — and certified in **March 1988** on the extended-range **A300-600R** (first delivered to **American Airlines in April 1988**) — Airbus realized the exact same trick worked at subsonic Mach 0.80! Adding the **6,150-liter** tailplane tank lifted total fuel to **68,150 L** and stretched range past **4,000 NM**, letting twin-engine A300-600Rs fly **ETOPS-180** routes across the North Atlantic and deep across Asia. From 1989 onward, **every single A300 built** left Toulouse with the `-600R` tail tank — a design Airbus carried straight forward into the A330, A340, and A380!

Level off at cruise (**FL310–FL390**, ceiling **FL400**, **M 0.78–0.80** / ~465–475 kt TAS, burning ~4,800–5,600 kg/hr total, TRP automatically on **`CRZ`**). Monitor Lower ECAM pages every 30 minutes, step-climb as weight burns down, and if stepping away in MSFS 2024 Premium (v1.0.7+), let **Pause at TOD** catch you cleanly before descent!

---

## Chapter 7: Emptying the Tail, Energy Management & The Speedbrake Prohibition

About **100–80 NM** before Top of Descent (**3:1 rule**: $3 \times \Delta\text{Altitude (k ft)} + 10\text{ NM}$ -> ~115–120 NM from FL350), pull destination METAR/ATIS and **Navigraph/LIDO** plates on the **EFB**, run the **EFB Landing Performance Calculator**, and program your MCDU arrival (`F-PLN` STAR/Approach, `DES FORECAST` winds, `RAD NAV` ILS freq/course, and `TO/APPR` QNH/Temp/Wind/Minimums/`30/40` config -> note **$V_{LS}$** and **$V_{APP}$**, typically **135–145 KIAS**).

Dial **DH/MDA** on the minimums selector, and arm **Autobrake** on the **Main Instrument Panel**: **`LO`** for long dry runways (> 2,500 m), **`MED`** for shorter or wet runways. *(Never pick `MAX` for normal landing — that's emergency RTO clamping!)*

3–5 NM before the white **`T/D`** arrow, dial your lower ATC altitude into the **FCU `ALT`** window and press **`PROFILE`** (or **`LVL/CH`** / **`V/S`**). Verify **`IDLE`** and **`P.DES`** on the FMA.

Watch **two critical physics events** during your descent:

1. **The Tailplane Empties Forward (`SD FUEL`):** As you descend below **FL245 / FL200**, the CGCC automatically pumps all remaining Trim Tank kerosene **forward** back into the Center/Inner wing tanks (with gravity-feed backup if pumps ever fail!), completing transfer well before **FL145 (14,500 ft)** and approach. *Why?* While an aft CG saves cruise drag, on a low-speed go-around or gusty flare you want **strong positive static stability** and maximum nose-down pitch authority — a forward CG makes the jet rock-solid on final! Always confirm **`TRIM TK 0 kg`** on `SD FUEL` before approach.
2. **The Hard FCOM Speedbrake Prohibition:** The A300-600R's wing is slippery, so using **Speedbrakes** while clean or at `15/0` / `15/15` is totally fine. **NEVER deploy Speedbrakes in `15/20` or `30/40`!** Why? With slotted trailing-edge flaps deflected 20°–40°, the wing already sheets a massive turbulent downwash straight toward the horizontal tail. Popping top-surface wing spoilers directly ahead of those flaps rips the flow apart, slamming violent oscillatory buffeting straight into the elevator and destroying lift margin right near the ground!

Passing **Transition Level**, set local **QNH**. Passing **10,000 ft**, slow to **≤ 250 KIAS**, switch **LANDING & RWY TURN OFF Lights ON**, **NOSE `TAXI`**, **SEAT BELTS ON**, and **ENG ANTI-ICE** as required.

### Stabilized Approach Configuration Schedule (100% Verbatim FCOM Limits)

| Approach Stage | Distance / Cue | Target Speed | Slat / Flap Config | Gear & Speedbrake | Power / FCU Mode |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Initial Arrival** | 25–15 NM out | **220–250 KIAS** (or Green Dot) | **`0/0` (Clean)** | Gear UP / S/B as req | `PROFILE` or `LVL/CH`, `NAV` / `HDG SEL` |
| **Base / LOC Intercept** | 12–10 NM out (prior to LOC capture) | **195–215 KIAS** (≤ $V_{FE}$ 250) | **`15/0`** (Slats 15°, Flaps 0°) | Gear UP / S/B max 1/2 | Press **`LOC`** (or **`LAND`**) on FCU; press `APP` phase on MCDU |
| **Intermediate Final** | 8–7 NM out (G/S alive, 1 dot above) | **175–185 KIAS** (≤ $V_{FE}$ 215) | **`15/15`** | Gear UP / **S/B RETRACTED** | `LOC*` -> `LOC`, `G/S` armed (`LAND` pressed) |
| **Glideslope Capture** | 6–5 NM out (1/2 dot to G/S capture) | **160–170 KIAS** (≤ $V_{FE}$ 205) | **`15/20`** | **GEAR DOWN** (≤ 270 kt) / **S/B ARMED** | **Arm Spoilers!** Engage **AP1 + AP2** for CAT III autoland |
| **Final Approach** | 4–3 NM out (≥ 1,000 ft AGL IMC) | **$V_{APP}$** (~**135–145 KIAS**, ≤ $V_{FE}$ 175) | **`30/40`** (Full Landing) | Gear DOWN (3 green) / **S/B ARMED** | **Set Missed Approach Alt** on FCU; **NOSE `T.O`**; **Landing Checklist** |

Verify your **Before Landing Checklist** by 1,000 ft AGL: **Gear DOWN (3 green)**, **Slats/Flaps `30/40`**, **Ground Spoilers ARMED**, **Autobrake `LO` or `MED`**, **Lights set**, **Trim Tank `0 kg`**, **ECAM Landing Memo ALL GREEN (no blue items)**, and **Missed Approach Altitude** dialed into FCU `ALT`.

---

## Chapter 8: Touching Down — Honest Yoke Feel vs. CAT III `LAND` Precision

You have two classic ways to bring 140 tonnes of aluminum onto the paint:

- **Manual Yoke Landing:** Click the **Yoke Red AP Disconnect** twice (disconnect + silence cavalry charge) by 1,000–500 ft AGL. Keep `ATS` in `SPD` mode (or match hardware throttles and click off `ATS` to fly power by hand). Notice how honest the pitch feel is: every flap notch and thrust change requires a crisp thumb-blip on the **electric stabilizer trim** — there is no fly-by-wire fairy hiding pitch moments here! Track **$V_{APP}$** at **~2.5–3° nose-up** and **~700–750 fpm**. Look down the runway at **50 ft RA**; at **30 ft RA**, flare smoothly **2–3° nose-up** (to ~**5–6°**) while smoothly pulling thrust to **`IDLE`** by **20 ft RA**. Don't float chasing a feather-light kiss — ground effect under a 260 m² wing will swallow 500 meters of runway in a blink! Let the aft-tilted main-gear trucks plant decisively in the touchdown zone.
- **CAT III Dual-Channel Autoland (`LAND`):** With **`LAND`** armed on the FCU and **BOTH `AP 1 + AP 2` (`CMD 1 + 2`)** engaged above 1,500 ft RA, watch the FMA sequence: **`CAT 3 DUAL`** -> **`LAND`** (locked ~400 ft RA) -> **`FLARE`** (~40–30 ft RA, servos smoothly retarding the physical thrust levers to `IDLE`) -> **`ROLLOUT`** (tracking localizer centerline right down the stripes via rudder and nosewheel steering until you disconnect to vacate!).

### Spoilers, Reverse Thrust & The 60-Knot Re-Ingestion Rule
Lower the nosewheel gently, confirm **GROUND SPOILERS DEPLOYED** (dumping wing lift instantly so 100% of aircraft weight presses onto the eight main tires for maximum friction!) and **`AUTOBRAKE DECEL`** green. Pull **Reverse Levers** to **`REV IDLE`** (verify green `REV` doors open), then **Max Reverse** as needed, tracking centerline with **Rudder Pedals** (hands off the tiller!).

Passing **80 knots**, smoothly reduce to **`REV IDLE`**, and stow fully to **`IDLE`** by **60 knots**. *Why 60 knots?* Below 60 knots, forward ram airflow can no longer sweep the forward-blasted hot exhaust plume behind the wing — the blazing hot, low-density exhaust curls right back around the lip into the 93–94 inch fan, triggering **compressor stall/surge** and sucking loose gravel straight into the titanium blades! Passing **30–40 knots**, tap manual toe brakes (disarming Autobrake) and vacate smoothly onto the taxiway.

---

## Chapter 9: Thermal Cool-Down, Securing & The Immortal Midnight Freighter

Once clear of the runway: stow **Speedbrake `RET`**, retract **Slats/Flaps `0/0`** (unless contaminated with slush/ice), start the **APU** (`APU MASTER SW ON` -> 3 s -> `APU START ON`), turn **LANDING & STROBE Lights OFF**, **NOSE `TAXI`**, **Weather Radar OFF**, **Transponder `STBY`**, and **ENG ANTI-ICE OFF**. Check Lower **ECAM `WHEEL`**: if brakes exceed **300°C**, switch **`BRK FAN` ON**.

Run both engines at idle for **at least 3 minutes** (taxi time counts!) before shutdown. Why? After reverse thrust, the thin outer turbine casing cools and contracts *faster* than the massive solid high-pressure turbine disks inside. Cut fuel immediately and uneven thermal contraction can warp clearances (**rotor bow**) and rub fragile abradable seals on the next start!

Turn **NOSE & RWY TURN OFF Lights OFF** approaching the stand, stop on the mark, set **Parking Brake ON**, transfer to **APU GEN** (or connect **GPU -> EXT PWR ON** via EFB), set **Wheel Chocks** (releasing Parking Brake if brakes exceed 250°C to avoid pad welding), and pull **Engine #1 & #2 FUEL Control Levers OFF**. Once $N_1 < 10\%$, turn **BEACON OFF**, **SEAT BELTS OFF**, disarm doors, and swing open the passenger stairs — or raise that giant **Freighter Main-Deck Cargo Door**!

To secure fully to **Cold & Dark**: switch all **Fuel Pumps OFF**, **PITCH TRIM 1/2, YAW DAMPER 1/2, ATS 1/2 OFF**, **IR 1/2/3 OFF**, **Window/Probe Heat, EMER EXIT LT, NAV/LOGO, OXY CREW SUPPLY, FLT RCDR `GND CTL` OFF**, **APU BLEED & PACKS OFF**, **APU MASTER SW OFF**, **EXT PWR OFF**, and **BAT 1, 2, 3 OFF**. Check **EFB -> Maintenance** to see how gently you treated the tires and carbon brakes.

Before you walk back down the airstairs into the night air, turn around and look one last time at that widebody silhouette sitting under the cargo-ramp floodlights.

> **Historical Detour — 1993 to the 2030s: How FedEx & UPS Made the A300 Immortal**
>
> Most 1970s-designed airliners retired to Arizona boneyards decades ago. Not the A300-600. On **December 2, 1993**, the purpose-built **A300F4-600R** freighter made its maiden flight (certified April 1994) for launch customer **FedEx Express**, followed by a massive **UPS** order in **September 1998** for 30 (eventually 52) **PW4158**-powered freighters. Express parcel giants fell head-over-heels for the A300's **222-inch cross-section**: it swallowed standard widebody pallets side-by-side while carrying up to **48–54 tonnes** of overnight packages on two-to-three short high-frequency cycles every single night — with far lower fuel burn than older DC-10s and MD-11s!
>
> Every single A300 built from **November 2002** until final delivery on **July 12, 2007** (an **A300-600RF** delivered to FedEx — the **313th A300-600** and **561st A300** overall!) was a dedicated freighter. Airbus later extended the A300-600's **Design Service Goal** to **51,000 flight cycles and 89,000 flight hours**, and upgraded cargo fleets with modern glass/IDC avionics. More than half a century after `F-WUAB` first climbed out of Toulouse in 1972, over **200 A300s** still thunder out of Memphis, Louisville, and Cologne every midnight — proving that great engineering never really grows old.

---

## Pocket Reference ("All the Numbers on One Napkin")

### 1. Power, Thrust & Configuration Schedule

| Flight Phase | TRP / Thrust Mode | GE CF6-80C2A5 (`N1`) | PW4158 (`EPR`) | Slats / Flaps | Bleed / Packs / Aux | Target Airspeed / Mach |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Ground Idle** | Manual Idle | 20–23% $N_1$ | 1.01–1.02 EPR | `0/0` | Engine Bleeds ON, Packs ON | 0 kt (Warm-up ≥ 3 min) |
| **Taxi** | Manual | 22–32% $N_1$ breakaway | 1.02–1.06 EPR | `15/0` or `15/15` | Spoilers ARMED, A/B `MAX` (RTO) | ≤ 30 kt straight / ≤ 10 kt turns |
| **Takeoff** | `TO` or `FLEX` (`ATS`) | 95–108% $N_1$ (TRP bug) | 1.40–1.55 EPR (TRP bug) | `15/0`, `15/15`, or `15/20` | Packs ON (or OFF per EFB), 5-min limit | Rotate $V_R$ -> Climb $V_2 + 10$ kt |
| **Initial Climb** | `CL` (`PROFILE`/`LVL/CH`) | ~92–98% $N_1$ | ~1.35–1.45 EPR | Clean up at `F` -> `S` -> `0/0` | Gear UP (≤ 240 kt), Spoilers disarmed | 250 KIAS (< 10,000 ft) |
| **En Route Climb** | `CL` (`PROFILE`) | ~92–99% $N_1$ | ~1.38–1.48 EPR | `0/0` (Clean) | Trim Tank aft transfer > FL255 (`AUTO`) | 300–310 KIAS -> M 0.78–0.80 |
| **Cruise** | `CRZ` (`ALT` / `SPD`) | ~82–88% $N_1$ | ~1.25–1.35 EPR | `0/0` (Clean) | Trim Tank CG ~30–33% MAC (`AUTO`) | M 0.78–0.80 (~465–475 kt TAS) |
| **Descent** | `IDLE` (`PROFILE`/`LVL/CH`) | Flight Idle (~30–40%) | Flight Idle (~1.00–1.05) | `0/0` (Clean) | Trim Tank fwd transfer < FL245; S/B OK | M 0.78 -> 290–300 KIAS -> 250 (< 10k) |
| **Initial Approach** | `SPD` (`ATS`) | ~45–55% $N_1$ | ~1.05–1.12 EPR | `15/0` -> `15/15` | S/B max 1/2 (`15/0`–`15/15` only!) | 210 -> 180 KIAS |
| **Final Approach** | `SPD` (`ATS` / `LAND`) | ~55–65% $N_1$ | ~1.12–1.22 EPR | `15/20` -> `30/40` | Gear DOWN, **S/B PROHIBITED** (ARMED), A/B `LO`/`MED` | $V_{APP}$ (~135–145 KIAS) |
| **Rollout / Cool-Down** | `REV` -> Idle | Max Rev -> Idle by 60 kt | Max Rev -> Idle by 60 kt | Retract `0/0` clear | Spoilers deployed; **≥ 3 min idle cool-down** | Rev Idle 80 kt / Stow 60 kt |

### 2. Airspeed, Altitude & Structural Weight Limitations (FCOM / AFM)

| Parameter | Limit (Primary) | Secondary / Mach / Notes |
| :--- | :--- | :--- |
| **$V_{MO}$ / $M_{MO}$** | **335 KIAS** | **M 0.82** (aural overspeed warning at $V_{MO}+6$ / $M_{MO}+0.01$) |
| **Service Ceiling** | **40,000 ft (FL400)** | Certified ETOPS-180 (both GE CF6 & PW4158) |
| **$V_{FE}$ Slats `15` / Flaps `0` (`15/0`)** | **250 KIAS** | **M 0.55** (Takeoff & Initial Approach) |
| **$V_{FE}$ Slats `15` / Flaps `15` (`15/15`)** | **215 KIAS** | Takeoff & Intermediate Approach |
| **$V_{FE}$ Slats `15` / Flaps `20` (`15/20`)** | **205 KIAS** | Takeoff / Approach / Landing (**Speedbrakes PROHIBITED**) |
| **$V_{FE}$ Slats `30` / Flaps `40` (`30/40`)** | **175 KIAS** | Full Landing (**Speedbrakes PROHIBITED**) |
| **Max Slats/Flaps Extension Altitude** | **20,000 ft** | Do not deploy high-lift devices above FL200 |
| **$V_{LO}$ (Gear Extension)** | **270 KIAS** | **M 0.59** |
| **$V_{LO}$ (Gear Retraction)** | **240 KIAS** | **M 0.53** |
| **$V_{LE}$ (Gear Locked Down)** | **270 KIAS** | **M 0.65** |
| **Max Tire Ground Speed** | **195 kt** | **225 mph** (Main 49×17 / Nose 40×14 tires) |
| **Green Dot ($V_{FTO}$ Best $L/D$)** | **205 KIAS @ 120 t** | `+1 kt` per tonne above 120 t; `+3 kt` per 1,000 ft above 20,000 ft |
| **Stick Shaker Speed** | **1.128 $V_S$** (Clean) | **1.11 $V_S$** (Configured); $V_{LS}$ = 0.3 g buffet margin > FL250 |
| **Max Takeoff Weight (MTOW)** | **170,500 kg** (`375,888 lb`) | High-gross -600R/-600RF weight option: **171,700 kg** (`378,534 lb`) |
| **Max Landing Weight (MLW)** | **140,000 kg** (`308,647 lb`) | Optional certified variant: **140,600 kg** (`309,970 lb`) |
| **Max Zero Fuel Weight (MZFW)** | **130,000 kg** (`286,601 lb`) | OEW ~90,060–90,115 kg (Pax) / ~81,900 kg (Freighter) |
| **Total Usable Fuel Capacity** | **68,150 L** | **54,520 kg** (@ 0.80 kg/L) / **53,505 kg** (@ 0.785 kg/L): Inner **28,112 kg**, Outer **7,408 kg**, Center **14,080 kg**, Trim Tank **4,920 kg** |

### 3. Engine & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Limit |
| :--- | :--- | :--- | :--- |
| **GE CF6-80C2A5 — Rated Thrust** | — | $N_1$-controlled (MEC/PMC/TCC) | **61,500 lbf (273.6 kN)** (5 min TO / 10 min OEI) |
| **GE CF6-80C2A5 — EGT** | — | 380–440°C idle / 720–880°C cruise | **750°C** Start / **925°C** MCT / **960°C** TO (5 min) / **965°C** Transient (20 s) |
| **GE CF6-80C2A5 — Rotor Speeds** | — | Idle ~20–23% $N_1$ / ~61–64% $N_2$ | **117.5% $N_1$** / **112.5% $N_2$** (Starter cutout 50% $N_2$; no re-engage > 30%) |
| **GE CF6-80C2A5 — Oil Pressure** | **10 psid** (Idle) | 15–30 psid (Idle) / 30–80 psid (Flight) | — |
| **GE CF6-80C2A5 — Oil Scavenge Temp** | — | 65–160°C | **160°C** Continuous / **175°C** Transient (15 min) |
| **PW4158 — Rated Thrust** | — | EPR-controlled (EEC/TCC) | **58,000 lbf (258.0 kN)** (5 min TO / 10 min OEI) |
| **PW4158 — EGT** | — | 320–380°C idle / 480–560°C cruise | **535°C** Ground Start / **625°C** MCT (610°C early) / **650°C** TO (5 min) & Air Start |
| **PW4158 — Rotor Speeds** | — | Idle ~21–24% $N_1$ / ~60–63% $N_2$ | **104.0% $N_1$** / **105.0% $N_2$** (Starter cutout 45% $N_2$) |
| **PW4158 — Oil Pressure** | **70 psid** (Diff) | 70–240 psid | No upper TCDS limit |
| **PW4158 — Oil Outlet Temp** | — | 65–160°C | **163°C** Continuous / **177°C** Transient (15 min) |
| **APU (GTCP331-250F) — EGT** | — | 380–450°C | **585°C** Max Continuous |
| **Hydraulic Pressure (Green / Yellow / Blue)** | — | **3,000 PSI** (PTU backup: **2,500 PSI**) | 3,300 PSI relief |
| **Brake Temperature (Before Takeoff)** | — | < 200°C | **300°C** (Fans OFF) / **150°C** (Fans ON) |
| **Brake Accumulator (Yellow Alternate)** | — | 3,000 PSI charged | **7 full applications** (no hydraulic pumps) |
| **Nosewheel Steering Limits** | — | Pedals **±6°** / Tiller **±65°** | Max Tow Angle **±95°** |
| **Engine Start Bleed Duct Pressure** | **30 PSI** recommended | 30–45 PSI (APU Bleed, Packs OFF) | — |
| **Trim Tank Automatic Transfer** | — | Aft > **FL255** (CG ~30–33% MAC) | Forward complete prior to **FL145 (14,500 ft)** / Approach |
