# "Why Is There a Barking Dog Under the Floor—and Why Won't This Airplane Let Me Stall?"
### The Physics, Quirks, and Engineering Story of Flying the Airbus A320-251N (FlyByWire A32NX, MSFS 2020 / 2024)

> *Anyone can memorize a checklist that says "start Engine 2 first, pull to CL at 1,500 feet, and pull to IDLE when the cockpit shouts RETARD." It is infinitely more fun to understand why seven flight computers refuse to let you bend the wings, why a reversible hydraulic motor barks like a terrier beneath Seat 12A, why a 78-inch fan woven on a 3D carbon loom needs a pre-start cooling spin, and why the airplane secretly nudges its own nose downward at 30 feet just so your hands feel a real flare.*

---

## Prologue: Standing Under a 78-Inch Fan That Changed Aviation History

Before you climb the jetbridge into the **Airbus A320-251N**, step out onto the asphalt and stand directly in front of the left engine.

Look at the sheer size of that circular intake staring back at you: **78 inches (1.98 meters)** across—tall enough for a basketball player to stand inside the lip without ducking—hanging effortlessly beneath the wing with generous daylight still showing underneath the bottom of the cowling. Look closely at the fan blades inside. Count them: just **18 wide, twisted, matte-black blades** edged with gleaming titanium strips. Then look out toward the wingtip, where a sculpted **2.4-meter (7 ft 10 in)** **Sharklet** sweeps upward like an inverted fin, stretching the wingspan to **35.80 meters** across a **37.57-meter** fuselage.

Wait a second. If you have ever walked underneath a Boeing 737 MAX, you may remember its slightly squashed, flat-bottomed engine nacelles sitting inches off the tarmac, forced to use a smaller 69.4-inch fan because the 1960s 737 sits low on stubby landing gear. **Why did Airbus slide a gigantic 78-inch, 11:1 bypass-ratio turbofan straight under a 1980s wing without redesigning the landing gear?**

Because back in 1984, Airbus engineers made two farsighted geometric decisions: they gave the A320 taller landing gear legs and a **3.95-meter** wide fuselage (18 cm wider than a 737) so it could swallow standard containerized cargo bins beneath the floor. Almost thirty years later, when fuel prices exploded and engine makers unveiled huge ultra-high-bypass fans, that tall 1984 stance turned into the biggest engineering jackpot in modern commercial aviation!

> **Historical Detour — The 1984 Digital Gamble & The 2010 "NEO" Checkmate**
>
> When Airbus formally launched the **A320** on **March 2, 1984**, Boeing ruled the single-aisle skies with the 727 and 737. Airbus President **Roger Béteille** and engineering visionary **Bernard Ziegler** realized a me-too narrowbody would die on the vine: *"Either we were going to be first with new technologies,"* Béteille later said, *"or we could not expect to be in the market."* Drawing lessons from the Dassault Mirage 2000 fighter and testing concepts on a modified A300, Ziegler championed the unimaginable for an airliner—**full digital fly-by-wire**, **sidesticks** replacing central control columns, a **six-screen glass cockpit with ECAM**, and a strict two-pilot **dark cockpit**. Rolled out in Toulouse on **February 14, 1987** (christened with champagne by Prince Charles and Princess Diana), prototype **`F-WWAI`** made a flawless 3-hour-23-minute maiden flight on **February 22, 1987**, before Air France launched commercial service on **April 18, 1988**.
>
> Twenty-six years later, Airbus struck again. On **December 1, 2010**, Airbus announced the **A320neo** ("New Engine Option"), pairing 2.4-meter Sharklets with a choice of two next-generation turbofans—Pratt & Whitney's geared PW1100G or CFM International's **LEAP-1A**—promising **15–20% lower fuel burn** and half the takeoff noise footprint. Prototype **`F-WNEO`** first flew on **September 25, 2014**; the first **LEAP-1A-powered A320neo (`F-WNEW`)** flew on **May 19, 2015** for 4 hours 25 minutes up to FL390 under test pilots Philippe Perrin and Malcolm Ridley. Lufthansa took delivery of the first A320neo (**`D-AINA`**, PW1100G) on **January 20, 2016** (entering service January 25), and Turkish carrier **Pegasus Airlines** accepted the world's first **CFM LEAP-1A A320-251N (`TC-NBA`)** in Hamburg on **July 19, 2016**. The A320neo became the fastest-selling airliner in history—catching Boeing completely off guard, forcing the rushed 737 MAX response, and propelling the A320 family past the Boeing 737 in **2025** to become the most-delivered commercial jetliner ever built (crossing **13,000 deliveries** and **20,000 orders** in 2026)!

That is the airframe waiting for us at the gate. Let's step inside the flight deck—where there is no control yoke in front of your knees, just a fold-out meal tray and a small black joystick resting under your left hand.

---

## Chapter 0: Getting Your Bearings in the FlyByWire A32NX

The free, open-source **FlyByWire Simulations A32NX** (compatible with both **MSFS 2020** and **MSFS 2024** via the **FlyByWire Installer**) models the **Airbus A320-251N** with **CFM International LEAP-1A26** engines, a **Pratt & Whitney APS3200** APU, custom **cFMS v2** avionics, custom **Normal/Alternate/Direct Law** fly-by-wire, **flyPadOS 3** dispatch, and **SimBridge** terrain radar and remote Web MCDU. Make sure you select **"FlyByWire Simulations A320neo (LEAP)"** in the aircraft selector—not the default Asobo A320neo or the iniBuilds A320neo v2—and give your very first launch after an install or update **10–20+ minutes** so MSFS can finish compiling its WASM modules.

Before you touch a single pushbutton, obey **three simulation golden rules**:
1. **Mandatory flyPad Throttle Detent Calibration:** Airbus thrust levers do not slide smoothly like a Cessna throttle—they snap into physical detents (`REV FULL`, `REV IDLE`, `IDLE`, `CL`, `FLX/MCT`, `TOGA`). Set your MSFS throttle axes to **purely linear (0% sensitivity curve distortion)**, then open **flyPadOS 3 -> Settings -> Sim Options -> Calibrate** and record each detent (works with 1 or 2 levers, with or without reverse-on-axis). If your `CL` detent isn't calibrated cleanly, **Autothrust (`A/THR`)** will fight you all day.
2. **Hands Off the Stock MSFS Weight & Balance Menu (and Watch Tonnes vs. KG!):** Always load passengers, baggage, and fuel strictly inside **flyPadOS 3 -> Ground / Payload & Fuel** (or synced from **SimBrief** / **GSX Pro**). Never drag the stock MSFS payload sliders—they scramble the 5-tank fuel geometry and 4-zone CG envelope. And catch the classic Airbus unit trap: **SimBrief and flyPad speak kilograms (`58,500 kg`)**, while the **MCDU `INIT B` page speaks metric tonnes (`58.5`)**—always divide by 1,000!
3. **TCA Quadrant Fuel-Valve Binding & No `Ctrl + E`:** If you own a Thrustmaster TCA Airbus quadrant and the engines refuse to start, open MSFS Controls and **delete** **`Toggle Engine 1/2 Fuel Valve`** (Buttons 3 & 4), keeping only **`Set Engine 1/2 Fuel Valve`**, and set **`Set Engine NORM Mode`** to **`ON RELEASE`**. Also note **`Ctrl + E`** auto-start is intentionally disabled—you are going to start these LEAP-1A26s the real way!

