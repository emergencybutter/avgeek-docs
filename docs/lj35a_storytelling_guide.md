# The Swiss Fighter Wing in a Business Suit
### A First-Principles Flight Guide to the Gates Learjet 35A (LJ35A) & Flysimware TrueSim for MSFS 2020 & MSFS 2024

> *"Anyone can memorize that you burn the tip tanks before transferring the fuselage tank, turn the Yaw Damper on before FL250, and kick it back off in the flare. The real joy begins when you see what the inertia, the Mach shock wave, the planetary gearbox, and the Venturi jet pumps are actually up to—because once you understand the physics, a 'civilian fighter jet' stops feeling twitchy and starts feeling like an extension of your own hands."*

---

## Prologue: Walking Up to the Civilian Fighter Jet

Step out onto the ramp before dawn, coffee steaming in the cold air, and stop thirty feet off the nose of a parked **Gates Learjet 35A (LJ35A)**. Even sitting dead still on chocks, it looks impatient—sleek, narrow, crouched low on short landing gear, with two bullet-shaped **wingtip fuel tanks** jutting out past razor-thin swept wings and a soaring **T-tail** cantilevered high over twin rear-mounted nacelles.

Walk closer and ask the question every curious engineer asks on their first walk-around: *"Wait a second—why on earth does a corporate jet have fighter-style tip tanks bolted to its wingtips, a razor-thin wing you can practically see across, a chine lip molded into its nose tire, and a cabin you have to duck to enter?"*

The answer isn't styling. It is pure, unfiltered 1950s Cold War fighter DNA.

Crouch down and sight along the wing from tip to root. That airfoil is a modified **NACA 64A-109**—just nine percent thick, built around an astonishing **eight-spar fail-safe aluminum wing box** originally engineered to yank a Swiss ground-attack jet fighter out of Alpine valleys at 600 knots! Because a wing that thin has almost no internal volume for kerosene, the designers hung two sculpted **175-gallon fuel pods** directly on the wingtips—where they simultaneously serve as fuel storage, end-plates that block wingtip vortices, and structural counterweights that ease wing-root bending loads in flight.

Now look at the twin **Garrett / Honeywell TFE731-2-2B** turbofans perched behind the cabin, each putting out **3,500 lbf (15.57 kN)** of thrust—7,000 pounds of push bolted to an airplane that weighs barely **10,120–10,500 lb** empty and tops out at **18,300 lb** at takeoff! That thrust-to-weight ratio ($\approx 0.38$ at MTOW, and over $0.50$ light) is why pilots have spent half a century calling the Learjet 35A a *"civilian fighter jet"*: it leaps off the runway at **4,340–4,525 fpm** at sea level (easily **6,000–8,000 fpm** light), slices straight past airline traffic to **FL450 (45,000 ft)** inside a **9.4 psid** cabin, and cruises at **Mach 0.81 (451–471 KTAS)**.

> **Historical Detour — Bill Lear, Hans Studer & the Orphaned Swiss Fighter (1955–1963)**
> The Learjet began with a fighter program that sank twice into Lake Constance. In the mid-1950s, Swiss aircraft builder Flug- und Fahrzeugwerke Altenrhein (FFA) and chief designer **Hans Studer** built the **FFA P-16**, a nimble ground-attack jet designed to leap out of short Alpine runways with two 30 mm cannon and 44 rockets. After two non-fatal prototype ejections—a broken fuel line on August 31, 1955, and a hydraulic failure on March 25, 1958, just six days after the Swiss Parliament ordered 100 aircraft—Switzerland cancelled the P-16 and bought British Hawker Hunters instead. In 1960, **Bill Lear Jr.**, running his family firm's Geneva office, test-flew the orphaned P-16 and came down raving to his father, prolific inventor **Bill Lear Sr.** (the man behind the car radio, the 8-track tape, and the Lear autopilot). Lear Sr. saw what everyone else missed: an ultra-strong, eight-spar transonic wing with tip tanks already paid for and flight-tested! He founded the Swiss American Aviation Corporation, hired Studer and the idle FFA engineers, wrapped a slender pressurized cabin around the P-16 wing structure, moved the factory to **Wichita, Kansas** in February 1962, and watched test pilots **Hank Beaird** and **Bob Hagen** lift the prototype **Learjet 23** off the runway on **October 7, 1963**. FAA certification arrived in under ten months—July 31, 1964—creating the modern business jet overnight.

---

## Chapter 0: Getting Your Bearings in the Flysimware TrueSim Cockpit

Before we touch a single toggle switch, let's orient ourselves inside the **Flysimware Learjet 35A**—covering both **MSFS 2020** and the comprehensive **Native MSFS 2024 (v0.4.1 TrueSim)** rebuild. Rather than porting old code, Flysimware spent roughly ten months rebuilding the 2024 release on MSFS 2024's native modular **TrueSim** architecture: **Modern Hydraulic System V2**, **Modern Electrical System** wired through **179 working circuit breakers**, **Modern Fuel System**, a custom **Pneumatic System**, **EA1 Design Activation & Computational Fluid Dynamics (CFD)** flight dynamics, a thunderous **Boris Audio Works** engine soundset, and a rebuilt **EFB Tablet** integrated right into the native MSFS 2024 tablet.

### The Two-Step Barber Pole & Speed Units

Every airspeed gauge on the instrument panel speaks **Knots Indicated Airspeed (KIAS)** and **Mach**—and the Learjet 35A hides a classic trap right on its barber pole: a **two-step Maximum Operating Speed ($V_{MO}$)**.

From sea level up to **8,000 ft**, $V_{MO}$ is **300 KIAS**. Pass **8,000 ft**, and the barber pole swings upward to **350 KIAS**! Why? Down low in thick air, **bird-strike kinetic energy** ($\frac{1}{2}mv^2$) against the heated windshield and structural gust loads govern the limit. Climb above 8,000 ft where birds disappear and air density drops, and the airframe can safely handle **350 KIAS** dynamic pressure all the way up to the Mach crossover around **FL240–FL250**, where local airflow accelerating over that curved wing starts forming transonic shock waves—handing the redline over to **$M_{MO}$ = Mach 0.81**. (One subtle caveat straight from the AFM: if you ever suffer a fuselage transfer failure leaving extra fuel trapped aft above MZFW, $V_{MO}$ drops to **325 KIAS** to protect wing-root bending margins.) And always keep indicated speed distinct from **ground speed**: your main tires spin-limit at **182 kt GS**.

### Five Flysimware TrueSim Details Worth Knowing Before You Flip a Switch

