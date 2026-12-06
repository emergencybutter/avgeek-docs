# The Mach 0.80 Pocket Rocket Without Thrust Reversers
### A First-Principles Flight Guide to the Embraer Phenom 300E (EMB-505) & FSReborn Simulation for MSFS 2024

> *"Anyone can memorize that Flap 1 is 180 knots and that you pull the thrust levers to idle at fifty feet. The trick is knowing what the air, the kerosene, the hydraulic fluid, and the trailing-link titanium are actually arguing about—because once you see the physics, the checklist stops sounding like rules and starts sounding like common sense."*

---

## Prologue: Walking Up to the Clean-Sheet Upstart

Walk out onto the FBO ramp on a crisp morning and stop ten paces in front of a parked **Embraer Phenom 300E (EMB-505)**. Before you climb the built-in airstair door, just stand there and look closely—because this little jet is packed with engineering clues that make you tilt your head and ask, *"Wait a second—why on earth did they build it like THAT?"*

First, crouch and squint down the length of the fuselage. It isn't a circle. Most pressurized jets are circular tubes because a cylinder resists hoop stress uniformly like a soda can. The Phenom's cabin cross-section is subtly squared-off at the shoulders and flat-floored along the center aisle—an **"Oval Lite"** profile that trades a tiny weight penalty in frame stiffening for noticeably more elbow room, taller headroom, and windows big enough that even the aft lavatory gets its own daylight window.

Second, walk back past the swept wing (20.4° of sweep, tipped with sculpted winglets) to the twin rear-mounted **Pratt & Whitney Canada PW535E1** turbofans. Look straight at the tailpipes. Something is missing. Where are the clamshell buckets or translating cowls of a **thrust reverser**? There aren't any. This airplane weighs up to **18,551 lb** at takeoff, cruises at **Mach 0.80 (464 KTAS)**, and climbs straight to **45,000 feet**—yet Embraer looked at the weight, mechanical complexity, and drag of thrust reversers, ran the physics of lift-dumping spoilers and computer-modulated wheel brakes, and left the reversers on the drafting table.

Third, peer underneath the tailcone right below the main rudder. Tucked neatly beneath the empennage is a miniature second rudder—the **Ventral Rudder Control System (VCS)**—that looks like a shark's pelvic fin. Why put a tiny servo-driven rudder underneath a perfectly good big rudder? And why are the main landing gear legs hinged backward like the knees of a running ostrich (**trailing-link gear**)? And why is there a single airliner-style **pressure refueling panel** hidden in the belly right next to an externally serviced lavatory port on a jet small enough to be flown by **one pilot**?

Every single one of those oddities has a sharp physical reason—and together they explain how a Brazilian regional-airliner company walked into Wichita's backyard in 2005 and built the most dominant light business jet of the twenty-first century.

> **Historical Detour — The 2005 Clean-Sheet Gamble & BMW's "Oval Lite"**
> In May 2005, Embraer—famous worldwide for its ERJ and E-Jet regional airliners, but a near-stranger to small private jets—stunned the business-aviation establishment by announcing two clean-sheet jets simultaneously: the entry-level **Phenom 100** (EMB-500) and the larger light jet **Phenom 300** (EMB-505). Originally, Embraer's planners wondered whether the 300 could simply be a stretched Phenom 100. Customer interviews killed that idea fast. Operators didn't want a heavier very-light jet; they wanted an airliner-tough light jet that could fly nearly 2,000 nautical miles, climb straight to FL450, turn around at an FBO in twelve minutes with single-point refueling, and never force a pilot to haul a portable toilet cartridge down the aisle. Embraer threw out the simple stretch and engineered an all-new swept wing with winglets, multi-function spoilers, bleed-air ice protection, and Pratt & Whitney Canada PW535E engines. For the cabin, Embraer turned to **BMW Group DesignworksUSA** in Newbury Park, California, asking automotive ergonomists to rethink light-jet space from the passenger's shoulders outward. The result—the **Oval Lite** cabin with flat sidewalls, generous seat tracking, oversized windows, and a built-in airstair—made traditional cigar-tube light jets feel instantly dated.

---

## Chapter 0: Getting Your Bearings in the FSReborn Cockpit

Before we touch a switch, let's get our mental map straight—both for the real airplane and for the **FSReborn Phenom 300E for MSFS 2024** (released May 2026), which models this jet with a native MSFS 2024 **Computational Fluid Dynamics (CFD)** flight model, Echo 19 Wwise audio, custom electrical/hydraulic/fuel physics, a placeable **FBO builder**, persistent **wear and random failures**, and a real-time **passenger satisfaction and cabin-cleaning system**.

### Speed Units, Mach Crossover & What Is (and Isn't) Automated

All airspeed indicators in the Phenom 300E—both 14.1-inch PFDs and the center **Integrated Electronic Standby Instrument (IESI)**—read in **Knots Indicated Airspeed (KIAS)** and **Mach**. Up to **27,600 ft**, your structural speed wall is **$V_{MO}$ = 320 KIAS**, set by dynamic pressure $q = \frac{1}{2}\rho v^2$ pushing against the windshield and leading edges. Above **27,600 ft**, the air gets thin enough that you bump into transonic shock-wave compressibility before dynamic pressure gets scary, so the limit switches seamlessly to **$M_{MO}$ = Mach 0.80** (which equals **464 KTAS** at FL330 on a standard day). Keep those two worlds separate from **ground speed**: your main tires are spin-rated to **182 kt ground speed**, which matters enormously at hot, high-elevation airports like Aspen or Toluca where true airspeed is far higher than indicated airspeed!

One candid cockpit note before we strap in: on the real-world Phenom 300E, Embraer introduced **ROAAS** (Runway Overrun Awareness and Alerting System) with the 2020 upgrade and began offering an optional **Autothrottle** in late 2024. The **FSReborn Phenom 300E** faithfully models the widely flown manual-thrust **Prodigy Touch (Working Title G3000)** flight deck—complete with FADEC thrust detents, FADEC-driven **ATR (Automatic Thrust Reserve)**, Phenom-specific **synoptic pages** (Status, Fuel, ECS, Electrical), **Vertical Situation Display (VSD)**, **Control Wheel Steering (CWS)**, and clickable yoke switches (via updates through v1.40+). Because the simulated cockpit does **not** include autothrottle servos or automated ROAAS callouts, *your* right hand is the autothrottle and *your* eyes are the overrun computer from brake release to rollout. Frankly, it makes flying the jet far more engaging.

### Three FSReborn Rules That Save You Hours of Confusion

1. **NEVER touch the default MSFS Fuel & Weight Panel:** Why is FSReborn so adamant about this? Because Jet-A fuel obeys thermal expansion: $\Delta V = \beta V_0 \Delta T$, where kerosene's volumetric expansion coefficient $\beta \approx 0.00099\text{ K}^{-1}$. Between a $-20\,^\circ\text{C}$ morning in Aspen and a $+40\,^\circ\text{C}$ ramp in Phoenix, the exact same mass of fuel swells by roughly **6% in volume**! FSReborn models that real thermal density change inside its custom **Electronic Fuel Control Unit (EFCU)**; the default MSFS fuel slider does not, and dragging it desynchronizes the custom fuel computer. **Always load fuel, passengers, and bags strictly through the FSReborn EFB.**
2. **Calibrate your Hardware Throttle Detents before Engine Start:** Open **EFB → Settings → Throttle Calibration** and teach the jet where your physical throttle sits for **`IDLE`**, **`CRZ`**, **`CON/CLB`**, **`TO/GA`**, and **`MAX`**. In a FADEC jet, the thrust lever is not a cable pulling a fuel valve—it is a rotary angle transducer (TLA — Thrust Lever Angle) telling a digital computer *which thrust rating schedule* you want. Without calibrated detents, you will constantly drift out of `CON/CLB` or miss `TO/GA` right when you need `ATR` armed.
3. **Sync Baro, Bind Yoke Events & Meet Your FBO:** Turn on **Sync Altimeter Baro Pressure** under `GTC → Utilities → Setup → Avionics Settings → System` so tuning the left baro knob mirrors the copilot side (avoiding amber `BARO MISCOMP` cautions). Bind MSFS 2024 input events for **AP Disconnect**, **CWS**, and **Chronometer** on your yoke. And if you want a private home base, open **EFB → FBO Utility** to drop a custom-branded hangar at any airport and click **FBO Park Aircraft** to tuck your Phenom right inside.

