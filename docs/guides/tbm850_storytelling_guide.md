# "Wait—You Unlocked 150 Horsepower With the *Flap* Switch?"
### The Physics, Quirks, and Transatlantic History of Flying the Socata/Daher TBM 850 (Black Square, MSFS 2020 / 2024)

> *There is a big difference between memorizing a turbine checklist and knowing what is happening three feet ahead of your toes at 38,000 RPM and 800 degrees Celsius. The TBM 850 doesn't care how briskly you flip switches. It cares about compressor mass flow, Newton's first law, gearbox shear stress, and whether you remembered who the torque limiter is right now.*

---

## Prologue: A Texas Speed Freak, a French Rocket, and a Name That Stuck

Before you climb the airstair into the cabin, walk around the nose on the tarmac for thirty seconds and just *look* at this airplane.

At first glance, the **Socata/Daher TBM 850** looks impossibly sleek—like someone took a business jet, shrank it down to six seats, and bolted a gleaming **91-inch, four-bladed Hartzell propeller** onto the nose. Wait a second! Walk up to the wing and crouch down under the belly. Look at two weird things right away.

First, look at the **main landing gear legs**. They go straight down into the wheel hubs like rigid stilts—no cushioned "trailing-link" lever arms like you see on a King Air or a Citation. Why on earth would a two-and-a-half-million-dollar turbine speedster skip cushy trailing-link struts? Because **trailing-link gear eats wing space**, and Socata's engineers wanted every last cubic inch inside those slender wings filled with **290.6 US gallons of Jet-A**! Every design decision on this airplane trades softness for speed and range.

Second, walk along the trailing edge of the wing. Almost the *entire* back edge of the wing is one gigantic double-slotted Fowler flap—leaving barely a sliver of outboard wingtip for tiny ailerons! How does this thing roll crisply at 80 knots on final? Look right on top of the wing skin, about two-thirds of the way out: **roll spoilers**, mechanically linked to the ailerons. When you bank left, the left aileron goes up *and* a hinged spoiler pops up out of the left wing's top surface to dump lift and snap the wing down.

Where did a French single-engine turboprop get a wing like *that*? From a wild marriage between Kerrville, Texas, and the foothills of the French Pyrenees.

> **Historical Detour — The Texas-to-Pyrenees Speed Marriage (`TB` + `M`):**
> In the early 1980s, legendary American aerodynamicist **Roy LoPresti**—former Air Force fighter pilot, Grumman engineer, and patron saint of slippery airplanes—led a clean-sheet project at **Mooney Aircraft** in Texas called the **Mooney 301** (named after its projected top speed of 301 mph, or 262 knots). First flown on **April 7, 1983**, the lone 301 prototype packed a 360-hp Lycoming TIO-540 piston engine into a pressurized six-seat fuselage with a low-drag NASA laminar-flow wing, 90%-span double-slotted Fowler flaps, and upper-wing roll spoilers. Then corporate chaos hit: Mooney's parent company divested it in 1984 to a French-led consortium headed by Paris Mooney dealer **Alec Couvelaire** and **Armand Rivard**. They looked at the 301 and said two things: *"It's 200 pounds too heavy—and 262 knots isn't fast enough. We want **300 knots**."*
>
> Couvelaire brokered a joint venture between Mooney and **SOCATA** (the light-aircraft arm of French aerospace giant Aérospatiale, based in **Tarbes**, France). In December 1986, Socata chief designer **Denis Le-Grand** began scaling up the concept around a Pratt & Whitney Canada **PT6A-64** turboprop. Prototype **F-WTBM** lifted off on **July 14, 1988 — Bastille Day** — birthing the **TBM 700**, the world's first high-performance pressurized single-engine turboprop. Cash-strapped Mooney withdrew from the joint venture in May 1991 without ever building a single production aircraft. Yet Socata kept the initials forever: **TB** for **Tarbes**, **M** for **Mooney**. After 324 TBM 700s rolled off the line, Socata bolted on a much bigger Pratt & Whitney **PT6A-66D** in 2006—certificated as the **TBM 700N** and marketed to the world as the **TBM 850** (338 built through 2013, before evolving into the TBM 900/930/960 family).

Walk around the nose one last time. Notice the big rectangular chin scoop under the spinner, and the pair of swept-back stainless-steel exhaust stacks jutting out *right behind the propeller*, far ahead of the firewall. Wait—why are the exhaust pipes at the *front* of the engine, right next to the prop?

Because the engine inside that cowling is bolted in **backward**. And that is where our physics story really begins.

---

## Chapter 0: Getting Your Bearings in the Black Square Cockpit

Climb up the rear airstair (or hop straight through the optional left-side pilot door—both open cleanly in the **Black Square TBM 850**!) and settle into the left seat.

Look across the panel. Unlike the later 2008–2013 TBM 850s that went all-glass with the Garmin G1000, the **Black Square TBM 850** faithfully recreates the **2006–2007 analog/CRT flight deck**: a pair of glowing **Bendix/King EFS 40** CRT displays (EADI and EHSI) framed by custom-physics analog gauges with real needle bounce, stiction, and coupled-oscillator gyro precession. Beneath the skin sits one of the deepest systems simulations ever built for MSFS 2020 and 2024: custom PT6A thermodynamics (hot starts, secondary injector light-off, inertial separator penalties, compressor surges, torque-limiter bypass), **15 electrical buses** with **85+ pullable circuit breakers**, **95+ persistent/schedulable failures**, full **260-parameter state saving**, and a **Tablet Interface** with live visualizers for the turbine core, electrical bus schematic, and pressurized cabin (complete with an **Ear Discomfort Index**!).

Before we flip a switch, notice the **single most important operating rule** in this cockpit:
- Your Airspeed Indicator reads in **Knots Indicated Airspeed (KIAS)**, guarded by a red-and-white **barber pole** that starts at **$V_{MO} = 266\text{ KIAS}$** down low and creeps downward above ~22,000 ft as Mach effects ($M_{MO} \approx 0.55$) close in.
- Even more importantly, your **engine limits are alive**. Down low, you are **torque-limited** (**100.0% TRQ** with the limiter on, up to **121.4% TRQ** in `850` Mode). Up high in thin, warm air, you become **ITT-limited** (**840°C** max continuous) or **$N_g$-limited** (**104.0%** max continuous). And when you click the flap switch into `850` Mode, **the mechanical safety net disappears**—*you* become the torque limiter.

A few crucial Black Square hardware and cockpit tips before we touch a lever:
- **Hot-Swap Your Era of Flying:** Open the **Tablet** to hot-swap between **Single or Dual Garmin GTN 750 / GTNxi 750** (PMS50 or TDS), **GNS 530W + GNS 430W**, or **pure 1990s steam-gauge IFR** with Dual **Bendix/King KX-155B** radios and a working **Bendix/King KNS-80 RNAV** (which synthesizes phantom waypoints by triangulating radial and distance from a real VOR/DME!).
- **The 15% Flight-Idle Gate (Beta/Reverse Hardware Setup):** In a real turboprop, accidentally dragging the power lever into Beta in flight turns the spinning 91-inch propeller into a brick wall—instantly pitching the nose down and stalling the tail. Black Square models this physical **in-flight Beta lockout**: airborne, your throttle is mechanically capped at **Flight Idle (~15% MSFS throttle axis)**. On the ground, dipping below Flight Idle enters **Beta** (taxi speed control) and then **Reverse Thrust**.
  - *Standard throttles:* Bind MSFS **`Toggle Throttle Reverse Thrust`** (or **`Hold Throttle Reverse Thrust`**) to cross the Flight Idle gate on the ground.
  - *Dual-detent quadrants (Honeycomb Bravo, TQ6+, etc.):* Set an axis curve (or SPAD.neXt / AxisAndOhs mapping) putting your physical idle detent at **+15% throttle**. Then pulling to the detent in the flare lands cleanly at Flight Idle, and pulling through the detent on touchdown slides straight into Beta and Reverse with zero awkward "nudge" needed!