1. **Six Airframe Variants & Hot-Swappable Avionics:** Pick from **Corporate Passenger**, **Cargo**, or **Medevac** interiors, each available with **Standard Tip Tanks** or **Long-Range Tip Tanks + Ventral Fin**. Inside the rebuilt **EFB Tablet**, v0.4.1 lets you hot-swap live—without restarting the flight—between **Working Title GNS 530 + GNS 430** (included), **PMS50 GTN 750 + GTN 650**, or **TDS GTN 750Xi + GTN 650Xi**.
2. **TrueSim Hydraulic V2 & Dee Howard TR-4000 Lockout:** In v0.4.1, the **Dee Howard TR-4000** thrust reversers and **Parking Brake** are tied directly to live **hydraulic actuator pressure, accumulator charge, hydraulic valves, electrical arming, and WASM throttle-lever lockout** for *both* mouse and hardware throttle quadrants. You cannot pull hardware throttles into reverse unless `T/R ARM` is **ON**, hydraulic pressure is alive, and weight-on-wheels is compressed—and you can even practice **Sim Update 7 (SU7) thrust reverser failures** and wear via the EFB Free Flight Failures page! Configure your throttle/reverser axes cleanly through Flysimware's **EFB Hardware Binding Manager**.
3. **The Oil Pressure AC-Inverter Quirk:** Just like the real Learjet 35A, the **Engine Oil Pressure gauges run on 115V AC** from the Static Inverters. Leave both `PRI INV` and `SEC INV` **OFF**, and oil pressure will read a terrifying **0 PSI** even while healthy engines purr behind you!
4. **Rudder-Pedal Steering (`STEER LOCK`) & Boris Audio Headset:** Steering runs directly through the rudder pedals via **`STEER LOCK`** up to **45 kt GS**—it is crisp and responsive, so mild rudder-axis curvature makes narrow taxiways effortless. Click the cockpit **headset** (or EFB audio toggle) to engage the **Headset Audio Filter** when you want to soften the hypnotic geared-fan whine at FL450.
5. **Jet FC-200 / FC-530 Autopilot Family:** Classic Learjet 35As fly the iconic **Jet Electronics FC-200** autopilot (`ENG`, `HDG`, `NAV`, `BLC`, `GS`, `SPD`, `MACH`, `VS`, `ALT HLD`, `ALT SEL`, `LVL`, `½ BNK`, `SOFT RIDE`), while later serial numbers and Flysimware's panel pair those exact modes with **FC-530** annunciations (`LRN` GPS capture, `FNL` final-approach gain scheduling below 1,000 ft AGL). Everything you learn on the Center Pedestal console applies straight across the real-world 35A fleet.

---

## Chapter 1: Cold & Dark — Five Tanks, Wing Bending & 179 Breakers

### Step 1.1: Weight, Wing-Bending Relief & Why Five Tanks Exist
Open the **EFB Tablet** and look at the **Live Fuel** schematic before loading a single pound. Here is the structural envelope of the standard Gates Learjet 35A:
- **Maximum Ramp Weight (MRW):** **18,500 lb (8,391 kg)**
- **Maximum Takeoff Weight (MTOW):** **18,300 lb (8,301 kg)**
- **Maximum Landing Weight (MLW):** **15,300 lb (6,940 kg)**
- **Maximum Zero Fuel Weight (MZFW):** **13,500 lb (6,124 kg)** standard *(up to **14,000 lb** Zero Wing & Tip Fuel Weight when carrying up to 500 lb of fuselage fuel per AFM supplement)*
- **Maximum Usable Fuel:** **6,238 lb (931 US gal / 3,524 L)** at 6.7 lb/gal across **five interconnected tanks**:
  - **Left & Right Wingtip Tanks:** ~**175 US gal (~1,173 lb)** each (~**2,345 lb** combined)
  - **Left & Right Integral Wing Tanks:** ~**190.5 US gal (~1,276 lb)** each (~**2,553 lb** combined)
  - **Aft Fuselage Bladder Tank:** ~**200 US gal (~1,340 lb)** tucked behind the baggage compartment right between the two engines!

Stop and look at the gap between **MZFW (13,500 lb)** and **MTOW (18,300 lb)**. Why can the airframe legally carry **4,800 extra pounds** of fuel, yet not a single extra pound of passengers or cargo inside the cabin?

**Structural bending moment.** In flight, the wings lift upward while the fuselage hangs downward at the center wing box. Every pound you put inside the cabin increases the upward-prying torque bending the wing spars at the root. Put that same pound of kerosene *inside the wings and tip tanks*, and its downward weight cancels the upward lift right where the lift is born—**wing-bending relief!**

Now look at the flip side during landing. When you slam onto a runway, the wings stop lifting and the **main landing gear** punches upward near the wing roots. Suddenly, heavy fuel sitting out on the wingtips acts like iron barbells on the ends of a diving board, snapping the outer spars downward! That is why the Learjet 35A enforces two ironclad rules: **burn the tip tanks first** (never landing with more than **925 lb total / ~138 US gal combined** in the tips), and **keep lateral fuel imbalance under 200 lb** (and refuel symmetrically in the EFB—on the real ramp, filling one tip tank before the other can literally tip the wing onto the concrete!).

### Step 1.2: The Walk-Around — Chines, Vanes & Clamshell Doors
Step outside (MSFS 2024 Walk-Around Mode or EFB Ground Objects) and sweep clockwise around the airplane:
1. **Nose, Pitots, AOA Vanes & The Chine Tire:** Pull both **Pitot Covers** and check the dual **Angle-of-Attack (AOA) vanes**—those tiny side-mounted weathervanes measure local airflow angle directly for your AOA gauge, Stick Shaker, and Stick Pusher. Look down at the **Nose Landing Gear** tire: notice the flared rubber skirt molded onto its sidewalls? That is a **water chine** (checked for at least **0.75 in / 19 mm** ground clearance on the real jet). Because the Learjet's engines sit low and aft behind the wing, a regular nose tire rolling through puddles would blast a rooster tail of water straight into both compressor intakes and flame out both engines on takeoff! The chine deflects spray flat sideways beneath the nacelles. Remove **NLG chocks**.
2. **Right Century III / Softflite Wing:** Look closely at the wing leading edge. Originally, the P-16/Learjet 23 wing was so sharp it stalled cleanly and abruptly at high speed. The **Century III** modification reshaped the leading edge into a fuller, cambered cuff, lowering stall and approach speeds by roughly 10–15 knots; then **Softflite** added rows of tiny **boundary-layer energizers (vortex generators)**, a **stall fence**, and an inboard **stall strip**. What do those little metal tabs actually do? They stir high-energy freestream air down into the sluggish boundary layer hugging the wing skin, keeping airflow glued over the ailerons long after the inboard root begins to buffet—giving you docile, predictable roll control all the way to the stall! Confirm the leading edge is spotless (zero frost or ice), tip tank cap latched, **MLG chocks** removed, and flap/spoileron clear.
3. **Aft Nacelles, TR-4000 Reversers & T-Tail:** Pull both **TFE731-2-2B intake and exhaust covers**, inspect the front geared fan blades, confirm **Dee Howard TR-4000** clamshell buckets are stowed flush, and inspect the T-tail (plus the **Ventral Fin** if flying a Long-Range variant, which adds directional stability to offset the longer tip tanks) and closed tail **drag chute** compartment.
4. **Left Wing & Clamshell Door:** Pull left **MLG chocks**, inspect tip cap and surfaces, climb the fold-down lower airstair, pull the upper clamshell door shut, and lock both halves firmly so the microswitches extinguish the `CABIN DOOR` warning.

### Step 1.3: Cockpit Safety Sweep & Waking the Electrons
1. **Left & Right Sidewall Circuit Breaker Panels:** Scan all **179 working circuit breakers**—confirm every required breaker is pushed flush **IN**.
2. **Center Pedestal & Switch Panels (Power Off):** Confirm **Parking Brake SET**, **Thrust Levers `CUTOFF`**, **`T/R ARM` OFF**, **Flaps `0°`**, **Spoilers `RET`**, **Landing Gear `DN`**, Fuel Control Panel (`L/R STBY PUMPS` **OFF**, `X-FLOW` **OFF**, `FUS TRANS` **OFF**, `L/R JET PUMPS` **ON**), `BAT 1/2` **OFF**, `L/R GEN` **OFF**, `PRI/SEC INV` **OFF**, `AVIONICS MASTER` **OFF**, `AUX HYD PUMP` **OFF**, `ANTI-SKID` **ON**, `CABIN AIR` / `BLEED AIR` / `AIR COND` **OFF**, `ANTI-ICE` **OFF**, `ENG CMPTR` (`L` & `R`) **ON**, `ENG SYNC` **OFF**, and **Oxygen Supply Valve ON** (**1,550–1,850 PSI**).
3. **Energizing DC & AC Buses:**
   - Set **`EMER BATT`** to **`STBY`** (check standby gyro erects and backup altimeter lights; amber `EMER PWR` extinguishes once main power is up).
   - Flip **`BAT 1`** and **`BAT 2`** **ON** (Pilot Switch Panel). Verify each 24V battery reads **≥ 24.0 V** (minimum start voltage; battery temperature well below the **140 °F / 160 °F** thermal-runaway warnings).
   - Connect the **GPU** via the **EFB Tablet** (**28 V DC**, **1,100 A max**)—saving battery life and keeping voltage crisp at **28.0–28.5 V**.
   - Flip **`PRI INV`** and **`SEC INV`** **ON** (confirm `PRI INV`/`SEC INV` annunciators go out and AC voltmeter enters the **115 V AC** green arc—waking up your oil pressure gauges, synchros, and flight-control computers!).