---

## Chapter 1: Cold & Dark — Thermal Expansion, Smart Probes & Quiet Electrons

Embraer built the Phenom 300E around the **"Dark and Quiet Cockpit"** philosophy inherited from its airliners. Every automated switch sits dark when happy; if a light is glowing on the Left Side Panel, something is either abnormal, turned off, or temporarily demanding your attention.

### Step 1.1: Planning by Mass, Not Guesswork
Open your **FSReborn EFB**, pull your **SimBrief OFP** (and link **Navigraph Charts**), and verify your numbers against the PW535E1 structural envelope:
- **Maximum Ramp Weight (MRW):** **18,617 lb (8,444 kg)**
- **Maximum Takeoff Weight (MTOW):** **18,551 lb (8,414 kg)** *(notice the 66 lb difference—exactly matching the G3000's 66 lb / 30 kg standard taxi-fuel allowance!)*
- **Maximum Landing Weight (MLW):** **17,272 lb (7,834 kg)**
- **Maximum Zero Fuel Weight (MZFW):** **14,263 lb (6,469 kg)**
- **Maximum Usable Fuel:** **5,353 lb (2,428 kg)** split equally between two integral wing tanks (**2,676.5 lb** per side; 25 lb unusable per tank).

Notice something subtle about MZFW vs. MTOW: why does an airplane care *where* the weight lives? Because fuel sits inside the wings—right where lift is generated! Every pound of passenger or suitcase in the fuselage pulls downward at the wing root, creating a huge **root bending moment** as the outer wings lift upward. Fuel stored outboard inside the wing tanks pushes downward right underneath the lifting airfoil, **relieving** that bending moment. That is why you can load **18,551 lb** if the extra mass is fuel in the wings, but no more than **14,263 lb** of dry fuselage + payload.

Check the EFB **Maintenance** page (persistent tire tread, brake wear, battery health) and **Cabin** page (make sure the last charter's coffee cups were cleaned up and the refreshment center is stocked!). Then select your fuel and payload in the EFB—either Instant Load or **Realistic Loading** to call the fuel truck.

### Step 1.2: The Mechanical Safety Sweep
Before sending a single amp into the buses, verify every mechanical lock and switch state:
1. **Emergency Exit Locking Pin:** **REMOVE** and stow; confirm overwing exit **SECURED AND LOCKED**.
2. **Oxygen System:** **PUSH** the Oxygen Bottle Valve Handle to **RESTORE** (open); verify `SUPPLY CONTROL` knob at **`PAX AUTO`** and Crew Mask Regulator at **`100%`**.
3. **Left Side Panel:** `BATT 1/2` **OFF**, `GEN 1/2` **AUTO**, `BUS TIE` **AUTO**, `ELEC EMER` **PUSHED OUT**; `BLEED 1/2` **AUTO**, `XBLEED` **AUTO**; `TEST` knob **OFF**; `FUEL PUMP 1/2` **AUTO**, `XFEED` **OFF**; `HYD PUMP SOV 1/2` **OPEN**; `WSHLD 1/2` **OFF**, `ADS PROBES` **AUTO**, `ENG 1/2` & `WINGSTAB` **OFF**.
4. **Controls & Pedestal:** `ELT` **ARMED**; `PUSHER CUTOUT` **PUSHED OUT** (active); **Gust Lock Pin & Rudder Pedal Lock REMOVED/UNLOCKED**; `LDG GEAR` **DN**; `Flap` **0**; `SPEED BRAKE` **CLOSE**; `Start / Stop` knobs **STOP**; **Thrust Levers `IDLE`**; **Emergency / Parking Brake T-Handle SET**; `PRESSURIZATION` **AUTO** (`DUMP` pushed out); `ENG FIRE EXTINGUISHER` panel guards closed.

### Step 1.3: The Walk-Around — Smart Probes, Torque Links & 50 PSIG Kerosene *(Shift + C)*
Step out onto the ramp (`Shift + C`). In MSFS 2024 and FSReborn, this walk-around isn't cosmetics—leaving a cover or pin installed will ruin your takeoff:
1. **Nose & Smart Probes:** Pull the covers off both **IASP 1 & 2 (Integrated Air Data and Stall Protection Smart Probes)** and the **Standby Pitot Tube**. Wait—why are those two little L-shaped probes called *smart*? In older jets, separate static ports, pitot tubes, and mechanical angle-of-attack vanes all fed long pneumatic tubes back to air-data computers. Embraer replaced the whole plumbing tree with two solid-state multi-hole pressure probes whose tiny internal computers solve total pressure, static pressure, Mach, and local flow angle right at the nose skin and send clean digital numbers over a data bus! Also confirm the **Oxygen Discharge Indicator** green disk is intact (if blown, the oxygen bottle overpressurized and dumped overboard) and check forward baggage doors latched.
2. **Nose Gear & The "Walk of Shame":** Remove the **NLG Safety Pin** and chocks, inspect tire tread, and verify the **NLG Torque Link** is connected. *(In real-world Phenom 300 ops, line crews occasionally disconnect the torque link to tow the jet past its steering stops; forget to reconnect it, and the moment you try to taxi out of the ramp you drift straight ahead and have to shut down and climb out in front of the whole FBO—universally known as the "walk of shame"!)*
3. **Single-Point Pressure Refueling (Right Wing Belly):** If you chose Realistic Refueling in the EFB, watch the truck roll up, crouch beneath the right wing root, open the **Refueling Panel**, set `POWER` to **`BATT`** (if no GPU), run the **Lamp Test**, preselect your fuel weight, open the refuel valve, and run the **Shut-Off Test** (confirming `LH TANK` and `RH TANK` lights illuminate while `FAIL` stays dark). The real Phenom takes a full **5,353 lb** load in **under 12 minutes at 50 psig** while the EFCU automatically balances both wing tanks; FSReborn pumps at a realistic **30 GPM** and auto-shuts off at your target. Disconnect, latch the panel, inspect fuel drains, overwing caps, right **MLG safety pin/brakes/tires**, wing leading edge, winglet, aileron, spoilers, and Fowler flap.
4. **Engines, Tail & Left Wing:** Pull **intake and exhaust plugs** from both **PW535E1s**, check fan blades, starter-generator cooling inlets, **engine oil levels**, aft baggage and external lavatory service doors, the T-tail (including the **Ventral Rudder**), and sweep down the left wing removing the left **MLG pin** and chocks before climbing the airstair.

### Step 1.4: Waking the 28V DC Glass Deck
1. **Batteries & GPU:** Flip **`BATT 1`** and **`BATT 2`** **ON**. Verify each 24V lead-acid battery shows at least **24.0 V** (minimum start voltage; minimum battery temp $-10\,^\circ\text{C}$). Connect the **GPU** via the EFB; once **`GPU AVAIL`** glows white (confirming clean **26–29 V DC**—27 V minimum for battery charging), press **`GPU`** **IN**.
2. **Wait—Why Are There Two Batteries in Opposite Ends of the Airplane?** **Batt 1** lives in the nose, and **Batt 2** lives behind the right wing root. When you crank a jet engine on batteries, the starter motor draws a massive inrush current—hundreds of amps—which causes battery terminal voltage $V = \mathcal{E} - I r_{\text{int}}$ to sag sharply across internal resistance $r_{\text{int}}$. On an old jet, that voltage drop makes radios blink and displays reboot. On the Phenom 300E, **Batt 2** does the heavy cranking while a **Quiet Start Contactor** isolates the sensitive Garmin G3000 avionics onto **Batt 1**, keeping your glass screens rock-steady throughout engine start!
3. **System Tests:** Hold **CVDR `TEST`** for 5 seconds; check **Transponder / TCAS II** in `STBY`. Rotate the `TEST` panel knob through **`FIRE`**, **`SMOKE DET`**, and **`ANNUNCIATORS`**, pressing `START` on each to confirm bells, lights, and CAS alerts, then return `TEST` to **OFF**. *(We save `STALL` until hydraulic pressure reaches 3,000 PSI after start!)*
4. **Fuel, Oxygen & Cabin Doors:** Confirm fuel load matches SimBrief with lateral imbalance well below **220 lb** (`FUEL IMBALANCE` CAS) and `XFEED` **OFF**. Verify oxygen pressure is above **600 PSI** (`OXY LO PRES` threshold). Set `SIGNS / OUTLET` to **`BELTS / ON`**, `EMER LT` to **`ARM`**, `NAV` lights **ON**, and red **`BEACON`** **ON**. Push your SimBrief plan from the EFB into the G3000, verify **Weight & Balance** and **Taxi Fuel** (capped at 66 lb / 30 kg), and confirm all doors show green/closed on the MFD Status page.

---

## Chapter 2: Engine Start — Inside the Brayton Cycle & Dual-Channel FADEC

Before you twist that first start knob, pause and appreciate what is hiding inside each rear nacelle. The **Pratt & Whitney Canada PW535E1** is a twin-spool, medium-bypass turbofan: a single-stage front fan plus axial boost stage on the low-pressure spool ($N_1$), feeding a three-stage high-pressure compressor (two axial stages + one centrifugal impeller, all machined as single-piece **Integrally Bladed Rotors — IBRs**) spun by a single-stage high-pressure turbine ($N_2$), followed by a two-stage low-pressure turbine driving the fan.

Why did Pratt & Whitney put a **centrifugal compressor** at the back of the axial stages? Because at small engine sizes, axial compressor blades in the final stages become tiny—millimeters tall—so tip leakage losses skyrocket. A radial centrifugal impeller throws air outward by centrifugal force without leaking around tiny blade tips, delivering a crisp, surge-resistant final pressure jump in one rugged disk!

And managing every drop of kerosene going into that combustor is a **dual-channel FADEC** (one active channel, one hot standby). During start it runs off 28V DC airframe power; once the engine lights and accelerates, a shaft-driven **Permanent Magnet Alternator (PMA)** takes over so the engine generates its own private electricity—even if every battery and bus on the airplane dies!

### Step 2.1: Starting #2 (Right) First, Then #1 (Left)
1. Verify `ENG IGNITION 1 & 2` **AUTO**, **Thrust Levers `IDLE`**, **Parking Brake SET**, and ramp clear.
2. **Start Engine #2 (Right) First:** Rotate **Engine #2 `START / STOP`** clockwise to **`START`**, hold briefly until cranking begins, then release to **`RUN`**.
   - *Why #2 first?* The main airstair door is on the **left** side. Starting the right engine keeps blast and noise away from the entry side—and lets you use **Ground Power Mode (GPM)**, Embraer's clever APU-free trick where Engine #2 idles on the ramp to run the electric **vapor-cycle air conditioner** without spinning up #1!
   - **Watch the MFD EIS:** Electric Fuel Pump #2 kicks in automatically (`AUTO`). As $N_2$ climbs past ~10–12%, FADEC schedules fuel and fires one igniter (or **both igniters** automatically whenever ambient $T_{T0} \le 0\,^\circ\text{C}$ or during an in-flight start).
   - **ITT** climbs smoothly and must stay below **765 °C** (5-second starting limit; normal starts peak around 550–650 °C). Confirm **$N_1$** rotates freely before idle (~25% $N_1$, ~50–55% $N_2$).
   - **Oil Pressure** climbs above **25 PSI** (ground idle minimum; **45–160 PSI** normal operating).
   - Starter cuts out automatically around 45–50% $N_2$, and **Hydraulic Pressure** snaps to **3,000 PSI** as Engine-Driven Pump #2 comes online.
3. **Start Engine #1 (Left):** Repeat the sequence on Engine #1 (`START` → `RUN`), monitoring $N_2$, ITT ($\le 765\,^\circ\text{C}$ for 5 s), $N_1$, and Oil Pressure ($\ge 25\text{ PSI}$).
   - *Memory Item — Engine Abnormal Start:* Although FADEC guards against hot/hung/no starts on the ground (and caps $N_2$ acceleration to protect the accessory gearbox), if ITT races toward **765 °C**, fails to rise within 10 seconds of light-off, or $N_1$ stays frozen at idle, twist **`START / STOP` → `STOP`** immediately.
4. **The Mandatory 2-Minute Idle Warm-Up:** Start your chronometer! Both PW535E1s require **at least 2 minutes at or near `IDLE`** before demanding higher thrust, and **Oil Temperature $\ge 10\,^\circ\text{C}$** before takeoff (in deep winter cold, you may advance up to 70% $N_2$ after oil pressure stabilizes to warm the oil to $10\,^\circ\text{C}$). Why? Turbine disks are thick chunks of nickel superalloy while the outer case is thin; slamming takeoff power into a cold core expands the thin blades faster than the massive hub, shrinking blade-tip clearances unevenly and accelerating thermal fatigue.

---

## Chapter 3: After Start, Pascal's Law & Brake-by-Wire Taxi

With both engines purring at idle, we now have **28V DC** generator potential and **3,000 PSI** hydraulic muscle waiting to be tested.

### Step 3.1: Electrical Transfer & The Hydraulic Stick Pusher
1. **Disconnect GPU:** Press **`GPU`** **OUT** and dismiss the cart in the EFB. Look at the **MFD Electrical Synoptic**: **GEN 1** and **GEN 2** (each a **28V / 400 A** starter-generator, rated **330 A** on the ground and **390 A** in flight) stay politely offline while the GPU owns the Central Bus, and snap online automatically the instant the GPU disconnects!
2. **The `ELEC EMER` Battery Load Check:** Push **`ELEC EMER`** **IN**, read **`BATT 1`** and **`BATT 2`** voltage on the MFD (each must be **$\ge 23.5\text{ V}$**), then push **`ELEC EMER`** back **OUT**.
   - *Wait—why push an emergency button during a normal preflight?* Normally the generators hold the DC buses at 28V, masking a weak or sulfated battery behind charging voltage. Pressing `ELEC EMER` opens specific isolation relays so you see the **true loaded voltage** of each lead-acid battery while the generators keep your main buses alive—proving you really have your **45 minutes** of emergency battery endurance if both generators quit in IMC.
3. **Stall Warning Protection System (`SWPS`) Test:** Hands off the yoke! Turn the `TEST` knob to **`STALL`** and press `START`. Why do we wait until after engine start? Because the Phenom's **stick pusher** is **hydraulically actuated** by the 3,000 PSI system! Why does a T-tail jet need a hydraulic ram to shove the yoke out of your hands? At extreme angles of attack, turbulent low-energy wake peeling off a stalled wing can blanket a high-mounted T-tail horizontal stabilizer—the dreaded **deep stall** where the elevator loses pitch-down authority. The hydraulic stick pusher guarantees the airplane pitches nose-down *before* the wing wake ever reaches the tail! Watch the yoke slam forward cleanly, hear **"STALL, STALL"**, then turn `TEST` back to **OFF**.
4. **Cabin Climate:** Confirm `BLEED 1/2` **AUTO**, `XBLEED` **AUTO**, `ECS` **BOTH**, and set cockpit/cabin temps to **21–22 °C**. Remember: FSReborn's passengers feel thermal misery in real time—leaving them at 40 °C on a summer tarmac drains their satisfaction score in 10–15 minutes!

### Step 3.2: Hydraulics, Priority Valves & Why Flaps Are Electric
Before we roll, look at the engineering elegance of the Phenom 300E's hydraulic architecture. Unlike the Phenom 100's on-demand electric pump, the 300E mounts **two variable-displacement Engine-Driven Pumps (EDPs)**—one on each PW535E1 accessory gearbox (with a deliberately weakened **shear neck** on the drive shaft so a seized pump snaps off cleanly without stopping the engine!)—feeding a **1.3-gallon spring-biased bootstrap reservoir** (pressurized to 50 PSI so the pumps never cavitate at 45,000 ft) at a nominal **3,000 PSI**.

Those 3,000 PSI drive five critical actuators (**LBPRSS**): **L**anding Gear, **B**rakes, Stick **P**usher, **R**udder spring actuator, and **S**poilers/**S**peed brakes. What if you pull the gear lever right when you also need spoilers or brakes? A **Priority Valve** automatically starves the landing gear first so flight controls, stick pusher, and brakes always keep full pressure. And what if both engines or the entire hydraulic manifold fail? A hermetically sealed, helium-charged **Emergency / Parking Brake Accumulator** stores enough pressure for **6 full brake applications** via the center T-handle (with **no anti-skid**), the landing gear free-falls by gravity when you pull the floor handle between the seats, and—here's the cleverest touch—the **four-panel Fowler flaps aren't hydraulic at all!** They are driven by a **DC electric Power Drive Unit (PDU)** spinning six flexible shafts and mechanical jackscrews under **FCE 1** control (while **FCE 2** runs normal pitch trim and spoilers). Even with zero hydraulic fluid, your flaps still work.

### Step 3.3: Avionics, Takeoff Data, Flaps & Ground Icing
1. **AFCS Pre-Selects:** Set initial cleared `ALT`, align `HDG` with runway heading, and verify `FD` ready.
2. **Takeoff Data (`OAT` / `ATR`) & `LFE`:** On **GTC → `PERF`**, verify `OAT`, confirm **`ATR` ON** (white `ATR` on EIS), verify Destination **`LFE`** on Pressurization, and load calculated **`V1`, `VR`, `V2`, `VFS`**.
3. **Altimeters, Controls, Trims & Flaps:** Set and cross-check Pilot PFD, Copilot PFD, and **IESI** within ±75 ft; set Transponder. Check full/free flight controls; test **Roll, Yaw, Normal Pitch Trim (FCE 2), and Backup Pitch Trim (FCE 1)**, setting pitch trim squarely in the **green takeoff band**. Select **`FLAP 1`** (8°, $V_{FE}$ **180 KIAS**) for normal runways or **`FLAP 2`** (26°, $V_{FE}$ **170 KIAS**) for short/obstacle runways.
4. **Ground Icing Protocol:**
   - **SAT 5 to 10 °C + visible moisture:** **`ENG 1` & `ENG 2`** anti-ice **ON** (`WINGSTAB` and `WSHLD` OFF).
   - **SAT below 5 °C + visible moisture:** **`ENG 1/2`**, **`WINGSTAB`**, and **`WSHLD 1/2`** **ON**, with `ADS PROBES` **AUTO**.
   - **Hard Rule:** Never take off in icing conditions with **`A-I WINGSTB INHB`** displayed on CAS, and remember that selecting `WINGSTAB` ON immediately raises your stall-warning speeds to **`ICE SPEED`** margins!

### Step 3.4: Taxiing with Brake-by-Wire
Turn **`TAXI`** light **ON**, release the **Emergency / Parking Brake T-Handle**, and ease onto the taxiway. Notice two physics quirks immediately:
- **Idle Thrust Acceleration:** At light weights, residual idle thrust will accelerate the Phenom on flat pavement—use brief, deliberate brake applications to hold **15–20 kt** straight and **8–10 kt** in turns rather than dragging the brakes continuously.
- **Brake-by-Wire & Nosewheel Geometry:** Your rudder pedals steer the nosewheel **20°** left/right, and gentle differential braking/thrust adds another **23°** (43° total). Because the **Brake Control Unit (BCU)** automatically disables **Anti-Skid below 10 kt**, you can pivot crisply around a main wheel in tight FBO ramps—just stay smooth, because FSReborn tracks realistic **tire tread and brake pad wear** every time you scrub rubber at speed!

---

## Chapter 4: Hold-Short Line — The Five-Way `T/O CONFIG` Check & The Secret Mini-Rudder

Pause at the hold-short line and run the tightest, cleanest Before Takeoff flow in light-jet aviation:
1. **Press `T/O CONFIG`:** Wait for the calm voice: **`"TAKEOFF OK"`**. Behind that two-word blessing, the avionics computer simultaneously audited five failure modes that have bitten jet crews for seventy years: Flaps in `1` or `2` (never `0`, `3`, or `FULL`), Pitch Trim in green, Parking Brake off, Speed Brakes stowed, and no takeoff-inhibiting CAS messages.
2. **CAS & `ATR`:** Zero red/amber CAS messages; white **`ATR`** displayed at the top of the EIS.
3. **`SIGNS / OUTLET`:** Set to **`PED-BELTS / OFF`** (belts ON, cabin device outlets OFF).
4. **Yaw Damper:** Verify **`YD` is OFF** for takeoff!
   - *Wait—why turn the Yaw Damper OFF right before the highest-thrust phase of flight?* Remember that miniature shark-fin rudder we spotted under the tailcone during our walk-around? That is the **Ventral Rudder Control System (VCS)**. The moment airspeed passes **60 KIAS**, the VCS wakes up automatically via air-data inputs to damp Dutch roll *without* fighting your feet on the main rudder pedals! Once you turn `YD` ON in climb, the ventral rudder locks politely in trail. And because the Phenom 300E has **no automatic rudder-bias booster**, keeping `YD` off on takeoff ensures 100% pure, unobstructed pedal feel if a PW535E1 quits at $V_1$ (where real pilots stomp ~80 lb of rudder force and immediately dial in rudder trim while holding above $V_{MC}$ = **99 KIAS**).
5. **Final Clear-to-Go:** Advise passengers in the EFB, verify **`XFEED` OFF** (crossfeed is strictly forbidden for takeoff and landing), set **`LDG` & `STROBE` Lights ON**, `TAXI` **OFF**, and confirm Transponder **`ALT` / `TA/RA`**.

---

## Chapter 5: Takeoff & Initial Climb — Why 6,956 Pounds of Thrust Feels Like a Fighter

Every airline simmer who flies the FSReborn Phenom 300E for the first time asks the exact same question on the forums: *"Wait—is this flight model overpowered?! I had to pitch up 20 degrees just to keep from overspeeding the flaps!"*

Let's do the Newtonian math! Divide combined static thrust by a typical regional takeoff weight of **15,500 lb**:
$$\frac{T}{W} = \frac{2 \times 3{,}478\text{ lbf}}{15{,}500\text{ lb}} \approx 0.45$$
Compare that to a Boeing 737 or Airbus A320 at MTOW, where $T/W \approx 0.28\text{–}0.31$. At light-to-medium weights, the Phenom 300E has **50% more thrust per pound than an airliner**! Climb gradient in excess thrust is $\sin\gamma = \frac{T - D}{W}$. With a clean aerodynamic drag-to-weight ratio around $0.06$, an excess thrust ratio near $0.35\text{–}0.38$ yields a steady-state climb angle of $\arcsin(0.35) \approx 20^\circ$ and initial climb rates blasting past **4,500–5,500 fpm**! The FSReborn CFD flight model isn't broken—the real Phenom 300E genuinely leaps off the runway like a homesick angel.

> **Historical Detour — April 29, 2008 at Gavião Peixoto: Nineteen Months to Service**
> On the morning of **April 29, 2008**, Prototype Serial No. **50599801**—wearing Brazilian registration **`PR-XVI`**—lined up on the massive 16,000-foot runway at Embraer's Gavião Peixoto flight-test center in São Paulo state and lifted off on the Phenom 300's maiden flight. Eight days later, on May 6, it flew to Embraer's headquarters at São José dos Campos to join a brutally disciplined certification push. Just **three** flight-test Phenom 300s logged roughly **1,400 flight hours**, proving out hot-and-high climb margins that beat Embraer's own engineering predictions. On **December 3, 2009**, the EMB-505 earned FAA and ANAC type certification, and on **December 29, 2009**—barely nineteen months after first flight—Embraer handed the keys of the first production Phenom 300 to Executive Flight Services.

### Step 5.1: Brake Release, `ATR` Magic & Rotation
1. **Thrust Levers → `TO/GA` Detent:** Advance both levers crisply into `TO/GA`. Watch the EIS: **`TO`** locks in symmetrically, ITT stabilizes within **700 °C** (5-minute normal takeoff limit), and **`ATR` turns GREEN (armed)**.
   - *What is `ATR` doing in the background?* Automatic Thrust Reserve watches both engines continuously. If one engine fails and the $N_1$ split exceeds **20%** while both levers are at or above `TO/GA` (or if you shove both levers all the way forward into the **`MAX`** detent), FADEC instantly bumps the live engine from normal takeoff power up to **`TO-RSV`** (up to **725 °C** ITT) *and* commands the **ECS bleed valve closed** so not a single molecule of compressed air is wasted cooling the cabin while you climb away on one engine!
2. **80 KIAS Cross-Check & $V_1$:** Confirm PFDs and IESI agree at 80 KIAS.
   - *Rejected Takeoff ($\le V_1$):* **Thrust Levers `IDLE`**, **Brakes `APPLY MAXIMUM`** (anti-skid > 30 kt; ground spoilers auto-deploy to 35° in ~1.2 s), track centerline.
3. **Rotate at $V_R$:** Pitch smoothly to the exact flap-specific target:
   - **Flap 1 Takeoff:** **$10.5^\circ$ nose-up**
   - **Flap 2 Takeoff:** **$8^\circ$ nose-up**
   - *(At light weights, keep smoothly pitching up toward **15°–20°** following the Flight Director so speed doesn't race past $V_{FE}$!)*
4. **Positive Rate → `LDG GEAR` UP:** Confirm positive climb and raise the gear well below $V_{LO}$ (**250 KIAS**). Inside the wheel wells, **Gear Retract Braking** automatically pulses hydraulic pressure to stop the spinning tires before they tuck into the bays—eliminating gyroscopic torque and preventing a hot tire from rubbing inside the fuselage.
5. **Climb at $\ge V_2 + 10\text{ KIAS}$ → Cleanup at Acceleration Altitude (400–1,500 ft AGL):**
   - Lower the nose slightly to accelerate cleanly; retract **`Flap` → `0`** on schedule well below $V_{FE}$ (**180 KIAS** Flap 1 / **170 KIAS** Flap 2).
   - Pull thrust levers back one notch to **`CON/CLB`** (Max Continuous / Climb; max ITT **680 °C**).
   - Engage **`YD` ON** (locking VCS in trail), select **`FLC`** at **225–250 KIAS**, select `NAV`/`HDG`, and engage **`AP`**.
   - *(Tip: On low initial ATC level-offs like 3,000–5,000 ft, ease thrust out of `CON/CLB` into the `CRZ` band 1,500 ft early so you don't sail past your altitude!)*
6. **Passing 10,000 ft & Transition Altitude:** **`LDG` Lights OFF**, **`SIGNS / OUTLET` → `OFF / ON`** (free your FSReborn passengers!), Weather Radar as needed, and set **`STD` (29.92 inHg / 1013 hPa)** on PFD and IESI at Transition Altitude.

---

## Chapter 6: FL450 & Mach 0.80 — Thin Air, Jet-A Venturis & 9.4 PSID Comfort

Climb into the upper thirties and forties—leaving `CON/CLB` set and riding **`FLC`** at **225–250 KIAS** until intercepting **Mach 0.60–0.65** (around FL260–FL290), then toggling `SPD` to **Mach**—and you will discover why fractional owners fell head over heels for this airframe. At **FL450 (45,000 ft)**, atmospheric density $\rho$ is barely **19% of sea-level density**. You sit miles above commercial airliner traffic and nearly all mid-latitude thunderstorm tops, sipping fuel at a fraction of low-altitude burn.

Wait—why does the Phenom 300E feel so effortless up here? Look at three invisible pieces of physics working simultaneously:

1. **The 9.4 PSID Pressurization Cocoon:** Most light jets top out around 8.0–8.8 psid, leaving cabin altitude near 8,000 ft at ceiling. Embraer engineered the Phenom's Oval Lite hull for **9.4 psid** (relief at 9.6 psid; max TO/LDG differential 0.2 psid; max negative $-0.3\text{ psid}$), holding your cabin at a crisp **6,600 ft** even at **FL450**! And unlike loud air-cycle airliner packs, cooling comes from an electric **vapor-cycle machine** while engine bleed air supplies heating and pressurization. Better still, if a single pilot ever becomes hypoxic from a slow leak while on autopilot, **Emergency Descent Mode (EDM)** automatically wakes up, turns 90° left off the airway, and descends straight to **15,000 ft**.
2. **Moving Fuel Without Moving Parts (Venturi Ejector Pumps):** Open the MFD **Fuel Synoptic** in cruise and notice that both electric fuel boost pumps are **OFF**. Wait—how is kerosene reaching engines mounted behind the cabin? Each wing tank hides a **primary ejector pump** and a **scavenge jet pump**—zero motors, zero bearings, zero moving parts! A small stream of high-pressure fuel ("motive flow") returning from the engine-driven fuel pump shoots through a tiny Venturi nozzle inside the collector tank. By Bernoulli's principle, that high-speed jet drops local static pressure, entraining surrounding tank fuel and pushing a steady stream up to the engine. The electric DC boost pumps (`AUTO`) only wake up for **engine start**, **crossfeed**, or **ejector pump failure**.
3. **Kinetic Ram Heating Against Frozen Fuel:** At FL450 in winter, static air temperature (SAT) can plunge below **$-60\,^\circ\text{C}$**, approaching Jet-A's **$-37\,^\circ\text{C}$** minimum fuel temperature limit! Luckily, air slamming into the wing leading edge slows to rest in the boundary layer and converts kinetic energy into heat:
   $$\text{TAT} = \text{SAT}\left(1 + 0.2\,M^2\right)$$
   At Mach 0.75 in $-60\,^\circ\text{C}$ ($213\text{ K}$) air, that $0.2\,M^2$ term adds **+24 °C** of free aerodynamic warming! That is why the AFM mandates minimum Mach numbers in bitter cold (**Mach 0.55** at SAT $-54$ to $-65\,^\circ\text{C}$; **Mach 0.67** below $-65\,^\circ\text{C}$)—literally flying faster to keep your kerosene liquid!

> **Historical Detour — How NetJets Turned a Brazilian Upstart into a 14-Year Crown**
> For decades, Wichita owned the light business jet market—and nobody owned more Cessnas than **NetJets**. Then, in **2010**, NetJets stunned the aviation world by signing a blockbuster agreement with Embraer for **50 firm Phenom 300s plus 75 options**, taking delivery of its first custom "Signature Series" Phenom 300 in **May 2013**. NetJets owners adored the cabin space, speed, and short-runway reach so fiercely that the Phenom 300 became the most requested airplane in the fleet—and in **October 2021**, after operating more than 100 Phenoms across the U.S. and Europe, NetJets doubled down with a **\$1.2 billion** deal for up to **100 additional Phenom 300Es**. To meet surging North American demand, Embraer transitioned final assembly to a dedicated campus in **Melbourne, Florida** (handling all Phenom assembly after July 2016). By 2013–2015, the Phenom 300 was the most-delivered business jet of *any* size on earth. According to GAMA data, it has held the title of **world's best-selling light jet for more than 13 consecutive years** (marking **14 straight years** in early 2026), surpassing **900+ deliveries** (961 built by Q3 2026) across 40+ countries and logging over **2.5 million flight hours**.

### Step 6.1: Managing Mach 0.80 Cruise, `CSC`, Crossfeed & Bleed-Air Ice Protection
1. **Pull Out of `CON/CLB` at Level-Off:** Remember—**no autothrottle in FSReborn**! Leaving `CON/CLB` engaged at FL330–FL410 will drive you straight into **$M_{MO}$ = Mach 0.80** (and trigger automatic AP overspeed pitch-up). Pull thrust levers smoothly into the **`CRZ`** band (max ITT **680 °C**) for your chosen mission:
   - **High-Speed Cruise (FL330–FL370):** Up to **Mach 0.78–0.80 (450–464 KTAS)** (~1,200–1,500 lb/hr total).
   - **Normal Cruise (FL410–FL430):** **Mach 0.75–0.77 (430–445 KTAS)** (~950–1,050 lb/hr total).
   - **Long-Range Cruise (FL430–FL450):** **Mach 0.68–0.72 (375–400 KTAS)** (~720–800 lb/hr total, stretching to **2,010 nm** NBAA IFR range).
2. **Fine-Tune with `CSC` & `CWS`:** In level `ALT` cruise, press **`CSC` (Cruise Speed Control)** to let the FADECs trim **±15% $N_1$** automatically around your lever setting to hold speed steady. Need a gentle manual adjustment without disconnecting AP? Hold the yoke **`CWS`** button, steer smoothly, and release. In turbulence, respect **$V_B$ = 232 KIAS** ($\le 32{,}000\text{ ft}$) or **232 KIAS / Mach 0.65** ($> 32{,}000\text{ ft}$), and never exceed **$V_O$ = 205 KIAS** for full single-axis control inputs.
3. **Fuel Imbalance & Crossfeed:** Keep left and right tanks within **220 lb** (`FUEL IMBALANCE` CAS; `FUEL LO LEVEL` triggers at **310 lb** per side). To rebalance, point **`XFEED`** toward the **LOW tank** (`LO 1` or `LO 2`)—this opens the valve and fires the electric pump in the *heavier* tank so both engines draw from the fuller wing. When **`FUEL EQUAL`** pops up, immediately turn **`XFEED` OFF**.
4. **Bleed-Air Ice Protection (`WHSAIS`):**
   - **TAT 5 to 10 °C + visible moisture:** **`ENG 1` & `ENG 2` ON** (bleed air heats engine lips and vents cleverly across the starter-generator cooling inlets; `TT0` probes heat automatically).
   - **TAT below 5 °C + visible moisture or ice accretion:** **`ENG 1/2`**, **`WINGSTAB`**, and **`WSHLD 1/2` ON**. Why does the Phenom use hot engine bleed air (**WHSAIS**) rather than rubber pneumatic boots? Because clean, smooth metal leading edges keep drag low at Mach 0.80 and melt ice continuously rather than waiting for it to build up and pop off! Note that `WINGSTAB` automatically inhibits above 30,000 ft (`A-I WINGSTB ARM`/`INHB`) and immediately shifts stall-warning thresholds to **`ICE SPEED`**.
   - **Leaving Icing:** Only turn `ENG 1/2`, `WINGSTAB`, and `WSHLD 1/2` **OFF** after visually confirming zero ice remains, then press **`ICE SPEED RESET`**.
5. **VIP Service:** Check your FSReborn EFB Passenger page and serve coffee/snacks while cruising smoothly—your passengers notice!

---

## Chapter 7: Descent & Approach — Fighting a Slippery Wing Without Speedbrake Traps

Start your descent planning 50 miles before Top of Descent—because the Phenom 300E's clean, high-aspect-ratio wing with winglets gives it a glide ratio that refuses to shed altitude and airspeed at the same time.

### Step 7.1: Top of Descent Math, Windshield Thermal Shock & Speedbrake Logic
1. **3:1 TOD + Deceleration Buffer:**
   $$\text{TOD Distance (nm)} = \frac{\Delta\text{Altitude (ft)}}{1{,}000} \times 3 + 10\text{ nm deceleration buffer}$$
   Add ~10 nm per 30 kt tailwind and watch the Prodigy Touch **VNAV** TOD cue and **VSD (Vertical Situation Display)** on the MFD.
2. **Pre-Descent Checks *(Before TOD)*:**
   - **`WSHLD 1 & 2` Heating ON:** Wait—why turn windshield heat ON in crystal-clear summer weather before descending? Because your multi-ply glass has been cold-soaked at **$-55\,^\circ\text{C}$** for two hours! Plunging cold glass into warm, humid low-altitude air instantly flashes condensation/frost onto the glass *and* creates thermal stress across the laminated layers. Warming it early keeps the glass crystal clear and stress-free.
   - **Pressurization `LFE`:** Verify destination elevation so differential pressure reaches $\le 0.2\text{ psid}$ before touchdown.
   - **Landing Speeds (`VREF`, `VAC`, `VFS`):** Calculate in the EFB / GTC `PERF` for your expected landing weight (must be **$\le$ MLW 17,272 lb**).
3. **Start Down (`VNV` or `FLC`):** Set cleared altitude, engage `VNV` (or `FLC` at **Mach 0.72–0.76** transitioning to **270–290 KIAS**; `VS` is clamped at **±4,000 fpm**), and ease thrust toward **`IDLE`** (or ~45–55% $N_1$ if anti-ice is active to keep bleed pressure high).
4. **The Three Secret Laws of the Phenom Speed Brakes:** The Phenom's wing-top multi-function spoilers serve three separate jobs: **Roll Assist** (with flaps $> 0$, turning the yoke $> 30^\circ$ pops the down-going wing's spoiler to double roll crispness), **Ground Spoilers** (touchdown lift dump), and **In-Flight Speed Brakes**. In speed-brake mode, remember three strict computer interlocks:
   - They work in **`FLAP 0` ONLY**—they will not deploy if flaps are extended, and if already open they **automatically retract** the moment you select Flap 1!
   - They **automatically retract** if airspeed drops to **110 KIAS**.
   - They **automatically retract** if you advance the thrust levers (triggering a CAS alert until you cycle the switch closed).
   - *Bottom line:* Use speed brakes early in `Flap 0` to slow to **200–210 KIAS**, stow them cleanly, and *then* begin stepping down the flap ladder!
5. **Passing Transition Level & 10,000 ft:** Set local **QNH** on Pilot PFD, Copilot PFD, and **IESI**; slow to **$\le 250\text{ KIAS}$** below 10,000 ft; **`LDG` Lights ON**; **`SIGNS / OUTLET` → `PED-BELTS / OFF`**; verify **`XFEED` OFF**; brief passengers.

### Step 7.2: The Stabilized Configuration Ladder

| Approach Segment | Distance / Cue | Configuration | Speed Limit | Target Airspeed | Typical Power ($N_1$ / Thrust) |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **Terminal / Downwind** | 25–15 nm out | Clean (`Flap 0`), Gear UP | 250 KIAS (<10k ft) | **200–210 KIAS** | ~45–50% $N_1$ (Speedbrakes as req., Flap 0 only) |
| **Base / Initial Intercept** | 12–10 nm out | **`Flap 1`** (8°), Gear UP | $V_{FE}$ **180 KIAS** | **160–170 KIAS** | ~45% $N_1$ level |
| **Intermediate / Glideslope Alive** | 7–5 nm (1–2 dots below GS) | **`Flap 2`** (26°), **`Gear DOWN`** | $V_{FE}$ **170 KIAS** / $V_{LO}$ **250 KIAS** | **140–150 KIAS** | ~45–48% $N_1$ |
| **Final Approach Fix (FAF)** | 5 nm / GS Capture | **`Flap 3`** (Normal) or **`Flap FULL`** (Short Field) | $V_{FE}$ **170 KIAS** (F3) / **160 KIAS** (FULL) | **$V_{REF} + 5\text{ to }10\text{ KIAS}$** | ~42–46% $N_1$ on $3^\circ$ slope |
| **Short Final / Threshold** | 500 ft AGL → 50 ft AGL | Landing Config, `YD` OFF | Max Tire **182 kt GS** | **$V_{REF}$** (117–122 KIAS typical) | ~42% $N_1$ → **`IDLE` at 50 ft AGL** |

Check your exact reference speeds (FSReborn QRH): at MLW (~17,042–17,272 lb), **Flap 3** gives $V_{REF}$ **118 KIAS** ($V_{AC}$ 121, $V_{FS}$ 134), while **Flap FULL** gives $V_{REF}$ **117 KIAS** ($V_{AC}$ 117, $V_{FS}$ 134). Heavy MTOW return (Flap 3) is $V_{REF}$ **122 KIAS** ($V_{AC}$ 125, $V_{FS}$ 138); icing with `SWPS ICE SPEED` active (MLW, Flap 3) jumps to $V_{REF}$ **127 KIAS** ($V_{FS}$ 149).

**Before Landing Checklist (by 1,000 ft AGL):** Confirm **Gear DOWN — 3 GREEN** *(selecting Flap 3 or FULL with gear up fires an unsilenceable gear horn!)*, **Flaps `3`** (preferred for everyday/gusty winds for superior roll authority and minimal float) or **`FULL`** (short fields; max flap altitude **18,000 ft**), **Speed Brakes CLOSED** (ground spoilers auto-arm), and disconnect **`AP` and `YD`** before flare so your rudder has crisp crosswind control.

---

## Chapter 8: Touchdown — Kinetic Energy Squared, Trailing Links & Coupled Go-Arounds

Now we arrive at the moment that separates great Phenom 300E pilots from white-knuckle passengers: putting a sleek, reverser-less Mach 0.80 jet down onto 3,000 feet of asphalt.

Why is carrying "just ten extra knots for Mom and the kids" practically a felony in the Phenom 300E? Look at the kinetic energy equation:
$$E_k = \frac{1}{2} m v^2$$
Touch down at **130 kt** instead of **$V_{REF}$ = 117 kt**—just 11% fast—and your brakes must dissipate $(130/117)^2 - 1 \approx \mathbf{23\%}$ **more kinetic energy**. Worse yet, in **Flap FULL**, the low wing sits deep inside **ground effect** (where the runway traps wingtip vortices and slashes induced drag). Carrying even 5–10 extra knots turns the jet into a sailplane that floats 1,000 feet past the aiming point—and while you float in ground effect, your Weight-on-Wheels (WOW) switches stay open, so the ground spoilers stay shut and your brakes sit in thin air!

> **Historical Detour — January 2020: Breaking Mach 0.80 & Inventing ROAAS**
> On **January 31, 2020**, Embraer unveiled the upgraded **Phenom 300E**—and immediately rewrote two records at once. By uprating the PW535E to the **PW535E1** (3,478 lbf, up 118 lbf per side), Embraer pushed the Phenom past **Mach 0.80 (464 KTAS)** to become the fastest single-pilot jet in production, extended range to **2,010 nm**, stretched the cockpit seat tracks by **40%** so 6'4" pilots could finally stretch their legs, and introduced the Rio-sidewalk-inspired **Bossa Nova** interior. Yet the quiet breakthrough that earned triple **ANAC, FAA, and EASA certification in March 2020** was **ROAAS (Runway Overrun Awareness and Alerting System)**—the first system of its kind ever certified in business aviation. Real-world light-jet accidents (including the tragic 2015 Phenom 300 overrun at Blackbushe Airport in the UK after a steep, high-speed approach, and later winter-ops lessons like the 2023 Provo icing crash) proved that in a slippery, reverser-less jet, runway overruns almost always begin *in the air* with excess approach energy. Embraer's ROAAS continuously integrates aircraft weight, ground speed, glidepath, runway length, and surface condition like a silent co-pilot, calling out *"CHECK SPEED"* or *"RUNWAY TOO SHORT"* before the tires ever kiss pavement.

### Step 8.1: Flying It onto the Trailing Links
1. **Cross the Threshold Dead-On $V_{REF}$:** Trim cleanly so the jet holds $V_{REF}$ down the final 500 feet with ~42% $N_1$.
2. **`IDLE` at 50 ft AGL:** Close both thrust levers smoothly to **`IDLE`** passing 50 ft AGL.
3. **Check the Sink Rate—Don't Hold It Off!** Raise the nose a modest **2°–3°** at 20–30 ft AGL and let the **trailing-link main landing gear** kiss the touchdown zone positively. Look at the geometry of a trailing-link strut: instead of a rigid vertical telescoping piston that binds under fore-and-aft wheel spin-up loads, the main wheel sits at the back end of a pivoted lever arm angled aft. When the tire strikes asphalt, both the vertical impact and the rearward spin-up drag *help* pivot the arm smoothly upward into the oleo shock absorber—turning a firm, on-spot touchdown into a cushioned rollout!
4. **The 1.2-Second Lift Dump & Five-Layer Brake-by-Wire:**
   - The instant WOW triggers with thrust levers at `IDLE`, the **Ground Spoilers snap open to 35° in ~1.2 seconds**, destroying wing lift and slamming weight onto the main tires so tire friction $F_f = \mu N$ skyrockets immediately.
   - Lower the nose smoothly (max demonstrated landing crosswind: **28 kt**; max tire ground speed: **182 kt**) and **apply smooth, firm toe brakes** (maximum braking on short fields).
   - Inside the **Brake Control Unit (BCU)**, five protections guard your rollout: **Anti-Skid** (> 30 kt, pulsing hydraulic pressure near peak slip ratio so tires never lock), **Locked-Wheel Protection** (dumping pressure if one wheel slows below 30% of the other until it spins back to 70%), **Touchdown Protection** (ignoring accidental brake pressure during flare until wheel spin-up so you never pop a tire on contact), **Gear Retract Braking**, and **IBIT**. Track centerline cleanly with rudder and keep braking symmetrical through rollout.

### Step 8.2: The Coupled Go-Around (When in Doubt, Throw It Away!)
Never force a floated or unstable approach in a reverser-less jet:
1. **Press `TO/GA` Button** (left thrust lever) — Prodigy Touch immediately commands go-around pitch (**8°** from Flap 3, **6°** from Flap FULL) and wings level while staying coupled if AP is engaged.
2. **Thrust Levers → `TO/GA` Detent:** Advancing thrust levers above **24°** automatically retracts ground spoilers on a touch-and-go/balked landing and arms **`ATR`** (green).
3. **Rotate & Retract One Flap Notch:** Pitch to **8° (F3)** or **6° (FULL)** and retract **`Flap 3 → 1`** or **`FULL → 2`**.
4. **Positive Rate → `LDG GEAR` UP**, climb at **$\ge V_{AC}$** (117–121 KIAS typical), then clean up at Acceleration Altitude (`Flap 0`, **`CON/CLB`**, `YD` ON, `FLC`) just like a normal takeoff.

---

## Chapter 9: Cool-Down, Shutdown & Turning the Cabin Around

Clear the runway, retract **`Flap 0`** (ground spoilers stow automatically), switch **`LDG` & `STROBE` Lights OFF**, **`TAXI` Light ON**, turn **`ENG 1/2` / `WINGSTAB` / `WSHLD 1/2` OFF** (`ADS PROBES` **AUTO**), set Transponder as directed, and **start your 2-minute engine cool-down timer**.

Why does a jet engine need **at least 2 minutes at `IDLE`** before shutdown when you just spent twenty minutes descending at low thrust? Because the moment you cut fuel and stop the rotors, internal cooling airflow drops to zero while massive heat stored in the turbine disks conducts outward into the bearings and oil seals (**thermal soak**). Two quiet minutes at idle while you taxi back to the FBO flushes cool oil through the bearings and equalizes metal temperatures across the hot section.

### Step 9.1: Parking, Shutdown & FSReborn Post-Flight Ritual *(Walk-Around)*
1. **Park & Set Emergency/Parking Brake:** Roll smoothly onto your ramp spot (or your custom **FSReborn FBO**), verify thrust levers **`IDLE`**, and pull/lock the **Parking Brake T-Handle**.
2. **Confirm 2 Minutes Elapsed & Switches Dark:** Verify `WSHLD 1/2` **OFF**, `ADS PROBES` **AUTO**, and all `ICE PROTECTION` **OFF**.
3. **Shut Down Engines:** Rotate **Engine #1** and **Engine #2 `START / STOP`** knobs to **`STOP`**. *(Clever FADEC interlock: if you accidentally left a thrust lever above `IDLE`, FADEC ignores `STOP` so you can't kill a high-power engine by mistake!)* Once $N_1$ winds down to zero, turn **`BEACON`**, **`TAXI`**, and **`NAV`** lights **OFF**.
4. **Status Check & Passenger Disembarkation:** Scan **MFD Status Pages**, switch `SIGNS / OUTLET` to **`OFF / ON`**, open the airstair door, let your VIPs step off, and read your **FSReborn Passenger Satisfaction Report**.
5. **Securing the Jet:** **PULL** Oxygen Bottle Valve Handle to **CUTOUT**, switch **`EMER LT` OFF** (saves emergency packs), turn all remaining lights **OFF**, switch **`BATT 1` & `BATT 2` OFF**, and install the **Gust Lock Pin**, **Rudder Pedal Lock**, and **Emergency Exit Locking Pin**.
6. **Turnaround & Hangar *(EFB & Walk-Around)*:** Walk through the cabin (or use the EFB) to **clean up cabin clutter and restock refreshments** for the next trip, step outside (`Shift + C`) to place **chocks, gear safety pins, IASP/pitot covers, and engine plugs**, and—if you built a home FBO—hit **FBO Park Aircraft** to roll your Mach 0.80 pocket rocket smoothly out of the weather.

---

## Pocket Reference ("All the Numbers on One Napkin")

### Power & Configuration Schedule (PW535E1 / Prodigy Touch G3000)

| Flight Phase | Thrust Lever / Detent | Target $N_1$ / ITT | Flaps | Gear & Spoilers | Target Airspeed |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **Ground Idle / Warm-Up** | `IDLE` (min 2 min) | ~25% $N_1$ / < 650 °C | `0` | Gear DN, SpdBrk CLOSED | Taxi 15–20 kt (8–10 kt turns) |
| **Takeoff** | `TO/GA` (`ATR` Green) | FADEC TO / Max **700 °C** (5 min) / **725 °C** (`TO-RSV`) | `1` (8°) or `2` (26°) | Gear DN → UP on pos. rate | Rotate $V_R$: **10.5°** (F1) / **8°** (F2); Climb $\ge V_2 + 10$ |
| **Climb** | `CON/CLB` | FADEC CLB / Max **680 °C** | `0` (clean) | Gear UP, `YD` ON | **225–250 KIAS** → **Mach 0.60–0.65** |
| **High-Speed Cruise** | `CRZ` band (`CSC` opt.) | Max **680 °C** | `0` | Gear UP, `YD` ON | Up to **$M_{MO}$ 0.80 (464 KTAS @ FL330)** |
| **Normal / Long-Range Cruise** | `CRZ` band (`CSC` opt.) | Max **680 °C** | `0` | Gear UP, `YD` ON | **M0.75–0.77 (435 KTAS)** / **M0.68–0.72 (375–400 KTAS)** |
| **Descent** | `IDLE` (or ~45–55% A-I) | Low ITT | `0` | Speedbrakes as req. (`Flap 0` only) | **M0.72–0.76** → **270–290 KIAS** → **$\le 250$ KIAS** < 10k ft |
| **Intermediate Approach** | Manual mod. (~45% $N_1$) | Green | `1` → `2` | Gear DN at 5–7 nm | **160–170 KIAS** (F1) → **140–150 KIAS** (F2) |
| **Final Approach** | Manual mod. (~42–46% $N_1$) | Green | `3` (Norm) or `FULL` | Gear DN (3 Green), `YD` OFF | **$V_{REF}$** (**117–122 KIAS** typical) |
| **Touchdown & Rollout** | **`IDLE` at 50 ft AGL** | Idle | `3` or `FULL` | Auto Ground Spoilers (35°) + Max Brakes | Touchdown $\le V_{REF}$; Max Tire **182 kt GS** |
| **Go-Around** | `TO/GA` btn + `TO/GA` detent | FADEC GA (`ATR` Green) | `3→1` or `FULL→2` | Gear UP on pos. rate | Rotate **8°** (F3) / **6°** (FULL); Climb $\ge V_{AC}$ |
| **Shutdown Cool-Down** | `IDLE` (min 2 min) | Stabilized idle | `0` | Parking Brake SET | 0 kt |

### Airspeed Limitations ($V$-Speeds)

| Speed Designation | Limit Value | Notes / Operating Condition |
|:--- |:--- |:--- |
| **$V_{MO}$** (Max Operating Speed) | **320 KIAS** | Sea level to **27,600 ft** (per AFM chart) |
| **$M_{MO}$** (Max Operating Mach) | **Mach 0.80** | Above **27,600 ft** (464 KTAS max cruise at FL330) |
| **$V_O$** (Operating Maneuvering) | **205 KIAS** | Maximum speed for full, abrupt single-axis control deflection |
| **$V_B$** (Turbulent Air Penetration) | **232 KIAS** / **Mach 0.65** | **232 KIAS** at or below 32,000 ft; **232 KIAS / M0.65** above 32,000 ft |
| **$V_{LO}$ / $V_{LE}$** (Landing Gear) | **250 KIAS** | Max landing gear operating (extend/retract) and extended speed |
| **$V_{FE}$ — Flap 1** (8°) | **180 KIAS** | Takeoff / initial approach; max flap altitude **18,000 ft** |
| **$V_{FE}$ — Flap 2** (26°) | **170 KIAS** | Short-field takeoff / approach for Flap FULL landing |
| **$V_{FE}$ — Flap 3** | **170 KIAS** | Standard landing flap (recommended for normal/gusty conditions) |
| **$V_{FE}$ — Flap FULL** | **160 KIAS** | Short-field landing flap |
| **$V_{MC}$** (Minimum Control Speed) | **99 KIAS** | Takeoff and Landing (both icing and non-icing conditions, PW535E1) |
| **$V_{REF}$** (MLW, Flap 3 / Flap FULL) | **118 KIAS** / **117 KIAS** | Reference at 17,042 lb ($V_{AC}$ 121 / 117; $V_{FS}$ 134 KIAS); **127 KIAS** in icing (Flap 3, $V_{FS}$ 149) |
| **Max Tire Ground Speed** | **182 kt** | Ground speed limit on takeoff and landing |

### Engine, Weight & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **PW535E1 Thrust (Static, SL, ISA+15 °C)** | — | Dual-channel FADEC | **3,478 lbf (15.47 kN)** per engine |
| **ITT — Starting / Transient** | — | 550–650 °C start peak | **765 °C** (5 sec start / 20 sec transient) |
| **ITT — Takeoff / Continuous** | — | $\le 680\,^\circ\text{C}$ climb/cruise | **725 °C** (Max TO) / **700 °C** (5 min TO) / **680 °C** (Cont.) |
| **Engine Oil Pressure** | **25 PSI** (Ground Idle) | **45–160 PSI** | **160 PSI** |
| **Engine Oil Temperature** | **10 °C** (for TO/normal op) | 40–115 °C | **132 °C** |
| **Ground Idle Warm-Up / Cool-Down** | **2 minutes** | At or near `IDLE` | Required before high thrust & before shutdown |
| **Certified Weights (MRW / MTOW / MLW / MZFW)** | — | — | **18,617 / 18,551 / 17,272 / 14,263 lb** |
| **Usable Fuel / Lateral Imbalance / Low Level** | **310 lb/tank** (`FUEL LO LEVEL`) | **5,353 lb (2,428 kg)** total | **220 lb** max lateral imbalance (`FUEL IMBALANCE`) |
| **Fuel Temperature** | **$-37\,^\circ\text{C}$** | — | **$52\,^\circ\text{C}$** (Ground) / **$80\,^\circ\text{C}$** (Flight) |
| **Electrical (28V DC, 2x 400 A Starter-Gens)** | **24.0 V** start / **23.5 V** `ELEC EMER` | **28.0 V DC** | **330 A** (Ground) / **390 A** (Flight); **45 min** max battery endurance |
| **Hydraulic System (Dual EDPs, 1.3 gal Res.)** | — | **3,000 PSI** nominal | **6 applications** on Emergency/Parking Brake accumulator |
| **Cabin Pressurization Differential** | **$-0.3\text{ psid}$** | **9.4 psid** (6,600 ft @ FL450) | **9.6 psid** relief / **0.2 psid** max TO & LDG |
| **Service Ceiling / Max Flap Altitude** | — | FL390–FL450 | **45,000 ft** / **18,000 ft** flaps extended |
| **Structural Load Factor Limits** | **$-1.00g$** (F0) / **$0.00g$** (Flaps) | $+1.0g$ | **$+3.00g$** (Flaps 0) / **$+2.00g$** (Flaps Down) |
| **Demonstrated Crosswind / Minimum Crew** | **1 Pilot** (single-pilot certified) | — | **25 kt** Takeoff / **28 kt** Landing |
