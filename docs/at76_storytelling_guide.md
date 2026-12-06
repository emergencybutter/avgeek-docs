# The Airplane That Parks One Propeller to Run the Air Conditioner
### A First-Principles Physics, Quirks & History Guide to the ATR 72-600 (DeltaWing Simulations — X-Plane 12)

> *"Memorizing a checklist tells you which switch to push at 10,000 feet. Understanding the physics tells you why a Franco-Italian airliner locks one propeller in a vise on the ramp, refuses to fly with flaps in freezing rain, and turns two spinning fans into a set of barn-door airbrakes."*

---

## Prologue: Walking Up to a Beautifully Stubborn Machine

Walk across a regional airport apron toward a parked **ATR 72-600** (ICAO: `AT76`, type-certified as the **ATR 72-212A** with the Thales New Avionics Suite), and within ten seconds you will spot three things that make any curious engineer stop dead in their tracks and tilt their head.

First, look at the tail. Sticking straight down from the aft belly to the concrete like a giant aluminum kickstand is a slender strut—ground crews call it the **tail prop** or **"pogo stick."** Why on earth does a modern 23-tonne commercial airliner need a kickstand?

Second, watch the boarding process. The cargo loaders are shoving suitcases into a big door right behind the cockpit on the **forward left** side, while seventy-odd passengers are strolling all the way to the **back** of the airplane to climb an integral airstair door behind the wings. Almost every jetliner on earth does the exact opposite.