4. **Hydraulic Pre-Charge (Modern Hydraulic System V2):** Glance at the **Hydraulic Pressure** gauge (Center Instrument Panel). If accumulator pressure has bled below **1,000 PSI**, flip **`AUX HYD PUMP`** **ON** until the needle climbs to **1,500 PSI**, verify the **Parking Brake** holds solid brake-actuator pressure, then turn **`AUX HYD PUMP`** **OFF** *(strict motor duty cycle: **3 minutes ON, then 20 minutes OFF**)*.
5. **Pre-Start System Tests & Avionics:**
   - Press **`ANNUNCIATOR TEST`** (all bulbs bright; `CABIN DOOR` **OUT**).
   - Cycle the **Rotary Test Switch** through **`FIRE DET`** (`L/R ENG FIRE` T-Handles glow, fire bell rings; Halon bottles **600 PSI** at 70 °F), **`GEAR`** (3 green `LOCKED DN` + horn), **`CABIN ALT`** (cabin altitude horn), and **`OVERSPEED`** (clacker/horn).
   - Briefly test `L` and `R STBY PUMPS` (each extinguishes its `FUEL PRESS` annunciator) and `X-FLOW` (`X-FLOW` light illuminates), then return all three **OFF** while leaving `L/R JET PUMPS` **ON**.
   - Switch **`AVIONICS MASTER`** **ON**, load your flight plan into your chosen GPS (**PMS50 GTN 750/650**, **TDS GTN 750Xi/650Xi**, or **WT GNS 530/430**), set local **QNH** on both altimeters, dial initial cleared altitude into the **Altitude Preselector**, set **Transponder `STBY`**, and switch **`NAV`** and red **`BEACON`** **ON**.

---

## Chapter 2: Engine Start — Planetary Gears, Brayton Fire & Why #2 Goes First

Pause with your hand over the **`R START-GEN`** switch and picture what sits inside each nacelle. The **Garrett / Honeywell TFE731-2-2B** was an engineering marvel of the early 1970s: one of the first **geared turbofans** ever certified for civil aviation—nearly forty years before geared turbofans became headline news on modern airliners!

Why put a **planetary reduction gearbox** inside a jet engine? Physics presents a nasty mismatch inside a small turbofan. A small **low-pressure turbine** (three axial stages) works most efficiently when it screams around **21,000 RPM**, driving a four-stage axial LP compressor. Put a wide front fan directly on that same shaft, and the fan blade tips would go violently supersonic, wasting energy in shock waves and screaming like a siren. By slipping a compact **planetary reduction gearbox** between the LP shaft and the front fan, Garrett let the LP turbine and compressor spin clockwise at peak efficiency while gearing the front fan down to spin **counterclockwise** at roughly half speed—subsonic, quiet, fuel-sipping, and delivering **3,500 lbf** of push! Behind it sits the high-pressure core (**$N_2$**): a rugged single-stage **centrifugal compressor** driven by a single-stage axial HP turbine spinning around **30,000 RPM**, managed by an **Electronic Engine Computer (`ENG CMPTR`)** (later upgraded to **DEEC**) that meters fuel, prevents overspeed, and cracks an automatic **surge bleed valve** so the compressor never stalls during rapid power changes.

> **Historical Detour — Quieting the Screaming Cigar: Birth of the Model 35/35A (August 22, 1973)**
> The original Learjet 23, 24, and 25 were magnificent speed demons powered by General Electric CJ610 pure turbojets—derived from the supersonic Northrop T-38 trainer's J85 engine. They also drank fuel like a firefighting hose and roared so loudly on departure that angry airport neighbors began passing curfews aimed squarely at Learjets. Gates Learjet saw the writing on the wall. They stretched the Model 25 fuselage by **13 inches**, bolted on Garrett's brand-new geared **TFE731-2** turbofans, and launched the prototype **Model 35** on its maiden flight on **August 22, 1973** (earning FAA certification in July 1974, followed in 1976 by the upgraded **Model 35A** with TFE731-2-2B engines, Century III wing, and **18,300 lb MTOW**). The geared turbofans were magic: they nearly **doubled the range** (past 2,000 nautical miles), slashed noise far below Stage 2/3 thresholds, and kept the jet's 4,340+ fpm climb and Mach 0.81 punch. Over **738 Model 35/36 jets** rolled off the Wichita line through 1993–1994—more than 600 of them 35As—making it the best-selling Learjet ever built.

