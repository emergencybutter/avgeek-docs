# The Carbon Bullet from Redmond: A First-Principles Flight Through the Lancair Legacy RG, Turbo & StarHawk
### Physics, Aerodynamics, Thermodynamics, Quirks & History of the Flysimware Lancair Legacy (MSFS 2024 v0.4.9)

> *"Memorizing a checklist tells you to press upward on the canopy bow and drop the speedbrakes at 220 knots. Understanding laminar boundary layers, Bernoulli canopy suction, and combustion flame speed tells you why a 25-foot carbon wing flies like a miniature fighter—and why it never forgives sloppy energy."*

---

## Prologue: Walking Up to a Carbon-Fiber Optical Illusion

Walk across the tarmac toward a parked **Lancair Legacy RG**, and your brain immediately trips over a scale illusion. From thirty paces away, it looks like a sleek quarter-scale jet fighter that somebody forgot to put afterburners on. Walk right up to the leading edge, and you realize how shockingly *small* the wing really is: only **25 feet 6 inches** from wingtip to wingtip, with **82.5 square feet** of total lifting surface—roughly half the wing area of a Cessna 172!

Now crouch down and run your palm across that wing skin. You feel **nothing**. No rows of button-head rivets, no overlapping aluminum lap joints, not even the faint seam of flush metal panels. The entire airframe is a vacuum-formed, pre-impregnated **carbon-fiber and fiberglass composite sandwich** cured over a Nomex honeycomb core in precision female molds. Every curve on the cowling, wing-root fillet, and teardrop fuselage exists to whisper one polite suggestion to the oncoming air molecules: *please stay smooth, stay attached, and don't tumble into turbulence until the very last possible inch.*

Peek through the nose cooling inlets, and you discover the punchline to the joke: bolted inside that tiny, low-drag carbon dart is a **552-cubic-inch (9.05-liter) Continental IO-550-N** putting out **310 horsepower at 2,700 RPM**—or, in the twin-turbocharged **TSIO-550** variant, **310 to 350 horsepower** carried straight up into the thin air of the flight levels. At its **2,200 lb** Maximum Takeoff Weight (MTOW), the Legacy carries a power loading of **7.1 pounds per horsepower** and a wing loading of **26.7 pounds per square foot**. That combination is why a two-seat homebuilt kitplane built in somebody's garage outruns almost every certified piston single ever built by **70 to 100 knots**.

> **Historical Detour — 1981–1999: Lance Neibauer, a Salvaged Cessna 150, and a MoMA Masterpiece**
> The Lancair bloodline began because a graphic designer and engineer could not find a used airplane that matched his childhood memories. As a boy, **Lance Neibauer** had ridden with his uncle, **Ray Betzoldt**—who had collaborated with Al Meyers on the famously quick Meyers 200. Twenty years later, shopping for his own airplane and finding the certified market slow and boxy, Neibauer joined the EAA in 1981 and began sketching a sleek composite two-seater.
>
> To build the prototype, he bought a humble Cessna 150, stripped out its 100-horsepower Continental O-200 engine, instruments, and radios, and sold the aluminum carcass. Around that modest 100-hp motor he hand-shaped foam and fiberglass using a cutting-edge **NASA NLF(1)-0215F natural-laminar-flow airfoil**, lifting the prototype **Lancer 200 (`N384L`)** into the sky at Chino, California, in **June 1984**. Renamed the **Lancair 200** due to a naming conflict and unveiled at EAA Oshkosh in **July 1985**, it cruised past **200 mph on 100 horsepower**—an efficiency miracle that launched Neico Aviation (later **Lancair International**, relocating to Redmond, Oregon, in 1992) and earned `N384L` a permanent spot in the EAA Aviation Museum.
>
> The 200 evolved into the **Lancair 235**, then the **320** and **360**—an airframe so sculpturally pure that a **Lancair 320 hung on display in New York's Museum of Modern Art in 1995**. By August 1998, Lancair had sold roughly 1,400 kits. Then, in **1999**, Neibauer's team redesigned the two-place rocket from the tail forward with a wider **41-inch** cockpit, **Cole GC10/GC11** laminar-flow airfoils, carbon-composite structure, and room for a big six-cylinder Continental up front. They called it the **Lancair Legacy**.

Today, we are taking the **Flysimware Lancair Legacy (MSFS 2024 v0.4.9, built with 3DR and SimAcoustics)** from a dead-cold ramp all the way through high-altitude cruise, a speedbrake-sculpted descent, and a crisp high-wing-loading touchdown. At every single switch, lever, and dial, we are going to pause and ask: *Wait a second—why on earth is it built like THAT?*

---

## Chapter 0: Getting Your Bearings — 36 Variations, Voltages & Flysimware TrueSim

Before we flip a master switch, let's decode the unusual personality of the **Flysimware Lancair Legacy (v0.4.9)** so the cockpit never ambushes you.

### 1. Knots vs. Statute MPH (Don't Fall for the Brochure Trap!)
Early kitplane brochures loved quoting the Legacy's **276 MPH** cruise because it looked jaw-dropping on a magazine cover. Inside the cockpit, however, Lancair International's official Legacy RG POH and Flysimware's **Working Title G3X Touch**, redesigned **Garmin G5** (configurable between `KT` and `MPH`), and analog Airspeed Indicators speak **KIAS (Knots Indicated Airspeed)**—with the green arc ending at **$V_{NO} = 220$ KIAS** and redline sitting at **$V_{NE} = 274$ KIAS**. Every procedure below uses **KIAS** (with statute MPH equivalents right beside them in the Pocket Reference at the end).

### 2. Choosing From 36 Variations Across 9 Cockpit Panels
Because the Legacy is an experimental amateur-built aircraft, no two real-world cockpits are identical. Flysimware captures that world by pairing **9 distinct panel configurations** (4 Glass + 5 Analog) with **4 mechanical combinations** (**Standard NA**, **Turbo**, **Standard + Steering**, and **Turbo + Steering**) for **36 total aircraft variations**:

- **Legacy Glass (2 Panels — 24 V Battery / 28 V Dual Alternators):** Working Title **G3X Touch** + Flysimware **Garmin G5** & **GTX 345**, **PMS50 GTN 750** *or* **TDS GTN 750Xi** (both supporting Navigraph/Jeppesen charts), working **oxygen system**, and a real-world **illuminated blown-fuse drawer** on the lower right panel where failed fuses glow red for instant troubleshooting.
- **Legacy StarHawk `N321TF` (2 Panels — 24 V Battery / 28 V Dual Alternators):** Built directly with the owner of the real-world EAA Grand Champion **StarHawk**, featuring its flowing custom organic interior, calibrated **~19 A** cruise electrical bus load, **G3X + GTN 750 / 750Xi**, oxygen, illuminated fuse drawer, and a **feathering 3-blade propeller** with realistic in-flight feathering and airflow-driven unfeather windmilling (v0.4.1+).
- **Legacy Analog (5 Panels — 12.6 V Battery / 14 V Single Alternator):** Classic round flight instruments paired with **PMS50 GTN 750**, **TDS GTN 750Xi**, **Working Title GNS 430**, **Working Title Avidyne IFD5**, or **No GPS (dual KX-155 NAV/COM + DME/ADF)**. Equipped with push-pull **circuit breakers** (showing bright white stems when popped, including the 60 A `ALT MAIN` and `PRIMARY ALT FIELD`), the **BendixKing AeroCruze 230** touchscreen autopilot (replacing the KAP 140 in v0.4.1), a **CGR-30P** engine/fuel monitor (with save-state `WPT`/`DEST` mode), **Davtron M303** clock/OAT, and center-pedestal trim LED bars (~1° per light).

### 3. TrueSim, the MSFS 2024 Tablet App & Integrated Hardware Bindings
- **Free-Castering vs. Steering Variants:** The real Legacy has a **free-castering nosewheel** steered solely by differential toe brakes at taxi speed. Pick a **Standard / Turbo** variant if you have toe-brake pedals; pick a **Steering** variant if you fly with a twist-stick or lack toe brakes.
- **MSFS 2024 Tablet App (EFB):** Inside the native MSFS 2024 EFB sits Flysimware's **TrueSim** control center. Here you inspect and service wear items (engine condition, oil, magnetos, hydraulics, oxygen on Glass/StarHawk, and tires that visibly bulge and deform when deflated!), wash exterior dirt/bugs (rain also cleans the wings dynamically!), refuel from any ramp spot, summon custom GPU/Fuel Truck support, configure **Free Flight failures** (**MTBF**, **Speed-Based**, and **Scheduled**), and toggle realism options (**Primer Active**—renamed in v0.4.9—**Maintenance Active**, **Failures Active**, **Tank Timer**, and **TUG axis reverse**).
- **Integrated Hardware Bindings Manager:** Built right into the aircraft's EFB (tracking actual USB device names across reconnects as of v0.4.6 — zero third-party LVar software required!). Only **three controls strictly require Flysimware bindings**: **Avionics**, **Flaps**, and **Spoilers (Speedbrakes)** (default MSFS spoiler axes/keys are deliberately blocked so the speedbrakes obey electrical power and failures). Custom bindings for Fuel Selector, Essential Bus, Multi-Position Lights, Oil Cooler, Ram Air, Analog Cabin Heat, AeroCruze 230 UP/DOWN & Large/Small Alt Knobs, and *(Glass Only)* **Alternator 2** & **Propeller Feather** detent make cockpit flow effortless.
- **Other v0.4.9 Cockpit Nuances:** Flaps step in **5° increments (`0°–40°`)** to approximate the real continuous-drive switch; the control-stick **CWS button** uses a **short press** to disconnect the autopilot and a **long press** to engage Control Wheel Steering; and native MSFS 2024 save-state remembers your switches, eyeball vents, climate controls, and Davtron clock between flights.

---

## Chapter 1: Cold & Dark — Laminar Skins, Slosh Bays & Two Flavors of Electricity