### Four A32NX Cockpit Habits to Know Right Away
- **FCU Push vs. Pull:** Clicking the **top half (UP)** of an FCU knob **pushes** it away from you (*Managed Mode* — computer flies the MCDU profile, dashed `---` + white dot). Clicking the **bottom half (DOWN)** **pulls** it toward you (*Selected Mode* — you take tactical control with dialed numbers).
- **"Cabin Ready" Secret Switch:** Press **`CALLS -> ALL`** on the left overhead panel to turn the blue `CABIN READY` memo green before takeoff and landing.
- **SimBridge Superpowers:** Run the companion **FlyByWire SimBridge** app to unlock live **Terrain on ND (`TERR ON ND`)**, local PDF charts inside flyPad, and a **Web MCDU** you can tap on your iPad or phone!
- **Separate Tiller & `PEDAL DISC`:** If you have a dedicated tiller or twist axis, enable separate tiller steering in **flyPad -> Settings -> Sim Options**, and hold **`PEDAL DISC`** on the left tiller while sweeping the rudder during your Flight Controls check.

---

## Chapter 1: Cold & Dark — Dark Cockpits, Spinning Lasers & `DIFRIP`

Sit down in the silent, unlit cockpit. Notice how sparse and uncluttered the overhead panel looks compared to a 737 or older widebody. That is Bernard Ziegler's **dark-cockpit philosophy**: if a system is running normally in automatic mode, **its pushbutton light is OFF**. Your eyes do not have to hunt through a Christmas tree of green bulbs—any lit amber or white square jumps out instantly!

1. **Iron Safety Pre-Checks:** Verify **ENG MASTER 1 & 2 OFF**, **ENG MODE NORM**, **Thrust Levers IDLE**, **Parking Brake ON** (check the triple-indicator `ACCU PRESS` sits in the green band; if low, tap **YELLOW ELEC PUMP** briefly to recharge it), **Speedbrake RETRACTED/DISARMED**, **Flaps `0`**, **Landing Gear Lever DOWN**, **Weather Radar OFF**, and **Wipers OFF**.
2. **Wake Up the 400 Hz Grid:** On the overhead **ELEC Panel**, press **BAT 1** and **BAT 2 `ON`** (confirm > **25.5 V**), verify green **`AVAIL`** on **EXT PWR** (connect GPU via **flyPad -> Ground Services** if needed), and press **EXT PWR `ON`**. All six interchangeable LCDs wake up cleanly.
   - *Hold on—why do airliners run on **115V / 400 Hz** alternating current instead of the 50 or 60 Hz coming out of your wall at home?*
   - **Electromagnetism and weight!** Inside a transformer or electric motor, the magnetic core flux needed to transfer a given amount of power scales inversely with frequency ($\Phi \propto V / f$). Jumping from 60 Hz to **400 Hz** lets engineers build transformers, motors, and **200 A Transformer Rectifiers (`TR 1 & 2`)** that are **a fraction of the size and copper weight**! In flight, each engine spins a **90 kVA Integrated Drive Generator (IDG)**—a clever hydro-mechanical gearbox that holds generator frequency locked at exactly 400 Hz even as engine $N_2$ swings from 68% idle to 116.5% takeoff!
3. **Fire Tests & Waking the APS3200 APU:** Confirm **ENG 1, APU, and ENG 2 FIRE** pushbuttons are IN and GUARDED, then hold **APU FIRE TEST**, **ENG 1 TEST**, and **ENG 2 TEST** to verify chimes, Master Warnings, red fire lights, and `SQUIB`/`DISCH` circuits. Confirm **PACK 1 & 2** are **OFF** (or follow SOP after stabilization), press **APU MASTER SW `ON`**, and press **APU START `ON`** right away!
   - *Wait—don't Airbuses require a 3-second pause before pressing APU START?* Older A320s with Honeywell 131-9A APUs do, so the intake flap can open—but the FlyByWire A32NX models the **Pratt & Whitney APS3200** APU, whose controller smartly latches your `START` command during its self-test! Once **`AVAIL`** lights green at 100% $N$, wait ~1 minute, switch **APU BLEED `ON`**, and ensure **PACK 1 & 2** are **`ON`**.
4. **Align Three Ring-Laser Gyros & Sweep the Overhead (Left -> Center -> Right, Bottom -> Top):**
   - **Left Column:** Twist **`IR 1`, `IR 2`, `IR 3`** from `OFF` to **`NAV`** immediately. Inside the avionics bay below your feet, three ring-laser gyroscopes fire counter-rotating laser beams around tiny triangular glass cavities. Using the relativistic **Sagnac effect**, they sense the **15°-per-hour rotation of the Earth** beneath your parked tires—pinpointing True North and latitude from pure optics before GPS ever chimes in! Verify **FLT CTL (`ELAC 1`, `SEC 1`, `FAC 1`) ON** and **CREW SUPPLY (OXYGEN) ON** (check green `OXY` on `SD DOOR`).
   - **Center Column:** **STROBE `AUTO`**, **BEACON `OFF`**, **NAV & LOGO `1`**, **LAND `RETRACT`**, **NOSE `OFF`**, **SEAT BELTS `ON`** (after refueling), **NO SMOKING `AUTO`**, **EMER EXIT LT `ARM`**, **CABIN PRESS `AUTO`**, **PACK FLOW `NORM`**, **ENG BLEEDS `ON`**, **X BLEED `AUTO`**, **PROBE/WINDOW HEAT `AUTO`**, all **6 FUEL PUMPS `ON`** (`X FEED OFF`), **HYD ENG 1/2 PUMPS & BLUE ELEC & PTU `AUTO`** (all dark, **YELLOW ELEC PUMP `OFF`**).
   - **Right Column & Main/Pedestal:** **FLT CTL (`ELAC 2`, `SEC 2/3`, `FAC 2`) ON**, **SWITCHING Panel `NORM`**, **ISIS** horizon/QNH matched, **A/SKID & N/W STRG `ON`**, **RMP 1 & 2 `ON`**, **ATC/TCAS `STBY` + `ALT RPTG ON`** with your squawk dialed.
5. **flyPadOS 3 Dispatch & MCDU `DIFRIP` Programming:**
   - Pull your **SimBrief OFP** (`A20N` FlyByWire profile, KG) on the flyPad Dashboard. Open **Payload** (4 zones / **174 seats** + 4 cargo holds up to 9,435 kg) and **Fuel** (5 tanks / max **19,046 kg**) and load via SimBrief or **GSX Pro Sync**. Confirm Takeoff CG is inside **16%–40% MAC** (note an aft CG > 25% lowers cruise trim drag!).
   - Work the Captain **MCDU** cleanly using **`D-I-F-R-I-P`**:
     - **`DATA`** -> check `A320-251N` / `LEAP-1A26` & AIRAC dates; pull OFP via **`MCDU MENU -> ATSU -> AOC MENU -> INIT/PRES -> INIT DATA REQ*`**.
     - **`INIT` (Page A)** -> **`INIT REQUEST*`**, **`ALIGN IRS*`**, and **`WIND* -> WIND REQUEST*`**.
     - **`F-PLN`** -> select **`DEPARTURE`** (Runway/SID), en route **`AIRWAYS`**, and **`ARRIVAL`** (Runway/Approach/STAR), step through on `ND PLAN`, and `CLR` non-`MANUAL` discontinuities.
     - **`RAD NAV`** -> verify departure ILS / SID navaids.
     - **`INIT B` (Right Arrow, engines OFF)** -> enter **`ZFW/ZFWCG`** and **`BLOCK`** in **METRIC TONNES** (`kg / 1,000`, e.g., `58.5/28.4` and `6.8`), confirming **`TOW` ≤ 79.0 t (MTOW)** and **`LW` ≤ 67.4 t (MLW)**.
     - **`PERF TAKE OFF`** -> compute performance in **flyPad -> Performance -> Takeoff** (or SimBrief Takeoff Calc) and enter **`V1`**, **`VR`**, **`V2`**, **`TRANS ALT`**, **`THR RED/ACC`** (~1,500 ft AGL), **`FLAPS/THS`** (e.g., `1/UP0.4` for standard **`CONF 1+F`**), and **`FLX TO TEMP`** (blank if full `TOGA`).
   - **Glareshield:** Match **QNH** (Captain, FO, ISIS), verify **FD ON (`1FD2`)**, managed dashes (`---`) on SPD/HDG/V/S, dial **Initial Cleared Altitude** into **`ALT`**, verify cockpit sliding windows **LOCKED**, and brief the departure.