- **Yokes, Headphones & Walkaround Traps:** Click the yoke shaft base to hide the yokes; click the side-wall **headphone jack** for realistic headset quieting; and use the Tablet's **custom GPU** anywhere on Earth—no buggy airport ground-service truck required. Above all, **remove the engine inlet covers** before cranking—leaving a foam plug in the belly scoop is the fastest way in aviation to turn a PT6A into a blast furnace!

---

## Chapter 1: Cold & Dark — Plumbing, Safety Bars, and the Physics of Not Roasting Your Turbine

Before you wake up a single electron, check the physical state of the machine.

### Walkaround, Payload & Mechanical Sanity
1. **Covers & Chocks:** Confirm **Engine Intake Covers**, **Exhaust Covers**, **Pitot Covers**, and **Wheel Chocks** are removed (leave chocks until taxi if you like, but *never* leave intake covers in!). Verify the nose/aft baggage doors, airstair cabin door (ladder stowed), and pilot door are **CLOSED & LOCKED**.
2. **Weights, Fuel & Oxygen:**
   - Keep takeoff weight within **MTOW (7,394 lb)** (max ramp **7,430 lb**, max landing **7,024 lb**, typical empty **4,698 lb**).
   - Load Jet-A evenly in Left and Right wing tanks (**290.6 US gal total / 281.6 US gal usable**, or **1,858 lb usable**), imbalance well under **15 US gal (57 L / ~100 lb)**.
   - Check the **Oxygen Cylinder** pressure: verify **> 1,000 PSI** (refill to ~1,800 PSI on the Tablet). Black Square actually calculates biological oxygen burn based on **cabin pressure altitude, passenger headcount, and occupant weight**!
