# The Slickest Single in Wichita: A First-Principles Flight Through the Beechcraft Bonanza A36 & A36TC
### Physics, Thermodynamics, Quirks & History of the Black Square Bonanza (MSFS 2020 / 2024)

> *"Memorizing a checklist tells you which red knob to pull. Understanding combustion physics, vapor pressure, and wing-bending moments tells you why the airplane quietly rewards you—or violently complains—five seconds later."*

---

## Prologue: Walking Up to a Seventy-Nine-Year-Old Idea

Walk across the ramp toward a parked **Beechcraft Bonanza A36**, and before you even touch the wing step, your eyes catch three clues that this is not an ordinary light airplane.

First, run your palm along the wing leading edge. No proud, bumpy mushroom-head rivets snagging the boundary layer—just glassy, flush-riveted aluminum skin, a tight cowling wrapped like a tailored suit around a 300-horsepower **Continental IO-550-B** flat-six, and massive, clamshell wheel-well doors sealed completely flush underneath the belly. Second, peek behind the pilot's wing: instead of squeezing four adults through a single front door, the right rear fuselage splits open into **twin barn-style club doors**—a six-seat miniature airliner stretched ten inches longer than the original 1947 fuselage. And third, look down at the landing gear struts. They look absurdly thick, machined like they were borrowed off a small fighter.

They practically were. Beechcraft built the Bonanza to **Utility Category** load limits ($+4.4\text{ G}$ positive, $-1.76\text{ G}$ negative at standard **3,650 lbs** gross weight) with an electrically driven landing gear linkage so beefy you can drop it at **154 KIAS**—faster than a Cessna 172 can dive at redline!

> **Historical Detour — December 22, 1945: Walter Beech, Ralph Harmon & Aviation's Longest Production Run**
> When World War II ended, most American light-plane manufacturers dusted off their 1930s blueprints: high wings, steel tubing draped in doped fabric, fixed tailwheels, and noisy radial engines. **Walter H. Beech** and **Olive Ann Beech** in Wichita, Kansas, looked at that lineup and asked their young chief engineer, **Ralph M. Harmon** (working alongside Noel Naidenoff, Alex Odevseff, Jerry Gordon, and Wilson Erhart), for something that looked like it had flown in from the next decade.
>
> On **December 22, 1945**, veteran Beech test pilot **Vern L. Carstens** lifted the prototype **Model 35 Bonanza** off the Wichita tarmac. Certificated by the CAA on **March 25, 1947**, the Model 35 stunned the postwar world: flush-riveted all-metal low wing, electrically retractable tricycle gear, a streamlined 165-HP Continental flat-six, and a futuristic V-tail promising 172 mph cruise on executive-car fuel burn. Over 1,000 rolled off the Wichita line in 1947 alone.
>
> What followed became an untouchable record in aerospace history. Across the V-tail Model 35 (1947–1982), the straight-tail Model 33 Debonair/Bonanza (1960–1995), and the stretched six-seat Model 36 introduced in 1968, the Bonanza remained in **continuous production longer than any other aircraft in history**—**79 years** from 1947 until Textron Aviation's November 2025 announcement winding down final backlog deliveries in late 2026—with **over 18,000 Bonanzas** (and **over 6,000 twin-engine Barons** derived directly from its fuselage and wing) delivered worldwide.

Today, we are taking the **Black Square Bonanza** (both the *Steam Gauge Overhaul — Analog Bonanza* and its standalone MSFS 2020/2024 evolution, *Bonanza Professional*) from a stone-cold ramp to a flight-level cruise and back to chocks. And we are going to poke at every single lever along the way and ask: *Why on earth is it built like that?*

---

## Chapter 0: Getting Your Bearings — Units, Variants & Black Square Quirks

Before flipping a single switch, get three crucial simulator facts straight so the cockpit never ambushes you.

### 1. Knots, Not Statute Miles Per Hour
Older 1940s–1960s Bonanzas had Airspeed Indicators marked in statute MPH, creating decades of confusion when pilots transitioned between models. Our mid-2000s **A36** and **A36TC** cockpit ASI is calibrated primarily in **KIAS (Knots Indicated Airspeed)**. Every speed in this guide is given in **KIAS** (with approximate statute MPH alongside it in the Pocket Reference at the end).

### 2. Which Piston Variant Are You Strapping Into?
Black Square gives you two distinct piston personalities (plus, in *Bonanza Professional*, a third airframe—the PT6A-powered **B36TP** turboprop conversion—which operates on completely different turbine physics):
- **Normally Aspirated A36:** A mid-2000s airframe with the **Continental IO-550-B** (552 cubic inches, 8.5:1 compression, **300 HP at 2,700 RPM**). Standard usable fuel is **74 US gallons** (**37 gal/wing**; 80 gal total). Ideal cruise lives at **7,000–12,000 ft**.
- **Turbonormalized A36TC:** Depicts the 2001 A36TC fitted with an aftermarket **turbonormalizing package** (the real-world Tornado Alley Turbo concept). Unlike the factory Beechcraft A36TC/B36TC (which used a lower-compression **TSIO-520-UB** ground-boosted to **36.0 in. Hg**), a turbonormalized IO-550-B keeps its crisp 8.5:1 compression and uses an exhaust-driven turbocharger strictly to hold **sea-level manifold pressure (29.6 in. Hg)** all the way up to its **~20,000 ft critical altitude**, climbing comfortably to **25,000 ft (FL250)** with a **1,650°F (900°C)** Turbine Inlet Temperature (TIT) redline and an onboard **oxygen system**.
- **Optional Tip Tanks:** Both piston models can be flown with wingtip tanks, adding **+30 US gallons** usable (**15 gal per wingtip**) in Black Square for **104 US gallons total usable** (whereas real-world aftermarket Osborne tip-tank STCs typically add 20 gal/side for 114 gal usable and boost MTOW up to 4,000 lbs).

### 4. Black Square Cockpit Notes Before You Click
- **Tablet vs. Radar Screen:** In *Bonanza Professional*, open the **EFB Tablet** to configure your 12 radio layouts, failures, engine health, payload, chocks, engine preheater, and ground power cart. In *Steam Gauge Overhaul — Analog Bonanza*, those failure/maintenance screens live inside the **Bendix RDR1150XL Weather Radar** display.
- **Hide the Yoke:** Click the center yoke hub to make it vanish so you can see the lower electrical switches and three green gear lights clearly.
- **Hardware Traps:** If you fly with a Honeycomb Alpha/Bravo, set the physical ignition key to `OFF` before loading Cold & Dark so it doesn't silently override the cockpit starter. On the turbonormalized A36TC, avoid double-binding two axes to `MIXTURE`, because Black Square applies custom high-altitude fuel-flow math to that axis.
- **Real Parasitic Drag:** Leave the **cowl flaps** cracked or turn on the **air conditioner** (which drops a real condenser scoop into the slipstream beneath the fuselage), and you will literally watch cruise airspeed sag by several knots.