---

## Chapter 2: Pushback & Waking Two Woven-Carbon Turbofans

Confirm all passenger and cargo doors are **CLOSED / SLIDES ARMED** on `SD DOOR`, verify **APU `AVAIL`** and **APU BLEED `ON`**, deselect **EXT PWR**, disconnect GPU/jetway/chocks via **flyPad -> Ground Services**, flip the red **BEACON `ON`**, call the pushback tug (`NW STRG DISC` appears), release the **Parking Brake**, and push onto the ramp.

Now rotate **`ENG MODE`** from `NORM` to **`IGN/START`** (packs automatically close their valves so the full **~35–40 PSI** of APU bleed muscle feeds the starter) and flip **ENG MASTER 2** to **`ON`** first!

*Wait a second—two immediate questions!*
1. **Why Engine 2 (Right) before Engine 1 (Left)?** Because Engine 2 drives the **Yellow hydraulic pump**, which immediately supplies live 3,000 PSI pressure to your **Parking Brake and Alternate Braking** manifold the moment the tug disconnects—without having to whine the electric Yellow pump!
2. **Why is Engine 2 just sitting there spinning slowly with `COOLING` pulsing green on the E/WD instead of lighting up?**

Welcome to the **bowed-rotor physics** of an ultra-modern **40:1 pressure-ratio** jet core! When a blazing-hot LEAP-1A26 shuts down at the gate, hot air rises inside the stationary engine casing while cooler air settles at the bottom. Over the next 30 to 90 minutes, the top half of the high-pressure shaft stays hotter—and expands microscopically longer—than the bottom half, bowing the 16,645-RPM steel/nickel rotor into a subtle banana curve by fractions of a millimeter! Because CFM shrunk rotor-tip clearances to razor-thin tolerances to squeeze out 15% better fuel burn, lighting the fire on a bowed shaft would scrape blade tips straight into the compressor case!

So the LEAP-1A's dual-channel FADEC pauses fuel and ignition automatically, using APU bleed air to **dry-motor** the core gently (`COOLING` pulsing green) until fresh airflow flushes the thermal gradient flat. Only then—around 20–25% $N_2$—does FADEC inject kerosene, fire an igniter, and bring **EGT** up smoothly well below the **750°C ground-start limit** (with oil pressure climbing past **17.4 PSI** and the starter cutting out near 50% $N_2$). Watch Engine 2 flash green **`AVAIL`** and settle at its crisp ISA sea-level idle signature: **$N_1$ ~19%**, **$N_2$ ~68%**, **EGT ~520°C**, and **Fuel Flow ~290 kg/h**. *(Remember the starter limits: 60-second pause between failed attempts, 15-minute cooldown after 3 failed cycles, never engage starter > 20% $N_2$, and allow **2–3 minutes** of idle warm-up on cold engines before takeoff power!)*

> **Historical Detour — Weaving Jet Engines on a Loom: How CFM Built the 78-Inch LEAP-1A**
>
> When GE Aviation and France's Safran Aircraft Engines (the 50/50 joint venture **CFM International**) set out to replace the legendary CFM56, physics handed them a brutal paradox. Propulsive efficiency loves a gigantic, slow-spinning fan moving a huge mass of air gently ($\eta_p = \frac{2}{1 + V_e/V_0}$)—which is why the LEAP-1A jumps to an **11:1 bypass ratio** and a **78-inch (1.98 m)** fan. Normally, scaling up titanium fan blades to 78 inches makes the fan—and the heavy containment ring required to catch a broken blade—absurdly overweight.
>
> Safran's engineers answered with a literal textile machine: **3D-woven carbon-fiber composite** fan blades built via **Resin Transfer Molding (RTM)**, bonded to sleek titanium leading edges inside a composite fan case! Just **18 sculpted carbon blades** (half the 36 blades of an old CFM56!) move far more air while shaving hundreds of pounds off each wing pylon. Inside the core, GE's engineers pushed materials science even further: the first five stages of the 10-stage HP compressor (delivering a staggering **22:1** compression ratio on its own!) are carved from solid single-piece titanium **blisks** (blade + disk); the **TAPS II** combustor burns through **19 seamless 3D-printed fuel nozzles** (each replacing 20 welded parts); and the 2-stage HP turbine runs inside **Ceramic Matrix Composite (CMC)** shrouds—silicon-carbide ceramics one-third the weight of superalloys that shrug off blistering temperatures with far less cooling bleed air!

Now flip **ENG MASTER 1** to **`ON`**—and listen carefully under the floorboards!

---

## Chapter 3: The "Barking Dog" Under Seat 12A, Tiller Geometry & Carbon Brakes

Right as Engine 1 begins spinning up, a rhythmic, unmistakable mechanical chorus echoes straight up through the cabin carpet: **bark-bark-bark-bark!**

> **Historical Detour — "Excuse Me, Is There a Dog Trapped in the Cargo Hold?"**
>
> Ever since the first Air France A320 rolled out in 1988, flight attendants have fielded the same panicked question from window-seat passengers around Row 12 during pushback and shutdown: *"Excuse me—did someone forget a dog down in the luggage bay?"* That unmistakable sawing-and-barking noise has even starred in airline safety announcements and viral videos—and it is actually one of the smartest safety gadgets ever bolted into an airliner: the **Hydraulic Power Transfer Unit (PTU)**!
>
> The A320 runs **three completely independent 3,000 PSI hydraulic systems**: **GREEN** (driven by Engine 1), **YELLOW** (driven by Engine 2, plus an electric pump), and **BLUE** (driven by an electric pump, backed up by the drop-down **Ram Air Turbine [RAT]**). What if Engine 1 quits in flight—do you lose the entire Green system (landing gear, normal brakes, flaps, spoilers)? Not if you link Green and Yellow with a **bidirectional hydraulic motor-pump**! Whenever Green and Yellow pressures differ by more than **500 PSI**, high-pressure Skydrol on the healthy side spins a hydraulic motor connected by a solid steel shaft to a pump on the low-pressure side—**transferring pure mechanical power without ever mixing a single drop of hydraulic fluid** (so a leak in Green can never drain Yellow dry!). During first-engine start the PTU is inhibited; the moment you flip **ENG MASTER 1 ON**, the computers deliberately run a quick **PTU self-test** right beneath the center wingbox, turning the aluminum belly into an acoustic guitar amplifier!