3. **Pedestal & Safety Levers:**
   - **Parking Brake:** **SET**.
   - **Landing Gear Lever:** **DOWN**.
   - **Power Lever:** **FLIGHT IDLE** (resting against the gate, not in Reverse).
   - **Propeller Lever:** **FULL FORWARD** (2,000 RPM / Fine Pitch).
   - **Condition Lever:** **CUT-OFF** (full aft).
   - **Manual Override (`MOR`) Lever:** **FULL AFT (OFF)** and guarded. *(What does this ominous red-guarded lever do? Normally, the hydropneumatic Fuel Control Unit meters fuel using pneumatic reference air called $P_y$. If a $P_y$ line ever snaps in flight, the FCU thinks you yanked the throttle to idle and rolls the engine back to flight idle! Pushing `MOR` forward physically bypasses the pneumatic governor and meters fuel straight by hand. Leave it forward on the ground, though, and you'll flood the burner can with raw Jet-A during start.)*
   - **Flap Switch:** **UP** (confirm *not* in `850`!).
   - **Fuel Tank Selector:** **LEFT** or **RIGHT** (pick the slightly fuller tank; not `OFF`).
   - **Bleed Air:** **OFF** (keeps compressor air inside the engine during start so the hot section runs cooler).
   - **Pressurization `DUMP` Switch:** **NORMAL** (red guard closed).
   - **Inertial Separator (`INERT SEP`):** **ON**.

Wait a second—**how does an "inertial separator" clean intake air without a paper filter?**
Pure **Newton's First Law** ($\vec{F} = m\vec{a}$)! You can't put a fine mesh screen in front of a jet engine sucking dozens of pounds of air per second—freezing rain would turn a screen into a solid ice wall in three seconds and choke the engine dead. Instead, when you flip **`INERT SEP` ON**, a motorized vane drops into the belly duct and forces the airflow to make an abrupt, hairpin S-turn to reach the compressor, while opening a straight-through bypass door out the bottom of the cowling. Lightweight air molecules have almost zero momentum—they whip right around the sharp corner into the engine. Heavy pebbles, sand grains, hailstones, and supercooled water droplets have far too much **inertia** to make the turn—they fly straight down the chute and shoot harmlessly overboard! You pay a small price for that aerodynamic kink (~10–15°C warmer ITT and a few percent less torque), which is why you keep `INERT SEP` **ON** for all ground ops, takeoff, icing, and landing, and turn it **OFF** in clean cruise air.

### Waking Up the Fifteen Buses
Look up at the overhead panel and notice a big white metal bar sitting across the top switches: the **Crash Lever**. That single mechanical lever is pure French ergonomic brilliance—in an emergency evacuation, one downward slap knocks the Battery, GPU, Main Generator, and Standby Alternator offline simultaneously.

1. **Overhead Pre-Check:** Verify Starter **OFF**, Ignition **AUTO** (or OFF until start), `AUX BP` **OFF**, Avionics Master **OFF**, De-Ice **OFF**, exterior lights **OFF**. Scan the right-wall panel to verify all **85+ circuit breakers** are **IN**.
2. **Crash Lever:** Lift **UP**.
3. **Connect GPU:** Click the **GPU** on the Tablet (recommended whenever available!).
4. **Source Selector:** Select **GPU** (reads **28.0 V**) or **BAT** (must read **≥ 24.0 V**!).
   - *Why never attempt a battery start below 24.0 V?* Because in a turbine engine, **battery voltage equals cooling air**! A tired battery spins the gas generator sluggishly (stuck around 10–11% $N_g$ instead of briskly reaching 14–16%). Remember: Jet-A burns at ~2,000°C in the flame core. The only reason the metal turbine blades survive at ~750°C is that **roughly three-quarters of the compressor air isn't even used for combustion—it wraps around the flame as a cooling jacket!** Less voltage → slower $N_g$ → less cooling air → instant, blade-melting **hot start**.
5. **Generator Switch:** **MAIN** (arms the 300-amp starter-generator).
6. **Annunciator Test:** Press **TEST** — verify every warning/caution bulb lights and tones sound.
7. **Fuel Auto-Sequencer & Pressure Check:**
   - Verify Left & Right fuel quantities match your plan.
   - Set **Auto Fuel Selector** to **AUTO** (`AUTO SEL` caution goes out). Tap **SHIFT** momentarily to watch the active tank toggle to the opposite wing, verifying the motorized valve works.
   - Flip **Aux Boost Pump (`AUX BP`)** **ON** briefly: confirm `AUX BP ON` lights up, `FUEL PRESS` warning goes out, and Fuel Pressure sits cleanly in **10–50 PSI**. Return `AUX BP` to **AUTO** (or leave **ON** for start).
8. **Oxygen Master:** **ON** (`OXYGEN` amber caution goes out).
9. **Lights:** **NAV** ON (keep **STROBE** OFF on the ramp so you don't blind line crew—and wait until you see Black Square's voltage-dimming cockpit lights react as the starter pulls 500+ amps!).

---

## Chapter 2: Waking the Back-to-Front Engine (Thermodynamics at 38,000 RPM)

Pause with your hand hovering over the overhead **Starter** switch and open the Tablet's **Live Engine Visualizer** so you can watch the engineering magic sitting ahead of the firewall.

The **Pratt & Whitney Canada PT6A-66D** is a **reverse-flow, free-turbine** turboprop. Air enters the belly chin scoop, travels all the way to the *rear* of the engine near the firewall, gets compressed forward through **four axial stages plus one centrifugal impeller**, reverses 180 degrees into an annular reverse-flow combustion chamber where 14 fuel nozzles spray atomized Jet-A, reverses *again* through the single-stage **gas-generator turbine ($N_g$)** (spinning up to ~38,000+ RPM to drive the compressor and accessories), and finally rushes forward through a **two-stage free power turbine ($N_p$)** that drives a two-stage planetary reduction gearbox turning your Hartzell prop at **2,000 RPM**—before dumping exhaust out those twin side pipes right behind the spinner!

Stop and marvel at the word **"free"**: there is **zero mechanical shaft connecting the gas generator to the propeller!** The only thing turning that 91-inch aluminum propeller is a hurricane of hot gas blowing across the free power turbine blades. That is why the starter motor *only* has to spin the lightweight gas generator core—not a heavy frozen propeller—and why you can walk up to a parked PT6 and spin the prop easily by hand while the core sits completely still!

> **Historical Detour — The Back-to-Front Engine That Nearly Won the Indy 500:**
> In **1958**, a tiny team of engineers at Pratt & Whitney Canada in Longueuil, Quebec—led by a shoestring budget of just a quarter-million dollars—sketched a wild 500-shp turboprop mounted literally backward so the heavy reduction gearbox sat right behind the prop and mechanics could unbolt the front power section in the field to inspect the hot section without pulling the whole engine. The **PT6** first flew on **May 30, 1961**, bolted onto the nose of a modified twin-engine Beech 18 testbed! Since then, over **51,000 PT6 engines** have logged more than **400 million flight hours**, achieving an almost mythical reliability record: an in-flight shutdown rate of **1 per 651,126 flight hours** (2016 fleet data).
>
> Even wilder: in **1967**, Andy Granatelli stuffed a 550-hp **ST6** derivative of the PT6 into the **STP-Paxton Turbocar** at the **Indianapolis 500**. Driven by Parnelli Jones, the eerie, whisper-quiet "whooshmobile" lapped the entire field and led 171 of 200 laps—until a humble six-dollar transmission bearing failed with just **three laps remaining**! That same bulletproof, backward-breathing architecture is waiting beneath your cowling right now.

### The Start Sequence — Eyes Locked on Four Gauges
1. **Check Residual ITT:** If the engine was just shut down, ITT must be **below 100°C** (mandatory **< 99°C** at high density altitudes; **< 150°C** absolute sea-level ceiling). If it's hotter than that, **dry motor** first: Ignition **OFF**, Condition Lever **CUT-OFF**, Starter **ON** for 15–20 seconds until cool compressor air flushes ITT below 100°C, then Starter **OFF**.
2. **Prop Area:** Visually verify **CLEAR**.
3. **Aux Boost Pump (`AUX BP`):** **ON** (verify 10–50 PSI fuel pressure).
4. **Ignition:** **AUTO** (fires the high-energy spark igniters automatically during start).
5. **Starter:** Switch **ON** (respect starter duty cycle: max 20–30 seconds ON, 60 seconds cool-down). Watch the voltage dip as the starter-generator bites in.
6. **Wait for $N_g \ge 13\%$:** Do *not* get impatient! Wait until **$N_g$ reaches at least 13% and stabilizes** (14–16% on GPU buys you a gloriously cool start). Confirm **Oil Pressure** stirs off zero.
7. **Introduce Fuel — Condition Lever to `LO IDLE`:** Move smoothly from **CUT-OFF** to **LO IDLE** (first detent).
8. **Watch the Two-Stage Light-Off:**
   - Within **10 seconds**, the primary fuel nozzles light with a deep, hollow *whoosh*, and **ITT** climbs briskly (normal peak **700–820°C**).
   - Around **25–35% $N_g$**, the fuel flow divider cracks open the **secondary fuel injector ring**—you'll actually *hear* and *see* that secondary kick on Black Square's gauges and engine visualizer as $N_g$ accelerates strongly!
   - **Know Your Abort Triggers Cold:** Immediately yank Condition Lever back to **CUT-OFF** (leaving Starter **ON** for 15 seconds to blow cool air through the hot section, then Starter **OFF**) if:
     - **No ITT rise within 10 seconds** (raw Jet-A is pooling in the burner can—if it lights late, it explodes into a torching tailpipe fire!);
     - **ITT rockets past 850–900°C** racing toward the **1,000°C (5-second max)** limit (gauge redline **1,090°C**);
     - **$N_g$ hangs below 50%** while ITT keeps rising (a **hung start**).
9. **Self-Sustaining at 52% $N_g$:**
   - At **52% $N_g$**, turn **Starter OFF** (verify `STARTER` and `IGNITION` extinguish).
   - Confirm stable **LO IDLE (~52% $N_g$)**, ITT settling down to **550–650°C**, Oil Pressure solidly **≥ 60 PSI**, and Propeller **$N_p$** unfeathering smoothly to **~1,100–1,300 RPM**.
10. **Advance to `HI IDLE`:** Once Oil Pressure is green (**60–135 PSI**), push the Condition Lever smoothly to **HI IDLE (~70% $N_g$)**!
    - *Why immediately jump to `HI IDLE`?* On the TBM 850, **`LO IDLE` is strictly for start stabilization and pre-shutdown cool-down**. At `LO IDLE`, the starter-generator struggles under heavy avionics/AC loads, the prop can linger in the **450–1,100 RPM yellow resonance band** (where aerodynamic blade harmonics stress the hubs), and spool-up lag if you needed instant thrust would feel eternal. From taxi through touchdown, your Condition Lever lives in **`HI IDLE`**.

---

## Chapter 3: After Start, Avionics Setup & Steering With Blade Pitch (Beta!)

### Bringing the Cockpit Alive
1. **Disconnect GPU & Verify Generator:** Switch Source from **GPU** to **BAT**, then disconnect the GPU on the Tablet. Confirm `MAIN GEN` is extinguished and Bus Voltage holds steady at **28.0–28.5 V** as battery charging current tapers down.
2. **Fuel Automation:**
   - Switch **`AUX BP`** from **ON** to **AUTO** (the mechanical engine-driven pump now runs the show at 10–50 PSI; the electric pump waits automatically in reserve).
   - Confirm **Auto Fuel Selector** is **AUTO**. Notice a clever Socata touch: on the ground, the sequencer switches tanks every **~1 minute 15 seconds** so you prove *both* wing feed lines work before lifting off; once airborne, the squat switch lengthens the cycle to every **10 minutes**!
3. **Avionics & EFIS:**
   - Set **AP/TRIMS** to **TRIM ONLY** (or OFF until run-up test); switch **Radio/Avionics Master ON**.
   - Watch the **EFS 40** EADI and EHSI warm up, confirm the **KA 51B** remote compass synchroscope centers, and load your flight plan into your hot-swapped GPS (GTN 750 / GNS 530) or dial your VOR/DME phantom waypoints into the **KNS-80 RNAV**.
   - Set local QNH on both the Honeywell AM-250 and copilot altimeters, dial your initial cleared altitude into the **KAS 297B** and press **`ARM`**, and set **GTX 327** to **GND/STBY**.
   - Switch the **Bendix RDR 1150XL Weather Radar** to **STBY** (warm-up only—never radiate `WX` microwaves across the ramp into the fuel truck guy!).
4. **Pressurization & Bleed Air:**
   - Set **Bleed Air** to **AUTO**. Wait—why does the TBM 850 have **both `AUTO` and `HI`** bleed positions when the older TBM 700 only had one? Physics! A PT6A-66D has two bleed taps: **`AUTO`** taps mid-compressor **P2.5** air (lower pressure, cooler, less work stolen from the core → lower ITT and better fuel economy!), while **`HI`** taps final-stage **P3.0** air for maximum cabin heat on sub-zero mornings or peak high-altitude airflow, at the price of hotter ITT and ~2–4% less torque. Leave it in **`AUTO`** for normal ops.
   - Dial **Cruise Altitude + 500 ft** on the pressurization controller (e.g., `28,500` for FL280, yielding an ~8,000-ft cabin; at FL310 max ceiling, cabin peaks at **9,350 ft** at **6.2 psid**), with Cabin Rate at **12 o'clock** (~500 fpm).

### Taxiing in Beta — Don't Cook Your Brakes!
Flip **TAXI** lights **ON**, verify **`INERT SEP` ON**, release the **Parking Brake**, and test the toe brakes as she rolls.

Whoa—feel how eagerly she wants to gallop down the taxiway! Even at Flight Idle, a PT6A spinning at **70% $N_g$ (HI IDLE)** pushes plenty of residual forward thrust. If you try to hold taxi speed by riding your toe brakes like a Cessna 172, you will bake the TBM's compact main brake discs in three minutes flat.

Instead, use the magic of **Beta Range**:
- Above Flight Idle (**Alpha Range**), your Propeller Governor automatically adjusts blade pitch to hold **2,000 RPM** while your Power Lever controls fuel flow.
- Pull aft across the **Flight Idle gate** into **Beta Range**, and the Power Lever takes **direct mechanical command of blade angle ($\beta$)** via the Beta feedback ring! As you ease aft, the four Hartzell blades flatten toward **0°** (zero thrust—actually creating gentle aerodynamic drag!) and then slightly negative pitch. You can creep down the taxiway at a walking pace with your feet completely off the brakes—just listen to the crisp, throaty *whump-whump* as the blades slice flat through the air!

---

## Chapter 4: Run-Up & Before Takeoff — Taming 700 Horsepower Before You Release It

Stop at the run-up pad, set the **Parking Brake**, and keep **`INERT SEP` ON**.

1. **Flight Controls & Spoilers:** Sweep the yoke full left and right—glance out the window and watch the upper-wing **roll spoilers** pop up on the up-aileron wing! Check elevator and rudder full and free.
2. **KFC 325 Autopilot & Trim Test:**
   - Switch **AP/TRIMS** to **AP ON**.
   - Press **`TEST`** on the **KMC 321** mode controller: verify all annunciators cycle, disconnect tone chimes, and no `AP FAIL` stays lit. Test electric yoke trim, then press the red yoke **AP DISC** button to verify crisp disconnect.
3. **Takeoff Trims:**
   - **Elevator Trim:** Inside the green **TO** band.
   - **Aileron Trim:** Neutral (**0**).
   - **Rudder Trim:** Set **right rudder trim** to the green **TO** mark (or *just shy* of the mark—real-world TBM chief pilots trim a hair shy of full TO so when you click the Yaw Damper on after liftoff, the nose doesn't lurch sideways!).
4. **Flaps — Check the *Indicator*, Not Just the Lever:**
   - Move the Flap Switch to **`TO` (10°)** and visually confirm the **flap position gauge** reads **`TO`**. (Never accidentally bump past `TO` to `LDG` 34°—and *never* touch `850` on the ground!)
5. **Thermal, Fuel & Ice Checks:**
   - **Oil Temp:** Must be **≥ +10°C** (solidly in the green arc; normal warm-up 55–80°C) and **Oil Pressure 60–135 PSI** before applying takeoff power.
   - **Fuel:** Imbalance **< 15 US gal**, Auto Fuel Selector **AUTO**, **`AUX BP` AUTO**.
   - **Propeller Lever:** **FULL FORWARD (2,000 RPM)**; **Condition Lever:** **HI IDLE**.
   - **Pitot Heat (L & R) & Stall Heat:** **ON**. (Prop De-Ice / Windshield Heat / Boots ON/ready if OAT ≤ +5°C in visible moisture.)
   - **Inertial Separator:** Confirm **ON** for runway FOD/water protection.
   - **Annunciator Panel:** Clean of red/amber warnings.
6. **Line-Up Flow ("LAFTIC"):** **L**anding & Strobe Lights **ON** | **A**ux Boost Pump **AUTO** | **F**laps **TO** | **T**rims set (Elevator + Right Rudder!) | **I**nertial Separator **ON** (Ignition **AUTO** if standing water/heavy rain) | **C**ondition Lever **HI IDLE** + Transponder **ALT** + Radar **WX** (if weather ahead).

---

## Chapter 5: Takeoff & the Flap Switch That Unleashes 850 Horsepower

Here is a fun secret: **every single TBM 850 takes off as a TBM 700.**

Wait—why? With the flap switch in **`TO`** (or `UP` or `LDG`), a pneumatic **torque limiter** sits between the reduction gearbox torquemeter oil pressure and the Fuel Control Unit's $P_y$ air line. Even if you shove the Power Lever briskly forward, the limiter bleeds off $P_y$ air the instant torque hits **100.0% TRQ (700 SHP)**, capping shaft power right there.

### Takeoff Roll & Initial Climb
1. **Smooth Power Advance:** Align on centerline and advance the Power Lever smoothly over **3–5 seconds** to **95% TRQ**. As airspeed climbs down the runway, ram air packs denser air into the belly scoop and nudges torque cleanly up to **100.0% TRQ** (ITT ≤ 840°C, $N_g$ ≤ 104.0%, $N_p$ 2,000 RPM).
2. **Respect the Torque Reaction:** Even capped at 700 SHP, a single 91-inch propeller spinning clockwise (viewed from the cockpit) generates fierce P-factor, spiralling slipstream, and equal-and-opposite counterclockwise roll torque. Keep feet alive on the **right rudder** and wings level.
3. **Rotate at $V_R = 85\text{ KIAS}$:** (75–80 KIAS light, **85 KIAS** standard MTOW). Smoothly pitch to **+7° to +10° nose-up**. At sea level, ISA, MTOW, she breaks ground in just **~2,035 ft** (**2,840 ft** over a 50-ft obstacle)!
4. **Gear UP Fast (< 128 KIAS!):** The instant you see a positive rate of climb, snap the **Landing Gear UP**. Watch your speed! The TBM accelerates like a scalded cat, and **$V_{LO\text{ retract}}$ is only 128 KIAS** (even though you can *extend* gear up to 178 KIAS, retracting against high dynamic pressure strains the gear doors and actuators).
5. **Flaps UP & Clean Climb:**
   - Climb at **$V_X = 95\text{ KIAS}$** for obstacles or **$V_Y = 123\text{ KIAS}$** for maximum rate.
   - Passing **400–500 ft AGL and ≥ 110 KIAS** (below **$V_{FE\text{ TO}} = 178\text{ KIAS}$**), move the Flap Switch from **`TO`** to **`UP`**. Trim nose-down as those huge Fowler flaps tuck away.
   - Engage **Yaw Damper (`YD`)** once clean and accelerate into the classic TBM en route cruise-climb of **140–160 KIAS**.
   - Above **1,000–2,000 ft AGL** (clear of runway FOD and icing clouds), turn **`INERT SEP` OFF**—watch **ITT drop 10–15°C** immediately as smooth ram air pours straight into the axial compressor!

### The Moment of Truth: Clicking Into `850` Mode
Now look down at that innocent little flap switch on the center pedestal. Above `UP`, there is one extra gated notch labeled **`850`**.

> **Historical Detour — The Flap Switch That Fought the Very Light Jet Revolution:**
> Around **2005**, the aviation press was convinced that "Very Light Jets" (the Eclipse 500, Cessna Citation Mustang) were about to make turboprops extinct. EADS Socata faced a brutal choice: spend hundreds of millions designing a brand-new jet, or make the TBM 700 outrageously fast. Their engineers pulled off a masterstroke. They bolted Pratt & Whitney's massive **1,825-SHP-core PT6A-66D** onto the existing TBM 700C2 airframe, flat-rated it to **850 SHP**, and asked a clever certification question: *if we keep the 700-SHP torque limiter active whenever the flaps are down or in `UP` for takeoff and landing, we don't have to re-certify the fin and rudder for 850-SHP low-speed asymmetric torque!*
>
> So they put the extra **150 horsepower** behind a single forward detent on the **flap switch**—ensuring it can *only* be unlocked once the flaps are fully retracted! When the first production **TBM 850** (serial number **346**, registered **`N850TB`**) debuted in early **2006**, cruise speed vaulted **27 knots** to **320 KTAS at FL260**, sea-level-to-FL260 climb plummeted to **15 minutes** (cutting ISA+20 hot-day climb time to FL310 in *half*!), all while burning roughly **half the fuel of a light jet** and thriving in the uncrowded mid-20s where single pilots don't have to wear oxygen masks (mandatory above FL350 under FAR 91.211).

Above **1,500–2,000 ft AGL**, flaps `UP` and climbing smoothly:
1. Move the **Flap Switch** forward past `UP` into **`850`**.
2. **Remember:** You just disconnected the pneumatic torque limiter! Maximum allowable torque jumps from **100.0%** to **121.4% (850 SHP)**—*but nothing stops you from blowing past 121.4% and shearing planetary gearbox teeth except your own right hand!* (Real-world TBM 850s give you a **20-second** grace window to catch an overtorque before mandatory maintenance inspection—four times longer than the TBM 700's 5 seconds—and Black Square tracks every second of abuse in persistent engine health!)
3. Smoothly advance the Power Lever to **Max Climb Torque**, **actively pulling it back as you climb** to honor the altitude-tapering torque limits (while keeping **$N_p = 2,000\text{ RPM}$**, **ITT ≤ 840°C**, and **$N_g \le 104.0\%$**):
   - **Low Altitude (SL – 10,000 ft):** up to **121.4% TRQ** (ISA; climb rates explode past **2,000–2,300 fpm**!).
   - **FL150 – FL200:** ~**115–118% TRQ** (still climbing > 1,200 fpm at 160 KIAS with ITT loafing around ~780°C!).
   - **FL220 – FL260:** ~**109–114% TRQ** (passing FL260 just **15 minutes** after brake release!).
   - **FL280 – FL310:** ~**95–105% TRQ** (now thin air brings **ITT** up toward **800–840°C**, taking over as your ceiling; sea level to FL310 takes just **~20 minutes**!).

---

## Chapter 6: Cruise at 320 Knots — Flat-Rating, Pressurization & the KFC 325

### Why Flat-Rating Feels Like Cheating Physics
Have you ever wondered *why* a piston airplane wheezes to a halt at 12,000 feet while the TBM 850 is still roaring upward at 1,500 fpm through 25,000 feet?

Air density $\rho$ drops exponentially with altitude—at FL260, air is only about **43% as dense** as at sea level. A naturally aspirated piston engine loses over half its power because it can only gulp 43% as many oxygen molecules per stroke. The **PT6A-66D**, however, has a thermodynamic core built to digest enough air and fuel for **1,825 shaft horsepower** (helped by **single-crystal metallurgy** on its first-stage turbine blades and vanes—each blade grown as one continuous metallic crystal with zero grain boundaries to creep or crack under extreme centrifugal heat!). Because Socata flat-rated it to **850 SHP**, you have a staggering **975-SHP hidden thermodynamic reserve**. As air thins during your climb, the FCU simply lets the core work closer to its true capacity, holding huge shaft power all the way into the upper twenties before ITT finally touches its **840°C** redline!

### Mastering the Bendix/King KFC 325 & KAS 297B
1. **Preselect Altitude (`KAS 297B`):** Dial your cruise Flight Level (e.g., `28000` for FL280) and press **`ARM`** (`ALT ARM` illuminates).
2. **Engage `AP` (`KMC 321`):** Engages Autopilot + Yaw Damper (`YD`).
   - **Lateral:** **`HDG`** tracks the heading bug; **`NAV`** tracks whichever source is active on your EFIS/NAV selector (GTN 750/GNS 530 GPS, KX-155B VOR, or **KNS-80 RNAV** phantom waypoints!). Press **`HALF BANK`** above FL200 for gentle ~12–15° cruise turns.
   - **Vertical:** **Always climb in `IAS` mode**, never `VS`! Hold `UP`/`DN` on the KMC 321 to adjust target IAS (~0.75 kt/sec; climb ~150–160 KIAS low, tapering to 130–140 KIAS high). Climbing in `VS` lets the autopilot pitch straight into a high-altitude stall when the air gets thin. Save **`VS`** (armable right on Black Square's upgraded KAS 297B!) for smooth descents.
   - **Control Wheel Steering (`CWS`):** Hold CWS on the yoke to hand-maneuver around a cloud buildup without disconnecting the autopilot; release to lock the new pitch/roll.
   - **CRT Failure Trick:** If Black Square's failure engine kills one of your **EFS 40** displays, hit **`COMP` (Composite Mode)** on the EFIS panel to merge attitude and HSI onto the surviving CRT!

### Setting Cruise Power, Pressurization & Fuel Balance
Passing Transition Altitude (18,000 ft US), set **29.92 inHg / 1013 hPa (STD)**. Now pick your mission:
- **Max-Speed Cruise (FL260 – FL280, `850` Mode, 2,000 RPM):**
  - Set torque per altitude/OAT (**~100–111% TRQ**), respecting **ITT ≤ 840°C** (savvy owners cruise at **780–800°C** to baby the hot section) and **$N_g \le 104.0\%$**.
  - **FL260 (ISA):** **317–320 KTAS**, ~**66.6 GPH (441 PPH)**, **1,365 NM** range (45-min reserve).
  - **FL280–FL310:** **~305–319 KTAS** (Mach ~0.52), ~**55–60 GPH**.
- **Long-Range Economy Cruise (FL310, 2,000 RPM):**
  - Pull back to **~65–75% TRQ** (ITT ~680–720°C) → **252 KTAS**, sipping just **39.2 GPH (258 PPH)** for **1,520 NM** nonstop!
- **Cabin Pressurization Physics (6.2 psid):** Your aluminum cabin is a flying pressure vessel capped at **6.2 pounds per square inch** differential ($\Delta P = P_{\text{cabin}} - P_{\text{outside}}$). Up to **14,390 ft**, ambient pressure is still within 6.2 psi of sea level—so you ride at a **sea-level cabin**! Climb higher and the outflow valve holds $\Delta P = 6.2\text{ psid}$, lifting the cabin smoothly to **~8,000 ft at FL280** and **9,350 ft at FL310**. Keep Bleed Air in **`AUTO`** (P2.5 air) unless cabin differential or cabin heat demands **`HI`** (P3.0).
- **Fuel Auto-Selector & ETM Cross-Check:** In **`AUTO`**, the sequencer swaps wing tanks every **10 minutes in flight**, holding lateral imbalance far below the **15 US gal (57 L)** limit. Cross-check both gauges against the **Shadin ETM** fuel-used readout periodically (in Black Square, random fuel leaks and pump failures happen!).
- **Known Icing & Weather Radar (`RDR 1150XL`):** Scan ahead in **`WX`** mode (tilted slightly down at altitude to catch storm cores; avoid red/magenta cells—and watch for eerie blue **St. Elmo's Fire** dancing on the windshield if you skirt a thunderstorm!). In visible moisture at **OAT ≤ +5°C**, slow **≤ 200 KIAS** to engage **`INERT SEP` ON**, turn **Prop De-Ice ON**, **Windshield Heat ON**, **Ignition AUTO/ON**, and let ~¼–½ inch of ice form before cycling the **pneumatic wing/tail de-ice boots**.

> **Historical Detour — 12.1 Hours Across the North Atlantic in a "Gumby Suit" (`N893CA`):**
> Because every TBM is hand-built in Tarbes, France—and the majority of buyers live in North America—ferrying brand-new single-engine turboprops across the icy North Atlantic became a rite of passage. On **March 11, 2007**, AOPA editor **Thomas A. Horne** and Socata VP **Nicolas Chabbert** climbed into brand-new TBM 850 **SN 393 (`N893CA`)**—with just **two hours on the Hobbs meter** and fresh plastic still covering the leather seats—at Tarbes (`LFBT`). Wearing cold-water immersion ("Gumby") suits, they hopped Tarbes → Prestwick, Scotland → Reykjavik, Iceland → Narsarsuaq, Greenland → Goose Bay, Labrador → Montreal in just **12.1 flight hours** total (compared to grueling 35-hour, four-day marathons in piston singles!).
>
> Cruising at **FL280** at **111% TRQ**, **785°C ITT**, **60 GPH**, and **317 KTAS** (touching **395 knots groundspeed** with a tailwind, then slugging into a brutal **118-knot jet-stream headwind** that knocked groundspeed down to 178 knots!), they threaded a white-knuckle snowstorm NDB/DME approach down Greenland's rock-walled fjord into Narsarsuaq—spotting the runway right at the 4-DME missed approach point. As snow piled an inch deep and the controller announced *"The airport is closed, but we'll let you leave,"* they blasted off at **2,500 fpm** and popped into clear blue skies at 8,000 ft. Across the entire ocean crossing, with 281.6 usable gallons aboard, they **never landed with less than 95 gallons left in the tanks**.

---

## Chapter 7: Descent & Approach — Put the Safety Net Back On Before You Need It

Unlike a turbocharged piston engine, a PT6A turbine laughs off rapid power reductions—there are no cast-iron cylinder heads waiting to crack from shock cooling. Instead, descending a 320-knot TBM 850 is all about **energy management** and **one non-negotiable switch movement**.

### Step 7.1: Top of Descent & Re-Arming the Torque Limiter
1. **Plan Your TOD:** At ~300–320 KTAS descending at **1,500–2,000 fpm**:
   $$\text{TOD Distance (NM)} \approx \frac{\text{Altitude to Lose (ft)}}{1,000} \times 3 + 10\text{ NM}$$
   (From FL280 to 3,000 ft: $25 \times 3 + 10 = \mathbf{85\text{ NM}}$ out.)
2. **Disarm `850` Mode BEFORE You Descend:**
   - Pull the Power Lever smoothly below **100% TRQ** (~50–70% TRQ).
   - Click the **Flap Switch** aft from **`850`** back to **`UP`**.
   - *Wait—why do this BEFORE TOD (and strictly no later than 1,500 ft AGL)?* Two awesome reasons! First, if a deer walks onto the runway at 50 feet and you jam the power lever forward for a go-around, having the **700-SHP (100.0% TRQ) torque limiter** back online saves your gearbox from instant destruction. Second, remember that pneumatic **$P_y$ reference line** we talked about in Chapter 1? In the wildly improbable event that the $P_y$ line fractured while you were cruising in `850` mode (when the limiter was bypassed), re-connecting the torque limiter at altitude triggers an immediate rollback to flight idle—giving you thousands of feet to calmly engage the **MOR lever** or glide at **$V_G = 120\text{ KIAS}$** instead of discovering it at 300 feet!
3. **Pressurization Setup:** Set **Destination Field Elevation + 500 ft** on the `CABIN ALT` scale and keep Cabin Rate gentle (~300–500 fpm—peek at Black Square's **Ear Discomfort Index** on the Tablet so your virtual passengers don't hate you!).
4. **Descend Smoothly:** Preselect your lower altitude on the **KAS 297B** (`ARM`), select **`VS` (-1,500 to -2,000 fpm)**, and hold ~**35–55% TRQ** to stay 10–15 knots below the **$V_{MO}$ (266 KIAS)** barber pole. Slow to **≤ $V_A = 158\text{ KIAS}$** (~140 KIAS mid-weight) if bouncing through mountain turbulence!
5. **Passing FL180 / 10,000 ft:** Set local QNH, switch **Landing/Pulse Lights ON**, verify fuel imbalance **< 15 US gal**, set Weather Radar **STBY** when clear, and once **≤ 200 KIAS**, switch **`INERT SEP` ON** for landing FOD protection!

### Step 7.2: Flying the Pattern "By the Numbers"
| Approach Phase | Target Airspeed (KIAS) | Torque (TRQ) | Prop ($N_p$) | Flaps | Gear | Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Terminal / Downwind** | **150 – 160 KIAS** | ~30 – 35% | 2,000 RPM | `UP` | UP | `INERT SEP` ON (≤ 200 KIAS); `850` Mode OFF! |
| **Abeam Numbers / Initial Approach** | **120 – 130 KIAS** | ~25 – 30% | 2,000 RPM | **`TO`** (≤ 178) | **DOWN** (≤ 178) | Gear DOWN + Flaps `TO`; verify **3 GREEN** |
| **Base / Final Approach Fix (FAF)** | **100 – 110 KIAS** | ~22 – 28% | 2,000 RPM | **`TO`** | DOWN | Track glideslope; pitch nose down slightly |
| **Short Final (≤ 500 ft AGL)** | **80 – 85 KIAS** ($V_{REF}$) | ~15 – 22% | 2,000 RPM | **`LDG`** (≤ 122) | DOWN | **85 KIAS** heavy / **80 KIAS** light; **YD OFF**! |
| **Over Threshold (50 ft)** | **80 KIAS** | Smoothly → Flight Idle | 2,000 RPM | **`LDG`** | DOWN | Smooth flare; do **not** chop power high! |
| **Touchdown** | **70 – 75 KIAS** | **Flight Idle** | 2,000 RPM | **`LDG`** | DOWN | Mains first, lower nose smoothly → **Beta / Reverse** |

### Step 7.3: The "GIFY" Final Check (Passing 500 ft AGL)
As the TAWS voice calls *"Five Hundred,"* run the four-letter TBM owners' mantra:
- **G — Gear:** **DOWN**, **3 GREEN** lights, zero red.
- **I — Inertial Separator:** **ON** and indicating.
- **F — Flaps:** **`LDG` (34°)** selected below **$V_{FE\text{ LDG}} = 122\text{ KIAS}$** and verified on the indicator (expect a strong nose-down pitch trim kick as those giant Fowler flaps roll aft!).
- **Y — Yaw Damper:** **OFF** (along with Autopilot OFF so the servos aren't wrestling your crosswind rudder!).
- Confirm also: **Propeller 2,000 RPM**, **Condition Lever HI IDLE**, **`AUX BP` AUTO**, and **Cabin $\Delta P \approx 0\text{ PSI}$**.

### The Physics Warning Every TBM Pilot Respects: Low-Speed Torque Roll
Why do French BEA safety reports hammer one specific rule on TBM approaches? Imagine you let airspeed decay toward **70 KIAS** on short final with full `LDG` flaps—dangerously close to **$V_{S0} = 65\text{ KIAS}$**—and suddenly panic and slam the Power Lever full forward to 700 SHP! At 70 knots, your ailerons and spoilers have weak aerodynamic authority, *yet* 700 horsepower twisting a 91-inch propeller creates an enormous counterclockwise **torque roll** plus asymmetric helical slipstream across the left wing. The left wing can violently snap downward before you react! **The cure is effortless:** keep final strictly at **80–85 KIAS**, and on any go-around advance power smoothly over 2–3 seconds while feeding in crisp **right rudder** and wings-level control.

---

## Chapter 8: Landing Straight-Legged Gear & the 40-Knot Reverse Rule

Remember those rigid, straight-legged main gear struts we spotted on the tarmac? Right now is where they test your finesse.

1. **Carry Power to the Numbers:** Because that big 91-inch propeller flattens out at Flight Idle into a giant aerodynamic airbrake (modeled crisply in Black Square's propeller drag physics!), **do not chop the throttle to Flight Idle at 100 feet!** Carry **~15–20% TRQ** down to the threshold at **80–85 KIAS** (**85 KIAS** near MLW of 7,024 lb, **80 KIAS** light).
2. **Modest Flare, Gentle Retard (20–30 ft AGL):** Crossing the threshold at **80 KIAS**, start a modest round-out while **smoothly bringing the Power Lever to Flight Idle** (staying *above* the Flight Idle gate in the air!). Hold a gentle nose-high attitude—don't over-flare or risk scraping the tail—and let the main tires kiss at **~70–75 KIAS**.
3. **Plant the Nose, Pull Reverse:** As soon as the mains touch solidly, lower the nosewheel smoothly onto the asphalt, then pull cleanly across the Flight Idle gate into **Beta** and **Reverse Thrust** (keeping ITT ≤ 840°C). Sea-level ISA ground roll at MLW is just **~1,840 ft** (**2,430 ft** over a 50-ft obstacle), and crisp reverse makes even short mountain strips feel wide open.
4. **Out of Reverse by 40 KIAS!** As speed drops through **40 KIAS**, slide smoothly forward out of Reverse into **Beta / Flight Idle** and finish with light toe brakes.
   - *Why 40 knots?* At 70 knots, oncoming runway air sweeps reverse exhaust and loose pebbles safely behind the plane. Below **40 knots**, reverse thrust overcomes your forward motion and blows a swirling vortex of hot exhaust and tarmac grit *forward* right back through your spinning Hartzell blade tips and belly scoop!

> **Historical Detour — Oshkosh Centennial, a P-51 Mustang, and the Tarbes-to-Antarctica Bloodline:**
> In **July 2011**, brand-new TBM 850 **SN 585 (`N850LT`)** finished its maiden transatlantic ferry from Tarbes, France by flying straight into **EAA AirVenture Oshkosh** for Socata's **100th-anniversary** celebration of continuous aircraft manufacturing—highlighted by an exhibition air race pitting a TBM 850 against a **World War II P-51 Mustang**! The very next morning, `N850LT` departed Oshkosh, paused briefly in Denver, and touched down in Camarillo, California—covering **more than 1,800 statute miles in half a day**.
>
> That globe-shrinking bloodline hasn't slowed down since. Longtime TBM pilot-owner **Dierk Reuter**—who flew a **TBM 850 for nearly ten years** and logged thousands of TBM hours across the planet, including a journey all the way to **Antarctica**—later teamed up with Phil Bozek to set a New York-to-Paris speed record in the TBM family's successor, greeted at Le Bourget by **Jacques Lemaigre du Breuil**, who had blazed the trail 25 years earlier in a TBM 700 averaging 287 knots across the Atlantic!

---

## Chapter 9: After Landing, Thermal Symmetry & Securing the Machine

Never shut down a blazing-hot gas turbine the instant you turn off the runway! Inside that narrow stainless steel shroud, the hot-section turbine wheel is spinning mere thousandths of an inch from the outer case. Kill fuel suddenly while ITT is still 700°C and trapped heat rises unequally to the top of the case—warping the shroud slightly oval ("thermal bowing") and baking oil inside the hot shaft bearings into hard carbon coke.

### Runway Exit Flow
1. **Flaps:** **UP** (never taxi with flaps down; double-checks `850` isn't engaged).
2. **Lights:** **LANDING** OFF, **STROBE** OFF, **TAXI** ON.
3. **Ice Protection:** **Pitot Heat**, **Stall Heat**, **Prop De-Ice**, **Windshield Heat**, and **Boots** — **OFF** (don't scorch pitot elements on the ground!). Keep **`INERT SEP` ON** for taxi.
4. **Trims, Transponder & Radar:** Reset trims toward neutral/TO; Transponder **STBY/GND**; Weather Radar **OFF**.
5. **Taxi to Parking:** Stay in **HI IDLE** and control speed effortlessly with **Beta Range**.

### Cool-Down & Shutdown
1. **Parking Brake:** **SET** at the ramp spot.
2. **Condition Lever:** Pull smoothly from **HI IDLE** to **LO IDLE (~52% $N_g$)**.
3. **1–2 Minute Thermal Cool-Down:**
   - Switch **Bleed Air** **OFF**, **A/C** **OFF**, and **Avionics Master** **OFF**.
   - Watch **ITT** settle down to its lowest stabilized idle temperature (**~550–620°C**) and hold there for **at least 1 to 2 minutes**.
4. **Feather Before Cutoff:** Pull the **Propeller Lever** aft to **FEATHER**. Why feather *before* cutting fuel? With the blades twisted edge-on to the wind, aerodynamic drag halts the heavy propeller quickly while oil pressure is still healthy—stopping the reduction gearbox gears from rattling lazily with zero lubrication, and leaving the blades safely feathered on the ramp!
5. **Condition Lever → `CUT-OFF`:** Pull full aft. Sit quietly for 25 seconds and listen to the signature PT6 coast-down whistle—a smooth, clean deceleration with zero grinding tells you the bearings and blades are happy.
6. **Master Shutdown:**
   - **`AUX BP`:** **OFF** | **Ignition:** **OFF** | **Fuel Tank Selector:** **OFF** (for overnight parking).
   - **`INERT SEP`:** **OFF** (shuts the bypass vane once the engine stops).
   - **Oxygen Master:** **OFF** | **All Lights:** **OFF**.
   - **Generator:** **OFF** | **Source:** **OFF**.
   - **Crash Lever:** Slap **DOWN** — all 15 buses safely dead!
7. **Secure & Check Your Score:** Pop open the **ETM** or Black Square **Tablet** to check engine health (zero exceedances!), place **Wheel Chocks** and **Engine/Pitot Covers**, lower the **Airstair Door**, and step out onto the tarmac. Thanks to Black Square's 260-parameter state saving, every drop of Jet-A, PSI of oxygen, and switch position will be waiting right where you left it tomorrow.

---

## Pocket Reference ("All the Numbers on One Napkin")

### Power & Configuration Schedule
| Flight Phase | Torque (TRQ) | Prop ($N_p$) | Condition Lever | Flap Switch | Inertial Sep. | Bleed Air | Target Airspeed / Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Start & Stabilization** | Min (Idle) | ~1,100–1,300 RPM | `LO IDLE` (~52% $N_g$) | `UP` | **ON** | **OFF** | Introduce `LO IDLE` at **≥ 13% $N_g$**; Starter OFF at **52% $N_g$** |
| **Taxi (Beta Range)** | Modulate in Beta | ~1,600–2,000 RPM | `HI IDLE` (~70% $N_g$) | `UP` | **ON** | `AUTO` | Control speed with **Beta**, not wheel brakes |
| **Takeoff (700 SHP)** | **95% → 100.0%** | **2,000 RPM** | `HI IDLE` | **`TO` (10°)** | **ON** | `AUTO` | Torque limiter ON; $V_R = \mathbf{85\text{ KIAS}}$; Gear UP < 128 KIAS |
| **Initial Climb** | **100.0%** | **2,000 RPM** | `HI IDLE` | `UP` (≥ 400 ft) | **ON** → OFF | `AUTO` | $V_X = 95$, $V_Y = 123$, En route **140–160 KIAS** |
| **850-Mode Climb** | **Up to 121.4%** *(drops w/ alt)* | **2,000 RPM** | `HI IDLE` | **`850`** | OFF *(ON in ice)* | `AUTO` | Pilot is torque limiter! ITT ≤ 840°C; SL→FL260 in ~15 min |
| **Max-Speed Cruise (FL260–280)** | **~100–111%** *(per OAT/alt)* | **2,000 RPM** | `HI IDLE` | **`850`** | OFF *(ON in ice)* | `AUTO` | **317–320 KTAS** @ FL260 (~66.6 GPH) / ~315 KTAS @ FL280 (~58–60 GPH) |
| **Long-Range Cruise (FL310)** | **~65–75%** | **2,000 RPM** | `HI IDLE` | **`850`** or `UP` | OFF *(ON in ice)* | `AUTO` | **252 KTAS** (~39.2 GPH / 258 PPH), **1,520 NM** range |
| **Descent (TOD)** | **~35–55%** | **2,000 RPM** | `HI IDLE` | **`UP`** *(disarm `850`!)* | OFF → **ON** (≤ 200) | `AUTO` | -1,500 to -2,000 fpm; stay below $V_{MO}$ (**266 KIAS**) |
| **Final Approach (`LDG`)** | **~15–22%** | **2,000 RPM** | `HI IDLE` | **`LDG` (34°)** | **ON** | `AUTO` | **80–85 KIAS** ($V_{REF}$); Gear DOWN (3 green); **YD OFF** |
| **Touchdown & Rollout** | Flight Idle → **Reverse** | 2,000 RPM → Beta | `HI IDLE` | **`LDG`** | **ON** | `AUTO` | Touchdown **70–75 KIAS**; **exit Reverse by 40 KIAS** |
| **Cool-Down & Shutdown** | Idle (1–2 min) | **FEATHER** | `LO IDLE` → `CUT-OFF` | `UP` | **ON** → OFF | **OFF** | Stabilize ITT (~550–620°C) 1–2 min, Feather, then Cut-Off |

---

### Airspeed Limitations (Primary Cockpit Unit: KIAS)
| V-Speed / Limitation | Speed (KIAS) | Notes & Operational Meaning |
|:--- |:--- |:--- |
| **$V_{MO}$** (Max Operating Speed) | **266 KIAS** | Redline / Barber pole (tapers with Mach limit ~$M_{MO} = 0.55$ at high FL) |
| **Max Inertial Separator Operating** | **200 KIAS** | Maximum airspeed to extend/deploy the inertial separator vane |
| **$V_{FE}$ (`TO` Flaps, 10°)** | **178 KIAS** | Maximum speed with Takeoff flaps extended |
| **$V_{LE}$ / $V_{LO}$ (Gear Extend)** | **178 KIAS** | Maximum speed to extend landing gear and fly with gear extended |
| **$V_A$ (Design Maneuvering)** | **158 KIAS** | At MTOW (7,394 lb); reduces at lighter weights (~140 KIAS mid-weight) |
| **$V_{LO}$ (Gear Retract)** | **128 KIAS** | Maximum speed to **retract** gear — retract immediately after positive rate! |
| **$V_Y$ (Best Rate of Climb)** | **123 KIAS** | Clean configuration (en route cruise-climb **140–160 KIAS**) |
| **$V_{FE}$ (`LDG` Flaps, 34°)** | **122 KIAS** | Top of white arc; maximum speed for Landing flaps |
| **$V_G$ (Best Glide)** | **120 KIAS** | Clean, propeller feathered (engine-out glide) |
| **$V_X$ (Best Angle of Climb)** | **95 KIAS** | Obstacle clearance climb (`TO` flaps) |
| **$V_R$ (Rotation Speed)** | **85 KIAS** | Standard MTOW rotation (75–85 KIAS by weight) |
| **$V_{REF}$ (Final Approach)** | **80 – 85 KIAS** | `LDG` flaps (85 KIAS heavy, 80 KIAS light) |
| **$V_{S1}$ (Stall, Clean)** | **81 KIAS** | MTOW, flaps `UP`, gear UP |
| **$V_{S0}$ (Stall, Landing)** | **65 KIAS** | Bottom of white arc; MTOW, `LDG` flaps, gear DOWN |

---

### Engine & Systems Operating Limits (PT6A-66D / TBM 850)
| Parameter | Minimum | Normal Operating | Maximum / Redline Limit |
|:--- |:--- |:--- |:--- |
| **Torque (`850` Mode OFF)** | 0% | 0 – 100.0% | **100.0%** (700 SHP, torque limiter active) |
| **Torque (`850` Mode ON)** | 0% | Per altitude/OAT table | **121.4%** (850 SHP; max **20 sec** overtorque grace before inspection) |
| **ITT (Normal / Continuous)** | — | 550 – 800°C | **840°C** Max Continuous (840–870°C caution / 20s transient) |
| **ITT (Starting Peak)** | < 100°C pre-start dry motor | 700 – 820°C peak | **1,000°C** (5 sec max) / **1,090°C** absolute starting redline |
| **Gas Generator ($N_g$)** | **13%** (fuel intro) / 52% `LO` | 70% `HI IDLE` – 103% | **104.0%** max continuous (**104.1%** redline; ETM flags 105.5%) |
| **Propeller RPM ($N_p$)** | Avoid 450–1,100 yellow band | **2,000 RPM** (1,600–2,000 green) | **2,000 RPM** continuous (**2,050 RPM** transient redline) |
| **Oil Pressure** | **60 PSI** (idle) | **90 – 135 PSI** | **135 PSI** normal max (200 PSI cold-start transient) |
| **Oil Temperature** | **-40°C** start / **+10°C** takeoff | **55 – 99°C** | **104°C** maximum |
| **Fuel Pressure** | **10 PSI** | **10 – 50 PSI** | **50 PSI** |
| **Usable Fuel & Imbalance** | — | **281.6 US gal** (290.6 total; 1,858 lb) | **15 US gal (57 L / ~100 lb)** max lateral imbalance |
| **Pressurization ($\Delta P$) & Ceiling** | 0 psid (landing) | Sea-level cabin to **14,390 ft** | **6.2 psid** max; **FL310 (31,000 ft)** ceiling (**9,350 ft** cabin) |
| **Weights (MTOW / MLW / Ramp)** | ~4,698 lb empty | Useful load ~2,632 lb | **7,430 lb** Ramp / **7,394 lb** MTOW / **7,024 lb** MLW |
| **Electrical System** | **24.0 V** min battery start | **28.0 – 28.5 V** (MAIN Gen) | 300A Main Starter-Gen / 75A Standby Alt / 15 Buses / 85+ Breakers |