---

## Chapter 1: Cold & Dark — Wing Bending, Fuel Return Lines & 28-Volt Redundancy

Climb onto the wing walk, slide into the left seat, and pause before touching the Battery Master. Look down at the floor by your left ankle: the **Fuel Tank Selector** has only three clicks—**LEFT**, **RIGHT**, and **OFF**. Wait a second: *where is "BOTH"?*

### Why Low-Wing Continentals Don't Have a "BOTH" Setting
On a high-wing Cessna 172, fuel simply falls downhill by gravity from two overhead tanks into a carburetor, so joining both tanks together works fine. On our low-wing Bonanza, the tanks sit *below* the engine, and the Continental IO-550-B relies on an engine-driven pump that moves **more fuel than the engine burns**, continuously returning surplus fuel and vapor bubbles back to the wing tank via a **vapor-return line**. If both tanks were joined into a single "BOTH" position, an uncoordinated slip could let one wing tank unport (sucking air into the pump), or the return line could pump fuel out of one wing and overflow it out the vent of the opposite wing!

So Beechcraft makes *you* the fuel manager: pick **LEFT MAIN** or **RIGHT MAIN** (37 US gallons usable each), and swap every **30–60 minutes** in flight.

### The Hidden Structural Magic of Tip Tanks
Wait—if you load the tip-tank variant (**+30 US gal** = 15 gal per wingtip in Black Square, **104 US gal total**), why on earth would anyone bolt 90+ pounds of fuel out at the very *ends* of the wings? Wouldn't that snap the wing spar off?

In flight, **the exact opposite happens!** Think of a wing as a cantilevered beam bolted to the fuselage. Lift pushes *upward* across the whole span, bending the wingtips *upward* and putting huge upward bending stress on the wing root. Hanging fuel weight right out at the wingtip pulls *downward* at the maximum lever arm, directly **canceling out** a huge fraction of the upward aerodynamic bending moment:

$$M_{\text{root}} = \int_{0}^{b/2} \left(L'(y) - w_{\text{wing}}(y)\right) y \, dy - W_{\text{tip}} \cdot \frac{b}{2}$$

That wing-root bending relief is why real-world Osborne tip-tank STCs actually *increase* the Bonanza's allowable gross weight (up to 4,000 lbs) while boosting range! *(The catch? On the ground, there is no lift—so taxiing over rough potholes with heavy tip tanks puts downward shock loads on the spar, which is why you taxi gently and burn from main tanks first before transferring tip fuel inboard!)*

### Step-by-Step Cold & Dark Preparation
1. **Walkaround & Static Elements:** Remove chocks, pitot cover, engine inlet plugs, and control lock via the Tablet. If OAT is below **20°F (−7°C)**, connect the **Engine Preheater** until oil and cylinders warm above freezing; connect the **GPU Cart** if doing long avionics prep.
2. **Choose Avionics & Verify Weight:** Pick your radio stack (GPS or pure analog KNS-81/KX-155B) and confirm takeoff weight ≤ **3,650 lbs** and CG inside limits.
3. **Mechanical & Safety Check:**
   - **Parking Brake:** **SET**.
   - **Landing Gear Handle:** **DOWN**; **Flap Switch:** **UP (0°)**.
   - **Circuit Breakers:** All 80+ thermal breakers **IN**.
   - **Avionics Master, Air Conditioning & Lights:** **OFF** (Beacon **ON** right before start).
   - **Cowl Flaps:** **FULL OPEN** (zero ram air on the ground means you need the widest exit path possible).
   - **Alternate Air:** **IN / CLOSED** (normal filtered intake).
   - **Fuel Selector:** **FULLEST MAIN TANK** (`LEFT` or `RIGHT`); **Tip Tank Transfer Switches:** **OFF**.
   - **Oxygen *(A36TC)*:** Confirm pressure **1,500–1,850 PSI** (minimum usable **400 PSI**); cabin knob **OFF** on the ground.
4. **Power Up the 28-Volt Bus:**
   - Switch **`BAT` Master ON**, **`ALT` Master ON**, and **`STBY ALT` ON**.
   - *Why two alternators on a single engine?* Modern A36s run a **28-volt DC** electrical bus backed by a **100-amp main alternator** and a gear-driven **20-amp standby alternator**. In normal flight, the standby alternator sits quietly online at a slightly lower voltage setpoint; if the main alternator dies in IMC, the standby automatically steps in before your gyros, electric trim, or radios even blink!
   - Confirm battery bus **≥ 24.0 V** (or ~28.0 V on GPU), test **3 GREEN** landing gear lights, press **Annunciator Test**, verify **CO Detector** clear, cross-check fuel gauges, and flip **Beacon Light ON**.

---

## Chapter 2: Engine Start — Boiling Avgas, Impulse Couplings & The Hot-Start Dance

Ask ten flight instructors what terrifies new Bonanza pilots most, and nine will smile and say: *"Starting a hot Continental IO-550 in front of a crowded FBO ramp in July."*

Here is the physics of why—and how to beat it every single time.

### Why a Cold Start Is Easy—and a Hot Start Boils
The Continental IO-550-B does not have a carburetor bowl sitting cool beneath the sump. Instead, its **continuous-flow fuel injection** pumps fuel up to an aluminum **fuel manifold valve ("spider")** bolted right on top of the engine crankcase, then out through six thin stainless-steel injector tubes snaking over the hot cylinders.

- **When the engine is cold**, 100LL aviation gasoline stays happily liquid. Turning the **Aux Fuel Pump** to **HI** for **3–5 seconds** with Throttle Open and Mixture Rich sends a crisp shot of liquid fuel straight into all six intake ports (**4–6 GPH** on the gauge).
- **When you turn the key to `START`**, listen closely in Black Square: *clack… clack… clack!* Why is it clicking? A magneto generates its own voltage by spinning magnets past coils ($V \propto d\Phi/dt$). At slow starter cranking speeds (~60–100 RPM), the magnets spin too slowly to fire a fat spark. So Continental fits a spring-loaded **impulse coupling** inside the magneto drive: a pawl catches the rotor, winds up a coiled steel spring, and then *snaps* the magneto forward at high angular velocity right at Top Dead Center—retarding the spark timing so the engine won't kick backward, while unleashing a blistering hot spark!

Now picture what happens **30 minutes after shutdown** on a 95°F tarmac. Airflow stops, oil circulation stops, and the huge thermal mass of six cast-aluminum cylinder heads radiates heat straight upward into the trapped engine bay—**heat soak**. Inside the stainless injector lines and fuel spider, temperature climbs past the Reid Vapor Pressure boiling point of 100LL (per the Clausius-Clapeyron relation, as pressure drops after shutdown and temperature climbs, vapor pressure exceeds line pressure). Liquid avgas flashes into **compressible gas bubbles—vapor lock!**

If you try to crank a vapor-locked engine, the pump just compresses spongy gas bubbles instead of spraying liquid fuel. If you panic and flip the Aux Pump ON with Mixture Rich, raw liquid floods past the spider into the intake runners while the injector lines still cough vapor—now you are simultaneously **vapor-locked AND flooded**.

### The Continental Secret Weapon: The Vapor-Return Purge
Because Continental designed a **vapor-return line** from the engine-driven fuel pump back to the wing tank, you can flush the boiling vapor away *without putting a single drop of fuel into the cylinders*! Simply set **Mixture to IDLE CUT-OFF** (slamming the door to the cylinders shut) and run **Aux Fuel Pump HI for 30–60 seconds**: cool liquid fuel from the wing tank races through the hot pump housing, sweeps the vapor bubbles straight back to the wing tank, and chills the hardware back below boiling!

### Step-by-Step Start Procedures
**Cold Start:**
1. **Propeller:** **FULL FORWARD**; **Throttle:** **FULL FORWARD**; **Mixture:** **FULL RICH**.
2. *"Clear Prop!"* Flip **Aux Fuel Pump** to **HI** for **3–5 seconds** (6–8 sec in freezing air) until Fuel Flow peaks at **~4–6 GPH**, then **OFF**.
3. Retard **Throttle** to **½ inch open (~10–15%)**.
4. Twist key to **`START`** (max 30 sec cranking; 2–3 min cool-down if no start). Release to **`BOTH`** as soon as the IO-550 catches.
5. Set **1,000 RPM**, verify **Oil Pressure 30–60 PSI** (up to **100 PSI** cold) within **30 seconds**, and disconnect the GPU.

**Hot Start / Vapor Lock Recovery:**
1. **Throttle:** **HALF TO FULL OPEN**; **Mixture:** **IDLE CUT-OFF**.
2. **Aux Fuel Pump:** **HI** for **30–60 seconds** (up to 90 sec on scorching ramps; Fuel Flow stays near zero as vapor flushes back to the tank), then **OFF**.
3. Set **Throttle** **¼ open**, **Mixture** **FULL RICH** (optional 1–2 sec Aux Pump blip until Fuel Flow twitches, then **OFF**), and engage **`START`**. If idle hiccups from leftover spider vapor, briefly flick Aux Pump **LO** until smooth, then **OFF**.
4. *(If flooded: Throttle FULL OPEN, Mixture IDLE CUT-OFF, Aux Pump OFF, crank until it fires, then smoothly advance Mixture while pulling Throttle back to 1,000 RPM.)*

---

## Chapter 3: After Start, Warm-Up & Taxi — The Chemistry of Lead Fouling

The engine settles into a velvety **1,000 RPM** purr. Voltage jumps to **28.0–28.5 V**, the `LOW BUS VOLTS` and `ALT` lamps blink out, and vacuum suction climbs to **4.8–5.2 in. Hg**. Now comes the single best habit in piston aviation—and one that Black Square actively grades you on.

### Lean Aggressively on the Ground!
Pull the red **Mixture** vernier straight back **1–2 inches** until RPM rises slightly (25–50 RPM) and sits just shy of roughness.

*Wait—aren't we supposed to stay Full Rich on the ground?* **Not on a big-bore 100LL engine!** Aviation gasoline (100LL) still contains **tetraethyl lead** ($\text{Pb(C}_2\text{H}_5)_4$) to prevent detonation at high power, paired with ethylene dibromide as a "scavenger" meant to turn lead into volatile lead bromide gas that blows out the exhaust. Here is the chemical catch: that scavenging reaction only works cleanly when spark plug electrode temperatures exceed roughly **800°F–1,000°F**!

When you idle at **Full Rich** at 1,000 RPM, excess unburned fuel cools the spark plug tips down into the soot zone. Lead precipitates out as conductive **lead oxybromide and carbon crust** across the bottom spark plug electrodes (`L:var_engineFouling` in Black Square!). Ten minutes of rich taxiing behind a line of jets at LAX, and your run-up mag check will shake like a washing machine with a brick inside. Leaning aggressively at 1,000 RPM raises idle combustion temperature just enough to keep the plugs sparkling clean—*and* acts as a built-in safety interlock: if you forget to enrich before takeoff, the engine immediately stumbles when you advance the throttle, reminding you long before you ever reach the runway!

### Step-by-Step Warm-Up & Taxi
1. **Lean for Taxi** at **1,000 RPM**; turn **Avionics Master ON** (let GTN/GNS, JPI EDM-800, and KFC 150 finish self-tests).
2. Set ATIS/altimeter, verify slaved HSI against magnetic compass, transponder `ALT`/`GND`, and **NAV / Taxi Lights ON**.
3. Release **Parking Brake**, test toe brakes, and steer cleanly with the Bonanza's direct-linked rudder-pedal nosewheel steering (keep taxi speed 10–15 kt; verify Turn Coordinator and HSI during turns).
4. **Warm-Up Rule:** Do **NOT** exceed **1,700 RPM** until **Oil Temperature ≥ 75°F (24°C)** and **Oil Pressure is 30–60 PSI**—cold oil is too viscous to flow freely through tight bearing clearances and the propeller governor oil passages.

---

## Chapter 4: Run-Up — Flame Fronts, Flyweights & The Fail-Safe Prop

Nose into the wind on the run-up pad, hold the brakes, confirm **Oil Temp ≥ 75°F (24°C)**, restore **Mixture FULL RICH** (or lean slightly at high density altitude > 5,000 ft on the NA A36; stay **FULL RICH** on the A36TC), and smoothly bring Throttle to **1,700 RPM**.

### 1. Cycling the Hartzell Propeller (3 Times)
Pull the blue **Propeller** vernier back until RPM drops **100–300 RPM**, then push **FULL FORWARD**. Repeat **three times**.

*What is actually happening inside that shiny aluminum spinner?* Inside the constant-speed propeller governor, spinning **flyweights** sense RPM and fight against a **speeder spring** whose tension you set with the blue knob. When you pull the blue knob back, you relax the spring, allowing the governor to pump high-pressure engine oil into the propeller hub to twist the blades toward **coarse pitch (low RPM)**. Cycling it three times pushes cold, stagnant oil out of the hub and replaces it with warm engine oil.

Here is a cool engineering contrast: on a *twin-engine* Beech Baron, losing oil pressure causes a spring/counterweight to drive the blades to **feather** so a dead engine won't drag you down. On our *single-engine* Bonanza, if you lose oil pressure in flight, **centrifugal twisting moment** drives the blades to **full fine pitch (HIGH RPM)**—because with only one engine, you want maximum available thrust to limp to an airport rather than accidentally feathering your sole source of power!

### 2. The Magneto Check (And Why EGT *Rises* on One Mag!)
Switch `BOTH` → `R` → `BOTH` → `L` → `BOTH`. Maximum allowable drop is **150 RPM**, with no more than **50 RPM differential** between Left and Right.

Notice something wild on your **JPI EDM-800** during the mag check: when you turn one magneto OFF, RPM drops, **but EGT goes UP!** Why? With two spark plugs firing simultaneously from opposite sides of the combustion chamber, two flame fronts meet in the middle quickly, converting heat into piston push *early* in the power stroke. Shut off one spark plug, and a single flame front takes longer to crawl across the wide 5.25-inch cylinder bore—so the fuel is still burning as the exhaust valve opens, dumping hotter gas past the EGT probe!

*(If a mag drops > 150 RPM or runs rough in Black Square, you fouled a plug during taxi: run up to **2,000–2,200 RPM**, lean until EGT peaks on the EDM-800, hold **30–60 seconds** to thermally vaporize the lead crust, enrich, and retest!)*

### 3. Alternate Air & Before Takeoff Configuration
- **Alternate Air:** Pull **OUT (OPEN)** briefly—confirm slight RPM/MP drop as the engine breathes warmer, unfiltered air from inside the cowling (your backup if impact ice or a bird plugs the main air filter!)—then push **IN (CLOSED)**.
- **Gauges:** Oil Pressure **30–60 PSI**, Oil Temp **≥ 75°F**, CHT **< 380°F**, Suction **4.8–5.2 in. Hg**, Bus **28.0–28.5 V**. Pull back to **1,000 RPM** (verify smooth **600–700 RPM** idle briefly).
- **Before Takeoff:** Controls full & free; **Fuel Selector** on fullest Main Tank; **Tip Tank Transfers OFF**; test **Electric Pitch Trim** & AP disconnect; set **Elevator Trim ~3°–5° nose-up**, **Aileron Trim 0**; **Flaps UP (0°)** (12° optional short/soft field); **Cowl Flaps FULL OPEN**; **Autopilot OFF** (pre-set initial altitude on **KAS 297B** & runway heading bug); cabin & double club doors + storm window **LATCHED**; **Strobes & Landing Light ON**; **Pitot Heat ON** if IMC or < 40°F; **Aux Fuel Pump OFF**.

---

## Chapter 5: Takeoff & Initial Climb — 300 Horses, 4.5-Second Gear & The Cooling Climb

Line up on the centerline and smoothly walk the black throttle vernier to the firewall over three seconds.

- In the **NA A36**, Manifold Pressure leaps to ambient (~29–30 in. Hg at sea level), RPM locks cleanly at **2,700 RPM**, and Fuel Flow climbs to **~27.4 GPH**.
- In the **turbonormalized A36TC**, exhaust gas spins up the turbocharger wheel and the automatic wastegate clamps Manifold Pressure squarely onto the **29.6 in. Hg** redline while Fuel Flow surges to **32–35 GPH**—that extra 5–7 gallons per hour isn't wasted; it acts as liquid **internal cylinder cooling** via the **latent heat of vaporization** of fuel droplets absorbing heat inside the intake ports and chambers!

Your right calf immediately feels the **P-factor** and corkscrewing propwash of 300 horsepower trying to yaw the nose left—feed in smooth right rudder. At **73 KIAS**, give the yoke a firm, deliberate tug (the Bonanza's heavy nose demands a solid pull to break ground!) and pitch to **+10°**. Cross 50 feet at **$V_x$ = 84 KIAS**, confirm positive rate with no usable runway left, and lift the wheel-shaped **Landing Gear Handle UP**.

*Whir-clunk!* Four and a half seconds later, the gear lights blink out. Why is the Bonanza's gear twice as fast as most hydraulic singles? Beechcraft uses a single high-torque 28V electric motor tucked under the front seats driving a direct mechanical gearbox and push-pull rods—zero hydraulic pumps, zero fluid leaks, and near-instant drag cleanup!

Retract flaps (if 12° used) above **85 KIAS**, accelerate past **$V_y$ = 100 KIAS**, and by 500–1,000 ft AGL lower the nose to **110–120 KIAS (Cruise Climb)**.

*Why trade $V_y$ (100 KIAS) for 115–120 KIAS?* Air-cooled engines depend on the pressure differential ($\Delta P$) between the high-pressure upper deck above the cylinders and the low-pressure exit out the open cowl flaps underneath. Dynamic ram pressure scales with the **square** of airspeed ($q = \frac{1}{2}\rho v^2$). Raising climb speed from 100 to 120 KIAS boosts ram cooling pressure by **+44%**! That single 2-degree nose drop gives you a sweeping view over the cowling and knocks 25–40°F right off your hottest rear cylinders—keeping CHTs comfortably below **380–400°F**.

- **Climbing in the NA A36:** Keep **Full Throttle** and **2,700 RPM** (or **2,500 RPM** for quiet neighborhood climbs). Above 5,000 ft, lean smoothly to hold your sea-level takeoff target EGT (~1,300°F) as air thins out.
- **Climbing in the A36TC:** Keep **29.6 in. Hg**, **2,700 RPM** (or **2,500 RPM**), and **FULL RICH (32–35 GPH)** all the way up! Because the turbocharger keeps feeding dense sea-level air into the cylinders up to **~20,000 ft**, pulling mixture back too early in a full-power climb will send CHTs and TIT soaring past **1,650°F**.
- **Oxygen:** Passing **10,000 ft MSL**, pull the **Oxygen Knob ON**! As ambient pressure drops with altitude, the partial pressure of oxygen in your lungs falls in lockstep (Dalton's Law); above 12,500 ft (> 30 min) and 14,000 ft continuously (FAR 91.211), hypoxia quietly erodes judgment long before you feel short of breath. Black Square actively depletes your bottle based on pressure altitude and passenger count—watch that gauge!

---

## Chapter 6: Cruise, The Physics of Leaning & High-Altitude Mastery

Level off at cruise altitude—say 9,000 ft in the NA A36 or FL200 in the turbonormalized A36TC—and let the Bonanza accelerate before touching the power. Close the **Cowl Flaps** and watch airspeed instantly jump 3–5 knots as you seal the belly drag chute. Set **23–25 in. Hg** (or **Full Throttle** above 7,000 ft NA; **27.0–29.6 in. Hg** TC) and **2,300–2,500 RPM**.

Now comes the heart and soul of operating a fuel-injected Continental with a **JPI EDM-800**: **Rich of Peak (ROP) vs. Lean of Peak (LOP)**.

### The Physics of the Combustion Curve (And the "Red Box")
Most pilots assume the hottest exhaust temperature (Peak EGT) means the hottest engine—or that running "lean" automatically burns valves. **Physics says otherwise!**

Inside each cylinder, combustion does not explode instantaneously; a flame front propagates across the chamber at a speed controlled by the fuel-to-air ratio:
1. **Rich of Stoichiometric (~12.5:1 to 13:1 air-fuel ratio, roughly 20–50°F ROP):** Flame speed hits its **absolute maximum**. That blazing-fast flame front finishes burning right as the piston reaches Top Dead Center—spiking **Peak Internal Cylinder Pressure (ICP)** to its highest, most violent stress level and driving **CHT to its peak!** Operating at > 65% power inside this **0°F to +50°F ROP "Red Box"** cooks cylinder heads above 420°F and invites destructive detonation.
2. **Far Rich of Peak (50–100°F ROP):** Extra unburned fuel slows the flame front slightly and absorbs heat by evaporation—safe, fast (**165–174 KTAS** NA / **195–205 KTAS** TC), burning **15.5–17.5 GPH**.
3. **Lean of Peak (20–50°F LOP):** Pull the mixture *past* stoichiometric (~15.5:1 to 16.5:1 air-fuel ratio), and excess oxygen/nitrogen dilutes the fuel droplets, **dramatically slowing the flame front**! Peak pressure drops sharply and shifts safely *after* Top Dead Center. The result feels like magic: **CHTs plunge by 30–50°F** (often sitting in the crisp low 300s!), fuel burn drops 20–25% to **12.0–14.0 GPH**, carbon deposits vanish, and you only trade away ~8–10 knots (**155–165 KTAS** NA / **185–195 KTAS** TC)!

**How to Execute It on the JPI EDM-800 (`LF` Button):**
1. Press **`LF`** (Lean Find) on the EDM-800 and pull **Mixture** smoothly aft (~10–15°F/sec).
2. **For Max-Speed ROP:** The instant the *first* cylinder flashes `PEAK`, enrich smoothly back to **50–100°F Rich of Peak**. Verify **CHT ≤ 380°F** (hard redline **460°F**) and **TIT ≤ 1,600°F** (hard redline **1,650°F**).
3. **For Cool, Long-Range LOP:** Pull smoothly *straight through* peak until the *last* cylinder peaks, then lean another **20–50°F Lean of Peak** (**~12.0–14.0 GPH**). Keep **CHT ≤ 380°F** and **TIT ≤ 1,600°F**.

### Fuel Balancing & Tip Tank Transfers
Burn from your takeoff main tank for **1 hour**, then switch the floor **Fuel Selector** to the opposite main tank and swap every **30–60 minutes** (keep wing imbalance < 15 gal). If flying with **Tip Tanks**, wait until the corresponding main tank is down by at least **15–20 gallons**, flip that side's **Tip Tank Transfer Switch ON** to pump its **15 gallons** inboard, and switch **OFF** as soon as the tip empties!

> **Historical Detour — March 1949 & July 1958: The *Waikiki Beech*, Pat Boling's 7,090-Mile Marathon & The Birth of Tip Tanks**
> Where did the idea of bolting fuel tanks onto a Bonanza's wingtips come from? In January 1949, former wartime "Hump" pilot **Captain William P. "Bill" Odom** took the fourth production Model 35 Bonanza (**N80040**, nicknamed ***Waikiki Beech***), packed it with fuselage tanks and **62-gallon wingtip tanks** (stretching its 40-gallon standard capacity to ~268+ gallons), and flew 2,900 miles from Honolulu to the U.S. mainland—the first light airplane ever to cross from Hawaii.
>
> Two months later, on **March 6–8, 1949**, Odom climbed back into *Waikiki Beech* in Honolulu and didn't shut the engine down until he touched asphalt at **Teterboro, New Jersey**—**5,273 statute miles nonstop** in **36 hours and 1 minute**, averaging 146.3 mph and burning just **272.25 gallons** of fuel! (That very airplane later flew around the world in 1951 with Illinois Congressman Peter F. Mack Jr. as *Friendship Flame* and hangs today in the **Smithsonian National Air and Space Museum**.)
>
> Nine years later, on **July 31–August 1, 1958**, United Airlines Captain **Marion "Pat" Boling** topped even Odom: flying a newly fuel-injected **J35 Bonanza** (`N35U`, the *Philippine Bonanza*), Boling crossed the Pacific nonstop from **Manila, Philippines, to Pendleton, Oregon**—an astonishing **7,090 miles in 45 hours and 43 minutes**! Those epic wingtip-tank flights directly inspired the commercial **Osborne tip tanks** that turned everyday Bonanzas into continent-crossing machines.

### Coupling the KFC 150 Autopilot & Flying Classic No-GPS RNAV
- **Bendix/King KFC 150 + KAS 297B:** Confirm self-test passed, press **`FD`** and **`AP`**. Use **`HDG`** or **`NAV`** laterally (ensure CDI source matches GPS or VLOC). Dial target altitude into the **KAS 297B**, press **`ARM`**, and set **VS** (`ENG`) or tap the KFC 150 **`UP` / `DN`** rocker. Press **`ALT`** to hold altitude, or **`APR`** / **`BC`** for approaches.
- **No-GPS IFR Challenge (KX-155B + KNS-81 RNAV):** Want to fly like a sharp 1980s Bonanza captain? Select the pure-analog stack in the Tablet, tune any **VOR/DME** station in the **KNS-81** (`FRQ`), dial a **Radial (`RAD`)** and **Distance (`DST`)** to invent a phantom RNAV waypoint over any airport or fix within range, select `RNV ENR` / `RNV APR`, and hit **`NAV`** on the **KFC 150**—Black Square's Bonanza Professional tracks KNS-81 RNAV courses straight through the autopilot without a single GPS satellite!

---

## Chapter 7: Descent & Approach — Taming a Slick Airframe With the 154-Knot Speedbrake

Try descending a Bonanza the way you descend a Cessna 172—chop power to idle and point the nose down—and two bad things happen fast. First, the ultra-clean airframe happily shoots past the **167 KIAS** yellow arc ($V_{no}$) toward **$V_{ne}$ = 205 KIAS**! Second, plunging from a blazing 370°F cruise into sub-zero descent air at idle dumps cold airflow across thin aluminum cylinder heads that contract faster than their cast-iron valve guides and steel barrels—**thermal shock cooling** that cracks cylinder heads over time.

> **Historical Detour — The "Forked-Tail" Myth, Aerodynamic Torsion & How the Straight-Tail A36 Was Born**
> Why did the classic V-tail Model 35 Bonanza pick up the grim tabloid nickname "forked-tail doctor killer" in the 1970s? Ironically, an **AOPA Air Safety Foundation** study of 1982–1989 records revealed the V-tail's overall accident rate was actually *slightly lower* than comparable complex singles! The real culprit was pure physics colliding with pilot overconfidence: the Bonanza was so aerodynamically clean that an instrument-unrated pilot who flew into clouds and lost horizon reference could enter a graveyard spiral and blow past $V_{ne}$ in mere seconds.
>
> When pilots yanked back hard at extreme overspeed in turbulence, the V-tail's twin "ruddervators" suffered aerodynamic twisting (torsion) at their stabilizer leading edges. Following an exhaustive 1986–1987 FAA/NASA/Beech Task Force investigation, **FAA Airworthiness Directive 87-20-02** (superseded by **AD 94-20-04**, Beech SB 2188) mandated steel reinforcement cuffs along the V-tail stabilizer roots—virtually eradicating in-flight tail failures.
>
> Meanwhile, Beechcraft had already introduced the conventional straight-tail **Model 33 Debonair** in **1960** (rebranded Bonanza E33 in 1968), and in **1968** stretched that fuselage by **10 inches** with rear double club doors to create the **Model 36 / A36 Bonanza**—curing the short-body Bonanza's narrow aft-CG loading quirks while keeping every knot of Beechcraft speed and crisp control harmony.

### The Physics of the 154-Knot Speedbrake
Plan Top of Descent at **3 NM per 1,000 ft** to lose (500 fpm). Keep **Cowl Flaps CLOSED**, reduce Manifold Pressure smoothly **1–2 in. Hg per minute** down to **18–22 in. Hg** (**2,300–2,500 RPM**), enrich smoothly as air gets denser, keep **CHTs > 280°F** (cooling < 50°F/min), stay **≤ 167 KIAS** in turbulence, and turn **Oxygen OFF** below **10,000 ft MSL**.

Then, when ATC says *"Keep your speed up, then cross the marker at 3,000,"* pull out the Bonanza's trump card: **both the Landing Gear ($V_{lo}/V_{le}$) and Approach Flaps (12°) are certified to 154 KIAS!**

Remember that parasite drag scales with the square of airspeed:

$$D_p = \frac{1}{2} \rho v^2 S C_{D_0}$$

Dropping those huge wheels, wide clamshell doors, and 12° of flap at **150 KIAS** throws a massive drag spike ($C_{D_0}$) into high-dynamic-pressure airflow. Without touching the throttle below **15–17 in. Hg** (keeping your engine warm and happy!), airspeed drops like an anchor right into a rock-steady **110 KIAS** glideslope speed!

### Approach & Pattern Configuration Schedule

| Approach Segment | Manifold Pressure | Prop RPM | Mixture | Gear | Flaps | Cowl Flaps | Target Airspeed |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Initial Arrival / Descent** | 18–22" Hg | 2,300–2,500 | Enrich smoothly | UP | UP (0°) | CLOSED | **155–165 KIAS** (≤ 167 KIAS in bumps) |
| **Pattern Entry / Downwind** | 16–18" Hg | 2,300–2,500 | Full Rich (or Best Power high DA) | UP → **DOWN** (≤ 154) | UP → **12°** (≤ 154) | CLOSED | **120 → 110 KIAS** |
| **Abeam Threshold / FAF (3° GS)** | **15–17" Hg** | 2,300–2,500 | **Full Rich** | **DOWN (3 Green)** | **Approach (12°)** | CLOSED | **110 KIAS** (~500–600 fpm descent) |
| **Base Leg** | 13–15" Hg | 2,500 | **Full Rich** | **DOWN (3 Green)** | **12° → 30°** (≤ 124) | CLOSED | **95 KIAS** |
| **Final Approach** | 12–15" Hg (as req) | **2,700 RPM** *(short final)* | **Full Rich** | **DOWN (3 Green)** | **Full (30°)** | CLOSED | **80–85 KIAS** |
| **Short Final / Threshold** | Smooth → **Idle** | **2,700 RPM** | **Full Rich** | **DOWN (3 Green)** | **Full (30°)** | CLOSED | **75–80 KIAS** → Touch **65–70 KIAS** |

Run your **`GUMPS`** check before the Final Approach Fix or on downwind: **G**as (fullest Main Tank, Tip Transfers OFF, Aux Pump OFF), **U**ndercarriage (**DOWN ≤ 154 KIAS**, **3 GREEN**), **M**ixture (**FULL RICH**; Best Power high-DA NA), **P**rop (**2,500** → **2,700 RPM** on short final), **S**witches (**Landing Light ON**, **Air Conditioning OFF** for go-around climb power, Autopilot OFF, Flaps **12° ≤ 154** → **30° ≤ 124 KIAS**).

---

## Chapter 8: Landing — Forward CG, Ground Effect & Why You Never Fight a Bounce

Turn final at **80–85 KIAS** with **Full Flaps (30°)** and **3 GREEN** verified. Notice how solid and honest the controls feel—even in gusty crosswinds, Bonanza ailerons stay crisp all the way to stall ($V_{s0}$ = **61 KIAS**).

Now look at the **Elevator Trim Wheel**: on the stretched A36, especially when flying solo or two-up with empty rear club seats, that 500-pound Continental IO-550-B sits way out in front of the center of lift. As you slow down on final and dynamic pressure over the horizontal stabilizer drops, you need substantial **nose-up trim (typically 7.5°–12° nose-up)** so your flare feels light and effortless instead of an arm wrestling match.

1. **Cross the threshold at 75–80 KIAS.** Carry 10 extra knots and the low wing's **ground effect** (which suppresses wingtip vortices and slashes induced drag within half a wingspan of the pavement) will float you thousands of feet down the runway.
2. **At 15–20 ft AGL**, ease **Throttle smoothly to IDLE** and gently level off inches above the centerline.
3. **Hold it off** as speed decays from **70 → 65 KIAS**, smoothly adding aft yoke until the stall horn gives a polite chirp and the main wheels kiss the asphalt at **~65–70 KIAS**.
4. **Never Push Forward After a Bounce!** If you arrive fast and bounce, pushing the yoke forward slams the nosewheel down first. Because the nose strut sits ahead of the CG, hitting it pitches the nose violently *upward* into an even higher bounce—a self-amplifying **pilot-induced porpoise** that destroys nosegears and propellers. Hold pitch steady and add a breath of throttle to settle smoothly—or smoothly advance **Full Power**, pitch level, retract flaps to **12°**, gear **UP**, and **GO AROUND!**
5. Let the nosewheel settle naturally below ~55 KIAS, brake symmetrically, and **keep your hands off the Flap and Gear handles** until completely clear of the runway!

> **Historical Detour — Marian Rice Hart (Age 74) & Matt Guthmiller (Age 19): Seven Decades of Crossing Oceans**
> Few airplanes inspire loyalty across generations like the Bonanza. Consider **Marian Rice Hart**, born in 1891—the first woman to graduate from MIT in chemical engineering and author of a U.S. Navy WWII navigation textbook. She learned to fly at age 54, bought a **Beechcraft N35 Bonanza** in July 1961, and in **1966—at age 74—flew it solo across the Atlantic Ocean**. She went on to complete **seven solo trans-Atlantic crossings**, flying her Bonanza over every continent except Antarctica until age 87! (Her N35 is preserved today at the **Pima Air & Space Museum**.)
>
> Nearly half a century later, at the opposite end of the calendar, 19-year-old MIT student **Matt Guthmiller** departed El Cajon, California, on **May 31, 2014**, in a **1981 A36 Bonanza**, logging **30,500 miles** across 15 countries in 44 days to set a Guinness World Record as the youngest person ever to fly solo around the world. Whether piloted at 19 or 87, a well-managed Bonanza just keeps crossing horizons.

---

## Chapter 9: After Landing, Turbo Spool-Down & The Diagnostic Cutoff

Clear the hold-short line, stop briefly if needed, and clean up carefully: **Flaps UP (0°)** (look directly at the flap switch—never grab the gear handle by muscle memory!), **Cowl Flaps FULL OPEN**, **Lean Mixture aggressively** for taxi (no plug fouling on the way to the FBO!), **Pitot Heat / Strobes / Landing Light OFF**, **Taxi Light ON**, **Transponder STBY**, and neutral trim.

### Why Two Minutes at 1,000 RPM Saves a Turbocharger
Park on the ramp, set the **Parking Brake**, and resist the urge to immediately yank the red knob. Let the Continental idle at **1,000 RPM** with **Cowl Flaps OPEN** for **2–3 minutes** until **CHTs settle below 300°F** and Oil Temp stabilizes.

In the **turbonormalized A36TC**, this cool-down isn't optional—it's metallurgical survival. The turbocharger turbine spins on a microscopic film of pressurized engine oil directly beside 1,400°F+ exhaust gases. Shut the engine down hot, oil flow stops instantly, and heat conducts from the turbine housing into the stagnant oil trapped inside the center bearing—**coking (baking) oil into abrasive carbon grit** that grinds the bearings to dust on future flights! Two to three minutes at ≤ 1,000 RPM lets fresh oil carry away the residual heat and brings TIT down to idle minimum.

### Final Shutdown & Securing
1. Shed loads: **Air Conditioning / Blower OFF**, **Avionics Master OFF**, **Taxi / Nav / Interior Lights OFF** (keep **Beacon ON** until the prop stops).
2. **Live-Mag Safety Check:** Click Magneto key briefly to **`OFF`** and immediately back to **`BOTH`** at idle—confirm the engine stumbles cleanly (proves the P-leads ground the magnetos so nobody gets hurt moving the prop later!).
3. **Idle Cut-Off Check:** Pull **Mixture** smoothly to **IDLE CUT-OFF**. Watch the tachometer for a brief **25–50 RPM rise** right before the engine quits—that tiny bump happens as the slightly rich idle mixture briefly passes through stoichiometric peak power on its way to zero fuel, confirming healthy idle-mixture calibration!
4. Once the three Hartzell blades stop completely: **Magnetos OFF**, **Beacon OFF**, **`ALT` / `STBY ALT` / `BAT` Masters OFF**, **Fuel Selector OFF** (optional per SOP), **Oxygen OFF**, **Cowl Flaps CLOSED** (keeps rain and nesting sparrows out overnight—remember to open them next flight!), and install **chocks, pitot cover, engine plugs, and control lock** on the Bonanza Pro Tablet.

Step down onto the tarmac, glance back at those flush rivets and clamshell gear doors, and listen to the faint ticking of cooling aluminum under the cowling. Seventy-nine years after Vern Carstens lifted the first prototype off Wichita's runway, you've just flown one of the cleanest, smartest mechanical machines ever bolted together.

---

## Pocket Reference: All the Numbers on One Napkin

### Power Settings & Configuration Schedule

| Flight Phase | Manifold Pressure (A36 NA / A36TC) | Prop RPM | Mixture / Fuel Flow | Cowl Flaps | Aux Fuel Pump | Target Airspeed / Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Idle / Warm-Up / Taxi** | ~10–13" Hg | **1,000** | **Lean aggressively** | **OPEN** | OFF | Oil Temp ≥ 75°F before >1,700 RPM |
| **Run-Up** | ~17–19" Hg | **1,700** | Full Rich *(lean high DA NA)* | **OPEN** | OFF | Mag drop ≤ 150 RPM (diff ≤ 50); prop 3× |
| **Takeoff** | **Full** (~29–30" NA / **29.6" TC**) | **2,700** | **Full Rich** (~27.4 NA / **32–35 GPH TC**) | **OPEN** | OFF | Rotate **73 KIAS**, 50 ft **84 KIAS** |
| **Climb ($V_y$ / Cruise Climb)** | **Full** (**29.6" TC**) | **2,700** (or **2,500**) | Full Rich *(lean >5k' NA; Full Rich TC)* | **OPEN** | OFF | $V_y$ **100 KIAS**; Cruise Climb **110–120 KIAS** |
| **High-Speed Cruise (ROP)** | 23–25" or WOT (NA) / **27–29.6"** (TC) | **2,500** | **50–100°F ROP** (~15.5–17.5 GPH) | **CLOSED** | OFF | **165–174 KTAS** (NA) / **195–205 KTAS** (TC) |
| **Economy Cruise (LOP)** | WOT (NA ≥ 7k') / **27–29.6"** (TC) | **2,300–2,500** | **20–50°F LOP** (~12.0–14.0 GPH) | **CLOSED** | OFF | **155–165 KTAS** (NA) / **185–195 KTAS** (TC) |
| **Enroute Descent** | **18–22" Hg** (reduce 1–2"/min) | **2,300–2,500** | Enrich smoothly | **CLOSED** | OFF | **155–165 KIAS** (≤ 167 in turbulence) |
| **Approach / Downwind** | **15–17" Hg** | **2,300–2,500** | **Full Rich** | **CLOSED** | OFF | ≤ **154 KIAS** → Gear **DOWN** + Flaps **12°** → **110 KIAS** |
| **Final / Touchdown** | 12–15" Hg → **Idle** | **2,700** *(short final)* | **Full Rich** | **CLOSED** | OFF | **80–85 KIAS** (Flaps 30°) → Touch **65–70 KIAS** |
| **Cool-Down / Shutdown** | Idle | **1,000** (2–3 min) | Lean taxi → **IDLE CUT-OFF** | **OPEN** | OFF | CHT < 300°F; mandatory TC turbo spool-down |

### Airspeed Limitations (KIAS & MPH)

| Speed / Limit | KIAS (Primary ASI) | MPH (Approx.) | Notes |
|:--- |:--- |:--- |:--- |
| **$V_{ne}$ (Never Exceed)** | **205 KIAS** | 236 MPH | Red radial line — absolute structural limit |
| **$V_{no}$ (Max Structural Cruise)** | **167 KIAS** | 192 MPH | Top of green arc / start of yellow caution arc |
| **$V_{lo}$ / $V_{le}$ (Max Gear Operate/Extend)** | **154 KIAS** | 177 MPH | High speedbrake utility for rapid descent/slowing |
| **$V_{fe}$ Approach Flaps (12°)** | **154 KIAS** | 177 MPH | White triangle mark on ASI (matches $V_{lo}$!) |
| **$V_a$ (Design Maneuvering Speed)** | **141 KIAS** | 162 MPH | At 3,650 lbs MTOW (decreases at lighter weights) |
| **$V_{fe}$ Full Flaps (30°)** | **124 KIAS** | 143 MPH | Top of white arc |
| **$V_g$ (Best Glide, Clean)** | **110 KIAS** | 127 MPH | ~10:1 glide ratio clean (prop pulled back to low RPM) |
| **$V_y$ (Best Rate of Climb)** | **100 KIAS** | 115 MPH | Use **110–120 KIAS** cruise climb for cylinder cooling |
| **$V_x$ (Best Angle of Climb)** | **84 KIAS** | 97 MPH | 50 ft obstacle clearance speed |
| **$V_r$ (Rotation Speed)** | **73 KIAS** | 84 MPH | Normal flaps-UP takeoff |
| **$V_{s1}$ (Stall, Clean)** | **68 KIAS** | 78 MPH | Bottom of green arc at 3,650 lbs |
| **$V_{s0}$ (Stall, Full Flaps & Gear)** | **61 KIAS** | 70 MPH | Bottom of white arc at 3,650 lbs |

### Engine & Systems Operating Limits (IO-550-B & Turbonormalized A36TC)

| Parameter | Minimum | Normal Operating | Maximum Limit (Redline) |
|:--- |:--- |:--- |:--- |
| **Engine Speed (RPM)** | 600–700 (idle) | 2,100 – 2,500 (cruise) | **2,700 RPM** |
| **Manifold Pressure (NA / TC)** | — | 15 – 25" Hg (NA) / 22 – 29.6" Hg (TC) | Ambient (NA) / **29.6" Hg** (Black Square A36TC) *(36.0" factory TSIO-520-UB)* |
| **Cylinder Head Temp (CHT)** | 200°F (warm-up) | **300°F – 380°F** *(target ≤ 380°F)* | **460°F (238°C)** *(avoid > 400°F)* |
| **Exhaust Gas Temp (EGT)** | — | 1,300°F – 1,550°F (use EDM-800 Lean Find) | Avoid **0–50°F ROP** at > 65% power ("Red Box") |
| **Turbine Inlet Temp (TIT, TC)** | — | 1,450°F – 1,600°F | **1,650°F (900°C)** |
| **Oil Temperature** | **75°F (24°C)** (run-up/takeoff) | **160°F – 200°F** (71°C – 93°C) | **240°F (116°C)** |
| **Oil Pressure** | **10 PSI** (idle) / **30 PSI** (flight) | **30 – 60 PSI** | **100 PSI** (cold start max) |
| **Fuel Flow (Takeoff)** | 24.0 GPH (min NA SL) | **27.4 GPH** (NA) / **32–35 GPH** (TC) | Per POH altitude / boost schedule |
| **Electrical System (28V DC)** | **24.0 V** (battery) | **28.0 – 28.5 V** (100A Main / 20A Stby Alt) | 30.0 V (overvoltage trip) |
| **Gyro Vacuum / Suction** | **4.5" Hg** | **4.8 – 5.2" Hg** | **5.5" Hg** |
| **Fuel Capacity (Usable)** | — | **74 US Gal** (37 gal/wing, 80 total) | **104 US Gal** w/ Black Square Tip Tanks (+30 gal) |
| **Oxygen System (A36TC)** | 400 PSI min usable | 1,500 – 1,850 PSI (full bottle) | Mandatory > 12,500 ft (>30 min) & > 14,000 ft always |