Once Engine 1 shows green **`AVAIL`** and matches Engine 2's idle numbers:
1. **After Start Flow:** Rotate **`ENG MODE`** back to **`NORM`** (packs reopen), switch **`APU BLEED OFF`**, set **ENG ANTI-ICE** if OAT ≤ 10°C + visible moisture/contaminated ramp, and switch **`APU MASTER SW OFF`**. Pull **GROUND SPOILERS** up to **ARM**, hit **RUDDER TRIM `RESET` (`0.0`)**, set **FLAPS `1`** (**`CONF 1+F`**: Slats 18°, Flaps 10°—or `2`/`3` per Takeoff Calc), roll the **Pitch Trim Wheel** to your `PERF TAKE OFF` `THS` value inside the green band, check **`SD STS`** (`NORMAL`), and release the pushback tug (`NW STRG DISC` disappears).
2. **Flight Controls Check (`SD F/CTL`):** Slowly hold Full Up / Down / Left / Right on the sidestick and watch all control surfaces respond symmetrically; then click and hold **`PEDAL DISC`** on the captain's tiller while sweeping Full Left and Full Right Rudder so the nosewheel stays uncoupled from your pedal check!
3. **Rolling Out on Pure Idle Thrust:** Flip **NOSE `TAXI`** and **RWY TURN OFF `ON`**, release the **Parking Brake**, and marvel at the **78-inch LEAP-1A26s**—at light-to-medium weights, the A320neo begins rolling cleanly on **pure IDLE thrust** (if heavy, nudge gently to ≤ 30% $N_1$ to break inertia, then back to IDLE). Tap the toe brakes immediately for a **Brakes Check**—confirm symmetrical deceleration and verify the triple-indicator **`BRAKE PRESS`** drops to **zero** (proving Green normal brakes are active instead of Yellow alternate!).
4. **Steering Geometry & Carbon Brake Craft:** Keep the yellow taxi line tucked right along the **vertical grey bar between your PFD and ND** and slightly over-steer tight 90° turns. Your left-hand tiller deflects the nosewheel **±75°**, while your rudder pedals only give **±6°** (tapering to 0° by 130 kt). Keep straight taxi speed **≤ 30 kt** (**≤ 20 kt** in turns above 76 t; **8–10 kt** in tight corners). Remember how **carbon-carbon brakes** actually wear: abrasive wear depends mostly on **how many times you touch the pedals**, not how hard you press! Never drag the brakes—let speed build gently toward 25–30 kt, make **one crisp, smooth brake application down to ~10 kt**, and release completely. Watch `SD WHEEL`: if brake temps climb toward **300°C**, switch **`BRAKE FAN ON`**.

---

## Chapter 4: Before Takeoff, `T.O CONFIG` & The Kinetic Energy of 72 Knots

Pull up to the runway holding point. Arm **`AUTO BRK MAX`** on the main panel, verify your Flaps, Pitch Trim, FCU Initial Altitude, `V1 / VR / V2`, `FLEX TEMP`, and `FD ON` (`1FD2`), check `SD WHEEL` shows all four brakes **< 300°C** (and switch `BRAKE FAN OFF` before takeoff), press **`CALLS -> ALL`** on the overhead to trigger **`CABIN READY`**, and press **`T.O CONFIG`** on the ECP.

Verify the **E/WD `T.O MEMO`** is **100% green with zero blue lines**: `AUTO BRK MAX`, `SIGNS ON`, `CABIN READY`, `SPLRS ARM`, `FLAPS T.O`, `T.O CONFIG NORMAL`.

*Wait—why does `AUTO BRK MAX` only arm itself for a Rejected Takeoff above **72 knots**?*

Think about kinetic energy: $E_k = \frac{1}{2}mv^2$. Because energy scales with the **square** of velocity, rejecting a 79-tonne takeoff at 140 knots dumps nearly **four times** the heat into your four carbon brake stacks as rejecting at 70 knots—over **200 megajoules** of energy turned into glowing 1,000°C carbon friction in fifteen seconds! Below 72 knots, a pilot can safely modulate smooth manual braking without jolting the cabin or slamming the nosegear strut if they merely retard throttles during a taxi-speed hiccup. Above 72 knots, every split-second of reaction delay burns 50 meters of runway—so the instant you snap both thrust levers back to `IDLE` above 72 kt, **Ground Spoilers** pop up automatically and **`AUTO BRK MAX`** applies full anti-skid pressure instantaneously!

When Tower clears you to line up, set Radar **`SYS 1`** and **`PWS AUTO`**, switch **TCAS `TA/RA` (`ABV`)** and **XPDR `AUTO`/`ON`**, flip **STROBE `ON`**, **LANDING `ON`**, **NOSE `T.O`**, **RWY TURN OFF `ON`**, set ND **`ARC` 10–20 NM** with **`CSTR`** and SimBridge **`TERR ON ND`**, check final clear, and roll onto the centerline.

---

## Chapter 5: Takeoff, `FLEX` Thermodynamics & The Levers That Never Move

Cleared for takeoff! Start the **`CHR`** chronometer, push the sidestick **half-forward** to keep firm weight on the nose tire, advance both thrust levers smoothly to **~50% $N_1$**, wait two seconds for symmetrical spool-up, and push cleanly into **`FLX/MCT`** (or **`TOGA`** if runway-limited or contaminated).

*Hold on—what on earth is a **"FLEX +55°C"** takeoff? Why are we lying to the computers about the outside temperature?*

Pure turbine metallurgy and thermodynamics! A jet engine's thrust is limited by air density and how hot its turbine blades can run without creeping or cracking (**1,060°C** max TO/GA EGT on the LEAP-1A26). On a cool 15°C morning with a long 3,000-meter runway and a 65-tonne A320neo, full **27,120 lbf** `TOGA` thrust per engine is massive overkill—it blasts the 2-stage HP turbine with unnecessary thermal stress every single cycle! When you type an assumed temperature like **`+55°C`** into `FLX TO TEMP`, you are telling FADEC: *"Pretend it is a scorching 55°C desert afternoon, and only give me the reduced thrust I actually need for this runway!"* Dropping peak turbine temperature by even 30°C–50°C cuts thermal-fatigue blade wear exponentially—saving airlines millions of dollars in hot-section overhauls while full `TOGA` remains a single one-inch wrist push away if an engine ever quits!

Scan your FMA immediately: **`MAN FLX +XX`** (or **`MAN TOGA`**) | **`SRS`** / **`CLB`** | **`RWY`** / **`NAV`** | **`A/THR`** (blue) | **`1FD2`**. Steer with rudder pedals only (never touch the tiller!), smoothly release forward stick between **80 kt and 100 kt**, keep EGT ≤ **1,060°C** ($N_1 \le 101.0\%$, $N_2 \le 116.5\%$), and pull your hand off the thrust levers at **`V1`**—above 100 kt, you only reject before $V_1$ for fire, engine failure, reverser unlock, red ECAM warning, or an unflyable jet!

At **`VR`** (cyan `o`, ~125–155 KIAS), pull smoothly at **~3° per second** (count *"one-one-thousand... five-one-thousand"*) to **~15°–18° nose-up**, tracking the green **SRS** bar ($V_2 + 10$ kt; watch rotation rate so you stay well clear of the tailstrike margin). Confirm positive climb and raise **GEAR UP**—well below **$V_{LO}$ retraction (220 KIAS / M0.54)**!

*Wait—why is gear extension allowed up to **250 KIAS**, while gear retraction is capped at **220 KIAS**?* Aerodynamic hinge moments on the big main-gear doors! When extending, aerodynamic drag and gravity help pull the gear down and lock it; when retracting, hydraulic actuators must shove heavy gear struts and wide barn-door panels straight uphill *against* dynamic pressure ($q = \frac{1}{2}\rho V^2$)!

Passing **Thrust Reduction Altitude (~1,500 ft AGL)**, the FMA flashes **`LVR CLB`**. Pull both levers back one click into **`CL`**—FMA snaps to **`THR CLB`** and **`A/THR`** turns solid white. Engage **`AP1`** above 100 ft AGL (typically 400–1,000 ft).