Before climbing onto the wing walk (which you can literally walk across in MSFS 2024's v0.3.5+ walkaround mode!), pause and look at the surface finish of the wing leading edge. Why does TrueSim bother tracking exterior dirt and bug splatter, and why do Lancair owners carry a spray bottle of waterless wash in the baggage bay?

### The Physics of a Natural-Laminar-Flow Wing
When air slides over a smooth curved surface at low Reynolds numbers, it initially travels in orderly, parallel sheets called a **laminar boundary layer**—think of a deck of playing cards gliding gently over one another. Skin-friction drag in laminar flow is tiny. Further aft, tiny disturbances amplify until the boundary layer "trips" into a churning, chaotic **turbulent boundary layer**, where skin-friction drag jumps by a factor of three to five!

Aluminum wings with riveted skins usually trip into turbulence within the first 10–15% of the chord. The Legacy's molded carbon-composite **Cole GC10 (root) to GC11 (tip)** airfoil holds a favorable pressure gradient far back across the wing, keeping **50–60% of the chord laminar**. That is why a 310-hp Legacy flies 240 knots while a similarly powered riveted airplane struggles to pass 180. The catch? A single dried dragonfly carcass, frost crystal, or strip of grime near the leading edge acts like a miniature boulder in a smooth stream, tripping a V-shaped wedge of turbulence all the way to the trailing edge—costing knots of cruise speed and bumping stall speed upward. That is why **flight into known icing is strictly prohibited**, and why you inspect and clean those wings on the walkaround!

> **Historical Detour — 2005–2016: Two Rocket Scientists and the Birth of *StarHawk* (`N321TF`)**
> While most Legacy builders follow Lancair's fast-build kit straight out of the box, retired NASA aerospace engineers **Valin and Allyson Thorn** looked at the Legacy's sculpted exterior and decided the utilitarian, square-edged cockpit didn't match the poetry of the outside. Over more than a decade of evenings and weekends while still working for NASA, they re-engineered the cockpit from scratch—laying up flowing, organic carbon-fiber consoles, inventing overhead-mounted adjustable rudder pedals and seat backs so 6-foot-3.5-inch Valin could stretch out comfortably, wiring an ultra-clean 28-volt dual-alternator glass architecture with a slide-out illuminated fuse drawer, and installing a feathering propeller.
>
> *StarHawk* (`N321TF`, serial L2K-173) made its maiden flight in **2015**, just one month after the Thorns retired from NASA. At **EAA AirVenture Oshkosh 2016**, the judges were stunned: *StarHawk* swept the **Kit-Built First Place Gold Lindy (Grand Champion)**—plus Copperstate 2016 Grand Champion and the prestigious **Stan Dzik Memorial Award for Outstanding Design Contribution**. A decade later, Valin worked hand in hand with Flysimware and 3DR, providing 3D scans, recordings, electrical load targets (**~19 A** cruise load), and flight-test feedback so the *StarHawk* in your MSFS 2024 hangar flies and behaves like the actual airplane!

### Why There Is No "BOTH" on the Fuel Valve
Slide into the left seat and look down at the **Center Console** fuel selector: **`LEFT`**, **`RIGHT`**, and **`OFF`**. Why not **`BOTH`**?

All **64–66 US gallons** of 100LL avgas (**32.0 US gal usable per wing = 64 gal standard POH usable**) live inside the hollow composite wings themselves—integral "wet wings" fitted with internal **slosh bays** around the pickups so fuel doesn't slosh away from the outlet during slips. Unlike a gravity-fed high-wing trainer, the Legacy's low-wing **Continental IO-550-N / TSIO-550** relies on an engine-driven pump that deliberately pumps *more* fuel than the cylinders consume, sending the surplus fuel and vapor bubbles back to the wing through a **vapor-return line** routed to whichever tank is selected. If you joined both tanks together in a `BOTH` position, uncoordinated flight could unport one wing pickup while the return line steadily pumped fuel from one tank and vented it overboard out the other! Instead, you select **`LEFT`** or **`RIGHT`** and swap every **30 minutes** (helped by the optional **Tank Timer** gauge in the EFB) to keep lateral roll trim balanced.

### Step-by-Step Cold & Dark Preparation
1. **Walkaround & Static Elements:** Walk the airframe (and wings), independently remove **wheel chocks**, **pitot cover**, and **engine inlet plugs**, inspect **tires** for TrueSim deflation bulging, verify **fuel caps**, **oil access door**, and **removable nacelles** are closed (as of v0.4.6, removing chocks leaves open access panels open until you close them, release the parking brake, or start the engine).
2. **TrueSim Maintenance & Fueling *(MSFS 2024 Tablet App)*:** Check **Engine Health**, **Oil Level (8 US qt full)**, **Magnetos**, **Hydraulics**, **Tires**, and **Oxygen** (Glass/StarHawk). Wash dirt if needed. Load fuel (**≤ 64–66 US gal** 100LL) and verify total weight **≤ 2,200 lb MTOW** (**1,900 lb MZFW**, baggage **≤ 75 lb** POH limit) within CG. Connect the **GPU** via the Tablet *or* by clicking the **GPU plug hotspot inside the engine compartment** if doing lengthy avionics setup.
3. **Mechanical & Protection Check:**
   - **Parking Brake *(Center Console / Lower Panel)*:** **SET**.
   - **Landing Gear Selector *(Instrument Panel)*:** **DOWN**; **Emergency Gear Dump Valve:** **CLOSED**.
   - **Flaps:** **UP (`0°`)**; **Speedbrakes:** **RETRACTED**.
   - **Circuit Protection:** On **Glass/StarHawk**, slide open the **Fuse Drawer *(Right Lower Panel)*** and confirm zero glowing blown-fuse LEDs; on **Analog**, scan the **Circuit Breaker Subpanel** for any popped white stems (especially `ALT MAIN` 60 A and `PRIMARY ALT FIELD`).
   - **Switches:** **Avionics Master**, **Air Conditioning**, **Pitot Heat**, and **Exterior Lights** **OFF**.
   - **Cooling & Induction Levers *(Lower Panel / Center Console)*:** Pull **Oil Cooler Door** **OPEN** (maximum ground cooling); confirm **Ram Air** **CLOSED** (filtered intake—never suck ramp grit into unfiltered Ram Air!).
   - **Fuel Selector *(Center Console)*:** Select fuller wing tank (**`LEFT`** or **`RIGHT`**).
   - **Oxygen *(Glass / StarHawk)*:** Pressure verified, delivery valve **OFF** on the ground.
4. **Power Up the Electrical Bus:**
   - Switch **`BAT` Master ON** and **Alternator(s) ON** (`ALT 1` + `ALT 2` on Glass/StarHawk; `ALT` on Analog).
   - Confirm bus voltage: **≥ 24.0 V** on **Glass/StarHawk (24 V system)** (~28.0 V on GPU) or **≥ 12.4 V** green LED on **Analog (12.6 V system)** (~14.0 V on GPU).
   - Confirm **3 GREEN** triangular gear lights illuminated, amber **Hydraulic Pump** light **OFF**, cross-check fuel gauges, and flip **Beacon / Anti-Collision ON**.

---

## Chapter 2: Engine Start — Boiling Avgas, Continuous-Flow Spiders & TrueSim Priming

Why does starting a **Continental IO-550-N** or **TSIO-550** feel like a completely different art form depending on whether the cowling is cold or heat-soaked? Because there is **no carburetor**—and therefore no carburetor ice! Instead, Continental uses **continuous-flow fuel injection**: fuel flows continuously from a metering unit up to a top-mounted flow divider ("spider") bolted right on top of the hot crankcase, then out six thin stainless-steel tubes that spray fuel nonstop right behind each intake valve.

When the engine is **cold**, those six intake ports are dry and the fuel lines are unpressurized. With Flysimware's **Primer Active** setting enabled in the EFB (renamed in v0.4.9), TrueSim tracks engine temperature and locks out ignition until you physically push liquid fuel through the spider with the **`HIGH`** electric boost pump—just like the real airplane!

When the engine is **hot-soaked** (shut down 15–90 minutes earlier on a warm ramp), the tight carbon-fiber cowling traps a furnace of exhaust heat right around that spider and fuel line. Liquid 100LL boils at roughly **130°–160°F** at ambient fuel-line pressure (**Clausius–Clapeyron vapor pressure physics**), turning liquid avgas into **vapor lock** bubbles. Try a normal cold prime on a hot engine and you just compress hot vapor, then suddenly dump a slug of liquid fuel that floods the cylinders! The cure is pure plumbing brilliance: keep **Mixture in IDLE CUTOFF** so zero fuel can reach the cylinders, and run **`HIGH` Boost Pump for 10–15 seconds**. Cool fuel rushes up from the wing tank, pushes the hot vapor bubbles right out through the **vapor-return line** back to the wing, and chills the fuel pump back into liquid compliance!

### Step-by-Step Engine Start
1. **Cold Engine Start (First Flight of the Day):**
   - **Propeller Lever *(Center Console)*:** **FULL FORWARD** (High RPM—confirm out of Feather detent on StarHawk!).
   - **Mixture Lever:** **FULL RICH**; **Throttle:** **Open ~1/4 inch**.
   - **Electric Fuel Boost Pump *(Instrument Panel)*:** **`HIGH`** for **3–5 seconds** (up to **6–8 seconds** in sub-freezing cold) until **Fuel Flow** climbs to **~4–6 GPH**, then **`OFF`** (or **`LOW`** on hot/high-altitude ramps).
   - Visually verify **"CLEAR PROP!"** and engage **`START`** (max **10–15 seconds** cranking, then 30–60 s starter cool-down).
   - When the big flat-six barks to life, release to **`BOTH`**, catch **1,000–1,200 RPM** (green fuel-flow floor is **1.8 GPH** at 1,000+ RPM), and confirm **Oil Pressure ≥ 30 PSI** within **30 seconds** (max **100 PSI** cold start; shut down immediately if zero!). Disconnect GPU once stable.
2. **Hot Engine Start (Vapor-Lock Purge):**
   - **Mixture:** **IDLE CUTOFF**; **Throttle:** **FULL OPEN** (or 1/2 open).
   - **Electric Fuel Boost Pump:** **`HIGH`** for **10–15 seconds** to flush vapor back to the wing tank, then **`OFF`** (or **`LOW`**).
   - **Throttle:** **1/2 open**; keep **Mixture in IDLE CUTOFF**.
   - Crank **`START`**—the instant the engine sputters and catches on residual intake fuel, smoothly walk **Mixture → FULL RICH** while pulling **Throttle back to 1,000–1,200 RPM**.
   - *(Induction fire during start? Never panic: **Mixture IDLE CUTOFF**, **Throttle FULL OPEN**, **Boost Pump OFF**, and **keep cranking** to pull the flame harmlessly back into the engine!)*

---

## Chapter 3: Warm-Up & Taxi — Dual Alternators & The Shopping-Cart Nosewheel

With the 552-cubic-inch Continental rumbling cleanly through SimAcoustics' real-Legacy recordings, two pieces of clever engineering immediately introduce themselves before you even leave the ramp.

### 1. Why Glass Cockpits Have an "Alternator 2" That Wakes Up at 1,900 RPM
Look at your electrical bus on the **Glass / StarHawk** variants: **28.0–28.5 V** online, drawing a calibrated **~19 amps** (without pitot heat). Alongside the primary belt-driven **Alternator 1**, Lancair builders wire a smaller, gear-driven **Alternator 2** as a **backup and supplemental** power source. On the **Analog** 12 V panel, you have a single **14.0–14.4 V** alternator protected by a **60-amp `ALT MAIN`** breaker and **`PRIMARY ALT FIELD`** breaker. On Glass/StarHawk, if `ALT 1` voltage sags, `ALT 2` steps in automatically (provided its switch is `ON`) and illuminates **`ALT 2 ACTIVE`**—but because a smaller alternator spins slower at idle, it cannot deliver full bus current below **~1,900 RPM**, so in an `ALT 1` failure you keep engine RPM at or above 1,900 RPM (and shed non-essential loads) to keep the battery topped up!

### 2. The Physics of a Free-Castering Nosewheel
Release the parking brake on a standard (non-steering) Legacy, push a rudder pedal, and… *nothing happens!* Why didn't Lancair hook steering rods to the nosewheel?

Every mechanical steering linkage adds weight, drag-causing strut bulk, and complexity inside a razor-tight forward fuselage bay right under the engine sump. So Lancair borrowed an idea from the Grumman Tiger and Cirrus: let the nosewheel **caster freely on a trailing spindle** like the front wheel of a shopping cart! At walking speed, aerodynamic rudder force is practically zero because dynamic pressure scales with velocity squared ($q = \frac{1}{2}\rho V^2$). Instead, you steer by applying a brief torque couple with your **left or right toe brake**, pivoting the airplane around the braked main wheel (down to a tight **17 ft 5 in** turning radius!).

Wait—what happens if you *ride* one brake continuously to fight a crosswind while taxiing fast? Kinetic friction converts aircraft energy straight into heat inside tiny, tightly faired wheel pants with almost zero cooling airflow, warping discs or boiling brake fluid. The secret is **slow taxi (≤ 10–12 knots)** and **short, crisp brake taps**—giving the nose a gentle nudge and letting the castering wheel track straight on its own.

### Step-by-Step Warm-Up & Taxi
1. **Avionics & Gauges:** Verify **28.0–28.5 V** (Glass) or **14.0–14.4 V** (Analog), switch **Avionics Master ON**, set altimeter/COM/XPDR, check **Vacuum 4.8–5.2 in. Hg** (Analog), and pull **Mixture ~1–2 inches aft** to **lean aggressively for taxi** (keeping lead deposits off the bottom spark plugs!).
2. **Climate & Vents:** Twist **Eyeball Vent** outer rings counterclockwise to open; adjust cabin heat/fan (keep AC **OFF** for takeoff).
3. **Warm-Up Target:** Hold **1,000–1,200 RPM** until **Oil Temperature ≥ 100°F (38°C)** and **Oil Pressure** settles in **30–60 PSI**.
4. **Taxi Out:** **Taxi Light ON**, release **Parking Brake**, immediately verify symmetric toe brakes, keep speed **≤ 10–12 knots**, and use brief differential brake taps (or normal rudder on Flysimware's **Steering-Enabled** variants). If taxiing with the canopy cracked for cooling, stay **< 25 KIAS** (above 25 KIAS slipstream forces it shut in v0.3.4+).

---

## Chapter 4: Run-Up & Before Takeoff — Hydraulic Prop Governors & The Invisible Canopy Trap

Pull into the run-up bay into the wind, lock the brakes, and pause to appreciate two life-or-death pieces of physics before we ever touch the active runway.

### 1. Why You Cycle the Prop Three Times at 1,700 RPM
Your 3-blade constant-speed **Hartzell** or composite **MT** propeller is a tiny hydraulic robot. Inside the **propeller governor**, spinning flyweights feel engine RPM and slide a pilot valve that meters pressurized engine oil into (or out of) the propeller hub piston. On a typical Legacy Hartzell/Woodward/McCauley installation, **higher oil pressure twists the blades toward coarse pitch (lower RPM)**—which is also why the POH warns that zero/negative-G flight longer than **2 seconds** starves the wet-sump oil pickup, drops governor pressure, and lets the blades snap flat into an instant overspeed! *(On **StarHawk**, the specialized feathering hub uses counterweights and springs to drive blades all the way into feather when you pull past the flight-idle stop—never pull into feather during a ground run-up!)*

Cold oil sitting dead-ended inside the propeller dome is thick and sluggish. That is why Flysimware retuned the governor in v0.2.8+ so you can bring the engine to **1,700 RPM** and **cycle the propeller lever 3 times** (`3×`): each pull pushes warm sump oil into the hub and flushes cold oil back out, verifying a crisp **~200–300 RPM drop**, slight MP rise, brief oil-pressure dip, and smooth recovery before you bet your climb on it.

### 2. Bernoulli's Deadly Trick on a Flush Bubble Canopy
Now look over your shoulder at the **canopy latch handle between the seat backs**. This single lever is the most unforgiving preflight item on the entire airplane.

Because the Legacy's forward-hinged plexiglass canopy is molded flush to the fuselage loft, it rests **visually and audibly flat** on the sill even when completely unlatched. Worse, if you turn on the **inflatable pneumatic canopy seal**, the rubber tube grips the frame tightly enough to feel rock-solid during taxi! Yet the moment you accelerate down the runway, air accelerates over the curved dorsal dome of the canopy. By Bernoulli's equation ($P + \frac{1}{2}\rho V^2 = \text{const}$), faster airflow creates a powerful **low-pressure suction zone** directly above your head—lifting the unlatched aft canopy rim up **15° to 30°** right at liftoff! Once cracked open into a 90-knot airstream, the turbulent wake blasts directly across the horizontal tail, slashing climb performance, muddying elevator feel, and blinding forward vision.

In **ATSB investigation AO-2013-158** (involving Legacy `VH-ALP` in Australia, alongside three similar US accidents), an unlatched canopy with an inflated seal popped open during takeoff roll and led to a fatal undershoot. That is why every Legacy pilot builds an unbreakable physical habit: **handle firmly DOWN over-center, seal ON, and press UPWARD hard on the canopy bow with your palm before every single takeoff!** (And if a canopy ever pops in flight: *fly the airplane*, **slow to ~85 KIAS**, try to relock, and land immediately.)

### Step-by-Step Run-Up & Before-Takeoff Checklist
1. **Run-Up at 1,700 RPM (Oil Temp ≥ 100°F):**
   - **Mixture:** **FULL RICH** (lean for smooth max power above ~4,000–5,000 ft DA on NA; TSIO-550 FULL RICH).
   - **Magnetos:** Check `L` and `R` — drop **≤ 150 RPM**, L–R split **≤ 50 RPM**, return **`BOTH`**.
   - **Propeller Governor Check:** Pull back for **~200–300 RPM drop**, recover to 1,700 RPM — **cycle 3 times (`3×`)** (do **not** pull through StarHawk's feather detent!).
   - **Idle Check:** Smooth **650–800 RPM** at idle, reset **1,000 RPM**. Confirm **Oil Press 30–60 PSI**, **Oil Temp 100°–200°F**, **CHT < 380°F**, **Bus Voltage** green, **Vacuum 4.8–5.2 in. Hg** (Analog).
2. **Before Takeoff:**
   - **CANOPY:** Closed, latch handle **DOWN / LOCKED**, inflatable seal **ON**, **physical push-up test PASSED!**
   - **Flight Controls:** Free & correct; **Flaps:** **10°** (two 5° steps); **Speedbrakes:** **RETRACTED**.
   - **Trim:** Elevator **Neutral/Takeoff**, **Rudder Trim 2°–3° RIGHT** (2–3 LEDs right on Analog pedestal), Aileron **Neutral**.
   - **Fuel & Cooling:** **Fuel Selector** on fuller wing tank (`LEFT`/`RIGHT`, reset **30-min Tank Timer**), **Electric Fuel Boost Pump `LOW`**, **Oil Cooler OPEN**, **Ram Air CLOSED**.
   - **Lights, Heat & Avionics:** **Landing Light ON**, **Nav/Strobe ON**, **Pitot Heat ON** (if IMC or OAT ≤ 40°F), **Transponder `ALT`**, **Autopilot OFF** (heading/altitude pre-selected).

---

## Chapter 5: Takeoff & Initial Climb — 7.1 Pounds Per Horsepower & The Reno Rocket

Line up straight on the centerline so the free-castering nosewheel trails cleanly behind you. Before you feed in the throttle, remember what happens when **310–350 horsepower** awakens inside an airframe that weighs less than a compact hatchback.

Four left-turning forces hit simultaneously: **engine torque** (Newton's third law twisting the left wing down as the clockwise-from-cockpit prop spins right—restored realistically in Flysimware's v0.3.6 Modern prop flight dynamics!), **spiraling slipstream** corkscrewing into the left side of the vertical fin, **gyroscopic precession** as you lift the nose at rotation, and **P-factor** as the descending right blade bites at a higher angle of attack than the ascending left blade. Slam the throttle forward in half a second and you will swerve left before the rudder even wakes up! Feed the throttle in smoothly over **3–4 seconds** with pre-positioned right rudder (and light right toe-brake taps below ~35 KIAS on free-castering variants), and the Legacy rockets straight down the paint—lifting cleanly off at **75–80 KIAS** in just **800–1,000 feet**.

### Why You Wait Until > 90 KIAS to Retract the Gear
Notice a subtle safety quirk built into Lancair's wiring diagram: the Legacy's electro-hydraulic landing gear has an **airspeed safety switch** wired into the gear-up solenoid (factory-set around **80–90 KIAS**) so you cannot accidentally collapse the struts on the tarmac. Once climbing cleanly past **90 KIAS** (and strictly **≤ 140 KIAS [$V_{LO}$]**), flip **Gear UP**. The electric hydraulic pump whirs up to **1,000–1,200 PSI**—and here is a brilliant mechanical detail: the Legacy has **no mechanical uplock hooks**! Continuous hydraulic pressure trapped behind a check valve holds all three legs tucked tightly inside their flush wheel wells, automatically cycling the pump briefly if pressure ever sags.

> **Historical Detour — 2002–2023: Turning a Homebuilt Kit Into a 400-MPH Reno Pylon Monster**
> When the **Sport Class** opened at the Reno National Championship Air Races in Nevada for homebuilt piston aircraft with engines up to 650 cubic inches, nobody imagined kitplanes would start knocking on the door of World War II Unlimited fighters. Then the Lancair Legacy showed up.
>
> In **2002**, legendary test pilot and air-racing icon **Darryl Greenamyer**—the man who had already conquered Reno's Unlimited Gold in his F8F Bearcat *Conquest I* and even assembled a homebuilt F-104 Starfighter from scrapped parts—returned to Stead Field in a kit-built **Lancair Legacy 2000** and swept Sport Class Gold **four years in a row (2002–2005)**. Legacies kept tightening their grip: **Lee Behel** took 2008 Sport Gold in *Breathless* at **335.464 mph**; **David Sterling** won 2009 Gold in Legacy #8 at **352 mph**; and racers like **Race #33** (Jon Berndsen, **379.768 mph**), **Miss Karen II** (#44, 375 mph), and **Swiss Thunder II** (#67, 358 mph) packed the leaderboards.
>
> The jaw-dropping climax arrived on **September 16, 2018**: **Andrew Findlay** hurled his heavily modified, 750-hp twin-turbo Lancair Super Legacy ***One Moment*** (Race #30) around the desert pylons to win the John Parker Memorial Sport Gold at a race average of **402.716 mph**—shattering the 400 mph race barrier and leading a Lancair sweep of Gold, Silver, Bronze, and Medallion! Findlay dominated again in 2019 and later qualified *One Moment* at **406 mph** in 2023—proof that Lance Neibauer's slippery carbon silhouette had structural and aerodynamic headroom far beyond any ordinary general aviation single.

### Step-by-Step Takeoff & Initial Climb
1. **Smooth Takeoff Roll:** Align straight on centerline; advance throttle smoothly over **3–4 seconds** to **Full Throttle** (NA, ~25–26.7 GPH) or **35–38 in. Hg** max rated boost (Turbo, ~30–34 GPH—never exceed redline!), **2,700 RPM**, feeding steady right rudder.
2. **Rotation ($V_R$ = 75–80 KIAS):** Apply gentle back-pressure with **10° flaps**; avoid over-rotating.
3. **Cleanup:** Positive rate & cleanly **> 90 KIAS** (and **≤ 140 KIAS** $V_{LO}$) → **Gear UP** (confirm **3 GREEN** and amber pump light extinguish at 1,000–1,200 PSI). Passing **100–110 KIAS** and safe altitude (≥ 400–500 ft AGL) → **Flaps 10° → 0°** (two 5° clicks).
4. **Climb Speed Choice:**
   - **$V_X$ = 102 KIAS** (obstacle clearance only—steep nose, watch CHT!).
   - **$V_Y$ = 120 KIAS** (**2,000–2,200 fpm** MTOW / **3,000 fpm** solo!).
   - **Recommended Cruise Climb = 135–145 KIAS** (vastly better forward visibility and crisp cylinder cooling at **1,200–1,600+ fpm**).
5. **Climb Power (≥ 1,000 ft AGL):** Remember the order rule (**MP down first, then RPM** when reducing; **Mixture → RPM → MP** when increasing). Set **Full Throttle** (NA) or **30–33 in. Hg** (Turbo) and **2,500–2,600 RPM**, **Mixture FULL RICH** below 5,000 ft (then lean gently to keep **CHT ≤ 380°–400°F** and **TIT ≤ 1,550°–1,600°F**). Switch **Fuel Boost Pump `OFF`** (leave **`LOW`** > 12,000 ft on hot fuel), **Landing Light OFF**, and pull **Ram Air OPEN** on the NA engine once clear of runway dust for **+0.5 to +1.0 in. Hg** of free pressure recovery!

---

## Chapter 6: Cruise — The "Red Box," Turbocharged Physics, Oxygen & Autopilot Mastery

Climb up to **8,000–12,000 ft** in the Standard NA Legacy (where the `IO-550-N` hits its sweet spot at **235–245 KTAS**), or push past **18,000 ft** into **FL200–FL250** in the **Turbo (`TSIO-550`)** where thinner air slashes parasitic drag so dramatically that **280–300+ KTAS** flashes across your GPS groundspeed readout.

Wait a second—why does a turbocharged piston airplane go *faster* at 22,000 feet than at sea level, even at the exact same horsepower? Look at the lift and drag equation: indicated airspeed depends on dynamic pressure $q = \frac{1}{2}\rho V_{\text{TAS}}^2$. At **22,000 ft**, air density $\rho$ is roughly **half** its sea-level value! Because the twin turbochargers compress that thin ambient air back up to **28–31 in. Hg** (and intercoolers chill the compressed air so it stays dense and detonation-resistant), the engine still develops **75% power**—meaning the airplane holds a healthy indicated airspeed (~200–210 KIAS, safely below $V_{NO} = 220$ KIAS) while true airspeed rockets up by $\sqrt{\rho_0 / \rho} \approx 1.4\times$ to **280–300+ KTAS**!

Of course, the carbon fuselage is **unpressurized**, and your brain does not have a turbocharger! Under **FAR 91.211**, you must breathe supplemental **oxygen** above **12,500 ft MSL** (after 30 minutes), continuously above **14,000 ft MSL**, and provide it to passengers above **15,000 ft MSL**. On Flysimware's **Glass & StarHawk** variants, turn the **Oxygen Valve ON** passing 10,000–12,000 ft and keep an eye on remaining bottle pressure in the cockpit/EFB.

> **Historical Detour — February 2002: When the CAFÉ Foundation Met `N199L`**
> Aviation brochures are famous for creative math, which is why the EAA-sponsored **Comparative Aircraft Flight Efficiency (CAFÉ) Foundation** in Santa Rosa, California—led by **Brien Seeley** and Chief Test Pilot **C.J. Stephens**—installed precision calibrated flight-test booms, barographs, and fuel-flow meters to measure real-world truth without marketing spin.
>
> When Lancair handed them the keys to factory Legacy demonstrator **`N199L`** with a casual *"please bring it back in two weeks,"* the flight-test crew immediately noticed something eerie on the ferry flight down from Redmond, Oregon: to hold formation with their chase plane pulling **22 inches of manifold pressure**, the Legacy pilot had to throttle all the way back to **17 inches**! Across two weeks of calibrated speed runs, climb tests, stall evaluations, stick-force-per-G measurements, and glide-ratio polars, the CAFÉ Foundation reached an extraordinary verdict: **no aircraft they had ever tested had scored such high marks across every single category**—speed, climb, fuel efficiency, handling harmony, and stability—all in one airframe.

### Combustion Chemistry: Staying Out of the "Red Box" (ROP vs. LOP)
Once level and accelerated (give the sleek airframe 1–2 minutes to finish accelerating before pulling power back!), how should you lean a big Continental 550—especially with Flysimware's **TrueSim** custom turbocharged mixture math running under the hood?

Inside each cylinder, combustion isn't an instant explosion—it's a **flame front** sweeping across the chamber. At roughly **stoichiometric** to **~40°F Rich of Peak EGT** (the infamous **"Red Box"**), flame speed is *fastest*, which pushes peak **Internal Cylinder Pressure (ICP)** right near Top Dead Center while the piston barely moves—spiking CHTs past 400°F and flirting with destructive **detonation**! Move *either* side well away from the Red Box, and the flame slows down gently so peak pressure arrives cleanly at ~14°–18° after Top Dead Center:
- **Rich of Peak (ROP — Max Speed):** Lean to peak EGT/TIT on the first cylinder, then enrichen **75°–100°F ROP** (**15.0–18.7 GPH** NA; **17–20 GPH** Turbo). Unburned excess fuel absorbs heat via latent heat of vaporization, keeping **CHTs ≤ 380°F** and **TIT ≤ 1,600°F**.
- **Lean of Peak (LOP — Best Range & Longevity):** Excess *air* slows the flame front instead of excess fuel! Execute the **"Big Mixture Pull"**: briskly pull **Mixture** straight across peak into the cool lean side until you hear/feel a gentle power step-down, then tweak to **25°–50°F LOP** (**11.5–13.5 GPH** NA; **12.5–14.5 GPH** Turbo). You give up only ~5% airspeed while cutting fuel burn ~20%, slashing CHTs down into the **320°–350°F** sweet spot, and stretching range past **1,000+ NM**! *(Never exceed **1,650°F TIT** or **460°F CHT** under any circumstance!)*

### Step-by-Step Cruise, Fuel Swaps & Autopilots
1. **Adjust Cooling & Power:** Partially close **Oil Cooler Door** to hold **Oil Temp 170°–195°F**. Set **2,500 RPM** ROP (or **2,300–2,500 RPM** LOP) with **Full Throttle** (~20–23 in. Hg NA) or **26–31 in. Hg** (Turbo).
2. **Swap Fuel Tanks Every 30 Minutes:** Rotate **Fuel Selector `LEFT` ↔ `RIGHT`** every **30 minutes** (keep imbalance < 5–8 gal; toggle `LOW` boost pump briefly at high altitude if fuel pressure flickers).
3. **Working Title G3X Touch Autopilot *(Glass & StarHawk)*:** Select nav source (`GPS`/`VOR`/`LOC`), pre-select `ALT SEL`, engage **`AP`**, use **`HDG` / `NAV` / `APR`** laterally and **`IAS`** (climb) or **`VS`** (descent) vertically; **`LVL`** levels wings instantly. Use the stick **CWS button** (long press = CWS; short press = AP disconnect).
4. **BendixKing AeroCruze 230 *(Analog — v0.4.1+)*:** Dial altitude with the outer **Large Knob (1,000 ft)** and inner **Small Knob (100 ft)**, engage **`AP`** + **`HDG`/`NAV`/`APR`**, step vertical speed in **100 fpm** increments with **`UP`/`DOWN`**, and tap **`LVL`** for wings-level (−0.1° pitch) recovery. *(On **CGR-30P**, press the selector knob on `EST AT WPT / EST AT DEST` to flip between active-waypoint and destination fuel calculations!)*

---

## Chapter 7: Descent & Approach — Speedbrakes, Shock Cooling & The 3-Way Dump Valve

Imagine cruising at **280 KTAS** at **FL200** in the Turbo Legacy—nearly **five miles every minute**—and suddenly realizing the airport is only 20 miles ahead. If you chop the throttle to idle and point the nose down, two terrible things happen at once:
1. **Aerodynamic refusal:** With a razor-thin laminar wing and zero struts or fixed gear hanging in the breeze, the Legacy accelerates right toward the **220 KIAS ($V_{NO}$)** yellow arc before it loses altitude.
2. **Thermal shock cooling:** Dropping combustion power abruptly while blasting 200-knot sub-zero air over **370°F** finned aluminum cylinder heads drives convective heat transfer ($\dot{Q} = h A \Delta T$) through the roof, shrinking aluminum heads faster than their steel cylinder barrels and cracking heads over time!

### The Genius of Wing-Mounted Electric Speedbrakes
That is why Lancair pairs the Legacy with **Precise Flight wing-mounted electric speedbrakes**. Pop those perforated aluminum paddles vertically out of the upper wing skin—**approved at any speed all the way up to $V_{NE} = 274$ KIAS**!—and they trip airflow across a narrow mid-wing strip, roughly **doubling total aircraft drag** and **doubling your descent rate** (from ~500 fpm to **1,000–1,500+ fpm**) with almost zero pitch trim upset! Even better, you **leave cruise-descent power on** (**18–22 in. Hg** NA / **20–24 in. Hg** Turbo), keeping the cylinders warm (cooling **≤ 50°F/min**) while dropping comfortably down the glideslope. *(In Flysimware v0.3.2+, operate speedbrakes via the cockpit switch or EFB Hardware Binding—default MSFS spoiler bindings are intentionally blocked so electrical failures work realistically.)*

### What If the Hydraulic Pump Quits? The Clever 3-Way Dump Valve
Earlier Lancair 320/360 airplanes had actuator rods that *extended* out of their cylinders when gravity dropped the landing gear, pulling makeup fluid from the reservoir. On the Legacy RG, the landing gear geometry is reversed: the actuator rods **retract into the cylinders** during gravity extension, which means the piston displaces *excess* fluid that has nowhere to go unless you give it a low-resistance return path! So Lancair designed a dedicated **3-Way Emergency Gear Dump Valve** *(Center Console / Lower Panel)*: slow to **≤ 90 KIAS**, pull the **Gear CB & Relay OUT**, set **Gear Switch DOWN**, open the **Dump Valve** to vent high/low lines cleanly back to the reservoir, verify **3 GREEN** lights, and **CLOSE** the Dump Valve!

### Step-by-Step Descent & Pattern Configuration
1. **Top of Descent (3.5–4 NM per 1,000 ft to lose):** Begin **35–45 NM out** from 10,000 ft (**75–90 NM out** from FL240). Hold **18–22 in. Hg** (NA) or **20–24 in. Hg** (Turbo), deploy **Speedbrakes** as needed (≤ 274 KIAS), enrichen smoothly as density rises, and close **Ram Air** below **3,000 ft AGL**.
2. **Fly the Jet-Style Pattern Schedule:**
   - **Pattern Entry:** **150–160 KIAS**, **16–18 in. Hg**, deploy speedbrakes to slow, **Flaps 0°–10°** (≤ 170 KIAS).
   - **Downwind (Abeam Numbers):** **130–140 KIAS**, **14–16 in. Hg**, **Gear DOWN (≤ 140 KIAS)** → confirm **3 GREEN** & amber pump light off (~600 PSI down pressure), **Flaps 10°**.
   - **Base Turn:** **110–115 KIAS**, **12–15 in. Hg**, **Speedbrakes RETRACTED**, **Flaps 20°–30°** (≤ 120 KIAS). Keep turns crisp and coordinated!
   - **Final Approach (1–2 NM):** **95–100 KIAS**, **Flaps 40° FULL** (≤ 120 KIAS), **Prop FULL FORWARD (`2,700 RPM`)**, **Mixture FULL RICH** (field elevation appropriate), **Fuel Boost Pump `LOW`**, **Oil Cooler OPEN**, **AC OFF**, **Landing Light ON**, **Autopilot OFF**.
   - **Short Final / Threshold:** **85–90 KIAS** on centered **AOA Indicator** (recalibrated in v0.3.6). *(If going around: **RETRACT SPEEDBRAKES FIRST**, full/rated power + **right rudder**, flaps **40° → 10°**, positive rate **Gear UP**, flaps **0° > 105 KIAS**!)*

---

## Chapter 8: Landing — Kinetic Energy, Ground Effect & Respecting 26.7 lb/sq ft

Why does a Legacy pilot talk about airspeed on short final with the reverence of a carrier aviator? Do the physics!

At **26.7 lb/sq ft** wing loading, the Legacy's kinetic energy ($E_k = \frac{1}{2}mV^2$) grows with the **square** of your error speed. Cross the threshold at **105 KIAS** instead of **85 KIAS**—only 20 knots fast—and you carry **52% more excess kinetic energy** into ground effect! Because the sleek low wing sits only a couple of feet above the runway, ground effect chokes off wingtip vortices and induced drag collapses: the airplane simply refuses to quit flying. Push the stick forward to "force" it down, and the light free-castering nosewheel strikes first, bouncing the tail down, slamming the nose back down harder, and launching a terrifying **porpoise**.

Now flip to the opposite mistake: drag the Legacy across the fence at **72 KIAS** with **40° flaps** hanging down. On the back side of the power curve, induced drag climbs steeply as $1/V^2$, so sink rate rockets past 1,000 fpm—and because the laminar Cole airfoil breaks crisply at **$V_{S0} = 56$ KIAS** (especially if you yank the stick or bank uncoordinated), slow and uncoordinated near the ground leaves almost zero recovery altitude.

### Step-by-Step Touchdown & Rollout
1. **Nail the Gate:** Cross the runway threshold at **85–90 KIAS** with **40° flaps**, **3 GREEN**, **Speedbrakes RETRACTED**, and Flysimware's recalibrated **AOA Indicator** right in the sweet spot.
2. **Smooth Idle & Round-Out:** As the threshold slides beneath the nose, smoothly walk **Throttle to IDLE** and lift your eyes to the far end of the runway.
3. **Hold Off for the Mains (70–75 KIAS):** Flare gently ~10–15 ft above the asphalt. Bleed airspeed smoothly through **80 → 75 → 70 KIAS** inches above the concrete; let the **main wheels touch first** right as SimAcoustics' late-onset stall horn (retuned in v0.4.1) gives a polite chirp.
4. **Protect the Nosewheel:** Hold light aft stick to keep weight off the castering nosewheel through **60 → 45 KIAS**, lower it gently, steer centerline with rudder above ~40 KIAS, and transition to **smooth, symmetrical toe braking** below 40 KIAS (never lock a tire—TrueSim wears and flats abused rubber!). Wait until completely clear of the runway before touching the Flap switch!

---

## Chapter 9: Cool-Down & Shutdown — Turbocharger Coking & The Live-Mag Check

Clear the active runway, come to a full stop, visually confirm you are gripping the **Flap switch** (not the gear handle!), and bring **Flaps 40° → 0°**. Turn **Fuel Boost Pump `OFF`**, **Pitot Heat `OFF`**, **Landing/Strobe Lights `OFF`**, **Transponder `STBY`/`GND`**, **Oil Cooler OPEN**, and **lean aggressively for taxi** as you roll back to the ramp (canopy may be cracked below **25 KIAS** if hot).

### Why You Never Immediately Shut Down a Turbocharged Engine
Set the **Parking Brake** at your tiedown and hold **1,000 RPM**—and if you are flying the **Turbo (`TSIO-550`)** variant, **do not reach for the red Mixture knob yet!**

Inside those twin exhaust-driven turbochargers, turbine wheels spin past **60,000–100,000 RPM** bathed in **1,400°–1,600°F** exhaust gas while pressurized engine oil floats the spinning center shaft on a microscopic hydrodynamic film and carries heat away. If you pull Mixture to Cutoff thirty seconds after landing, oil pressure drops immediately to **zero** while the glowing-hot turbine housing conducts a wave of heat straight into the stagnant oil trapped inside the center bearing housing. Above ~400°F, stagnant oil thermally cracks into rock-hard black carbon grit called **coke**—literally turning your lubricating oil into grinding paste that ruins turbo bearings!

Letting the **TSIO-550** idle gently at **1,000 RPM for 2–5 minutes** (until **TIT settles below ~800°–900°F** and **CHT < 350°F**; **1–2 minutes** on the NA `IO-550-N`) keeps cool oil flowing through the bearings while exhaust heat dissipates harmlessly.

### Step-by-Step Shutdown & Securing
1. **Thermal Stabilization:** Hold **1,000 RPM** for **1–2 min** (NA) or **2–5 min** (Turbo, TIT < 800°–900°F).
2. **Shed Loads:** **Air Conditioning OFF**, **Avionics Master OFF**, **Exterior Lights OFF** (keep Beacon ON until prop stops).
3. **Diagnostic "Live Mag" Check:** At **1,000 RPM**, click Magnetos **`BOTH` → `OFF` → `BOTH`** for half a second to verify the engine cleanly cuts out (proving grounded P-leads so nobody ever gets struck by a "hot prop" on the ramp!).
4. **Idle Cutoff Check:** Pull **Mixture → IDLE CUTOFF** (full aft). Watch for a tiny **25–50 RPM rise** just before the engine stops cleanly, verifying healthy idle fuel metering. Wait for the 3-blade prop to stop completely.
5. **Secure & Debrief:** Switch **Magnetos `OFF`**, **Beacon `OFF`**, **Oxygen `OFF`**, **Fuel Selector `OFF`** (if desired), **Alternators & `BAT` Master `OFF`**. Deflate the **Canopy Seal**, raise the **canopy latch handle UP**, pop the bubble canopy open on its gas struts, and step out onto the wing. Open the **MSFS 2024 Tablet App** to set **chocks, pitot cover, and engine plugs**, check TrueSim oil/tire/engine wear, and wipe the bug splatter off that 25.5-foot laminar-flow wing—it earned its rest!

---

## Pocket Reference ("All the Numbers on One Napkin")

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