Third, listen closely. There is **no auxiliary power unit (APU)** screaming out of a tiny exhaust hole in the tail cone. Instead, the **right-hand engine (#2)** is whistling cheerfully away at idle—pumping cool air into the cabin and keeping all five cockpit LCDs glowing—while its six-bladed composite propeller sits **completely, eerily frozen** at `0 RPM`.

Wait a second. How do you run a 2,750-shaft-horsepower turboprop engine with its propeller clamped dead still without snapping the shaft in half?

That single question unlocks the entire soul of the ATR 72-600. This is an airplane built by engineers who hated dead weight more than they loved convention. Every strange switch, lever, and quirk you are about to operate in the **DeltaWing Simulations ATR 72-600** for **X-Plane 12** exists because two European aerospace giants sat down in 1981 and asked: *what is the absolute minimum mass, fuel burn, and runway length needed to carry seventy people reliably between small towns, islands, and mountain strips?*

> **Historical Detour — The 1981 Franco-Italian Marriage:**
> On **November 4, 1981**, France's **Aérospatiale** (today part of Airbus) and Italy's **Aeritalia** (today Leonardo S.p.A.) signed an equal-partnership accord merging their competing regional airliner studies into a new joint venture: **ATR**—*Avions de Transport Régional* in French, *Aerei da Trasporto Regionale* in Italian. Work was split straight down the blueprint: Italy builds the semi-monocoque fuselage and T-tail in Naples (Pomigliano d'Arco), France builds the high wing (using carbon-fiber composites for roughly 30% of the wing's weight, trimming 20% off wing mass!) in Bordeaux, and every aircraft comes together on the final assembly line in **Toulouse**.
>
> The 42-seat **ATR 42** made its maiden flight on **August 16, 1984**. Airlines immediately clamored for more seats on the same frugal architecture, so ATR launched the stretched **ATR 72** on **January 15, 1986**. The prototype ATR 72 first flew on **October 27, 1988**, and entered revenue service exactly one year later, on **October 27, 1989**, with launch customer **Finnair**—who famously ordered a rare front passenger door option so their ATRs could dock directly with Helsinki Airport's jet bridges! In October 2007, ATR launched the glass-cockpit **-600 series** (first flight **July 24, 2009**), combining **Pratt & Whitney Canada PW127M** engines, six-bladed **Hamilton Sundstrand 568F** composite propellers, and a Thales five-LCD flight deck.

Let's climb the aft airstair, step past the forward cargo bulkhead, and fly this remarkable piece of physics from Cold & Dark to shutdown.

---

## Chapter 0: Getting Your Bearings in the DeltaWing Cockpit

Before we touch a switch, let's get our units and X-Plane 12 add-on quirks straight—because good physics starts with good measurement.

### The Metric/Imperial Trap
The ATR 72-600 flies in **Knots (`KIAS` / `KTAS`)**, **Feet**, and **Degrees Celsius (`°C`)**, while standard European ATR loadsheets, fuel gauges, and SimBrief profiles default to **Kilograms (`kg`)** (with pounds selectable in airline/EFB preferences). Mixing `lb` and `kg` between your SimBrief OFP, the DeltaWing EFB, and the Thales MCDU is the fastest way to compute nonsense V-speeds. Throughout this guide, weights are given as **`kg (lb)`** with `kg` primary so you never lose track of a factor of 2.2046.

### DeltaWing Simulations XP12 Toolkit
A few add-on-specific tools make flying the DeltaWing ATR 72-600 vastly more natural:
- **SkunkCrafts Updater:** Always run the **SkunkCrafts Updater** before loading X-Plane 12 so you have the latest systems, flight-model, and sound revisions.
- **Throttle Quadrant Overlay:** Turn on the **Throttle Quadrant Overlay** in the EFB settings if you fly with hardware throttles. Because an ATR pilot lives by physical detents (`REV` / `GI` / `FI` / `RAMP` / `NOTCH` / `MAX PWR`), seeing your real-world throttle position overlaid against the virtual ATR gates eliminates guesswork during takeoff and flare.
- **Persistent Aircraft State:** DeltaWing saves every switch, fluid level, brake wear state, and panel configuration between sessions—even surviving a crash to desktop. Select Cold & Dark on the EFB if you want a clean morning start.
- **Interactive EFB & Interlocked Ground Ops:** Import your **SimBrief** plan (syncing trip/reserve fuel and payload), browse **Navigraph Charts**, and run ground services (GPU, chocks, tail stand, refueling, cargo, catering, boarding, water/lavatory) with realistic **door and boarding interlocks**—either in real time, instantly, or via the one-button turnaround sequencer.
- **Editable Yoke Notes & Forward Attendant Panel (FAP):** Click the clipboard paper on either yoke to type or sketch ATIS, clearances, and V-speeds; head back to the cabin (or open the EFB) to operate the fully modeled **FAP** for cabin lighting and `ACW SVCE BUS` control.
- **Electronic Checklists & Real Consequences:** The center **EWD** includes ATR's real interactive normal/abnormal/emergency checklists and hundreds of FWS cautions—and mistakes carry real X-Plane 12 consequences, from **tire bursts** (brake misuse or exceeding 165 kt GS) to **propeller ground strikes** and **visible structural icing** that only clears when the boots actually cycle.

---

## Chapter 1: Cold & Dark — Fulcrums, Dark Cockpits & Three Flavors of Electricity

### The Physics of Not Doing a Wheelie on the Ramp
Open the **EFB Tablet**, import your **SimBrief OFP**, set **Wheel Chocks IN**, connect the **External GPU**, deploy the **Tail Stand**, and open the **Aft Left Passenger Door** and **Forward Left Cargo Door** to begin loading. Keep your weights within certified limits: Max Taxi **23,170 kg (51,081 lb)**, **MTOW 23,000 kg (50,705 lb)**, **MZFW 21,000 kg (46,296 lb)**, Max Payload **7,250 kg (15,982 lb)**, Max Fuel **5,000 kg (11,024 lb)** across two **2,500 kg (5,510 lb)** wing tanks (max imbalance **730 kg / 1,609 lb**).

Now pause and think like a physicist about that little **tail stand** under the back of the airplane.

Picture the ATR 72-600 from the side as a giant seesaw. The fulcrum is the **main landing gear**, tucked neatly into aerodynamic blisters under the mid-fuselage right below the high wing. Forward of the fulcrum sit the cockpit, avionics bay, and forward cargo hold; aft of the fulcrum stretches the long rear cabin and tall T-tail. The tipping torque around the main gear is simply:

$$\tau = \sum_i m_i \, g \, x_i$$

where $x_i$ is each mass's distance aft of the main gear axis. On an empty ATR, the center of gravity sits comfortably *ahead* of the main gear, pinning the nosewheel firmly to the tarmac. Now open the **aft passenger door** and let thirty passengers walk up the rear airstair and queue in the rear aisle before the forward rows or cargo hold have any weight. Suddenly $\sum m_i g x_i$ flips positive aft of the fulcrum—and without that aluminum tail prop catching the rear fuselage, the entire 13-tonne airliner smoothly lifts its nosewheel into the air and smacks its tail onto the asphalt!

> **Historical Detour — Why ATR Puts Luggage in Front and People in Back:**
> Rear-door passenger boarding wasn't an eccentricity—it was acoustic and operational genius. On a turboprop, the loudest, highest-vibration zone in the fuselage is the **propeller plane** just aft of the cockpit, where blade-tip pressure pulses hammer the aluminum skin 100 to 120 times per second. By putting the **cargo compartment** right inside that noisy forward zone, ATR did two brilliant things at once: passengers sit farther back in a dramatically quieter cabin, and on quick island turnarounds passengers climb on and off the rear airstair far away from spinning props and hot exhaust. The one trade-off—tail-tipping geometry during boarding—is solved in five seconds by snapping in the famous ATR "pogo stick."

### Mechanical Safety & The "Dark Cockpit" Power-Up
Before touching electrical power, run your mechanical safety sweep:
1. **Parking Brake:** **SET** (verify Emergency/Parking Brake accumulator **≥ 1,600 PSI**—that nitrogen-charged sphere stores enough pressure for **6 full emergency brake applications** even if every hydraulic pump dies).
2. **Landing Gear Lever:** **DOWN**.
3. **Gust Lock:** **ENGAGED**. Look at how clever this mechanical lever is: it locks the cable-driven elevators and ailerons against ramp wind gusts *and* physically erects a metal stop blocking the Power Levers from advancing past low taxi thrust. You literally cannot forget to release the Gust Lock and try to take off—the throttles won't let you!
4. **Power Levers (PL 1 & 2):** **GI (Ground Idle)**. **Condition Levers (CL 1 & 2):** **FUEL SO**.
5. **Flaps:** `0°` (UP). **Wipers:** OFF. **Fire Handles:** IN and guarded.

Now wake up the airplane:
1. **Battery Master (`BAT`):** **ON** (verify Main & Emergency battery voltage **≥ 24V**).
2. **External Power (`DC EXT PWR` / `AC EXT PWR`):** Confirm green `AVAIL`, then press **ON**. Notice the light goes *out*—welcome to the European **Dark Cockpit** philosophy: in normal continuous operation, every overhead pushbutton stays dark, so any lit amber or white tile instantly screams *"look at me!"*
3. **Press the DC `AUX HYD PUMP` Button:** Tucked near the captain's right hip, this little pushbutton runs a battery-powered auxiliary hydraulic pump on the **Blue** system for **30 seconds**, topping the Blue system and Brake Accumulator straight up to **3,000 PSI**.
4. **Fire & Smoke Tests:** Press **ENG 1 & 2 FIRE TEST** and **SMOKE / AVIONICS TEST** (confirm CRC chime, red handles, EWD alerts).
5. **Nav Lights:** **ON** (this also illuminates the tiny **Ice Evidence Probe** outside your left windshield!).

### Why Does an ATR Have *Three* Electrical Networks?
Peek at the overhead electrical panel and you'll spot a curious acronym: **`ACW`** — **Alternating Current Wild Frequency**. Why "wild"?

On a Boeing or Airbus jet, each engine spins an AC generator through a heavy, finicky mechanical transmission called a Constant Speed Drive (CSD / IDG) that holds generator shaft speed mathematically locked so AC output stays strictly at **400 Hz**. ATR engineers looked at two heavy CSDs, shook their heads, and asked: *what actually needs 400 Hz on a turboprop?* Only the sensitive avionics and instruments—which draw just a few hundred watts! The real power hogs—**3,000 PSI hydraulic pump motors, windshield heaters, propeller de-ice mats, and landing lights**—are simple resistive heaters and induction motors that couldn't care less whether the AC frequency is 341 Hz or 488 Hz!

So ATR bolted two lightweight, air-cooled **20 kVA brushless ACW generators** directly onto the **Propeller Reduction Gearboxes** with zero CSDs. As propeller speed $N_p$ changes between 70% and 100%, the electrical frequency $f$ swings proportionally with shaft RPM $N$ and generator pole count $p$:

$$f = \frac{p \cdot N}{120} \quad \Longrightarrow \quad 341\text{ Hz (at }70\%\text{ }N_p\text{)} \;\longleftrightarrow\; 488\text{ Hz (at }100\%\text{ }N_p\text{)}$$

Meanwhile, clean **115V / 26V 400 Hz** constant-frequency AC for the Thales glass cockpit comes from two solid-state **500 VA Static Inverters** fed by the **28V DC** network (which is itself powered by two **Starter-Generators** geared to the engines' high-pressure `NH` shafts, plus a backup **TRU** converting ACW to DC). Elegant, lightweight, and—as we're about to see in Chapter 2—it creates one unforgettable quirk in Hotel Mode.

### MCDU, FGCP & Overhead Flow
1. **Thales MCDU:** Load your SimBrief flight plan, enter **ZFW** and **Block Fuel** (double-check `kg`!), program **SID / Enroute / STAR**, cruise level (max **FL250**, typically FL180–FL240), and compute **Flaps 15°** takeoff speeds ($V_1$, $V_r$, $V_2$, **White Bug**, **Red Bug**) and send them to the PFDs.
2. **Yoke Notes:** Jot down ATIS, QNH, initial altitude, squawk, and $V_1 / V_r / V_2$ on the captain's yoke clipboard.
3. **FGCP:** Set **QNH** on both PFDs and **IESI**, dial initial cleared altitude (`ALT SEL` armed), set runway heading, switch **`FD` ON**.
4. **Overhead Flow:** `BLUE` & `GREEN HYD PUMPS` **ON** (`X FEED` OFF), `FUEL PUMPS 1 & 2` **ON** (`X FEED` OFF), Pressurization **AUTO** (check `LDG ELEV`), `PACK 1 & 2` **ON**, `BLEED 1 & 2` **ON**, `RECIRC` **ON**, `PWR MGT` **`TO`**, `ATPCS` **ARMED**, `EEC 1 & 2` **ON**, and **Beacon ON** when doors close for start.

---

## Chapter 2: Hotel Mode & Engine Start — The Physics of a Decoupled Shaft

Now let's answer the riddle from the tarmac: how do you run **Engine #2** with its propeller clamped completely motionless in **Hotel Mode**?

### Inside the Three-Shaft PW127M
Look inside a **Pratt & Whitney Canada PW127M**, and you won't find a single solid axle running from nose to tail. You'll find **three completely separate concentric shafts**—and **zero mechanical connection** between the gas generator and the propeller!
1. **Low-Pressure Spool (`NL`):** Centrifugal LP compressor + LP turbine.
2. **High-Pressure Spool (`NH`):** Centrifugal HP compressor + HP turbine—this shaft drives the rear accessory gearbox, including the **28V DC Starter-Generator** and fuel/oil pumps.
3. **Free Power Turbine (`NP`):** Sitting behind the HP and LP turbines is an independent two-stage **free turbine** spun *purely by the rushing stream of hot exhaust gas*—like a pinwheel held in front of a hair dryer! That free turbine turns a two-stage **Propeller Reduction Gearbox (RGB)** that drives the six-blade **Hamilton Sundstrand 568F** propeller, the **ACW generator**, the **Propeller Valve Module (PVM)**, and (on Engine #2 only) a hydraulic disc brake called the **Propeller Brake**.

Hold a finger on that pinwheel in front of a hair dryer. Does the hair dryer explode or stall? Not at all! The hot air simply slips past the stationary pinwheel blades and exits out the exhaust duct! That is **Hotel Mode**: clamp the hydraulic Propeller Brake onto Engine #2's reduction gearbox, spin up the `NH` / `NL` gas generator to ~66–71% `NH`, and you have **28V DC electrical power** (driving both 400 Hz static inverters!) plus **hot compressor bleed air** feeding Pack 2 for cabin air conditioning—while the propeller stands dead still at `0% NP`!

And notice the instant consequence of our Chapter 1 electrical layout: because **ACW GEN 2** sits on the *Propeller Reduction Gearbox*, locking the #2 prop freezes ACW GEN 2 at `0 RPM`! That's why in Hotel Mode all DC and 400 Hz avionics buses are alive, **but ACW Bus 1 & 2 remain OFF**—meaning no main ACW hydraulic pumps, no windshield/prop anti-ice, and no ACW landing/taxi lights until you release that brake.

> **Historical Detour — Why Hotel Mode Killed the APU:**
> On a regional airliner flying six to eight 45-minute hops a day into tiny islands and mountain strips with no ground power carts, an independent tail-cone APU looks tempting—until you weigh it. A conventional APU installation adds roughly **120–150 kg** of dead weight (engine, gearbox, firewall, fire bottle, ducting, extra fuel lines), pushes empty CG even farther aft toward our tail-tipping fulcrum, and adds a third turbine to maintain and overhaul. By exploiting the PW100 family's free-turbine architecture with a compact hydraulic disc brake on Engine #2's gearbox, ATR gave airlines self-sufficient electrical power and air conditioning anywhere on earth at a fraction of the weight and cost—turning one main engine into an onboard "hotel" power plant.

### Engaging the Propeller Brake & Starting Engine #2
Never fight the Propeller Brake switch—it obeys **five strict mechanical/hydraulic interlocks** before lighting the green **`READY`** lamp:
1. Aircraft **on the ground** (gear struts compressed).
2. **Gust Lock:** **ENGAGED** (you must not be able to advance Power Levers against a locked brake!).
3. **CL #2:** **`FUEL SO`** (or **`FTR`**).
4. **Engine #2 Fire Handle:** **IN**.
5. **Blue Hydraulic Pressure > 2,100 PSI:** Pulse the **DC `AUX HYD PUMP`** button to pressurize the Blue system to 3,000 PSI.
6. Confirm green **`READY`** light, lift the guard, and set **Propeller Brake ON** → amber `UNLK` flashes briefly, then blue **`PROP BRK`** illuminates steady.

Now start **Engine #2**:
1. Confirm `FUEL PUMP 2` ON and `PL #2` at `GI`.
2. Rotate **Engine Start Selector** to **`START A`** (odd legs) or **`START B`** (even legs—alternating exciters catches latent failures).
3. Press **`START 2`**. Watch **`NH`** climb and **Oil Pressure** rise positively.
4. At **`NH` ≥ 10% (10–15%):** Move **CL #2** to **`FTR`**.
5. Watch light-off like a hawk on the EWD:
   - **ITT Limits:** Normal peak ~650–730°C. Max **800°C** unlimited; **800–840°C** max **20 seconds**; **840–950°C** max **5 seconds**. Exceeding **950°C** = instant **`CL` → `FUEL SO`** and **`OFF / START ABORT`**! (Starter duty limit: max **3 starts / 90 seconds** combined, then **4 minutes** cooling OFF.)
   - **45% `NH`:** Starter cuts out automatically (`START 2` light out).
   - **61.5% `NH`:** **DC GEN 2** comes online automatically!
   - **Stabilized Hotel Mode:** `NH` ≥ **66%** (typically 67–71%), Oil Press **≥ 40 PSID** (55–65 PSID above 75% NH), **ITT ≤ 715°C**, `NP` = **0%**, Oil Temp unlimited up to **120°C** (120–125°C max 20 min).
6. Disconnect **External GPU** (`EXT PWR` OFF, remove cart on EFB), finish loading, lock all doors, and **REMOVE THE TAIL STAND & CHOCKS**!

### Releasing the Prop Brake & Starting Engine #1
Once cleared to push back and right prop is visually clear:
1. Confirm **Gust Lock ENGAGED**, **CL #2 in `FTR`**, pulse **DC `AUX HYD PUMP`** (> 2,100 PSI) → green **`READY`** light ON.
2. Select **Propeller Brake OFF** → watch `#2 NP` spin up gently as the feathered blades break free.
3. Advance **CL #2** to **`AUTO`**. Instantly, `#2 NP` accelerates to ground-idle governing (~70–82%), **ACW GEN 2** roars online, the automatic Bus Tie Contactor (`BTC`) energizes **both ACW Bus 1 & 2**, and both **Blue and Green 3,000 PSI hydraulic pumps** jump to life!
4. Clear left prop, verify `FUEL PUMP 1` ON, `PL #1` at `GI`, and press **`START 1`** (cross-start assists main battery with DC GEN 2 from 10% to 45% `NH`).
5. At **`NH` ≥ 10%:** Move **CL #1** to **`FTR`**; monitor ITT (< 840°C / 20s, < 950°C / 5s), starter cutout at **45% `NH`**, `DC GEN 1` online at **61.5% `NH`**, stabilized `NH` ≥ 66%.
6. Return **Start Selector** to **`OFF / START ABORT`**, and move **CL #1** to **`AUTO`**. **ACW GEN 1** comes online, `BTC` opens cleanly, and the Hamilton Sundstrand **synchrophaser** locks both propellers into dead-quiet acoustic phase!

> **The Physics of Synchrophasing (Why the Cabin Stops Humming):**
> Have you ever ridden in an older twin-prop airplane and heard that hypnotic, teeth-rattling *whoom... whoom... whoom...* throbbing through your seat? That is pure acoustic wave interference: when two propellers spin at slightly different frequencies $f_1$ and $f_2$, their pressure waves drift in and out of phase at the beat frequency $f_{\text{beat}} = |f_1 - f_2|$. Even if both props spin at the *exact* same RPM, if their blades hit the fuselage sidewall simultaneously, the pressure peaks add constructively! The ATR's **PEC (Propeller Electronic Control)** tracks six magnetic targets on each propeller bulkhead and actively nudges the slave propeller's blade pitch by fractions of a degree so both props spin at identical RPM *and* at an exact phase offset that cancels cabin noise peaks.

---

## Chapter 3: After Start & Taxi — Blue, Green & Beta Range

### After-Start Flow
1. **Level 1 Ice Protection:** Switch **Probes Heating** (`CAPT`, `F/O`, `STBY`) **ON** and **Windshield Heating (`L` & `R`) ON**—mandatory on *every* flight after pushback. (If ground icing exists—**SAT ≤ +5°C** and wet/visible moisture—also turn ON **Level 2 Anti-Icing**: Props, Engine Air Intakes, Horns + **`CONT RELIGHT`** ignition.)
2. **Flaps:** Select **Flaps 15°** (driven by the **Blue** hydraulic system).
3. **Rudder TLU:** Verify **`AUTO`** and **`LO SPEED`** (full rudder travel below 185 KIAS).
4. **Trims:** Pitch Trim inside the **GREEN takeoff band**; Roll & Yaw Trim **0**.
5. **Lights & NWS:** **Taxi/Takeoff Lights ON**, confirm **Nosewheel Steering (`NWS`) ON**.

### The Blue & Green Split (Who Powers What?)
The ATR carries one unpressurized **Common Hydraulic Reservoir** in the left main gear fairing, baffled straight down the middle into **Blue** and **Green** halves (`LO LVL` alert below **2.5 L** per side; overheat alert above **121°C**; `X FEED` valve automatically slams shut on low level so one leak can never drain both sides). Both systems run at **3,000 PSI** (`LO PR` < **1,500 PSI**):
- **Blue System (ACW Bus 1 pump + DC Battery `AUX HYD PUMP`):** Flaps, Roll Spoilers, Nosewheel Steering, Engine #2 Propeller Brake, and Emergency / Parking Brakes (via accumulator).
- **Green System (ACW Bus 2 pump):** Landing Gear extension/retraction and Normal Brakes (with Anti-Skid).

### Taxiing in Beta Range
Release the **Parking Brake**. Instead of pushing throttles forward and riding your brakes like a heavy car, think about propeller blade pitch. Between **`GI` (Ground Idle)** and **`FI` (Flight Idle)** lies the **Beta Range**, where the Power Levers command blade angle directly through the PVM. Bump **PL 1 & 2** gently forward of `GI` to get rolling, then ease them right back into `GI`—flattening the six-blade discs kills forward thrust effortlessly so your **Green** normal brakes stay cool (vital in DeltaWing, where overheated brakes burst tires!). Never exceed **58% TQ** statically on the ground, avoid dwelling in the **41.6–62.5% NP** propeller resonance band, and steer tight turns cleanly with the **Blue hydraulic tiller**.

---

## Chapter 4: Holding Short — Oil-Heated Splitters & the Six-Point Guard

Turboprops skip piston magneto checks, so holding short is all about confirming four physical safeguards before entering the runway:

1. **Both Engine Oil Temperatures ≥ +45°C:** Wait—why specifically **+45°C**? Look inside the PW127M's chin air intake: a sharp metal wedge called the **inlet splitter lip** separates ram air for the compressor from bypass cooling air. ATR anti-ices that splitter lip using **hot engine oil**! Below +45°C, oil isn't hot enough to prevent stealthy intake icing (and cold oil viscosity limits bearing protection). If you taxied out single-engine, give Engine #1 time to pass +45°C before taking the runway.
2. **Gust Lock OFF & Flight Controls Check:** Release the Gust Lock and sweep yoke and rudder full travel in every axis. Remember: your **ailerons, elevators, and rudder are 100% cable-and-pushrod mechanical**—the only hydraulic assistance on the wings is the pair of **Blue-powered roll spoilers** that pop up symmetrically on the down-going wing at larger wheel deflections to give crisp roll authority.
3. **Press `T.O. CONFIG TEST`:** One pushbutton interrogates six mechanical/electronic guards simultaneously: **`PWR MGT` = `TO`**, **Flaps = `15°`**, **Pitch Trim in GREEN**, **Rudder TLU = `LO SPEED`**, **No Aileron/Gust Lock**, and **Parking Brake RELEASED**. Silence + `T.O. CONFIG OK` means you're legally and mechanically clean to fly.
4. **Final Line-Up Prep:** Cabin advised, **Transponder `TA/RA`**, **Weather Radar ON**, **Strobes & Landing Lights ON**, **CL 1 & 2 in `AUTO`**, **`ATPCS ARM`** green on EWD.

---

## Chapter 5: Takeoff & Initial Climb — The Notch, ATPCS & Shedding 216 RPM

Line up on centerline, smoothly advance **PL 1 & 2** to ~45–50% TQ to confirm symmetrical spool-up, then push both levers cleanly over the tactile **Ramp** and park them firmly in the **`NOTCH`** (confirming exact seating on the **DeltaWing Throttle Quadrant Overlay**).

With `PWR MGT` in **`TO`**, the EECs automatically command **Normal Takeoff Power: 90% TQ (2,475 SHP)** at **100% NP (1,200 RPM)** (5-minute limit; **ITT ≤ 765°C** at OAT ≥ 15°C, max **800°C**; Oil Press **55–65 PSID**; +5% **BOOST** available on the PW127M for hot-and-high fields).

### What Happens in the Milliseconds After an Engine Fails?
Suppose Engine #1 flames out just past $V_1$. In an older twin turboprop, you instantly lose half your thrust while the dead six-blade propeller windmills into a massive aerodynamic flat-plate drag disc—yanking the nose violently into the dead engine while your brain is still registering what happened.

In the ATR 72-600, **ATPCS (Automatic Takeoff Power Control System)** beats human neurology by an order of magnitude. The moment one engine's torque plunges below ~18% while the other is > ~46% in the `NOTCH`:
1. **Uptrim:** The surviving engine's EEC instantly boosts torque from **90% TQ (2,475 SHP)** up to **Reserve Takeoff: 100% TQ (2,750 SHP)** (10-minute single-engine limit).
2. **Autofeather:** After a 2.15-second confirmation window, the Auto-Feather Unit drives the failed propeller's blades smoothly to **`+78.5°` (Feather)**—slicing windmilling drag by ~80%—while locking out autofeather on the surviving engine so a glitch can never feather both sides! *(Still, never rush a hand onto a Condition Lever: always verify the dead side on the EWD before shutting anything down.)*

### Rotation, Cleanup & the Magic of 82% NP
1. **70 KIAS:** Crosscheck airspeed alive. Keep feet on rudder pedals (max dry crosswind **35 kt**; max tire speed **165 kt GS**).
2. **$V_r$ (~109–113 KIAS at mid-weight):** Smoothly rotate at 2.5–3°/sec to **~8–10° pitch** to reach **$V_2$ (~115–118 KIAS)** by 35 ft AGL.
3. **Positive Rate → Gear UP** (below **$V_{lo}$ = 160 KIAS**). Engage **`YD`** and **`AP`** (if desired) above minimum height with **`IAS`** mode selected ($V_2$ to $V_2 + 5$ kt).
4. **Acceleration Altitude (1,000–1,500 ft AGL):**
   - Dial **`IAS`** to **170 KIAS** (Normal Climb).
   - Passing the **White Bug** ($V_{mLB0}$ normal, ~126–132 KIAS; or **Red Bug** ~142–148 KIAS in icing!), retract **Flaps 15° → 0°** (below $V_{fe15}$ = 185 KIAS).
   - Leave **PL 1 & 2 untouched in the `NOTCH`** and click **`PWR MGT`** from **`TO`** to **`CLB`**.

Listen to the cockpit the instant you turn that single knob from `TO` to `CLB`: the PEC pulls both 12.9-foot propellers smoothly back from **100% NP (1,200 RPM)** to **82% NP (984 RPM)** while EEC schedules **Climb Torque** (up to **97% TQ**). Dropping 216 RPM lowers propeller blade-tip Mach number—slashing aerodynamic compressibility losses, cutting cabin noise dramatically, and keeping climb efficiency razor sharp all the way up to cruise!

---

## Chapter 6: Climb, Cruise, TLU Physics & the Roselawn Icing Revolution

### Climbing Past 185 Knots: Why the Rudder Shrinks
Climb in **`IAS`** mode at **170 KIAS** (or **190 KIAS** cruise climb; best gradient = **White Bug** / **Red Bug**, best rate = **Bug + 10**). Notice what happens silently in the tail as you accelerate past **185 KIAS**: the **Rudder Travel Limitation Unit (TLU)** automatically shifts from **`LO SPEED`** to **`HI SPEED`**.

Why? Aerodynamic force on a vertical tail fin scales with dynamic pressure—the *square* of airspeed:

$$F_{\text{fin}} \propto q = \frac{1}{2}\rho V^2$$

At $V_2$ (~115 kt), you need huge rudder deflection to hold the nose straight if an engine quits. At $V_{mo}$ (**250 KIAS**), dynamic pressure is **$(250/115)^2 \approx 4.7\times$ higher**! Slamming full low-speed rudder deflection at 250 KIAS could literally tear the tall T-tail vertical stabilizer off the fuselage. The mechanical TLU cams automatically restrict rudder deflection above **185 KIAS** to protect the tail, and unlock full authority again below **185 KIAS** for approach and landing.

### Leveling Off in Cruise (No Autothrottle Required)
Leveling at cruise altitude (max **FL250**, typically FL180–FL240, Cabin $\Delta P$ **≤ 6.35 PSI**), `ALT SEL` transitions smoothly to green **`ALT`**. Keep PL 1 & 2 in the **`NOTCH`** and rotate **`PWR MGT`** to **`CRZ`** (**82% NP / 984 RPM**, up to **94.5% TQ**; typical FL220 cruise runs ~72–82% TQ, **190–210 KIAS / 270–280 KTAS**, sipping just **~650–750 kg/hr** total—roughly 40% less fuel than a regional jet!).

Because the ATR has **no autothrottle**, if cruising low (FL120–FL160) where `CRZ` Notch power drives airspeed toward **$V_{mo}$ = 250 KIAS** ($M_{mo}$ = 0.55), simply nudge PL 1 & 2 slightly aft of the Notch to hold 220–240 KIAS. On the Thales FGCP, remember that **`LO BANK`** limits bank to **15°** (otherwise the AFCS automatically picks 27° above $V_{mHB}$ and 15° below), and toggling **`CPL`** while on VOR/LOC/LNAV reverts lateral mode to basic roll so you must re-arm your lateral mode. Monitor fuel balance well inside the **730 kg (1,609 lb)** max imbalance limit, and keep Oil Temp **45–115°C** (max 20 min 115–125°C) and ITT **≤ 800°C**.

### The Physics of Winter: Levels 1, 2, 3 & APM
Now imagine entering a dark, wet cloud deck at FL160 with **TAT = +2°C**. Here is where the ATR 72-600's hard-won engineering shines—and where DeltaWing's X-Plane 12 visible icing model rewards pilots who understand the physics:

- **Level 1 (Basic — always ON since pushback):** Probes Heating + Windshield Heating.
- **Level 2 (Anti-Icing — ON entering icing conditions: flight TAT ≤ +7°C + visible moisture, or ground SAT ≤ +5°C wet):** **Propeller Anti-Ice** (electric blade heating active above **63% NP**; 60s normal / 90s cold `SAT < -10°C`), **Engine Air Intake Boots**, and **Flight Control Horns** (electric heat on aileron/elevator/rudder balance horns so ice can never jam the mechanical control cables!).
- **Level 3 (De-Icing — ON at first sign of ice accretion):** The vibrating left-wing **Electronic Ice Detector** triggers an amber **`ICING`** alert at **0.5 mm** of ice (and visually you'll spot frost building on the **Ice Evidence Probe** outside your left windshield). Flip **Airframe De-Icing Boots ON**: pneumatic rubber boots along the wings and horizontal stabilizer inflate and crack away ice on an automatic **60-second FAST** cycle (`SAT ≥ -20°C`) or **180-second SLOW** cycle (`SAT < -20°C`). Instantly, the FMS shifts your minimum clean speed from the **White Bug** up to the **Red Bug** (~+15–20 kt higher) and arms the lower **ICING AOA** stall threshold.

> **Historical Detour — The Night Over Roselawn & the SLD Revolution:**
> On **October 31, 1994**, **American Eagle Flight 4184** (Simmons Airlines, ATR 72-212, registration `N401AM`) was holding at 10,000 feet near Roselawn, Indiana, waiting for Chicago O'Hare traffic with **Flaps 15° extended** inside an invisible layer of freezing rain and drizzle. Every transport airliner of that era—ATR included—was certified under FAA **Appendix C**, which assumed cloud droplets stayed below ~40 microns in diameter and froze cleanly on the heated/booted leading edge.
>
> Flight 4184 had flown into **Supercooled Large Droplets (SLD)**—hundreds of microns wide. Because large droplets carry much higher momentum than tiny mist droplets, they refused to curve cleanly around the wing's leading edge; instead, with Flaps 15° pitching the wing nose-down, liquid water splashed *behind* the pneumatic de-icing boots and froze into a sharp ridge right ahead of the **unpowered mechanical ailerons**. That spanwise ridge created a localized airflow separation pocket right over the aileron hinge—reversing the aerodynamic hinge moment and snapping the yoke violently into an uncommanded roll that overwhelmed the autopilot and caused a fatal spiral dive, claiming all 68 lives aboard.
>
> Out of that tragedy, ATR and regulators rewrote winter aviation worldwide: ATR extended the wing de-icing boots farther aft, **prohibited holding with any flaps extended in icing conditions** (except single-engine ops), introduced the enhanced Anti-Icing Advisory System (AAS), and invented an aviation first: the **Aircraft Performance Monitoring (APM)** system—while the FAA and EASA ultimately created **Appendix O** SLD certification rules for *every* future transport aircraft.

### How APM Watches Your Drag Coefficient in Real Time
Running inside the Multi-Purpose Computer (MPC) whenever flaps and gear are up, both engines running, SAT < 10°C, and icing/de-icing active, **APM** solves the aircraft's real-time equation of motion continuously. It knows your exact thrust (from engine torque/RPM), weight, climb rate, and air density—so it computes the exact **clean theoretical airspeed** the ATR *ought* to be flying. When unseen SLD or runback ice builds behind the boots, parasitic drag $\Delta C_D$ rises and real airspeed falls below the clean model. APM escalates in three unmistakable stages:
1. **`CRUISE SPEED LOW`** (Advisory): Speed is ~10 kt below clean prediction—verify Level 2 & 3 boots ON and watch closely.
2. **`DEGRADED PERF`** (Amber Caution): Significant abnormal drag—add power (`MCT` if needed), feel the yoke manually for any roll-trim anomaly, and ask ATC to climb/descend out of the icing layer.
3. **`INCREASE SPEED`** (Amber Caution + audio): Speed decaying toward the **Red Bug**—immediately pitch down, set **MCT (100% NP / 90.9% TQ)**, and **exit severe icing immediately**!

Keep Level 3 boots cycling until the **Ice Evidence Probe** and wings are visibly completely clear of ice before turning boots off and returning to Normal (White Bug) speeds.

---

## Chapter 7: Descent & Approach — Turning Propellers Into Airbrakes

### Planning Top of Descent & Cabin Pressure
Plan a standard **3° descent** (~**3 nm per 1,000 ft** to lose, plus 10–15 nm deceleration buffer). At **220–240 KIAS**, that's roughly **1,200–1,500 fpm** in **`VS`** or **`VNAV` (`V-FP`)** mode. Verify **Landing Elevation** on the Pressurization panel (normal cabin descent rate **-400 fpm**, or **-500 fpm** `FAST`), and enter destination winds, QNH, and landing weight in MCDU `PERF APPR` for **$V_{ref}$** (~105–115 KIAS) and **$V_{app}$** ($V_{mHB30} + 5$ kt + wind factor: 1/3 headwind or full gust, max +15 kt; typically **110–120 KIAS**).

Now pull **PL 1 & 2** smoothly back from the Notch while keeping **`PWR MGT` in `CRZ` (82% NP)**—and notice a delightful piece of turboprop physics. Jet pilots constantly complain about being "high and fast" and reaching for speedbrakes. An ATR pilot just eases the Power Levers toward **`FI` (Flight Idle)**: the constant-speed propellers flatten their blade pitch automatically to hold 82% NP, turning two 12.9-foot discs into smooth, whisper-quiet aerodynamic brakes that let you descend *and* slow down at the same time! Passing **185 KIAS**, the **Rudder TLU** unlocks back to **`LO SPEED`**.

### The Approach Configuration Dance

| Approach Phase | Target Airspeed (`KIAS`) | Flaps | Landing Gear | `PWR MGT` / `NP` | Typical Torque (`TQ`) | Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Initial Arrival / Downwind** | **180–190** | `0°` (UP) | UP | `CRZ` (**82% NP**) | ~20–35% | Below 185 kt → Rudder TLU shifts to `LO SPEED` |
| **Base / Prior to LOC Intercept** | **160–170** | **`15°`** (< $V_{fe15}$ 185) | UP | `CRZ` or `TO` | ~25–35% | Select Flaps 15° once < 185 KIAS; arm `APP` (`LOC`/`GS`) |
| **Glideslope Alive (1 Dot High)** | **145–155** | `15°` | **DOWN** (< $V_{lo}$ 170) | **`TO` (100% NP)** | ~20–30% | **Set `PWR MGT` → `TO` (`CL` `AUTO` or `100% OVRD`)** for 100% NP go-around readiness! |
| **Final Approach Fix (GS Capture)** | **125–135** | **`30°`** (< $V_{fe30}$ 150) | DOWN (3 Green) | `TO` (**100% NP**) | ~25–35% | Never select Flaps 30° above 150 KIAS |
| **Stabilized Final (500–1,000 ft AGL)** | **$V_{app}$ (110–120)** | **`30°`** | DOWN (3 Green) | `TO` (**100% NP**) | ~22–32% | Fully stabilized; **AP OFF** before minima |
| **Over Threshold (50 ft AGL)** | **$V_{ref}$ (105–115)** | **`30°`** | DOWN | `TO` (**100% NP**) | ~15–20% → **`FI`** | Smooth small flare; never chop power early at 100 ft! |

Notice why we switch **`PWR MGT` back to `TO` (100% NP / 1,200 RPM)** before glideslope capture: on final approach, spinning the propellers up to 1,200 RPM eliminates rotational inertia lag—if windshear hits or a sheep wanders onto a Highland runway, shoving the Power Levers to the Notch delivers instant, explosive Go-Around thrust! Complete your Before Landing check: **Gear 3 Green**, **Flaps 30°**, **100% NP**, **Cabin $\Delta P \le +0.35$ PSI**, **Missed Approach Altitude set**, **Lights ON**.

---

## Chapter 8: Landing — Don't Chop the Props Early!

Here is the single biggest surprise for pilots transitioning from jets to the ATR 72-600. On a 3° glideslope with Flaps 30° and 100% NP, the ATR flies slightly **nose-down (~0° to -2°)** with a huge panoramic runway view. If you follow old jet habits and chop **PL 1 & 2** straight to `FI` at 50 or 80 feet above the asphalt, the blade pitch instantly flattens on two spinning 13-foot discs—drag jumps like deploying a drogue chute, lift collapses, and you will slam the main landing gear onto the runway hard enough to rattle the galley coffee pots!

Instead, fly the ATR with finesse:
1. Disconnect **AP & YD** cleanly and carry **~15–25% TQ** right down through 50 ft AGL.
2. At **~20–30 ft AGL**, apply a gentle, measured flare—just **+3° to +5°** of pitch (never over-flare an elongated ATR fuselage or you risk a tail strike!).
3. Smoothly slide **PL 1 & 2 back to `FI` (Flight Idle)** right as the main wheels kiss the pavement, then gently lower the nosewheel onto the runway—no prolonged aerodynamic wheelies.
4. **The Idle Gate Click:** The instant both main landing gear struts compress, the mechanical **Idle Gate** snaps rearward, unlocking **`GI` (Ground Idle)** and **`REV` (Reverse, `-14°` blade pitch)**. Pulling smoothly into `GI` alone produces wonderfully firm propeller braking; on short or wet runways, lift the reverse latches into **`REV`** (up to ~60–75% TQ) and return smoothly to **`GI` by 70 KIAS** to prevent FOD or exhaust re-ingestion. Use progressive **Green** anti-skid brakes (respecting brake temperature to avoid DeltaWing tire bursts!) and clear the runway cleanly.

> **Historical Detour — From Aegean Islands to the Scottish Highlands:**
> Why did the ATR 72 outlive nearly every competitor in its class—crossing **1,000 ATR 72 deliveries on July 17, 2018**, and surpassing **1,700+ ATR 42/72 aircraft delivered across ~200 airlines in ~100 countries** while the faster Bombardier Dash 8 Q400 paused production in 2021? Pure short-field, short-sector physics. At maximum landing weight, an ATR 72-600 stops in just **915 meters (3,002 ft)**—over 350 meters shorter than a Q400—while emitting roughly **69 grams of $\text{CO}_2$ per seat-kilometer**.
>
> That combination made the ATR 72-600 the irreplaceable lifeline of geography's hardest regional networks: hopping tight, sun-baked Cycladic island runways like Paros, Mykonos, and Naxos for **Olympic Air / Aegean** and **SKY express**; punching through 35-knot North Atlantic crosswinds and sleet into the Scottish Highlands and Orkney/Shetland strips for **Loganair**; and knitting together mountain valleys and archipelagos from Corsica and Andorra to New Zealand and Indonesia.

---

## Chapter 9: Cool-Down, Hotel Mode Turnaround & Shutdown

Clear of the runway, retract **Flaps UP (`0°`)**, turn Level 2/3 ice protection **OFF**, set **Weather Radar OFF/STBY**, **Transponder `STBY`**, **Strobes & Landing Lights OFF**, and start your **2-minute thermal cool-down timer** at low thrust (`GI`). Turbine disks and oil-film bearings need those two minutes to shed heat evenly so residual oil doesn't coke into carbon varnish inside the hot section.

After 2 minutes at low power, many real-world ATR crews feather and shut down **Engine #1** (`CL #1` → `FTR`, wait ~15s → `FUEL SO`) and glide neatly into the stand on **Engine #2** alone—ready to slip straight back into **Hotel Mode**!

On the stand:
1. **Set Parking Brake**, switch **Taxi Lights OFF**, and **ENGAGE THE GUST LOCK**.
2. On the **EFB**, place **Wheel Chocks IN** and **INSTALL THE TAIL STAND** before anyone touches the aft airstair!
3. **For a Hotel Mode Turnaround:** Confirm Engine #1 shut down, move **CL #2** to **`FTR`**, verify Gust Lock ON and Blue HYD > 2,100 PSI (pulse `AUX HYD PUMP` if needed), confirm green **`READY`** light, and flip **Propeller Brake ON** → wait for steady blue **`PROP BRK`** and `#2 NP = 0%`, switch **Beacon OFF**, open the aft passenger door, and let your zero-APU power plant keep the cabin cool!
4. **For Full Cold & Dark Shutdown:** Connect External GPU (if desired), after the 2-minute cool-down move **CL 1 & 2** to **`FTR`** (wait ~15s) → **`FUEL SO`**. Once `NP` = `0%`, switch **Beacon OFF**, **Level 1 Probes/Windshields OFF**, **Fuel Pumps 1 & 2 OFF**, **Packs/Bleeds OFF**, **Blue/Green HYD Pumps OFF**, deplane with the Tail Stand installed, then close doors, disconnect GPU, switch **Nav Lights OFF**, and click **Battery Master (`BAT`) OFF**. DeltaWing's persistent state remembers every last switch position waiting for your next island hop.

---

## Pocket Reference: All the Numbers on One Napkin

### 1. Power & Configuration Schedule

| Flight Phase | `PWR MGT` | Power Levers (PL) | Condition Levers (CL) | Target `NP` (RPM) | Target Torque (`TQ`) | Flaps / Gear | Target Airspeed (`KIAS`) |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Hotel Mode (Ground)** | `TO` | `GI` | #2 `FTR` (#1 `FUEL SO`) | **0%** (Braked) | 0% (NH ≥ 66%) | `0°` / Down | 0 kt (Gust Lock ON) |
| **Taxi (Both Engines)** | `TO` | `GI` / Low Beta | `AUTO` | ~70–82% | ≤ 58% (ground max) | `15°` / Down | 10–20 kt GS |
| **Normal Takeoff (5 min)** | **`TO`** | **`NOTCH`** | `AUTO` | **100%** (1,200 RPM) | **90%** (2,475 SHP) | `15°` / Down→Up | $V_r$ ~109–113 / $V_2$ ~115–118 |
| **Reserve TO / Uptrim (OEI)** | **`TO`** | **`NOTCH`** | `AUTO` | **100%** (1,200 RPM) | **100%** (2,750 SHP) | `15°`→`0°` / Up | $V_2$ → White/Red Bug |
| **Max Continuous (MCT)** | **`MCT`** | **`NOTCH`** | `AUTO` | **100%** (1,200 RPM) | **90.9%** (2,500 SHP) | `0°` / Up | White/Red Bug + 10 |
| **Normal Climb** | **`CLB`** | **`NOTCH`** | `AUTO` | **82%** (984 RPM) | Up to **97%** | `0°` / Up | **170 KIAS** (190 cruise climb) |
| **Normal Cruise (FL200–240)** | **`CRZ`** | **`NOTCH`** (or mod.) | `AUTO` | **82%** (984 RPM) | ~72–82% (max 94.5%) | `0°` / Up | **190–210 KIAS** (~275 KTAS) |
| **Descent** | `CRZ` | Modulate (`FI`–50%) | `AUTO` | **82%** (984 RPM) | 15–45% | `0°` / Up | **220–240 KIAS** (< 250) |
| **Initial Approach** | `CRZ`→`TO` | Modulate | `AUTO` | 82% → **100%** | 20–35% | `15°` / Down | **150–170 KIAS** |
| **Final Approach** | **`TO`** | Modulate | `AUTO` (`100% OVRD`) | **100%** (1,200 RPM) | 22–35% | **`30°`** / Down | **$V_{app}$ 110–120 KIAS** |
| **Flare / Touchdown** | `TO` | Smooth to **`FI`** | `AUTO` | **100%** (1,200 RPM) | Idle at touchdown | `30°` / Down | **$V_{ref}$ 105–115 KIAS** |
| **Rollout / Reverse** | `TO` | **`GI`** / **`REV`** | `AUTO` | 82–100% | Up to ~70% REV | `30°`→`0°` / Down | Out of `REV` by **70 KIAS** |

### 2. Airspeed, Weight & Structural Limitations

| Limitation | Value | Operational Notes |
|:--- |:--- |:--- |
| **$V_{mo}$ / $M_{mo}$** | **250 KIAS** / **M 0.55** | Maximum operating speed / Mach |
| **$V_a$** (Design Maneuvering) | **175 KIAS** | Max speed for full roll/yaw deflection |
| **$V_{ra}$** (Rough Air / Turbulence) | **180 KIAS** | Recommended turbulence penetration speed |
| **$V_{fe}$ Flaps 15°** | **185 KIAS** | Maximum speed with Flaps 15° extended |
| **$V_{fe}$ Flaps 30°** | **150 KIAS** | Maximum speed with Flaps 30° extended |
| **$V_{le}$** (Gear Extended) | **185 KIAS** | Maximum speed flying with landing gear down |
| **$V_{lo}$ Extension / Retraction** | **170 KIAS** / **160 KIAS** | Maximum speed while operating gear doors/actuators |
| **$V_{wo}$** (Windshield Wipers) | **160 KIAS** | Maximum wiper operating speed |
| **Max Tire Ground Speed** | **165 kt GS** | Exceeding requires tire replacement (DeltaWing models bursts!) |
| **Rudder TLU Transition** | **185 KIAS** | `LO SPEED` (full travel) below 185 kt; `HI SPEED` above 185 kt |
| **$V_{mcl}$** (Min Control Landing) | **98 KIAS** | Minimum single-engine control speed (Flaps 15°/30°) |
| **Max Demonstrated Crosswind** | **35 kt** (dry) | **20 kt** degraded stopping / RVR ≤ 400 m; **45 kt** cargo door |
| **Max Tailwind (TO / LDG)** | **15 kt** (AFM) | Many airline SOPs restrict to **10 kt** |
| **Load Factor Limits** | **+2.5g / -1.0g** (clean) | **+2.0g / 0.0g** with Flaps or Gear extended |
| **Design Weights (`kg` / `lb`)** | Taxi **23,170 / 51,081** · MTOW **23,000 / 50,705** | MLW **22,350 / 49,272** · MZFW **21,000 / 46,296** · Max Payload **7,250 / 15,982** |
| **Usable Fuel / Max Imbalance** | **5,000 kg (11,024 lb)** total | **2,500 kg (5,510 lb)** per wing · Max imbalance **730 kg (1,609 lb)** |
| **Altitude & Pressurization** | Ceiling **FL250 (25,000 ft)** | TO/LDG alt **-1,000 to 8,500 ft** · Max $\Delta P$ **6.35 PSI** (LDG **+0.35 PSI**, neg **-0.5 PSI**) |

### 3. Engine (PW127M) & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum / Transient Limit |
|:--- |:--- |:--- |:--- |
| **Torque (`TQ`)** | — | TO **90%** (5m) · MCT **90.9%** · CLB **97%** · CRZ **94.5%** | RTO **100%** (5m dual / 10m OEI) · **106.3%** (10m) · **120%** (20s) |
| **Start ITT** | — | 650–730°C peak | **800°C** unlim · **840°C** (20s) · **950°C** (5s, abort!) |
| **Operating ITT** | — | TO ≤ **765°C** (OAT ≥ 15°C) · Hotel ≤ **715°C** | RTO / MCT **800°C** steady · **840°C** (20s transient) |
| **HP Spool (`NH`)** | **66%** (Ground Idle) | 66–101.9% | **103.2%** (34,360 RPM) steady · **106.4%** (20s transient) |
| **LP Spool (`NL`)** | — | 60–101.4% | **104.2%** steady |
| **Propeller (`NP`)** | **82%** in-flight (984 RPM) | **82%** CLB/CRZ · **100%** TO/MCT/LDG (1,200 RPM) | **101%** steady · Overspeed Gov **102.5%** · Avoid ground **41.6–62.5%** |
| **Engine Oil Pressure** | **40 PSID** (< 75% NH) | **55–65 PSID** (≥ 75% NH / above FI) | **100 PSID** (20s cold transient) |
| **Engine Oil Temperature** | **-54°C** start · **+45°C** takeoff | **45–115°C** (Hotel unlimited ≤ **120°C**) | **115–125°C** max **20 min** (Hotel: 120–125°C max 20 min) |
| **Starter Duty Cycle** | — | 1 start (~25–35s) | Max **3 starts / 90 sec** combined, then **4 min OFF** |
| **Hydraulic Pressure (Blue/Green)** | `LO PR` < **1,500 PSI** | **3,000 PSI** (Prop Brake ready > **2,100 PSI**) | Brake Accumulator min **1,600 PSI** (6 apps) · `OVHT` > **121°C** |
| **ACW Wild-Frequency Gen** | `70% NP` (**341 Hz**) | **115/200V**, 3-phase, **20 kVA** | `100% NP` (**488 Hz**) · Offline in Hotel Mode (`0% NP`) |
| **Constant-Freq AC (Inverters)** | 18 VDC input min | **115V / 26V**, **400 Hz**, 500 VA | Active in Hotel Mode from DC Buses |
| **Icing Conditions & Boots** | Ground **SAT ≤ +5°C** · Flight **TAT ≤ +7°C** | Level 1 always · Level 2 in icing · Level 3 on accretion | Boots **60s FAST** (SAT ≥ -20°C) · **180s SLOW** (SAT < -20°C) · No flaps holding in ice! |