From this second until you are **20 feet above the destination runway**, **those two thrust levers stay parked motionless in `CL`!** Unlike a Boeing where servo motors physically walk the throttles back and forth, Airbus thrust levers act as a **thrust ceiling**: placing them in `CL` authorizes `A/THR` to modulate thrust silently between Idle and Max Climb. At Acceleration Altitude, clean up the wing strictly on the PFD speed tape—if departing `CONF 2`/`3`, select `FLAPS 1` passing green **`F`**, then `FLAPS 0` passing green **`S`** (and if you forget from `CONF 1+F`, Airbus automatically retracts the flaps to slats-only `CONF 1` at **210 KIAS** before the 215 kt $V_{FE}$ limit!). Disarm **GROUND SPOILERS**, turn **NOSE** and **RWY TURN OFF `OFF`**, and climb away.

---

## Chapter 6: Climb, Cruise, Bending Relief & The Laws That Kept 155 People Alive

Let the A320neo climb smoothly in **Managed `CLB`** (push `ALT` UP to respect SID constraints), **Open `OP CLB`** (pull `ALT` DOWN for unrestricted direct climb), or **`EXPED`** (best-rate climb at Green Dot speed—never climb at high altitude in `V/S`, which can bleed airspeed into the stall band!). Pull Baro to **`STD`** at Transition Altitude; passing **10,000 ft**, retract **LANDING** lights (retracting those wing-root lamp pods cuts noticeable aerodynamic drag and cabin rumble!), switch **SEAT BELTS `OFF`** in smooth air, and let speed rise to **290–300 KIAS / Mach 0.78** (safely beneath **$V_{MO}$ 350 KIAS / $M_{MO}$ 0.82**). Use **ENG ANTI-ICE** whenever TAT ≤ +10°C and SAT > −40°C with visible moisture (adding **WING ANTI-ICE** if ice accretes).

Level off at **FL340–FL390** (certified ceiling **FL398 / 39,800 ft**, chosen so the dual packs hold cabin altitude ≤ 8,000 ft within the **+8.6 PSI** safety relief differential) cruising at **Mach 0.78** (~445–455 KTAS).

### Sharklets & The 5-Tank Bending-Relief Ballet
Glance out the cockpit side window at those tall **2.4-meter Sharklets** curving skyward. Every wing generates lift from high pressure underneath and low pressure on top; at a blunt wingtip, that high-pressure air leaks sideways around the edge and rolls up into energy-sapping **wingtip vortices** (**induced drag**, $D_i \propto L^2 / (\rho V^2 b^2)$). Those 2.4-meter blended Sharklets act like aerodynamic fences that weaken the tip vortex and increase the wing's effective aspect ratio—trimming fuel burn by **up to 3.5–4%** on longer sectors (about **900 tonnes of $\text{CO}_2$ saved per airplane per year**)!

Now press **`FUEL`** on the ECP and watch the A320neo's **5-tank fuel system** (**19,046 kg** max) perform a clever structural-engineering trick:
1. **Center Tank (6,622 kg) burns FIRST:** Transferred automatically into the Inner Wing Tanks (pausing whenever slats are extended on takeoff).
2. **Inner Wing Tanks (2 × 5,519 kg) burn SECOND:** Feeding both LEAP-1A26s directly.
3. **Outer Wing Tanks (2 × 693 kg) stay FULL until the very end:** Only when **either** Inner Tank drops to **750 kg** do all four transfer valves latch open to gravity-drain both Outer Tanks inward!
- *Why save 1,386 kg of fuel way out near the wingtips until the last hour of the flight?* **Wing-root bending relief!** In cruise, 70 tonnes of upward aerodynamic lift bends the wings skyward like an archer's bow. Parking heavy kerosene *inside the outer wings* pulls downward right where lift pushes upward—canceling bending stress at the wing root so Airbus can build a lighter, longer-lived wing spar! *(Keep an eye on fuel temperature too: Jet A-1 freezes at **−47°C**, Jet A at **−40°C**.)*

### Seven Computers & Normal Law
While `AP1` flies smoothly, remember what sits between your sidestick and the hydraulic actuators: **seven flight control computers** (**2 ELACs**, **3 SECs**, **2 FACs**) running **Normal Law**.
- In **pitch**, your sidestick doesn't command elevator angle—it commands **C\* vertical load factor**! Let go of the stick and the A320 holds **1.0g** (a rock-solid flight path, automatically re-trimming the horizontal stabilizer as speed, thrust, or flaps change). Pull full back or push full forward and the computers enforce structural limits (**−1.0g to +2.5g** clean / **0g to +2.0g** with flaps) and pitch limits (**+30° / −15°**).
- In **roll**, stick deflection commands roll rate; release the stick anywhere inside **±33° bank** and the airplane stays neatly banked hands-free! Beyond 33°, it gently springs back unless you hold stick pressure up to the hard **±67°** bank wall.
- Pull full aft stick at slow speed and **Alpha Protection** locks the wing right at maximum lift ($\alpha_{\text{MAX}}$) without stalling—while **Alpha Floor (`A.FLOOR`)** automatically slams both engines to **`TOGA LK`** full power! Dive past $V_{MO}/M_{MO}$ and **High-Speed Protection** smoothly pulls the nose back up.

Does all that digital envelope protection really matter when the sky turns upside down? Ask the 155 people who walked off the wings of an A320 in the middle of the Hudson River.

> **Historical Detour — January 15, 2009: US Airways Flight 1549 (`N106US`) & The APU That Saved Normal Law**
>
> Ninety seconds after lifting off LaGuardia Runway 4 on a frigid January afternoon in 2009, **US Airways Flight 1549**—an **Airbus A320-214 (`N106US`)** carrying **155 people**—plowed straight through a flock of Canada geese at 2,818 feet. Both engines lost virtually all thrust instantly. Within seconds, Captain **Chesley "Sully" Sullenberger** did something remarkable that wasn't even at the top of the dual-engine-failure checklist: **he immediately started the APU** while First Officer **Jeffrey Skiles** worked the relight drill!
>
> Years later, the **NTSB final report (`AAR-10/03`)** revealed just how pivotal that split-second APU start was: without the APU generator coming online to back up the drop-down Ram Air Turbine, the A320 would have shed flight-control computers and degraded out of **Normal Law**! Because Sully woke the APU, `N106US` stayed in full **Normal Law** all the way down to the icy Hudson. While Sully scanned bridges, ferries, and glide path, Normal Law autotrimmed the glider continuously and—below 150 feet—engaged **Alpha Protection**, holding the wings squarely at peak lift so the jet could never tip-stall into Manhattan! True to physics, the NTSB also noted a subtle trade-off: Alpha Protection prevented Sullenberger from pitching even higher in the final seconds to soften the **13 ft/s** splashdown (nearly four times the 3.5 ft/s certification sink rate). Yet the fuselage held intact, the wings kept the jet afloat, and all **155 souls** survived—the most dramatic real-world proof of Airbus flight-control engineering ever recorded.

---

## Chapter 7: Slippery Wings, Energy Math & The Stabilized Approach Ladder

Ten to fifteen minutes before **Top of Descent (TOD)**, prepare your descent—because a slippery supercritical wing topped with 2.4-meter Sharklets and pushed by high-idle 78-inch LEAP fans hates shedding speed and altitude at the same time!