### Step 2.1: Starting Right (#2), Then Left (#1)
Always light the **Right Engine (#2) first**—the cabin door and GPU plug sit on the **left** side, keeping suction and exhaust safely clear of ground crew.

1. Confirm **Cabin Door** latched (`CABIN DOOR` **OUT**), **Parking Brake SET**, **`ENG CMPTR` L/R ON**, **`AIR COND` / `CABIN AIR` / `BLEED AIR` OFF**, **Thrust Levers `CUTOFF`**, **`T/R ARM` OFF**, and **`BEACON` ON**.
2. **Right Engine (#2):**
   - Switch **`R STBY PUMP`** **ON** (extinguishes `R FUEL PRESS`).
   - Move **`R START-GEN`** to **`START`**. The starter-generator acts as a high-torque DC motor spinning the **$N_2$ core** via the accessory gearbox.
   - Watch **`R N2`** rise smoothly to **15%** (10%–15% window) and verify positive **`R N1`** rotation! *(Why check $N_1$? That proves the planetary fan gearbox isn't seized or iced before you introduce kerosene!)*
   - Lift the latch and advance the **Right Thrust Lever** from **`CUTOFF` → `IDLE`**. `R AIR IGN` illuminates and kerosene atomizes into the reverse-flow annular combustor.
   - **Keep your hand on the lever and watch three gauges like a hawk:**
     - **ITT:** Expect light-off within **10 seconds** (normal peak **550–700 °C**; strict **860 °C** redline!).
     - **Oil Pressure:** Must rise within **10 seconds** of light-off, clearing **23 PSI** (`OIL PRESS` light extinguishes above **30 PSI**; normal **35–48 PSI**).
     - **Starter Cutout:** At **45%–50% $N_2$**, the starter and igniters automatically drop out. Return **`R START-GEN`** to **`OFF`**, switch **`R STBY PUMP`** **OFF** (confirm engine-driven pump + jet pump hold pressure with `R FUEL PRESS` **OUT**), and check stable ground idle: **~24–28% $N_1$**, **~56–60% $N_2$**, **ITT ~400–520 °C**, **Oil Pressure 35–48 PSI**.
   - *(If starting on batteries without a GPU, switch `R GEN` **ON** now to help crank Engine #1; if using a GPU, wait until both engines are running and the GPU is disconnected before bringing generators online.)*
3. **Left Engine (#1):** Repeat the exact sequence on the Left Engine (`L STBY PUMP` **ON** → `L START-GEN` **`START`** → at **15% $N_2$** + positive **$N_1$**, **Left Thrust Lever `CUTOFF` → `IDLE`** → verify ITT **≤ 860 °C**, Oil Pressure rising within 10 s, cutout at **45%–50% $N_2$** → `L STBY PUMP` **OFF**).
4. **Abort Start Immediately (`Thrust Lever → CUTOFF`, `START-GEN → OFF`)** if ITT races toward **860 °C**, fails to rise within **10 seconds** (wet start—dry-motor 15–20 seconds after cutoff!), oil pressure stays zero past **10 seconds**, $N_2$ hangs below **45%**, or $N_1$ fails to turn. Respect the starter duty cycle (**30 sec ON / 60 sec OFF**).

---

## Chapter 3: After Start, Warm-Up & Rudder-Pedal Steering

### Step 3.1: Generators, Bleed Air & Thermal Stabilization
1. **Disconnect GPU** via the **EFB Tablet**, then flip **`L GEN`** and **`R GEN`** **ON**. Watch DC voltage settle crisply to **28.0–28.5 V** with balanced loads (**≤ 320 A** ground / **≤ 400 A** flight per generator).
2. **Confirm Hydraulics:** Engine-driven pumps now hold **1,500–1,550 PSI** steadily with `AUX HYD PUMP` **OFF** and `HYD PRESS` **OUT**.
3. **Bring Pneumatics & Pressurization Online:** Switch **`L/R BLEED AIR`** **ON** and **`CABIN AIR`** **ON**—glance at the **EFB Live Pneumatics** page to watch warm compressor bleed flow through the heat exchangers! Set **Pressurization Controller** to **`AUTO`** (Landing Field Elevation or Cruise + 500 ft per controller style, cabin climb rate ~300–500 fpm) and set **Cabin Temp** comfortably (**Freon Air Cond** `ON` only if needed on a hot ramp, and back `OFF` before takeoff).
4. **Warm-Up Physics (≥ 2 Minutes Idle):** Give both geared cores **at least 2 minutes at idle** (3+ minutes below −25 °C) until **Oil Temperature** reaches **≥ 10 °C**. Inside a cold turbine, thin outer casings and hollow blades expand faster than the chunky central nickel-alloy disks; rushing full thrust into a cold engine squeezes tip clearances unevenly and chews through overhaul hours.
5. **Performance Setup:** Run the **EFB Takeoff Calculator** for your exact weight, pressure altitude, and OAT, set your airspeed bugs ($V_1$, $V_R$, $V_2$), and note your target **Takeoff $N_1$**.

### Step 3.2: Taxiing with `STEER LOCK`
Switch **`TAXI`** light **ON**, verify **`ANTI-SKID` ON**, confirm **`STEER LOCK` ENGAGED**, and release the **Parking Brake**. A light Learjet 35A barely needs **35–40% $N_1$** to break away—and will happily roll along on idle thrust once moving!

Test toe brakes and nosewheel steering immediately. Notice how differently the Learjet steers compared to an airliner: there is no side-console tiller. Engaging **`STEER LOCK`** couples an electro-hydraulic steering actuator directly to your **rudder pedals**, giving brisk, sporty ground authority up to **45 kt GS** (**10 kt GS** if two anti-skid lights are inoperative). Keep straightaway taxi speeds under **20–25 kt** and turns under **10 kt**, and apply brief, deliberate brake taps rather than dragging your toes—thermal kinetic energy ($\frac{1}{2}mv^2$) dumped into brake disks during a long taxi doesn't vanish before takeoff, and hot brakes can fade right when you need a high-speed rejected takeoff!

---

## Chapter 4: Before Takeoff — T-Tail Deep Stall, Mach Tuck & Reverser Checks

At the hold-short line, we verify the four systems that make a high-altitude, T-tail, fighter-winged jet safe to fly:

1. **Controls, Spoilerons, Speedbrakes, Flaps & Trim:**
   - Cycle yoke and rudder **Free and Correct**. Watch the wings during full aileron deflection: notice how the **spoileron** pops up on the down-going wing? Why? Those heavy wingtip fuel pods give the Learjet huge **roll inertia** ($I_{xx} = \sum m r^2$, where $r$ is half the wingspan—mass at the tip counts *quadratically*!). Small manual ailerons alone would feel sluggish and create adverse yaw; popping the inboard spoileron kills lift on the falling wing while adding drag on the *inside* of the turn, turning adverse yaw into crisp, fighter-like proverse roll!
   - Flip **`SPOILER`** to **`EXT`** (confirm `SPOILER EXT` light ON and both panels up symmetrically), then back to **`RET`**.
   - Cycle **Flaps `0° → 20° → 40°`**, then set **`8°`** for standard takeoff (or **`20°`** for heavy/short-field departures—dropping $V_R$ by ~6–7 knots, from ~144 KIAS to ~137 KIAS at 18,300 lb ISA SL).
   - Test **Primary Pitch Trim** (control-wheel dual switch) and **Secondary Pitch Trim** (pedestal, half rate), confirming the yoke **Master Switch (MSW)** kills trim motion instantly. Set pitch trim in the green **`T.O.`** band (`T.O. TRIM` light **OUT**), and center **Aileron & Rudder Trim** at **0**.
2. **Stall Warning, Stick Shaker & Stick Pusher Test (The T-Tail Lifeline):**
   - Switch **`L STALL`** and **`R STALL`** **ON** and run the **Stall Test**. Watch the **AOA needles** sweep from green into red, feel the **Stick Shaker** buzz the column as red `STALL` lights flash, and verify the **Stick Pusher** shoves the yoke firmly forward!
   - *Why is a mechanical pusher mandatory on a Learjet?* Look back at that tall **T-tail**. At normal angles of attack, the horizontal stabilizer flies in clean, undisturbed air high above the wing. Push the wing past stall to a steep angle of attack, however, and the turbulent, low-energy stalled wake from the wing and aft nacelles sweeps straight upward and blankets the tailplane (**deep stall**)—leaving the elevator powerless to lower the nose! The Stick Pusher eliminates that regime altogether by firing just ahead of stall and physically forcing the nose down while the tail still has crisp airflow.
3. **Mach Trim & Overspeed Test:**
   - Confirm **`MACH TRIM` ON** and run the **Mach Trim / Overspeed Test**—verify the overspeed horn sounds and `MACH TRIM` tests clean, then extinguishes on release.
   - *Why does a jet need Mach Trim?* As you cross roughly **Mach 0.72–0.74**, supersonic shock waves form on the upper wing, dragging the wing's **center of pressure** aft behind the CG. Without compensation, that aft shift pitches the nose gently downward—**Mach tuck**—causing the jet to accelerate even faster into a steeper dive! Mach Trim senses Mach automatically and feeds subtle nose-up stabilizer trim to keep positive stick-force stability all the way to **Mach 0.81**. (If Mach Trim and Autopilot are inoperative, AFM caps you at **Mach 0.77**—or **Mach 0.74** if the stick puller is inoperative!)
4. **Dual Yaw Dampers & Dee Howard TR-4000 Check:**
   - Test **`PRI YD`** and **`SEC YD`** individually on the pedestal, then **disengage** for takeoff.
   - Switch **`T/R ARM`** **ON**, lift the reverse levers briefly at idle to confirm `UNLOCK` → `DEPLOY` lights illuminate and hydraulic pressure stays steady at **1,500 PSI**, then stow (`DEPLOY` & `UNLOCK` **OUT**) leaving **`T/R ARM` ON** for takeoff.
5. **Final Line-Up Sweep:** **`ENG SYNC` OFF** *(amber light OUT)*, **`PITOT HEAT` & `STALL VANE HEAT` ON**, **`WINDSHIELD HEAT` ON/LOW**, **`NAC HEAT` / `WING-STAB ANTI-ICE` AS REQUIRED** (ON if OAT ≤ +10 °C in visible moisture), **`AIR IGN`** ON if wet/icing, **`FREON AIR COND` OFF**, **`CABIN AIR` ON**, **Landing & Strobe Lights ON**, **Transponder `ALT`**.

---

## Chapter 5: Takeoff & Initial Climb — Riding 7,000 Pounds of Push

Line up on the centerline and take a breath—because the next forty seconds happen fast.

1. **Smooth Spool-Up to Takeoff $N_1$:** Bring thrust levers smoothly to ~**60% $N_1$** to confirm both geared fans spool symmetrically with green oil pressure (**35–48 PSI**), then advance smoothly to your calculated **Takeoff $N_1$** (typically **95%–100.0% $N_1$**, strictly **≤ 100.0% $N_1 / N_2$** and **≤ 860 °C ITT**; **5-minute takeoff limit**). Notice how the **Boris Audio Works** soundset shifts from an idle turbine whisper into a raspy, metallic geared-fan snarl as the Learjet shoves you back into the seat.
2. **Transitioning Off `STEER LOCK`:** Track centerline gently; passing **45–60 KIAS**, aerodynamic flow over the tall vertical fin takes command (**`STEER LOCK`** disengages/locks out cleanly). Call **"80 knots — Crosscheck."**
3. **Rotate at $V_R$ (125–144 KIAS):** At your EFB-calculated **$V_R$** (e.g., **~144 KIAS** at Flaps 8° or **~137 KIAS** at Flaps 20° at **18,300 lb MTOW ISA SL**), apply smooth, measured back pressure to **+10°–12° nose-up**. Resist yanking—light on fuel, the 35A rockets off the pavement and can easily hit 6,000+ fpm in seconds!
4. **Positive Rate → Gear Up → Flaps Up:**
   - Positive climb verified: raise **Landing Gear `UP`** (well below **$V_{LO}$ = 200 KIAS**).
   - Passing **400 ft AGL** and accelerating safely through **$V_2 + 10$ to $V_2 + 20$ KIAS** (min 150–160 KIAS, well under **$V_{FE}$ 8° = 200 KIAS** and **$V_{FE}$ 20° = 185 KIAS**), retract **Flaps `0°`**. Re-trim smoothly as the extra camber disappears.
5. **After-Takeoff Reduction (1,000–1,500 ft AGL):**
   - Pull thrust levers gently back to **Climb / Max Continuous Thrust**: Garrett/Honeywell recommends **≤ 795 °C ITT** (hard MCT limit **832 °C**; ~**94%–97% $N_1$**).
   - Engage **`PRI YD` ON** (taming yaw oscillation immediately!), switch **`T/R ARM` OFF**, retract **Landing/Taxi Lights**, turn **`AIR IGN` OFF** (if dry), and match $N_1$ within **2.5%** before engaging **`ENG SYNC` ON**.
   - Pitch promptly to hold **250 KIAS** below 10,000 ft—left unguarded, a clean Learjet 35A will blow straight through 250 KIAS and flirt with the **300 KIAS** low-altitude $V_{MO}$ barber pole before you finish reading back departure frequency!

---

## Chapter 6: Climb, Cruise, Tip-Tank Inertia & The Five-Tank Shuffle

### Step 6.1: Climbing Straight to FL450 — Dutch Roll & Hoop Stress
Once past **10,000 ft** (and above **8,000 ft**, where $V_{MO}$ steps up to **350 KIAS**), accelerate smoothly to **250–280 KIAS** (**250 KIAS** for best climb rate; **270–280 KIAS** for fast en-route climb). Set **29.92 inHg (1013 hPa)** at **18,000 ft**. Around **FL240–FL250**, your airspeed meets **Mach 0.72–0.74**—click over from **`SPD`** to **`MACH`** climb and watch the Learjet march effortlessly up into the stratosphere toward **FL390–FL450**, gently trimming thrust levers back as air thins to keep **ITT ≤ 795 °C** (max **832 °C**).

Two gorgeous pieces of physics wake up above **FL250**:

- **Why Dual Yaw Dampers Are Mandatory Above FL250:** Every swept-wing jet suffers from **Dutch roll**—a coupled yaw-and-roll corkscrew wiggle where a yaw to the right sweeps the left wing forward into the airstream, generating extra lift and rolling the jet right while drag pulls the nose back left. Now bolt **1,173-pound kerosene torpedoes onto each wingtip** and climb into thin stratospheric air where aerodynamic damping drops with air density $\rho$! Without yaw damping, a gust at FL410 could turn into a sickening, divergent oscillation. That is why the Learjet 35A carries **two independent Yaw Dampers (`PRI YD` and `SEC YD`)**—at least **one must be ON above FL250**—sensing yaw rate electronically and nudging the rudder milliseconds before you even feel the nose wiggle.
- **9.4 PSID Inside a Soda Can at FL450:** At **45,000 ft**, outside atmospheric pressure is barely **2.1 PSI**—less than one-seventh of sea-level air! Breathing ambient air there leaves you with barely **9–15 seconds of useful consciousness**. The Learjet 35A's slender circular fuselage acts like a tough aluminum pressure vessel: hoop stress scales as $\sigma_\theta = \frac{\Delta P \cdot r}{t}$, and because the cabin radius $r$ is compact (~2.5 ft), the structure comfortably holds **8.7–9.4 psid** (max structural relief **10.0 psid**). That **9.4 psid** differential keeps a **sea-level cabin all the way to 25,700 ft** and a remarkably comfortable **~7,200 ft cabin at FL450**! Always monitor cabin altitude during climb and cruise—at **8,700 ft** cabin altitude pressurization reverts to manual, at **9,500 ft** emergency bleed valves open, at **10,100 ft** the cabin altitude warning horn blares, and at **11,500 ft** cabin altitude limiters actuate.

### Step 6.2: Mastering the Jet FC-200 / FC-530 Autopilot *(Center Pedestal)*
Remember the golden rule of a classic manual-thrust autopilot: **vertical modes steer speed or rate using pitch; your right hand is the autothrottle!**

- **Engage:** Trim near zero force, confirm `PRI YD` **ON**, and press **`ENG`**.
- **Lateral Modes:** **`HDG`** tracks your HSI heading bug (25° max bank); always press **`½ BNK`** above FL300 to cap bank at **15°** so high-altitude load factor $n = \frac{1}{\cos\phi}$ doesn't push your wing into Mach buffet! Press **`NAV`** to couple to **NAV 1** or **GPS** (PMS50 GTN 750, TDS GTN 750Xi, or WT GNS 530; Flysimware illuminates **`LRN`** on GPS capture), **`BLC`** for back-course localizers, or **`LVL`** for wings level.
- **Vertical Modes:** Always dial your target altitude on the **Altitude Preselector** and arm **`ALT SEL`**! Climb in **`SPD`** (250–280 KIAS) switching to **`MACH`** (M0.72–0.74) at crossover—avoid climbing to FL450 in **`VS`**, because if thrust fades in thin air, `VS` will pitch the nose blindly upward until the stick shaker wakes you up! Use **`ALT HLD`** to hold current altitude, **`GS`** for ILS/LPV glidepath capture (`FNL` illuminates below 1,000 ft AGL for crisp final tracking), and **`SOFT RIDE` / `TURB`** to soften servo kicks in turbulence.

### Step 6.3: Cruise & The Five-Tank Fuel Shuffle
Level at cruise (`ALT HLD`), let the jet accelerate smoothly, and pull power back *before* touching **$M_{MO}$ = Mach 0.81**:
- **High-Speed Cruise (FL410):** **Mach 0.78–0.80 (~451 KTAS)** at ~**91%–94% $N_1$**.
- **Long-Range Cruise (FL430–FL450):** **Mach 0.74–0.76 (~418–424 KTAS)** at ~**88%–91% $N_1$**.
- Keep **Oil Temp ≤ 140 °C** (above FL300; **≤ 127 °C** below FL300) and **Fuel Temp ≥ −54 °C** (Jet A). Match engines within 2.5% and switch **`ENG SYNC` ON** to erase that throbbing acoustic beat frequency $f_{\text{beat}} = |f_1 - f_2|$ between the twin geared fans!

Now watch your **Fuel Control Panel** and **EFB Live Fuel** diagram—because the Learjet's five tanks follow a strict fluid-mechanics choreography:
1. **Tip Tanks Drain First (Venturi Jet Pumps):** The engines drink *only* from the **Left and Right Wing Tanks**. Inside each tip tank sits a **motive-flow jet pump**—no moving parts, just high-pressure return fuel shooting through a Venturi nozzle to suck tip fuel inboard into the wing! Keeping **`L/R JET PUMPS` ON** continuously empties the tips first, shedding outboard roll inertia and meeting the **≤ 925 lb total** landing tip-fuel limit automatically. If Left and Right wings drift apart by more than **100 lb** (AFM limit: **200 lb**), open **`X-FLOW`** and run the heavy side's **`STBY PUMP`** until symmetrical, then turn both **OFF**.
2. **Transfer the Aft Fuselage Tank Early:** The **200-gallon (~1,340 lb) Fuselage Bladder Tank** sits far aft between the engines. **As soon as the Tip Tanks read empty** (and the wing tanks have burned down ~200–300 lb of space so wing pressure stays below the **5 PSI** auto-shutoff switch), flip **`FUS TRANS` ON**. The electric transfer pump pushes aft fuel forward into both wings—shifting CG comfortably forward for landing, restoring wing-bending relief inside the wings, and proving the transfer pump works hours before descent (relying on gravity alone leaves ~**162 lb** trapped, and trapped fuselage fuel above MZFW restricts you to **325 KIAS $V_{MO}$**!). Once `FUS` reads **0 lb**, switch **`FUS TRANS` OFF**.
3. **Wing Reserve Watch:** Finish the flight feeding cleanly out of both integral wing tanks, watching for the amber **`FUEL`** low-fuel caution if either wing drops to **400–500 lb** (~60 gal).

> **Historical Detour — Arnold Palmer's 57-Hour Race Around the Earth (May 1976) & Pete Conrad's Encore (1996)**
> To prove to a skeptical world that a light turbofan Learjet could cross oceans, Gates Learjet handed golf legend and 20,000-hour pilot **Arnold Palmer** the keys to a **Learjet 36** (`N200Y`, *"Freedom Way USA"*—the 35A's sibling with an enlarged fuselage tank trading 18 inches of cabin for 500 miles of extra range). On **May 17, 1976**, Palmer, co-pilots **Jim Bir** and **Bill Purkey**, and aviation writer **Bob Serling** blasted out of Denver heading east—hopping through Boston, Paris, Tehran, Sri Lanka (where Palmer famously hopped on an elephant during refueling), Jakarta, Manila, Wake Island, and Honolulu. They touched back down in Denver **57 hours, 25 minutes, and 42 seconds** later, having covered **22,894 miles** and shattered the class record by more than 28 hours! Twenty years later, on **February 12, 1996**, cable pioneer Bill Daniels's standard **Learjet 35A (`N10BD`)**—crewed by Mark Calkins, Apollo 12 Moonwalker **Pete Conrad**, Paul Thayer, and Daniel Miller—circled the planet in **49 hours, 21 minutes, and 8 seconds**. That record-breaking 35A still hangs proudly from the ceiling of Terminal C at Denver International Airport.

---

## Chapter 7: Descent & Approach — Taming Slippery Energy & Flaps 40°

A wing shaped for Mach 0.81 does not like giving up altitude and airspeed at the same time. Give yourself room!

### Step 7.1: Top of Descent & Speedbrake Aerodynamics
1. **3:1 TOD + Decel Pad:** Multiply thousands of feet to lose by **3 NM**, then add **10–15 NM** to bleed Mach 0.78 down to 250 KIAS (e.g., FL430 → sea level $\approx 129 + 15 = \mathbf{144\text{ NM}}$ out).
2. **Pre-Descent Prep:** Pull destination ATIS, compute exact **$V_{REF}$** in the **EFB Approach Calculator** (verifying landing weight **≤ 15,300 lb MLW** and tip fuel **≤ 925 lb combined**), dial destination **Field Elevation + 500 ft** on the **Pressurization Controller**, turn **`ENG SYNC` OFF**, and switch **`NAC HEAT`** and **`WING/STAB ANTI-ICE` ON** *before* descending into clouds at **≤ +10 °C**.
3. **Flying the Descent:** Arm lower altitude (`ALT SEL`), ease thrust levers back to **flight idle (~55%–62% $N_1$)** so bleed air stays strong, and descend at **Mach 0.76–0.78** transitioning to **280–300 KIAS** (`VS` −2,000 to −3,000 fpm or `SPD`). High on path? Pull **`SPOILERS` (`EXT`)**—they are approved at **any speed up to $V_{MO}$ / $M_{MO}$**! Unlike roll spoilerons, speedbrake extension pops both wings' spoiler panels symmetrically, dumping lift and adding clean drag for an extra 1,000–1,500 fpm of sink with a mild nose-up pitch trim shift.
4. **18,000 ft & 10,000 ft Gates:** Set local **QNH** passing **18,000 ft**, slow to **≤ 250 KIAS** before **10,000 ft**, and remember **$V_{MO}$ steps down to 300 KIAS below 8,000 ft**! Turn Landing/Recognition lights **ON** and **`AIR IGN` ON** if weather is wet or turbulent.

### Step 7.2: Approach & Pattern Configuration Schedule

| Approach Segment | Target Airspeed (KIAS) | Flaps | Landing Gear | Spoilers / Speedbrakes | Typical Power ($N_1$) | Key Actions |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Terminal Arrival / Initial** | **200–220 KIAS** | `0°` | `UP` | As required (retract by 180 kt) | 50–60% $N_1$ | Brief ILS/RNAV, verify `VREF` bug & AOA |
| **Base / Prior to IAF or Glidepath** | **180–200 KIAS** | **`8°`** ($V_{FE}$ 200) | `UP` | **`RET` (Stowed)** | 55–62% $N_1$ | Arm `NAV` / `GS` (or `BLC` for back-course) |
| **1–1.5 Dots Below Glideslope** | **160–175 KIAS** | **`20°`** ($V_{FE}$ 185) | **`DN`** ($V_{LO}$ 200) | **`RET`** | 58–65% $N_1$ | Confirm **3 Green `LOCKED DN`**, `ANTI-SKID` ON |
| **Glideslope Intercept / FAF** | **140–150 KIAS** | **`40°`** ($V_{FE}$ 150) | `DN` | **`RET`** | 65–72% $N_1$ | Flaps 40° adds heavy drag—add thrust proactively! |
| **Stabilized Final (1,000–500 ft)** | **$V_{REF}$ to $V_{REF} + 5$** *(116–134 KIAS)* | **`40°`** | `DN` | **`RET`** | 62–70% $N_1$ | **`T/R ARM` ON**, AOA centered in green ("on speed") |
| **Short Final / Threshold (50 ft)** | **$V_{REF}$** *(116–134 KIAS)* | **`40°`** | `DN` | **`RET`** | Smoothly to **`IDLE`** | **Autopilot OFF**, **Yaw Damper OFF in flare!** |

### Step 7.3: Before Landing — Why Flaps 40° Is Your Best Friend
By **1,000 ft AGL**, confirm **Gear `DN` (3 Green)**, **Flaps `40°`** (below **$V_{FE}$ = 150 KIAS**), **Spoilers `RET`** *(prohibited with flaps below 500 ft AGL or in the flare!)*, **`T/R ARM` ON**, **`ENG SYNC` OFF**, **`FREON AIR COND` OFF**, **Cabin Diff ~0.0 psid**, and **`STEER LOCK` OFF/Standby** until rollout slows below **45 kt GS**.

Notice what happens when you drop flaps from `20°` to **`40°`**: drag jumps dramatically, forcing you to carry **62%–72% $N_1$** all the way down the glideslope at **$V_{REF}$ (116–134 KIAS)**. Far from being a nuisance, that high drag is a thermodynamic safety net! Turbine engines accelerate exponentially faster from **65% $N_1$** than from idle (~25% $N_1$). Carrying 65% $N_1$ against Flaps 40° keeps both TFE731 cores spun up and eager—so if wind shear hits or a truck wanders onto the runway, slamming the levers forward delivers instant go-around thrust in barely a heartbeat!

> **Historical Detour — The USAF C-21A "Cougar," Midnight Bank Checks & Flying ICUs (1984–2030s)**
> Why are over 500 Learjet 35As still working hard half a century after the prototype flew? Because nothing else moves time-critical cargo or patients quite so fast into short regional strips. Between **April 1984 and October 1985**, the U.S. Air Force bought **84 Learjet 35As**—designated **C-21A**—to haul VIPs, priority cargo, and aeromedical litters (one litter patient or five ambulatory patients). During Operations Desert Shield and Desert Storm, C-21As raced across the desert delivering daily paper Air Tasking Orders (ATOs) to frontline fighter wings that lacked digital links; repeatedly slated for retirement, the Air Force kept reprieving the fleet—retrofitting glass cockpits and enlarged aft **delta fins** to keep C-21As flying into the **2030s**! Meanwhile, civilian 35As became the nocturnal legends of American **bank-check hauling** (screaming across the dark Midwest to beat Federal Reserve clearinghouse deadlines before electronic imaging) and **international air-ambulance** medevac—which is why Flysimware includes dedicated **Cargo** and **Medevac** variants right beside the corporate executive cabin.

---

## Chapter 8: Landing — Ground Effect, Clamshell Buckets & Drag-Chute Backup

### Step 8.1: Disengaging the Yaw Damper & Touching Down Cleanly
1. **Autopilot OFF & Yaw Damper OFF in the Flare:** Disconnect **Autopilot** no later than decision height, and **switch Yaw Damper (`PRI YD` / `SEC YD`) OFF** entering the flare! On the **Jet FC-200**, landing with the Yaw Damper engaged is explicitly **prohibited**—the yaw-rate gyro can't tell the difference between an unwanted gust and your intentional rudder kick to align the nose with the centerline in a 20-knot crosswind, and it will fight your feet right at touchdown!
2. **Cross 50 ft at $V_{REF}$ — Don't Over-Flare:** Keep the **AOA needle** dead center in the green band at **$V_{REF}$ (116–134 KIAS)**. At **20–30 ft AGL**, ease both thrust levers smoothly to **`IDLE`** and lift the nose just **2°–3°**. Because that low, thin fighter wing rides a tight cushion of **ground effect** just inches above the tarmac, floating while trying to paint the runway wastes thousands of feet. Set the main wheels down cleanly and firmly!
3. **Spoilers + Dee Howard TR-4000 + Anti-Skid Brakes:**
   - Gently lower the nosewheel onto the pavement.
   - **Snap `SPOILERS` (`EXT`) IMMEDIATELY:** Until you dump wing lift, the tires barely press against the asphalt and wheel brakes do almost nothing. Popping the spoilers transfers all 13,000–15,000 pounds onto the main rubber in half a second!
   - **Pull the Dee Howard TR-4000 Reversers:** With `T/R ARM` **ON**, squat switch compressed, and **1,500 PSI** hydraulic pressure backed by the **accumulator**, lift the reverse levers cleanly into reverse detent (`UNLOCK` → `DEPLOY` lights ON) and apply up to **~80% $N_1$** reverse thrust symmetrically. Twin hydraulic clamshell target buckets swing behind each tailpipe, reversing the exhaust jet forward and outward!
   - **Stow by 60 KIAS:** Smoothly return reversers to **stowed / forward idle by 60 KIAS** (`DEPLOY` & `UNLOCK` **OUT**) so the forward-directed blast doesn't kick runway gravel or hot exhaust back into the aft engine intakes.
   - *(Emergency Note: Real-world Learjet 35As equipped with the optional tail-mounted **emergency drag chute** deploy it only if wheel brakes or hydraulics fail—a pure fighter-jet insurance policy tucked in the tailcone!)*
4. **Engage `STEER LOCK` Below 45 kt GS** and turn smoothly onto the high-speed exit.

### Step 8.2: Go-Around / Missed Approach
Unstable or balked landing? Advance **Thrust Levers to Takeoff Power (≤ 100% $N_1$, ≤ 860 °C ITT)**, confirm **`SPOILERS RET`** immediately, pitch to **+10°–12°**, retract **Flaps `40° → 20°`**, verify positive climb and raise **Gear `UP`**, then accelerate past **$V_{REF} + 20$ / 150+ KIAS** and clean up **Flaps `20° → 8° → 0°`** at Climb Thrust (**≤ 795 °C ITT** rec.).

---

## Chapter 9: After Landing, Thermal Cool-Down & Putting the Fighter to Bed

### Step 9.1: Clearing the Active
1. **`SPOILERS`:** **`RET`**; **`T/R ARM`:** **OFF**; **Flaps:** **`0° (UP)`**.
2. **All Anti-Ice & Probe Heat OFF:** **`PITOT HEAT`**, **`STALL VANE HEAT`**, **`WINDSHIELD HEAT`**, **`NAC HEAT`**, **`WING/STAB ANTI-ICE`** **OFF**—without 200-knot airflow cooling them, heated elements cook quickly on the taxiway!
3. **`AIR IGN` & `STALL WARNING`:** **OFF**; **Landing / Strobe Lights OFF**, **`TAXI` Light ON**; **Transponder `STBY`**.
4. **Start the 2-Minute Cool-Down Timer:** Let your taxi time at idle double as the **mandatory 2-minute cool-down** so both TFE731-2-2B hot sections contract evenly before cutoff.

### Step 9.2: Shutdown & Securing
1. **Park & Set Parking Brake** (confirm ~1,500 PSI hydraulic brake pressure).
2. Switch **`CABIN AIR`**, **`BLEED AIR`**, **`AIR COND`**, and **`AVIONICS MASTER`** **OFF**; **CAGE** Standby Attitude Indicator.
3. Once ≥ 2 minutes at idle have elapsed and ITT stabilizes around 400–500 °C, lift latches and pull both **Thrust Levers `IDLE` → `CUTOFF`**. Listen to Boris Audio's geared fans sigh down to silence as Fuel Flow drops to **0 PPH**.
4. Switch **`L/R GEN` OFF**, **`PRI/SEC INV` OFF**, exterior **`TAXI` / `NAV` / `BEACON` Lights OFF** (once fans stop), **`EMER BATT` OFF**, **`BAT 1` & `BAT 2` OFF**, and **Oxygen Valve OFF**.
5. Open the clamshell airstair, set **chocks, pitot covers, engine covers, and windshield cover**, inspect your **EFB Failures & Wear** report (and click **Wash Aircraft** to scrub off those high-speed bugs from the tip tanks!). Look back once over your shoulder at that razor-thin Swiss fighter wing resting quietly on the ramp—and smile.

---

## Pocket Reference: All the Numbers on One Napkin

### Power & Configuration Schedule (Gates Learjet 35A — TFE731-2-2B)

| Flight Phase | Thrust / $N_1$ Target | ITT Limit / Target | Flaps | Gear | Spoilers / Reversers | Target Airspeed / Mach |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| **Engine Start** | Fuel at **15% $N_2$** (+$N_1$ rot.) | **≤ 860 °C** (peak 550–700 °C) | `0°` | `DN` | Stowed / `T/R` OFF | 0 kt (Brakes Set) |
| **Ground Idle / Warm-Up** | ~24–28% $N_1$ / ~56–60% $N_2$ | ~400–520 °C | `0°` | `DN` | Stowed / `T/R` OFF | ≤ 20–25 kt taxi (`STEER LOCK` ≤ 45 kt) |
| **Takeoff (5-Min Limit)** | Calculated T/O $N_1$ (**≤ 100.0%**) | **≤ 860 °C** (870 °C 10s trans.) | `8°` (std) / `20°` | `DN` → `UP` | `RET` / `T/R ARM` ON | $V_R$ 125–144 KIAS / $V_2$ 132–148 KIAS |
| **Initial Climb (< 10,000 ft)** | Climb / MCT (~94–97% $N_1$) | **≤ 795 °C rec.** (832 °C MCT) | `0°` | `UP` | `RET` / `T/R` OFF | **250 KIAS** |
| **En-Route Climb (10k–FL450)** | Climb / MCT (≤ 100.0% $N_1$) | **≤ 795 °C rec.** (832 °C MCT) | `0°` | `UP` | `RET` / `T/R` OFF | **250–280 KIAS** → **Mach 0.72–0.74** |
| **High-Speed Cruise (FL410)** | ~91–94% $N_1$ (`ENG SYNC` ON) | **≤ 795 °C rec.** (832 °C MCT) | `0°` | `UP` | `RET` / `T/R` OFF | **Mach 0.78–0.80** (~451 KTAS) |
| **Long-Range Cruise (FL430–450)** | ~88–91% $N_1$ (`ENG SYNC` ON) | **≤ 795 °C rec.** (832 °C MCT) | `0°` | `UP` | `RET` / `T/R` OFF | **Mach 0.74–0.76** (~418–424 KTAS) |
| **En-Route Descent** | Flight Idle (~55–62% $N_1$) | Normal | `0°` | `UP` | `EXT` as req. (up to $V_{MO}/M_{MO}$) | **M0.76–0.78** → **280–300 KIAS** → **250 KIAS** |
| **Approach & Base** | ~55–65% $N_1$ | Normal | `8°` → `20°` | `UP` → `DN` | **`RET`** | **180–200** → **160–175 KIAS** |
| **Stabilized Final** | ~62–72% $N_1$ (`ENG SYNC` OFF) | Normal | **`40°`** | `DN` | **`RET`** / `T/R ARM` ON | **$V_{REF}$ 116–134 KIAS** (AOA centered) |
| **Landing Rollout** | `IDLE` → Reverse **≤ 80% $N_1$** | Normal | `40°` | `DN` | **`EXT` + `TR-4000`** → Stow 60 kt | Decel to **60 KIAS**, `STEER LOCK` ≤ 45 kt |
| **Shutdown Cool-Down** | Ground Idle (**≥ 2 min**) | Stabilized ~400–500 °C | `0°` | `DN` | `RET` / `T/R` OFF | 0 kt → Thrust Levers `CUTOFF` |

### Airspeed & Aerodynamic Limitations (KIAS & Mach)

| Designation | Limit Value | Notes & Operational Context |
| :--- | :---: | :--- |
| **$V_{MO}$ (Sea Level – 8,000 ft)** | **300 KIAS** | Lower-altitude dynamic-pressure barber pole |
| **$V_{MO}$ (Above 8,000 ft – Crossover)** | **350 KIAS** | Restricted to **325 KIAS** if fuselage fuel above MZFW cannot transfer |
| **$M_{MO}$ (Normal — Mach Trim & AP ON)** | **Mach 0.81** | Crossover ~FL240–FL250; up to ~460–471 KTAS |
| **$M_{MO}$ (Mach Trim & AP Inop/OFF)** | **Mach 0.77** | **Mach 0.74** if Stick Puller is inoperative |
| **$V_{FE}$ (Flaps `1°–8°`)** | **200 KIAS** | Max flap extension altitude: **20,000 ft** |
| **$V_{FE}$ (Flaps `9°–20°`)** | **185 KIAS** | Short-field takeoff / intermediate approach flap |
| **$V_{FE}$ (Flaps `21°–40°`)** | **150 KIAS** | Full landing flap; high drag requires proactive thrust |
| **$V_{LO}$ (Landing Gear Operating)** | **200 KIAS** | Maximum speed for gear extension or retraction |
| **$V_{LE}$ (Landing Gear Extended)** | **260 KIAS** | Maximum speed flying with gear locked down |
| **$V_{SB}$ (Spoilers / Speedbrakes)** | **Up to $V_{MO}$ / $M_{MO}$** | Symmetrical drag; prohibited with flaps below 500 ft AGL or in flare |
| **$V_{S0}$ (Landing Stall, Mid-Weight)** | **~96 KIAS** | Stick shaker ~7–10% above stall; stick pusher precedes deep stall |
| **Max Tire Ground Speed** | **182 kt GS** | Critical at hot/high-elevation runways |
| **Max Nosewheel Steering (`STEER LOCK`)** | **45 kt GS** | **10 kt GS** if two anti-skid lights are inoperative |
| **Max Crosswind / Max Tailwind** | **24.7 kt / 10 kt** | Demonstrated crosswind / certified tailwind limit |

### Engine, Fuel & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Limit |
| :--- | :---: | :---: | :---: |
| **Takeoff Thrust (TFE731-2-2B)** | — | 3,500 lbf (SL to 72 °F / 22 °C) | 3,500 lbf per engine (5 min) |
| **ITT — Start / Takeoff (5 min)** | — | 550–700 °C (start) | **860 °C** (**870 °C** trans. 10 s) |
| **ITT — Continuous / Climb-Cruise** | — | **≤ 795 °C** (recommended) | **832 °C** (Max Continuous) |
| **$N_1$ (Geared Fan / LP Spool)** | ~24–28% (idle) | 55–97% | **100.0%** (**103%** 1 min / **105%** 5 s) |
| **$N_2$ (Core / HP Spool)** | ~56–60% (idle) | 60–99% | **100.0%** (**103%** 1 min / **105%** 5 s) |
| **Engine Oil Pressure** | **23 PSI** (warn < 23) | **35–48 PSI** (requires AC Inverter) | **50 PSI** |
| **Engine Oil Temperature** | **−40 °C** (start) | **10–127 °C** (≤ FL300) / **140 °C** (> FL300) | **127 °C / 140 °C** (**149 °C** 2 min trans.) |
| **Fuel Capacity (5 Tanks Usable)** | **400–500 lb** (`FUEL` warn) | **6,238 lb (931 US gal)** total | **925 lb** max landing tip fuel / **200 lb** max imbalance |
| **Fuel Temperature (Jet A)** | **−54 °C** (in-flight) | Above −29 °C (takeoff) | — |
| **Hydraulic Pressure (Main System)** | **1,125 PSI** (warn) | **1,500–1,550 PSI** | Aux Pump: **3 min ON / 20 min OFF** |
| **Cabin Pressurization (to FL450)** | 0.0 psid | **8.7–9.4 psid** (SL cabin to 25,700 ft) | **10.0 psid** relief / Horn **10,100 ft** cabin |
| **Electrical (28V DC / 115V AC)** | **24.0 V** (batt start) | 28.0–28.5 V DC / 115 V AC | **320 A** ground / **400 A** flight per gen; GPU **1,100 A** |
| **Weights (MRW / MTOW / MLW / MZFW)** | — | BOW ~10,120–10,500 lb | **18,500 / 18,300 / 15,300 / 13,500 lb** *(14,000 ZW+TF)* |
| **Dual Yaw Dampers** | 1 ON above **FL250** | `PRI YD` engaged climb–approach | **OFF in landing flare** (FC-200) |