1. **Destination Prep & `PERF -> APPR`:** Pull destination METAR/ATIS via **flyPad** or MCDU **`ATSU -> AOC MENU -> WX REQUEST`**. Confirm landing weight **≤ 67.4 t (MLW)** and winds within limits (**≤ 38 kt** demonstrated crosswind dry, **≤ 10 kt** tailwind; **CAT II/III Autoland: 30 kt HW / 20 kt XW / 10 kt TW**). Verify arrival STAR/Approach on `F-PLN` and confirm the arrival ILS auto-tuned on **`RAD NAV`**. On **`PERF -> APPR`**, enter **`QNH`**, **`TEMP`**, **`MAG WIND`**, **`TRANS FL`**, chart minimums (`BARO` or `RADIO`), and landing flaps (**`CONF FULL`** standard; if landing **`CONF 3`** in gusty winds, also press overhead **`GPWS -> LDG FLAP 3`**!). Select **`AUTO BRK LO`** (long dry runways) or **`AUTO BRK MED`** (short/wet runways—never `MAX`, which is RTO only!).
2. **TOD Math & Managed Descent:** Cross-check the ND's white **`(T/D)`** hockey stick against energy reality:
   $$\text{Descent Distance (NM)} \approx \frac{\text{Altitude to Lose (ft)}}{1{,}000} \times 3 + 10\text{ NM (deceleration buffer)}$$
   Dial your cleared lower altitude into `ALT` and **Push `ALT` UP** for **Managed Descent (`DES`)** (`THR IDLE` | `DES` | `NAV`), monitoring the green **Vertical Deviation dot ("yo-yo")** on the PFD. Need an immediate unrestricted dive ignoring STAR constraints? **Pull `ALT` DOWN** for **Open Descent (`OP DES`)**. If tailwinds push you high (`MORE DRAG` on PFD), smoothly deploy **Speedbrakes up to ½ (`HALF`)**—the autopilot automatically caps spoiler deflection at half, and speedbrakes are inhibited altogether in `CONF FULL`!
3. **Passing Transition Level & 10,000 ft:** Push Baro (`UP`) back to local **QNH** (match Captain, FO, ISIS). Passing **10,000 ft**, turn **LANDING Lights `ON`**, **SEAT BELTS `ON`**, press **`LS`** on the EFIS panel to summon magenta ILS diamonds (leave `LS` **OFF** if flying a managed **`FINAL APP`** RNAV/RNP approach!), confirm deceleration to **250 KIAS**, and set **TCAS `BLW`**.
4. **The Stabilized Approach Configuration Ladder:** Passing the magenta circled **`(D)` (Decel Point)** (~15–20 NM out), `APPR PHASE` activates automatically (or activate manually on `PERF` if vectored) and slows toward **Green Dot** (best clean $L/D$, ~205–215 KIAS). Walk smoothly down the configuration ladder:

| Approach Gate / Distance | Target Speed | Flap / Slat Selection | Gear / Spoilers / Notes |
|:--- |:--- |:--- |:--- |
| **~15–20 NM (`(D)` Point)** | **Green Dot** (~205–215 KIAS) | `CONF 0` (Clean) | Verify `APPR PHASE` active; **`LS` ON**; arm **`LOC`** when cleared |
| **~10–12 NM (Intercepting LOC)** | **Decel toward `S` Speed** (~185–195 KIAS) | **FLAPS `1`** (`CONF 1`: Slats 18°, Flaps 0°; max **230 kt**) | Press **`APPR`** on FCU once cleared (`G/S` & `LOC` armed, or `FINAL` for RNAV/RNP) |
| **~7–8 NM (1 dot below G/S)** | **Decel toward `F` Speed** (~145–155 KIAS) | **FLAPS `2`** (Slats 22°, Flaps 15°; max **200 kt**) | `G/S*` -> `G/S` capture; press **`AP1 + AP2`** for CAT II/III Autoland |
| **~5–6 NM (2,000–2,500 ft AGL)** | **≤ 180 KIAS** (approaching `F`) | **GEAR DOWN** (max **250 kt** ext) | Arm **GROUND SPOILERS**; **NOSE `T.O`**, **RWY TURN OFF `ON`**; **`CALLS -> ALL`** |
| **~4–5 NM (~1,800 ft AGL)** | **Decel toward $V_{APP}$** | **FLAPS `3`** (Slats 22°, Flaps 20°; max **185 kt**) | Pause if landing `CONF 3`, or continue straight to `CONF FULL` |
| **≥ 1,000 ft AGL (IMC) / 500 ft (VMC)** | **$V_{APP}$** (~128–142 KIAS) | **FLAPS `FULL`** (Slats 27°, Flaps 40°; max **177 kt**) | **Stabilized!** Dial **Missed Approach Altitude** into FCU `ALT` |

Verify the **E/WD `LDG MEMO`** is **100% green, zero blue** (`LDG GEAR DN`, `SIGNS ON`, `CABIN READY`, `SPLRS ARM`, `FLAPS FULL`).

---

## Chapter 8: Flare Law, "RETARD!" & Stopping 67 Tonnes

Disconnect Autopilot at **500–1,000 ft AGL** (tap the sidestick red disconnect button twice to silence the chime), and **leave `A/THR` engaged in `CL`**! Why? Because Airbus **Ground Speed Mini** constantly watches live headwind shear and automatically nudges your target airspeed upward in gusts so your ground-referenced kinetic energy never collapses on short final!

Now pay attention to one of the cleverest pieces of human-factors control theory ever written into aircraft software: **Flare Law**.

Above 50 feet Radio Altitude, **Normal Law** autotrims continuously so neutral stick holds your exact 3° glideslope. Think about what would happen if you tried to flare in Normal Law: you'd pull back slightly, let go, and the computer would just hold whatever pitch angle you stopped at—zero "heaviness," zero feedback, way too easy to float half the runway or slam the nose!

So at exactly **50 feet RA**, the ELACs quietly flip into **Flare Law**:
1. Autotrim **freezes** and memorizes your current approach pitch (~2.5°–3°).
2. Passing **30 feet RA**, the computers deliberately start adding a smooth **−2° nose-down pitch bias** over 8 seconds!
3. Without you even realizing why it feels so natural, that subtle nose-down nudge compels you to **pull gently back on the sidestick** to raise the nose **3°–4°** (total pitch **~5°–7°**; stay safely under the **9.5°** landing tailstrike limit!) and kiss the main tires softly onto the aiming markers!

At **20 feet RA**, the synthetic voice calls **"RETARD! RETARD!"** *(A gentle French-English engineering reminder—literally "retard the thrust levers"—never an insult!)* Pull both thrust levers smoothly to **`IDLE`**, which disengages `A/THR` right as the main struts compress.

The instant the main wheels touch down with thrust levers at `IDLE`, **Ground Spoilers** snap vertically into the airstream! Why do spoilers matter far more for braking than for air drag? Look at friction physics: $F_f = \mu N$. Right after touchdown, your wings are still carrying half the airplane's weight—meaning normal force $N$ on the tires is light and brakes can't bite hard. Dumping lift with ground spoilers instantly slams all **67 tonnes** onto the four main tires so **`AUTO BRK LO`/`MED`** bites the runway cleanly! Lower the nosewheel gently (never hold the nose floating in the air), pull levers back into **`REV MAX`** (green **`REV`** on E/WD), track centerline strictly with rudder pedals, and stow reversers smoothly back to **`REV IDLE`** at **70 kt** and full **`IDLE`** by **60 kt** so the giant 78-inch LEAP fans don't vacuum runway gravel or re-ingest hot exhaust gas! Tap manual toe brakes to disconnect Autobrake and vacate cleanly at **≤ 15 kt** (≤ 10 kt for 90° exits).

*(Flying in zero-visibility fog? With **`AP1 + AP2`** active, **`LS` ON**, and winds inside **30 kt HW / 20 kt XW / 10 kt TW**, watch the FMA perform a full **CAT 3 DUAL Autoland**: **`LAND`** -> **`FLARE`** -> pull levers to `IDLE` at the **10 ft `RETARD`** callout -> **`ROLL OUT`** tracking the localizer straight down the centerline!)*

---

## Chapter 9: Cool-Down, Heat Soak & Putting the Jet to Bed

Clear of the runway hold-short bars: push **GROUND SPOILERS** down to **DISARM**, retract **FLAPS `0`**, set **STROBE `AUTO`**, **LANDING `RETRACT`**, **NOSE `TAXI`**, **Weather Radar `SYS OFF` / `PWS OFF`**, **TCAS `STBY`**, **ANTI-ICE `OFF`**, and wake up the **APS3200 APU** (`MASTER SW ON` -> `START ON`) so power and bleed air are ready before you pull onto the stand.

Keep an eye on **two hidden thermal clocks** during taxi-in:
1. **3-Minute LEAP-1A26 Idle Cool-Down:** Running reverse thrust heats the turbine casings right before shutdown. Letting both LEAP-1A26s run **at least 3 minutes at idle / low taxi power** lets the HP turbine shrouds and shaft cool evenly—shrinking the thermal stratification that causes bowed-rotor motoring delays for the next crew!
2. **Brake Heat Soak (`SD WHEEL`):** Carbon brake temperatures actually keep *rising* for several minutes after you stop braking as heat conducts outward from the friction surfaces into the temperature sensors! If any brake climbs past **300°C** (amber arc), press **`BRAKE FAN ON`**—and if any brake is **> 500°C**, place **Chocks** first and **release the Parking Brake** so glowing brake discs don't clamp and fuse together!

Turning onto the stand, switch **NOSE** and **RWY TURN OFF `OFF`** so you don't blind the marshaller, stop on the `A320` line, set **PARKING BRAKE `ON`**, and place **Chocks** via **flyPad -> Ground Services**. Confirm **APU `AVAIL`** (or **EXT PWR `ON`**), switch **APU BLEED `ON`**, verify your **3-minute cool-down** is complete, and flip **ENG MASTER 1 & 2 `OFF`**. Once $N_1$ drops below ~10%, kill the **BEACON `OFF`**, switch **SEAT BELTS `OFF`**, turn all six **FUEL PUMPS `OFF`**, connect the jetway/doors via flyPad (or GSX), and verify remaining fuel.

Securing for the night? Turn **ADIRS `IR 1–3` OFF**, **CREW OXYGEN `OFF`**, **EMER EXIT LT `OFF`**, **NO SMOKING `OFF`**, **NAV & LOGO / all exterior lights `OFF`**, **APU BLEED `OFF`**, and **APU MASTER SW `OFF`**. Wait ~2 minutes for the APS3200 to finish its cool-down and close its intake flap, disconnect **EXT PWR**, and press **BAT 1 & BAT 2 `OFF`**.

Six glass screens go dark. Down in the belly, the PTU is finally asleep. Not bad for a day's work with seven computers and two woven-carbon fans!

---

## Epilogue: Meet the Siblings — Why the A319neo and A321neo Fly So Differently

Before you walk up the jetbridge, look out the terminal window at the two gates flanking your A320neo: a stubby **A319neo** on the left, and a sleek, stretch-limousine **A321neo** on the right. Every pilot rated on the A320neo can legally climb into either cockpit tomorrow morning—yet physics ensures the three siblings have wildly different personalities:

- **The A319neo (`33.84 m`, 75.5 t MTOW, up to 3,700 NM):** Chop **3.73 meters** out of the fuselage while keeping the exact same **122.6 m²** wing, **35.80 m** Sharklets, and 5-tank fuel bay, and wing loading ($W/S$) plummets. Powered by ~24,000-lbf `LEAP-1A23/24` engines, the A319neo climbs like a homesick angel out of hot, high-altitude airports, turns inside a nimble **20.5-meter** radius, lands slow (~122–135 KIAS), and enjoys a forgiving **13.9° compressed / 15.5° extended** tailstrike limit!
- **The A321neo / LR / XLR (`44.51 m`, 93.5 t to 101 t MTOW, up to 4,700 NM):** Stretch the fuselage by **6.94 meters** (+4.27 m forward of the wing, +2.67 m aft), boost thrust up to **32,000–35,000 lbf** (`LEAP-1A30/32/33/35A`), and almost every structural and aerodynamic assumption changes:
  1. **Double-Slotted Fowler Flaps:** Lifting up to **101 tonnes** off normal runways required a reinforced **128 m²** wing with **double-slotted flaps**—channeling high-energy under-wing air through two successive slots so the wing generates massive lift at just **25°** `CONF FULL` deflection (further optimized on the XLR) while raising $V_{FE}$ limits (`243 / 225 / 215 / 195 / 186 kt` on A321neo) to match heavier **140–155 KIAS** approaches!
  2. **No Outer Wing Tanks—Jet Pumps, ACTs & the XLR Rear Center Tank:** The A321 deletes the A319/A320's outer wing tanks entirely, replacing them with two large unified wing tanks fed from the center tank via **Venturi jet pumps**. To conquer 4,000 NM transatlantic routes, the **A321LR** bolts up to **three removable Additional Center Tanks (ACTs)** in the cargo holds (97 t MTOW); to reach an astonishing **4,700 NM**, the **A321XLR** integrates a permanent **12,900-liter Rear Center Tank (RCT)** straight into the aft fuselage belly (101 t MTOW)—effectively replacing the Boeing 757 on thin intercontinental routes!
  3. **Tail Swing & The 9.7° Tailstrike Ceiling:** That extra 2.67 meters of aft tailcone pushes the minimum turning radius to **27.5 meters** (making the **tail** swing wider than the wingtips during tight taxi turns!) and shrinks the geometric tailstrike limit from **11.7°** (A320) down to just **9.7° compressed / 11.2° extended**. On the A321, you rotate gently at **2°–2.5°/s** and fly a crisp, shallow **4.5°–5.5°** touchdown flare—never pulling back to salvage a bounce!

*(Want to fly all three classic CEO siblings—including dual **CFM56-5B** and **IAE V2500-A5** engines and A321 **ACT** fuel management? Check out the paired **Fenix A320ceo Family** guides!)*

---

## Pocket Reference — All the Numbers on One Napkin (Airbus A320-251N / LEAP-1A26)

### 1. Power, Thrust Detent & Configuration Schedule

| Flight Phase | Thrust Lever Detent | Typical $N_1$ / $N_2$ | EGT Target | Flap / Slat Config | Gear / Spoilers | Target Airspeed / Mach |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Ground Idle / Warm-Up** | `IDLE` | ~19% $N_1$ / ~68% $N_2$ | ~520°C (< 750°C start) | `CONF 0` | DOWN / Disarmed | 0 kt (2–3 min warm-up if cold) |
| **Taxi (Straight / Turn)** | `IDLE` (≤ 30% breakaway) | ~19–30% $N_1$ | ~520–580°C | `CONF 1+F` (set after start) | DOWN / ARMED | ≤ 30 kt straight / 8–10 kt turns |
| **Takeoff Roll** | `FLX/MCT` or `TOGA` | 85–101% $N_1$ | ≤ 1,060°C (5-min limit) | `CONF 1+F` (or `2`/`3`) | DOWN / ARMED (`MAX`) | $V_1$ / $V_R$ (~125–155 KIAS) -> $V_2 + 10$ |
| **Initial Climb (> THR RED)** | `CL` (`A/THR` Active) | `THR CLB` (~82–92% $N_1$) | ≤ 950°C | Retract at `F` -> `1`, `S` -> `0` | UP / Disarmed | 250 KIAS (< 10,000 ft) |
| **En Route Climb** | `CL` (`A/THR` Active) | `THR CLB` | ≤ 950°C | `CONF 0` (Clean) | UP / Disarmed | 290–300 KIAS / M0.78 |
| **Normal Cruise (FL340–398)** | `CL` (`A/THR` Active) | `MACH` (~78–86% $N_1$) | ~720–860°C | `CONF 0` (Clean) | UP / Disarmed | **M0.78** (~445–455 KTAS) |
| **Descent (TOD -> 10,000 ft)** | `CL` (`A/THR` Active) | `THR IDLE` (~22–32% $N_1$) | ~480–580°C | `CONF 0` (Spdbrk ≤ ½) | UP / Retracted | M0.78 -> 280–300 KIAS -> 250 KIAS |
| **Intermediate Approach** | `CL` (`A/THR` Active) | `SPEED` (~30–50% $N_1$) | ~520–650°C | `CONF 1` -> `CONF 2` | UP -> DOWN (2,000–2,500 ft) | Green Dot -> `S` -> `F` Speed |
| **Final Approach (Stabilized)** | `CL` (`A/THR` Active) | `SPEED` (~40–55% $N_1$) | ~560–700°C | `CONF FULL` (or `CONF 3`) | DOWN / ARMED (`LO`/`MED`) | **$V_{APP}$ (~128–142 KIAS)** |
| **Flare & Rollout** | `IDLE` (at 20 ft) -> `REV` | Idle -> Reverse | ≤ 950°C | `CONF FULL` | Auto-Spoilers + Autobrk | Stow Rev by 60–70 kt; vacate ≤ 15 kt |
| **Gate Cool-Down & Cutoff** | `IDLE` -> `MASTER OFF` | ~19% $N_1$ / ~68% $N_2$ | ~520°C | `CONF 0` | Chocks / Park Brk | Min **3 min** idle before cutoff |

---

### 2. Airspeed, Flap, Wind & Structural Limitations

| Limitation / Parameter | Primary Limit (KIAS / Mach) | Operational / Engineering Notes |
|:--- |:--- |:--- |
| **$V_{MO}$ / $M_{MO}$** (Max Operating Speed) | **350 KIAS / Mach 0.82** | Clean configuration; crossover near FL245 ISA |
| **$V_{FE}$ — CONF 1** (Slats 18°, Flaps 0°) | **230 KIAS** | Holding & initial approach slats-only configuration |
| **$V_{FE}$ — CONF 1+F** (Slats 18°, Flaps 10°) | **215 KIAS** | Standard takeoff config; flaps auto-retract to `CONF 1` at **210 KIAS** |
| **$V_{FE}$ — CONF 2** (Slats 22°, Flaps 15°) | **200 KIAS** | Takeoff & glideslope-intercept approach configuration |
| **$V_{FE}$ — CONF 3** (Slats 22°, Flaps 20°) | **185 KIAS** | Takeoff, intermediate approach, or alternate landing config |
| **$V_{FE}$ — CONF FULL** (Slats 27°, Flaps 40°) | **177 KIAS** | Standard landing configuration (speedbrakes inhibited) |
| **$V_{LO}$** (Max Gear Extension) | **250 KIAS / Mach 0.60** | Normal Green hydraulic extension limit |
| **$V_{LO}$** (Max Gear Retraction) | **220 KIAS / Mach 0.54** | Lower than extension due to gear-door airloads |
| **$V_{LE}$ / $M_{LE}$** (Max Gear Extended) | **280 KIAS / Mach 0.67** | Maximum flight speed with gear locked down |
| **Max Tire Ground Speed** | **195 kt** | Nose and main landing gear tire centrifugal limit |
| **Max Windshield Wiper / Window Speed** | **230 KIAS** (Wipers) / **200 KIAS** (Window) | Structural wiper & sliding cockpit window limits |
| **Max Operating Altitude** | **FL398 (39,800 ft)** clean / **FL200 (20,000 ft)** flaps | Ceiling ensures cabin altitude stays ≤ 8,000 ft |
| **Flight Maneuvering Load Factor** | **−1.0g to +2.5g** (Clean) / **0g to +2.0g** (Flaps) | Enforced automatically by Airbus Normal Law |
| **Max Crosswind (Dry, incl. Gusts)** | **38 kt** demonstrated landing (**35 kt** TO) | Autoland limits: **30 kt HW / 20 kt XW / 10 kt TW** |
| **Max Tailwind (Takeoff / Landing)** | **10 kt** landing (**10–15 kt** takeoff per airline ops) | Observe 10 kt standard unless 15 kt TO option authorized |
| **Nosewheel Steering / Taxi Speed** | **±75°** Tiller (**±6°** Pedals) / **30 kt** straight | Max **20 kt** in turns > 76 t (**8–10 kt** tight 90° turns) |

---

### 3. Weights, Fuel, Engine & Systems Operating Limits

| System / Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **Max Ramp / Taxi Weight (MRW)** | — | Per OFP | **79,400 kg (79.4 t / 175,047 lb)** |
| **Max Takeoff Weight (MTOW — FBW A32NX)** | — | Per OFP | **79,000 kg (79.0 t / 174,165 lb)** |
| **Max Landing Weight (MLW — FBW A32NX)** | — | Per OFP | **67,400 kg (67.4 t / 148,591 lb)** |
| **Max Zero Fuel Weight (MZFW — FBW A32NX)** | — | Per OFP (OEW **42,500 kg**) | **64,300 kg (64.3 t / 141,757 lb)** |
| **Takeoff Center of Gravity (CG)** | **16% MAC** | 25%–33% MAC (Aft = lower drag) | **40% MAC** |
| **Total Usable Fuel (5 Tanks — FBW A32NX)** | Final Res (30 min) | 2× Outer (693) + 2× Inner (5,519) + Ctr (6,622) | **19,046 kg (41,989 lb / ~23,724 L)** |
| **Fuel Temperature (Jet A-1 / Jet A)** | **−47°C** (Jet A-1) / **−40°C** (Jet A) | −35°C to +35°C | **+54°C** |
| **LEAP-1A26 Static Thrust** | ~19% $N_1$ (Idle) | `CL` / `FLX` / MCT | **120.64 kN (27,120 lbf)** (5-min TO/GA; 10-min OEI) |
| **Rotor Speeds ($N_1$ / $N_2$)** | ~19% $N_1$ / ~68% $N_2$ (Idle) | 100% Ref: 3,856 RPM ($N_1$) / 16,645 RPM ($N_2$) | **101.0% $N_1$ (3,894 RPM) / 116.5% $N_2$ (19,391 RPM)** |
| **EGT (Exhaust Gas Temperature)** | ~520°C (Idle) | 520°C – 1,025°C (**1,025°C** MCT max) | **750°C** Grd Start / **875°C** Air Start / **1,060°C** TO/GA *(1,065°C 30s)* |
| **Engine Oil Pressure** | **17.4 PSI** (Idle) / **29 PSI** (MCT) | **35 – 90 PSI** | Regulated by FADEC / lubrication unit |
| **Engine Oil Temperature & Quantity** | **10.6 qt** dispatch floor (8.9 + 0.45/hr) | **50°C – 130°C** | **140°C** continuous / **155°C** transient (15 min) |
| **Hydraulic Pressure (GREEN / BLUE / YELLOW)** | Low-press caution < 1,450 PSI | **3,000 PSI (±200 PSI)** | **3,200 PSI** max; PTU triggers at **> 500 PSI** ΔP |
| **Electrical Power (2× IDG / APS3200 APU / RAT)** | 25.5 V DC min (`BAT 1 & 2`) | **2× 90 kVA** IDGs (115V / 400 Hz) | **90 kVA** APU Gen / **200 A** per TR / **5 kVA** RAT |
| **Cabin Pressurization Differential** | **−1.0 PSI** (Max Negative) | ~6,000–7,400 ft cabin at FL370–390 | **+8.6 PSI** Safety Relief Valve (+8.06 PSI normal max) |
| **Carbon Brake Temperature (4 Main Brakes)** | Ambient | < 300°C before takeoff | **300°C** Takeoff Limit (no park brk > **500°C** w/ chocks) |
