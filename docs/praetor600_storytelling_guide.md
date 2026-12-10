# The Magistrate in the Stratosphere: Physics, Fly-By-Wire & History of the Embraer Praetor 600
### A First-Principles Flight Narrative for Working Title Simulations / MSFS 2024 Expert Series 03

> *"Anyone can memorize a checklist; a pilot who understands what the air, the electrons, and the turbine blades are actually negotiating never gets surprised when one of them changes its mind."*

---

## Prologue: A Walk Under the Belly Skid Plate

Walk out onto a quiet FBO ramp at sunrise and look closely at an **Embraer Praetor 600 (`EMB-550`)** parked beside its super-midsize rivals. At first glance it looks almost impossibly sleek — `68 ft 1 in` long, sweeping `26.7°` wings stretched to `70 ft 6 in` by tall, sculpted winglets, a compact T-tail perched `21 ft 2 in` above the asphalt, and a nose clean enough to slice through Mach 0.83 air without breaking a sweat.

Now crouch down and peek underneath the center fuselage, right beneath the cabin floor.

*Wait a second — why on earth does a sleek, twenty-one-million-dollar intercontinental business jet have a metallic skid plate bolted onto its belly?*

That unobtrusive skeg is the single best visual tell separating a **Praetor 600** from its slightly older sibling, the **Legacy 500** — and it unlocks the entire engineering story of how this airplane came to exist.

Back in April 2008, Embraer made a gutsy bet. Until then, its large business jets (the Legacy 600 and 650) were executive conversions of its regional airliners. This time, the engineers in São José dos Campos threw away the regional-jet playbook and drew a clean-sheet midsize jet from scratch: the **Legacy 500 (`EMB-550`)**. It first flew on **November 27, 2012** and earned certification on **August 12, 2014**, bringing two things nobody had ever put into a midsize business jet before: a true **6-foot-tall, flat-floor cabin** (no sunken trench aisle to trip over) and **full closed-loop fly-by-wire flight controls** with sidesticks.

It was a technological triumph — yet customers kept asking one relentless question: *"Can it cross the Atlantic nonstop from London to New York against winter headwinds?"* At 3,125 NM, the Legacy 500 fell just short.

So Embraer went quietly to work in secret. Starting **March 31, 2018**, three test aircraft logged 300 flight-test hours before Embraer pulled the curtain back at NBAA-BACE in Orlando in **October 2018**. They had extended the wingspan by more than four feet with sweeping winglets, coaxed an extra **492 lbf** out of each **Honeywell HTF7500E (`AS907-3-1E`)** turbofan (up to **7,528 lbf** each, flat-rated to `ISA + 18°C`), and tucked **two auxiliary ventral fuel tanks** right under the belly — protected in a gear-up landing by that telltale metallic skid plate.

They named it the **Praetor 600** — from the Latin *praeire* ("to go before, to lead the way") and the ancient Roman magistrate who served as both commander and protector. Embraer's design vice president Jay Beever explained that the jet was meant to act as its owner's pathfinder. Even Embraer's own engineers underestimated what their aerodynamic and fuel upgrades had accomplished: they targeted **3,900 NM** of range and a 4,800 ft takeoff distance. When Brazil's ANAC certified the Praetor 600 on **April 18, 2019** — followed by triple certification from **EASA and the FAA on May 20, 2019** — flight test had beaten every promise: **4,018 NM** of range (4 passengers, NBAA IFR reserves) and a **4,717 ft** MTOW takeoff roll.

And in **MSFS 2024**, the **Working Title Simulations / Microsoft Expert Series 03** edition (released **December 8, 2026**, with 3D art by Asobo Studio and two-day real-aircraft audio recordings by Boris Audio Works) lets us pry open the physics under every panel. Instead of lookup tables, Working Title built a **stage-by-stage thermodynamic turbine solver**, hundreds of individual electrical circuits and live circuit breakers, three physics-based hydraulic networks, real IRS/AHRS drift, physical GPS satellite tracking, and RF terrain shadowing.

Let's walk up the airstair door, pull the seat up to the sidestick, and fly the Praetor 600 from first principles — asking *why* at every single switch.

---

## Chapter 0 — Getting Your Bearings Before You Touch a Switch

Before waking up four 15.1-inch glass screens, a good pilot checks two things: **units** and **what the simulation is actually calculating behind the glass**.

> [!IMPORTANT]
> **Units Discipline (KIAS, Mach & Pounds):**
> The **Collins Pro Line Fusion** cockpit displays speed in **Knots Indicated / Calibrated Airspeed (KIAS / KCAS)** and **Mach** above the crossover altitude (**29,833 ft** at $V_{MO}/M_{MO}$). Fuel and weights default to **pounds (lb)** — **MTOW 42,858 lb (19,440 kg)**, **MLW 37,479 lb (17,000 kg)**, **MZFW 28,660 lb (13,000 kg)**, and **16,138 lb (7,320 kg)** usable fuel. Make sure your SimBrief flight plan and MSFS 2024 EFB loadsheet speak the same weight language before pressing `SEND` on the FMS takeoff page; feeding kilograms into a pounds field will under-compute $V_R$ and $V_2$ by more than a factor of two in mass!

Here is what makes the **Working Title MSFS 2024 Praetor 600** behave differently from ordinary simulator jets:

- **The Engine Solver Calculates Real Airflow:** Air doesn't look up a curve in a table — it passes sequentially through the **single-stage fan**, **4-stage axial + 1-stage centrifugal compressor**, **annular combustor**, **2-stage HPT**, **3-stage LPT**, and **exhaust mixer**. If you forget to pull the exterior engine inlet plugs during your walkaround, air physically cannot reach the compressor, and FADEC will abort a genuine **hot start**!
- **The EFB Is an X-Ray Machine:** Working Title's custom app inside the native **MSFS 2024 EFB** exposes the guts of the airplane in real time: stage pressure ratios, combustor fuel-air temperature rise, spool torque, individual electrical contactors, hidden remote circuit breakers, axial-piston hydraulic pump swash-plate loads, fuel-hydraulic heat exchange, solar heat soaking through the fuselage skin, and actual vs. sensed fuel temperatures. It also includes **400+ triggerable failures** (individual or random, filtered by *Minor*, *Major*, or *Critical*).
- **Real-World Checklists & Synchronized Charts:** Nearly **800 pages of real Electronic Checklists** (photographed from an actual Praetor 600) live inside the Pro Line Fusion `CHKLIST` pane and react dynamically to CAS faults. Approach and airport charts sync automatically to your flight plan (with Navigraph plugin support).
- **SimBrief, HUD & Platform Realities:** SimBrief routes import through the EFB (enter payload manually and fuel via EFB or the **exterior single-point Refueling/Defueling Panel**). The left-seat waveguide **HUD** projects **Synthetic Vision (SVS)** terrain, Flight Path Vector (FPV), and Flight Path Angle (FPA) straight from inside the glass combiner (infrared EVS video is not rendered due to MSFS platform constraints; the nose EVS fairing is an optional sim attachment). The avionics run in pure HTML/JS (zero WASM hangs), support **MSFS 2024 Career Mode** and **VR**, and tolerate up to **4× sim rate** (beyond 4×, the 100 Hz FBW loop runs out of frame data).
- **Hardware Setup:**
  - Use a linear sidestick curve with a **`3–5%` center deadzone** so spring slop never fights the flight-path-stable FBW.
  - Because the Praetor 600 uses **motorized moving thrust levers** (no Airbus fixed cruise detents), leave your physical throttle still when autothrottle (`AT`) is engaged; pushing past **`~40°` TLA** on takeoff hands off to `AT` takeoff thrust.
  - Bind a reverse-thrust toggle/axis for the piggyback reverser levers, and bind a sidestick button to **`CWS / TCS`** for landing-configuration trim.
  - Do not look for a steering tiller — the real jet has none! Your **rudder pedals** drive **steer-by-wire** (`±62°` below 10 kt, tapering to `±3°–4°` by 68 kt).

---

## Chapter 1 — Cold & Dark: Walkaround, Electrons & the Tiny Jet in the Tail

### Why You Must Walk Around First
Step outside the jet before climbing aboard. Crouch beside the nose and look just below the wraparound windshield: you will not find traditional swinging metal angle-of-attack vanes sticking out into the wind. Instead, Embraer fitted **four flush digital SmartProbes**. Each probe samples pitot and angled static pressures simultaneously to compute airspeed, altitude, and AoA mathematically — no delicate mechanical bearings to freeze or bend on the ramp.

Beside them sit **two ice detectors** and, on the right forward fuselage, the flush door hiding the **Ram Air Turbine (RAT)**. Keep walking aft along the right fuselage ahead of the wing root to the **single-point Refueling/Defueling Panel** (note its push-to-unlock latch instead of a dangling tether).

1. **Pull every cover and pin:** Remove pitot/SmartProbe covers, downlock pins, wheel chocks (once brakes are confirmed set), and **both HTF7500E inlet/exhaust covers**.
2. **Fuel at the Exterior Panel:** Open the right-fuselage refueling door, power the panel on, dial your required total fuel in pounds (up to **16,138 lb / 7,320 kg** — `6,526 lb` per wing, `1,433 lb` forward ventral, `1,653 lb` aft ventral), let the automatic shutoff valves finish, and latch the door.

### A 28-Volt Airplane in a 115-Volt World
Climb the airstair, duck left past the galley into the yoke-free flight deck, and sit down. Notice how extraordinarily open the space feels without two control columns jutting through the floor. Before flicking a switch, verify **Parking Brake SET**, **Thrust Levers IDLE**, **ENG 1/2 Switches STOP** (guards down), **Landing Gear DOWN**, **Flaps 0 (UP)**, and **Speedbrake RET (0)**.

Now look up at the **Overhead Panel (Electrical)**:

1. Check **BATT 1** and **BATT 2** (`≥ 24.0 V`) and switch both **ON / AUTO**.
2. Listen closely: Boris Audio Works recorded the real Praetor 600 over two full days. You hear the heavy mechanical *clunk* of DC contactors snapping closed, followed by the soft whirr of cockpit avionics cooling fans. If a **28V DC GPU** is connected via the EFB, press **GPU** (`AVAIL` → `ON`) and listen again — the fan pitch subtly steps upward!

*Why did the fans change pitch?* Because the Praetor 600 is an **all-DC-dominant aircraft** (`28V DC` nominal), unlike heavy airliners that generate 115V 400 Hz AC via constant-speed Integrated Drive Generators. On battery alone, bus voltage sits around `24–25 V`; once a `28.0–28.5 V` GPU or generator comes online, the extra ~15% voltage spins the DC cooling blowers measurably faster — and Working Title wired the audio straight to the live electrical bus voltage.

3. Turn **NAV** lights **ON** and hold **FIRE TEST** on the Overhead Fire Protection panel to verify all engine, APU, and baggage fire loops and warnings light cleanly.

### Waking the Honeywell 36-150(EMB) APU
Now let's light the little jet tucked into the tailcone (exhausting aft-right so passengers climbing the left-side airstair don't get blasted with noise and kerosene fumes):

1. Confirm overhead **Fuel Pumps** are **AUTO** (at least one electric pump feeds the APU from the right wing tank).
2. Rotate the **APU** selector on the Overhead Panel from **OFF** → **ON**, pause 2–3 seconds while the inlet door swings open and FADEC completes its built-in test, then rotate to **START** and release.
3. Watch **APU RPM** climb to **100%** and **APU EGT** stabilize on the `STATUS / APU` synoptic. Notice the starter sound itself isn't a canned audio clip — Working Title models the starter motor's rotational inertia and RPM directly!
4. Confirm **APU GEN** comes online (`28.0–28.5 V`), disconnect GPU if used, and verify **APU BLEED ON / AUTO**, **XBLEED AUTO**, and **PACK AUTO**.

Wait — why does the cabin temperature actually creep *up* on a sunny afternoon before the PACK kicks in? Because Working Title's **ECS physics model** computes heat transfer across the aluminum/composite fuselage skin from **direct sunlight**, adds the waste watts from the **avionics racks**, and even sums **passenger metabolic heat**! Once the single air-conditioning PACK spins up its air-cycle machine, compressed bleed air expands across a cooling turbine — dropping temperature via adiabatic expansion ($T_2/T_1 = (P_2/P_1)^{(\gamma-1)/\gamma}$) — and cools the cabin back toward your dialed `21–22°C`.

---

## Chapter 2 — Pro Line Fusion: Inertial Drift, Satellites & Digital Dispatch

Four **15.1-inch Collins Pro Line Fusion Adaptive Flight Displays** glow to life — three across the main instrument panel and a fourth angled atop the Center Pedestal. You drive them like a precision workstation using the **Cursor Control Panel (CCP)** trackball beside each thigh and the tactile, alphabetical **Multifunction Keyboard Panel (MKP)** (yes, alphabetical — fewer columns across the narrow pedestal makes one-handed hunt-and-peck faster in turbulence than a cramped QWERTY grid).

### Why You Never Push Back Before Alignment
Verify **IRS / AHRS** alignment is running and confirm your present ramp coordinates on `IDX` → `POS INIT`, checking that the **Integrated Electronic Standby Instrument (IESI)** matches local baro with zero flags.

Why does Working Title care whether you sit still? Because inertial reference units measure acceleration and angular rate starting from an assumed dead-still Earth-rotation vector ($\Omega_\oplus \approx 15.04^\circ/\text{hr}$). If you roll the airplane during alignment, the gyros misread taxi acceleration as local gravity tilt — baking permanent pitch and drift errors into the navigation solution! Even when properly aligned, Working Title simulates genuine **IRS/AHRS drift**, tracks **actual orbital positions of GPS satellites** to calculate geometric accuracy, and computes **line-of-sight RF terrain blockage** on VHF and VOR/ILS receivers. Park in a deep Alpine bowl or descend into the Grand Canyon, and a ground VOR behind the canyon rim will fade and vanish just as Maxwell's equations demand.

### Programming the Flight in Three Minutes
1. **Route (`FPLN`):** Import from SimBrief via the MSFS 2024 EFB (or enter Origin, SID, Enroute, STAR, and Approach manually). Notice the **Charts Pane** automatically pulls and synchronizes the airport diagram and departure charts for your active route.
2. **Fuel Check (`FUEL` Synoptic):** Verify total fuel (up to **16,138 lb**), **FUEL XFEED OFF**, and **VENTRAL TRANSFER AUTO**.
3. **Weight & Balance (`PERF` → `WT & BAL`):** Enter passenger seating and baggage. Confirm **ZFW ≤ 28,660 lb**, **Ramp ≤ 42,990 lb**, **TOW ≤ 42,858 lb**, **Est. LW ≤ 37,479 lb**, and CG squarely inside the graphical envelope.
4. **Takeoff Performance (`PERF` → `TAKEOFF`):** Enter wind, OAT, QNH, runway condition, anti-ice, and flap setting (**Flaps 1** standard; **Flaps 2** short field). Verify FMS-computed **$V_1$, $V_R$, $V_2$, $V_{FS}$**, and field length, then press **`SEND`** to paint the bugs onto both PFDs and the HUD.
5. **VNAV Speed Schedule (`PERF` → `VNAV`):** Confirm climb (`250` → `270–280 KIAS` → `M 0.74–0.76`), cruise (`M 0.80` normal / `M 0.82` fast / `M 0.76` LRC), and descent (`M 0.78` → `280` → `250 KIAS` on a `3.0°` path).
6. **Glareshield / FCP & Pressurization:** Set **ALT** preselector to initial cleared altitude, **HDG** to runway heading, **BARO** to local QNH, **SPEED** collar to **FMS** (magenta), fold down the pilot **HUD** if desired, verify **PRESSURIZATION AUTO** (destination elevation auto-loaded), and run the **Before Start** Electronic Checklist.

---

## Chapter 3 — Engine Start: Inside a Real Brayton Cycle

Confirm **Cabin & Baggage Doors CLOSED**, **BEACON ON**, **Hydraulic Pumps (Sys 1/2/3 & PTU) AUTO**, **Thrust Levers IDLE**, and **Parking Brake SET**.

Why do we start **Engine #2 (Right)** before **Engine #1 (Left)**? Simple ramp courtesy and safety: the airstair door and ground handler sit on the left side, so lighting the right engine first keeps high-velocity exhaust and intake suction farthest from the boarding side while verifying pneumatic bleed and hydraulic stabilization.

1. On the Center Pedestal, lift the clear guard on **ENG 2**, rotate **STOP → RUN → START**, and release.
2. Watch what happens on the Center Display EICAS — and, if you're curious, open the **EFB Engine Inspector** right beside it:
   - The pneumatic manifold briefly closes the cabin **PACK** so all of the APU's compressed air blasts into the #2 air-turbine starter, spinning the high-pressure core (`N2`).
   - Around **`18–20% N2`**, dual-channel **FADEC** fires the igniters and meters Jet-A into the annular combustor.
   - **ITT** climbs smoothly (well under the **`860°C`** start transient redline) as the **2-stage HPT** begins driving the 4-stage axial + 1-stage centrifugal compressor, while the **3-stage LPT** spins the big front fan (`N1`).
   - Oil pressure rises promptly into the green (`≥ 35–40 PSI`), `N2` settles at **`~58–62%`** (with `N1` around `~21–24%`, ITT `~430–500°C`, fuel flow `~280–340 pph`), and **GEN 2** takes load automatically.
3. Repeat for **ENG 1 (Left)**: lift guard → **STOP → RUN → START** → release.

*Wait — why does the HTF7500E govern on `N2` at idle, then switch to `N1` once you push the thrust levers forward?*

At idle, the engine's main job isn't pushing the airplane — it's keeping the **high-pressure core (`N2`)** spinning fast enough to avoid compressor stall, sustain clean combustion, and drive the **accessory gearbox** (which turns your DC generator, fuel pump, and variable-displacement hydraulic pump). Once you demand real thrust, over 75% of the HTF7500E's thrust comes from the **bypass fan (`N1`)**, so FADEC switches to governing `N1` directly against ambient temperature and pressure.

Now try a live physics experiment in Working Title's cockpit: look at **ITT** on EICAS, then sweep your sidestick left and right! You'll actually watch **ITT tick upward by a few degrees** as the axial-piston hydraulic pumps tilt their swash plates to supply fluid to the wing actuators, demanding extra torque from the accessory gearbox and forcing FADEC to inject a tiny bit more fuel to hold `N2`. Turn on **Engine/Wing Anti-Ice** or watch the **PACK** come back online, and ITT jumps again because bleeding high-pressure compressor air away before the combustor steals mass flow from the turbine!

4. **After Start Cleanup:** Verify **GEN 1 & GEN 2** online (`28.0–28.5 V`), **Hydraulic Systems 1, 2 & 3** at **`~3,000 PSI`** (`2,800–3,200 PSI` normal band), **ENG 1/2 BLEED** feeding the PACK, **APU OFF** (letting its automatic cool-down cycle run), **WINDSHIELD HEAT ON/AUTO**, **ADS/PROBES AUTO**, and **ENG/WING/STAB ANTI-ICE AUTO**.
5. **Flight Control Check (`FLT CTRL` Synoptic):** Sweep sidestick and rudder full travel and confirm **FBW Mode = NORMAL**. Notice the sidesticks are passive (not mechanically coupled) — if both pilots push opposite directions, haptic motors shake both sticks and a voice warns `"DUAL INPUT"`. Pressing the red **Priority / AP DISC** button locks out the other stick (`"PRIORITY LEFT"` / `"PRIORITY RIGHT"`).

---

## Chapter 4 — Taxi & Before Takeoff: Steer-By-Wire, Carbon Brakes & Three Hydraulics

Set **TAXI light ON**, select **Flaps 1 (~7°)** (or **Flaps 2 (~21°)** for short runways), verify pitch trim sits in the green takeoff band, release the **Parking Brake**, and nudge thrust briefly (`~28–32% N1`) to start rolling before pulling back to **IDLE**.

Immediately test the toe brakes and steer around the first ramp corner using only your feet.

*Where did the nosewheel steering tiller go?*

Embraer deliberately deleted it! On a compact flight deck with outboard sidesticks, a left-wall tiller would crowd your forearm and complicate ergonomics. Instead, your rudder pedals talk digitally to an electro-hydraulic **steer-by-wire** actuator with speed-scheduled gain: up to **`10 kt`**, full pedal deflection turns the nosewheel a dramatic **`±62°`** so you can pivot inside tight European FBO ramps; as you accelerate down the runway, software smoothly narrows authority down to **`±3°–4°`** by **`68 kt`** so you never over-control at rotation speed.

And treat the **brake-by-wire carbon brakes** like a pro: carbon-carbon discs actually wear primarily by *number of discrete applications* (oxidation and surface shearing during each engagement) rather than gentle sustained energy, so let taxi speed build to `18–20 kt`, make one smooth firm application down to `8–10 kt`, and release — keep turns **`≤ 10 kt`**. (Should normal braking ever fail, Working Title even models the **Parking/Emergency Brake handle** with progressive, stepped pressure modulation!)

### Holding Short — Final Readiness
1. **Autobrakes:** Set **`RTO`** (Rejected Takeoff — commands full anti-skid braking automatically if you chop thrust above abort threshold).
2. **Speedbrakes:** Verify **`RET (0)`**.
3. **Takeoff Configuration Test:** Press **`T/O CONFIG`** on the Center Pedestal and listen for **`"TAKEOFF OK"`**.
4. **FCP & Guidance:** Press **`TO/GA`** on the left thrust lever (FD commands `TO / TO`, `~10°–12°` nose-up), verify **`AT`** armed, **VNAV** armed if flying a constrained SID, and **ALT** preselector set.
5. **Lights, Radar & Oil:** **STROBE** and **LANDING** lights **ON**, **Transponder TA/RA**, **MultiScan Weather Radar** (`ON` if needed) + **ADS-B In CDTI** active, and confirm **Engine Oil Temp ≥ 40°C**.

---

## Chapter 5 — Takeoff & Initial Climb: Letting the Computers Carry the Weight

Line up on the centerline, glance at the waveguide **HUD** projecting crisp green symbology straight out of the thin glass plate in front of your left eye (no heavy overhead projector box waiting to bump your forehead in turbulence), and push both thrust levers forward.

The moment the levers pass **`~40°` thrust lever angle** (roughly halfway up the quadrant), pause for half a second: the **autothrottles (`AT`)** wake up with a mechanical glide, driving both levers smoothly to the FADEC-computed **`TO`** rating — up to **7,528 lbf (33.49 kN)** per side (**5-minute limit**, extendable to **10 minutes** single-engine).

- **80 KIAS:** Crosscheck both PFDs and the standby IESI agree; confirm `N1`, `N2`, `ITT`, and oil pressure green.
- **$V_1$:** Hands off the thrust levers (mid-weight `~32,300 lb`, Flaps 1: $V_1 \approx 111$, $V_R \approx 117$, $V_2 \approx 125$, $V_{FS} \approx 144$ KIAS; scaling higher toward MTOW `42,858 lb`).
- **$V_R$:** Pull back smoothly (~2.5°–3°/sec) to tuck the aircraft symbol into the Flight Director V-bars for **$V_2 + 15$ KIAS**.
- **Positive Rate → Gear UP** (well below **$V_{LO}$ 250 KIAS**).
- **Above 400 ft AGL:** Engage **`AP`** (and verify **FMS / VNAV** speed mode on the FCP), or keep hand-flying — and marvel at what your thumb is *not* doing.

### Why You Didn't Touch the Trim Switch Once
Conventional airplanes are **speed-stable**: every time you accelerate from `135 KIAS` to `250 KIAS` or retract flaps, changing wing pitching moment ($C_m$) forces you to re-trim the horizontal stabilizer continuously.

The Praetor 600's **Normal Mode Fly-By-Wire** is **flight-path-stable** (closer in philosophy to a Dassault Falcon or Airbus than a conventional yoke jet). You point the Flight Path Vector where you want to go and let the spring-centered sidestick return to neutral; the two Flight Control Computers continuously adjust the compact horizontal stabilizer and elevators behind the scenes to hold that exact trajectory regardless of thrust, speed, or flap changes. Even better: because the computers provide artificial longitudinal stability, Embraer was able to shrink the **horizontal tailplane**, slashing trim drag across 4,000-mile legs!

And what if an engine quits right after $V_1$? The FBW computers detect the asymmetric yaw acceleration in milliseconds and automatically apply most of the required rudder and aileron to stop any wing drop — yet Embraer's test pilots deliberately tuned the software to leave a **small residual sideslip** so your seat-of-the-pants instinct immediately feels *which* engine died and invites you to finish centering the slip indicator with your foot.

At acceleration height (`1,000–1,500 ft AGL`), let FADEC shift from **`TO` → `CLB`**, retract **Flaps 2 → 1** (if used) above `V2 + 10` and **Flaps 1 → 0** passing **$V_{FS}$** (keeping below **$V_{FE}$ 1 210 KIAS**), switch **Autobrakes OFF**, and kill **TAXI / LANDING** lights passing `10,000 ft`.

---

## Chapter 6 — Climb, Cruise & Fuel Physics: 4,018 Miles at 5,800 Feet

Climb smoothly at **`250 KIAS`** below `10,000 ft`, then **`270–280 KIAS`** until intercepting **`Mach 0.74–0.76`** around `FL270–FL280` (pressing **`STD`** on both PFDs and the IESI passing Transition Altitude). At medium weights, you cross **FL300 in ~10 minutes** and settle into **FL410–FL430 in ~17–22 minutes**, stepping up to the **`FL450`** ceiling as fuel burns off.

### The Physics of a 5,800-Foot Cabin at FL450
Glance at the **`ECS`** synoptic once level at **FL450**: outside, the stratosphere sits at a thin `2.14 psi` (`-56.5°C`), yet inside the cabin your altimeter reads just **`5,800 ft`** (`11.87 psi`). Subtract the two:

$$\Delta P = 11.87 - 2.14 = 9.73\text{ psid}$$

Why is that **9.73 psid** differential such a big engineering flex? Because a cylindrical pressure vessel fights circumferential **hoop stress**:

$$\sigma_{\theta} = \frac{\Delta P \cdot r}{t}$$

Every extra pound per square inch of cabin differential demands heavier fuselage frames, thicker skins, stronger door latches, and deeper fatigue testing across tens of thousands of pressurization cycles. Most older super-midsize jets stop around `8.8–9.0 psid` (leaving passengers breathing `7,000–8,000 ft` mountain air for eight hours). By building the EMB-550 hull for **9.73 psid** — and backing up the single fresh-air/HEPA **PACK** (exchanging 100% of cabin air every 3 minutes) with a **Backup PACK mode** good all the way to **FL450** — passengers step off an eight-hour Atlantic crossing feeling markedly less dehydrated and jet-lagged.

### Automatic Ventral Tank Transfer: Bleed Air as a Fuel Pump
Now open the **`FUEL`** synoptic on an MFD (and Working Title's EFB Fuel page). If you fueled past `13,051 lb`, watch the **Forward Ventral (1,433 lb)** and **Aft Ventral (1,653 lb)** tanks slowly empty into the wings without you lifting a finger.

*How does fuel climb uphill from belly tanks below the cabin floor into the wings without extra heavy electric transfer pumps submerged in the belly?*

**Engine bleed air!** Regulated pneumatic bleed pressure gently pressurizes the sealed ventral tanks, pushing fuel from the **Aft Ventral → Forward Ventral → Left & Right Wing Tanks** automatically as the wings burn down (with gravity/level sensors controlling the sequence to keep Center of Gravity squarely inside its trim sweet spot). And in Working Title's thermodynamic solver, that bleed-air demand for ventral tank pressurization isn't free — it draws tiny real airflow from the HTF7500E compressors, just like the real airplane! Meanwhile, watch bulk fuel temperature on long polar routes so Jet-A stays safely above **`-40°C`**.

> **Historical Detour — Proving the Belly Tanks: São Paulo to Florida & Transatlantic on SAF (May 2019)**
>
> Days after winning Brazilian certification in April 2019, Embraer decided to prove the Praetor 600's ventral tanks in the real world rather than on a PowerPoint slide. On **May 8, 2019**, the newly certified jet lifted off from **São Paulo International Airport (GRU)** bound nonstop for **Fort Lauderdale, Florida (FLL)** with a 1,200 lb six-passenger-equivalent payload. Airspace restrictions forced the crew to detour west around Venezuela over Colombia — stretching the ground track to **3,904 NM** (`3,678 NM` air distance) — yet the Praetor 600 touched down in Florida with full NBAA IFR reserves still sloshing in the wings.
>
> Eight days later, on **May 16, 2019**, the same jet launched from **Teterboro, New Jersey (TEB)** across the North Atlantic to **Farnborough, UK (FAB)** — covering roughly **3,000 NM** on `15,000 lb` of fuel that included **3,000 lb of Sustainable Alternative Jet Fuel (SAJF)** — arriving in time to headline the May 18 *"Fuelling the Future"* biofuel showcase before flying on to EBACE Geneva, where EASA and the FAA jointly awarded triple type certification on **May 20, 2019**.

### Active Turbulence Reduction, Load Alleviation & Envelope Walls
Pick your cruise speed on the FMS `PERF` → `CRZ` page:
- **Long-Range Cruise:** **`Mach 0.76`** (~433 KTAS at FL450) — unlocks the full **4,018 NM** range.
- **Normal / Optimal Cruise:** **`Mach 0.80`** (~445–455 KTAS, burning `~1,560–1,750 pph` total, giving **3,719 NM** range).
- **High-Speed Cruise:** **`Mach 0.82`** (up to **466 KTAS**, burning `~1,800–1,950 pph` total; never exceed **$M_{MO}$ 0.83** / **$V_{MO}$ 320 KIAS**).

Hit a patch of clear-air jet-stream chop at FL430, and you experience the Praetor 600's signature party trick: **Active Turbulence Reduction**. The two Flight Control Computers sample inertial accelerometers and SmartProbe air-data ~**100 times per second**, pulsing the elevators and multifunction wing spoilers in tiny counter-phase deflections to cancel vertical gust acceleration *before* it reaches the passengers' coffee cups — all while holding altitude strictly inside RVSM tolerances.

Behind the scenes, the exact same dual-computer, triple-hydraulic architecture (`3,000 PSI` nominal across Systems 1, 2, and 3, complete with variable-displacement axial-piston pumps, priority valves, torque-based **PTU**, and fuel-cooled hydraulic heat exchangers) enforces two layers of Normal Mode protection:

- **Soft Limits:** Bank past **`33°`** or pitch past **`+30° / -15°`** and release the stick — the aircraft smoothly rolls/pitches back inside the normal box.
- **Hard Limits (Non-Overridable in Normal Mode):**
  - **Load Factor & Active Load Alleviation:** Capped at **`+2.5g / -1.0g`** clean (**`+2.0g / 0.0g`** with any flaps out). Above **`2.0g`**, **Active Load Alleviation** symmetrically deflects *both* ailerons upward — shifting lift inboard toward the wing root to slash bending moment without adding structural aluminum weight!
  - **Low-Speed / High-AoA Protection:** Pull the throttles to idle and hold full aft stick: at `1.13 V_S`, the autothrottles automatically wake up to rescue speed; even with `AT` manually turned off, FBW caps AoA at `V_AOA` (~8% above stall in level flight) and `V_LIM` = `1.03 V_S` with full aft stick while keeping full roll authority. That is why the Praetor 600 **does not even have a stick shaker**!
  - **Overspeed Protection:** Push past **`320 KIAS / M 0.83`**, and the autothrottles retard while FBW gently pitches the nose up to bleed speed without locking out bank maneuvers.
- **Direct Mode Reversion:** Lose 3 of 4 SmartProbes or both Hydraulic Systems 1 and 2 (or flip the overhead `FBW` switch manually), and the jet cleanly reverts to **Direct Mode** — straight stick-to-surface feel with zero protections and manual pitch trim. And if *all* normal electrical power ever vanished, the **Ram Air Turbine (RAT)** pops automatically out of the right nose (or via right-seat manual release) to power essential flight controls, avionics, and radios at any altitude above **`135 KIAS`**.

> **Historical Detour — From Maltese Debut to Flexjet's 110-Jet Praetor Armada (2019–2026)**
>
> The very first customer Praetor 600 left São José dos Campos on **June 28 / July 1, 2019** for European charter operator **Luxwing** in Malta. Months later, fractional-ownership giant **Flexjet** — already an enthusiastic operator of Embraer's Legacy 450 and 500 — stepped forward as the **Praetor fleet launch customer**, signing a landmark order for 64 Embraer jets (Praetor 500s, Praetor 600s, and Phenom 300Es) with deliveries kicking off in December 2019. By 2026, the wider Flexjet group was operating **more than 110 Praetor 500 and Praetor 600 aircraft** across North America and Europe (including a dedicated Farnborough terminal for transatlantic London–New York owners) and signed on again as the launch customer for the next-generation **Praetor 600E**!

---

## Chapter 7 — Descent & Approach: Taming Energy at 3.0° — and 5.5°

Roughly **80–100 NM** before Top of Descent (`~135–145 NM` from destination at FL450 for a clean `3.0°` idle descent), program your arrival and approach on `PERF` → `LANDING`, confirm **Estimated Landing Weight ≤ 37,479 lb**, check your FMS-computed **$V_{REF}$** (`108–116 KIAS` typical at `29,000–34,000 lb`), click **`SEND`**, and verify the synchronized approach chart on your MFD.

Dial the **ALT** preselector down before reaching `TOD` and let **`VNAV / VPATH`** pull the autothrottles toward idle (`Mach 0.78` → `280 KIAS` → `250 KIAS` below `10,000 ft`, switching from `STD` back to local QNH at Transition Level, turning **LANDING** lights and **FASTEN SEATBELTS** **ON** at `10,000 ft`, and verifying the ventral belly tanks are empty).

If ATC keeps you high, pull the **Speedbrake Lever** smoothly to deploy the wing's multifunction spoilers — just remember their smart safety logic: below **`160 KIAS`** (or at high thrust/AoA), the spoilers **auto-stow** to preserve lift margin and flash `"SPEEDBRAKE LEVER DISAGREE"` on CAS until you physically slide the lever back to `RET (0)`.

### Normal Approach Progression (3.0° ILS / RNAV LPV / SA CAT I SVGS)
Follow the Praetor 600's smooth step-down schedule (remembering its **4 extended flap detents: `1 / 2 / 3 / FULL`**):

| Approach Segment | Target Airspeed | Flap Setting | Gear / Spoilers | Autothrottle / Power & Guidance |
| :--- | :--- | :--- | :--- | :--- |
| **Terminal Arrival (< 10,000 ft)** | `250 KIAS` → `210 KIAS` | `Flaps 0` (UP) | Gear UP / Spoilers as needed | `VNAV` / `FLC` (`AT` active); decelerate cleanly |
| **Downwind / Base / Initial Vector (~15–18 NM)** | `180–200 KIAS` | **`Flaps 1`** ($V_{FE}$ 210) | Gear UP / Spoilers RET | `HDG` or `LNV`, `ALT` / `VPATH`; arm `APPR` when cleared |
| **LOC / Final Course Intercept (~8–10 NM)** | `160–170 KIAS` | **`Flaps 2`** ($V_{FE}$ 185) | Gear UP | Capture `LOC` / `LPV`; verify dual-lane guidance on ILS |
| **1–2 Dots Before GS / FAF (~5–6 NM)** | `140–150 KIAS` | **`Flaps 3`** ($V_{FE}$ 185) | **Gear DOWN** ($V_{LO}$ 250) | Confirm 3 green; **Autobrake `LO` / `MED` / `HI`** set |
| **Final Approach (Stabilized by 1,000 ft IMC / 500 ft VMC)** | **$V_{APP}$** ($V_{REF} + 5$ kt, typ. `113–121 KIAS`) | **`Flaps FULL`** ($V_{FE}$ 170) | Gear DOWN / Spoilers RET *(or STEEP APPR active)* | `GS` / `GP` captured; `AT` holding $V_{APP}$ (`~42–50% N1`) |
| **Threshold / Flare (`50 ft → 30 ft AGL`)** | **$V_{REF}$** (typ. `108–116 KIAS`) | **`Flaps FULL`** | Gear DOWN | `AT` retards to **IDLE at 30 ft**; gentle flare & touchdown |

Note that on ILS approaches, the Praetor 600's **two independent Flight Guidance Channels** and **two Flight Control Computers** run **dual-lane guidance** — and on approved **Special Authorization (SA) CAT I** runways with SBAS, the Praetor 600 became the world's first business jet certified for **Synthetic Vision Guidance System (SVGS)** approaches down to **`150 ft RA` DH / `1,300 ft` RVR** even without touchdown-zone or centerline lighting!

### The Physics of a 5.5° Steep Approach (London City Airport)
Why can't an ordinary Mach 0.83 business jet simply point its nose down a **`5.5°`** glidepath into **London City Airport (`EGLC`)**?

Do the energy math: on a `5.5°` slope (nearly twice the steepness of a standard `3.0°` ILS), gravity injects an extra $W \sin(5.5^\circ) \approx 9.6\%$ of aircraft weight as forward accelerating force (versus 5.2% at `3.0°`). On a slippery swept-wing jet, that extra downhill pull either forces you to accelerate past $V_{REF}$ — guaranteeing a terrifying overrun into the Royal Docks — or forces you to yank both turbofans all the way to **flight idle**, where turbine cores take 5–8 excruciating seconds to spool back up if you need a go-around!

The Praetor 600 solves the dilemma with pure control-law elegance:
1. Configure **Gear DOWN**, **Flaps FULL**, and stabilized at **$V_{REF}$** *before* intercepting the `5.5°` glidepath.
2. Select **Steep Approach Mode** and set **Autobrakes `HI` (or `MED`)**.
3. The FBW computers automatically **deploy and modulate the wing's multifunction spoilers symmetrically** on final. That controlled drag cancels the extra downhill gravity component so the HTF7500Es stay spooled safely above idle (`~50%+ N1`) — instant go-around thrust on tap, rock-steady speed at `~1,050–1,150 fpm` sink rate, and zero float in the flare!

> **Historical Detour — Conquering London's Docklands: The 5.5° Steep Approach Heritage**
>
> Tucked between two former Victorian shipping docks just three miles from Canary Wharf and seven miles from the Square Mile, **London City Airport (`EGLC`)** was built in 1987 for short-takeoff turboprops — with a tight `1,508 m` runway (`1,199 m / 3,934 ft` usable TORA/LDA) and a steep **`5.5°`** glidepath over Thames-side skyscrapers and noise-sensitive neighborhoods. For decades, super-midsize jets capable of crossing the Atlantic had to divert out to Farnborough or Luton, turning a 20-minute cab ride into an hour-long commute.
>
> In **May 2016**, Flexjet's **Legacy 500** (`EMB-550`) completed steep-approach certification for London City — proving Embraer's FBW spoiler-modulation laws in the tightest urban airspace in Europe. The **Praetor 600** inherited that exact steep-approach DNA, allowing an intercontinental, flat-floor jet capable of **New York to London nonstop** to drop straight into the financial heart of London and stop comfortably inside half the runway.

Before passing 1,000 ft AGL, complete the **Before Landing Checklist**: Gear **DOWN — 3 GREEN**, **Flaps FULL** (or `3`), **Speedbrakes RET** (or Steep Approach active), **Autobrakes** set (`LO` `6 ft/s²`, `MED` `10 ft/s²`, or `HI`), **Anti-Ice** as needed, and **Missed Approach Altitude** dialed into the FCP **ALT** window.

---

## Chapter 8 — Landing: Jelly in the Doughnut, 20-Foot Uncoupling & Auto-Derotation

Disconnect the autopilot (`AP`) via the red sidestick button once visual and stabilized, and leave the **autothrottles (`AT`) engaged**.

Look straight through the waveguide **HUD** (or down at the PFD): Embraer demonstration pilots call this game **"putting the jelly in the doughnut."** The circular **Flight Path Vector (FPV)** shows the exact spot on Earth your trajectory is aimed at; the dashed **`-3.0°` Flight Path Angle (FPA)** line (or `-5.5°` at London City) shows the true glide angle from your airplane. Aim the FPV slightly short or long until the FPA bar sits squarely across the runway aiming markers, then park the FPV right on top of the FPA bar with the magenta Flight Director dot nested inside the circle.

Notice one subtle trick of Embraer's landing control law: once gear and flaps are down with autopilot off, FBW adds gentle **speed-stability feel** so you sense speed deviations intuitively through your hand. If you feel any residual pitch pull or push on final, click the sidestick **TCS (Touch Control Steering)** button once — the computer instantaneously trims the force back to zero at your current approach speed.

### The Final 50 Feet: Three Invisible Miracles
1. **Below 20 ft AGL — Crosswind Uncoupling:** Above 20 ft, FBW coordinates roll and yaw automatically. The instant the radar altimeter dips below **`20 ft AGL`**, the Flight Control Computers quietly **suppress yaw/roll coupling** — freeing you to apply classic wing-low, opposite-rudder crosswind correction right onto the centerline (up to **`25 kt`** max demonstrated crosswind) without fighting the computer!
2. **At 30 ft AGL — Automatic Retard & Modest Flare:** Listen to the synthetic voice count down: **`"100"` ... `"50"` ... `"30"`**. At **`30 ft`**, the autothrottles glide smoothly to **IDLE**. Give the sidestick a gentle **`~2°–3°`** aft nudge (start slightly earlier, around `40–50 ft`, on a `5.5°` steep approach to arrest the higher sink rate) and let the mains kiss the touchdown zone cleanly without floating.
3. **Touchdown — Spoilers, `2°/sec` Auto-Derotation & Brake-By-Wire:** The millisecond main-gear weight-on-wheels switches compress:
   - All six **multifunction ground spoilers** pop straight up, destroying wing lift and planting weight squarely onto the tires.
   - **FBW Automatic Derotation** smoothly lowers the nosewheel onto the runway at a crisp, controlled **`2°/second`** — no nose slam, no frantic forward push needed.
   - **Autobrakes (`LO` `6 ft/s²` / `MED` `10 ft/s²` / `HI` max)** clamp the carbon brakes with anti-skid precision. **Keep your feet off the pedals** until you're ready to disarm autobrakes manually!
4. **Thrust Reversers & Turnoff:** Lift the piggyback reverse levers on the Center Pedestal and pull aft into **MAX REVERSE** (confirm green **`REV`** on EICAS). Smoothly stow reversers to **IDLE by `60 KIAS`** to prevent hot exhaust re-ingestion and FOD ingestion. Take manual braking around `30–40 KIAS` and turn cleanly off the runway as full `±62°` steer-by-wire returns below `10 kt`.

*(Need to go around? Hit **`TO/GA`** on the left thrust lever, pitch into the `10°–12°` command bars, raise flaps one notch, **Positive Rate → Gear UP**, clean up passing $V_{FS}$, and engage `AP` above `400 ft AGL`.)*

---

## Chapter 9 — After Landing, Cool-Down & Securing the Jet

Once clear of the runway, retract **Flaps 0 (UP)**, verify **Speedbrakes RET (0)**, turn **Autobrakes OFF**, switch **STROBE / LANDING** lights **OFF** (**TAXI** light **ON**), reset **Anti-Ice** to **AUTO / OFF**, put **Weather Radar** and **Transponder** to **STBY / GND**, and start the **APU** on taxi-in if no GPU is waiting on the ramp.

### Why Two Minutes at Idle Saves Million-Dollar Turbine Blades
Pull onto the marshal's mark, set the **PARKING BRAKE**, and resist the urge to twist both engine switches to `STOP` right away. Let the twin **Honeywell HTF7500Es** purr at ground idle for **`2–3 minutes`** after reverse thrust (your taxi-in counts toward this clock) until **ITT** settles cleanly below `~480–500°C`.

*Why?* Inside each engine, massive nickel-superalloy **2-stage HPT** disks spin microns away from their thinner outer shrouds. Immediately after landing and reverse thrust, the thin outer casing cools faster than the heavy spinning rotor core — shutting down hot traps stagnant superheated air at the top of the engine ("thermal bowing" of the shaft) and bakes lubricating oil into hard carbon coke inside the bearing sumps. Two calm minutes of idle airflow equalizes metal temperatures across every stage of the turbine.

1. Confirm **APU GEN** (or connected **28V DC GPU**) is carrying the `28V` DC buses cleanly.
2. Lift the clear guards on the Center Pedestal and rotate **ENG 1** and **ENG 2** from **RUN → STOP** — watch fuel flow drop to `0 pph` and listen to Boris Audio Works' turbine spools sigh down to silence.
3. Turn **BEACON OFF** once fans are clear, **FASTEN SEATBELTS OFF**, and confirm cabin differential reads **`0.0 psid`** before opening the main airstair door.
4. Once deplaned: verify electric hydraulic & fuel pumps **OFF / AUTO**, exterior/interior lights **OFF**, **PACK & APU BLEED OFF**, rotate **APU OFF** (wait for its automatic cool-down cycle to finish and reach `0% RPM`!), disconnect **GPU** if used, and finally turn **BATT 1** and **BATT 2** to **OFF** — listening to those final electrical relays clunk shut in the dark.

---

## Pocket Reference ("All the Numbers on One Napkin")

### Power & Configuration Schedule

| Flight Phase | Thrust / FADEC Mode | Target `N1` / `N2` | Flaps | Gear / Spoilers | Autobrakes / Aux | Target Airspeed |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Ground Idle / Taxi** | `IDLE` (`N2` governed) | `~21–24% N1` / `58–62% N2` | `0` → `1` or `2` | Gear DOWN / RET | `OFF` → `RTO` | `≤ 20 kt` straight / `≤ 10 kt` turns |
| **Takeoff (5 min; 10 min OEI)** | `TO` (`AT > 40° TLA`) | FADEC `TO` (`7,528 lbf` ea) | `1` (~7°) or `2` (~21°) | Gear DOWN → UP | `RTO` armed | Rotate $V_R$ → $V_2 + 15$ KIAS |
| **Initial Climb / Cleanup** | `CLB` (`AT` / `FLC`) | FADEC `CLB` | `0` above $V_{FS}$ | Gear UP / RET | `OFF` | `200` → `250 KIAS` (< 10,000 ft) |
| **Enroute Climb** | `CLB` (`VNAV` / `FLC`) | FADEC `CLB` | `0` (UP) | Gear UP / RET | Ventral Xfer `AUTO` | `270–280 KIAS` → `M 0.74–0.76` |
| **Long-Range Cruise (4,018 NM)** | `CRZ` (`AT` `VNAV`) | `~82–86% N1` (FL450) | `0` (UP) | Gear UP / RET | Cabin `5,800 ft` (`9.73 psid`) | `M 0.76` (~433 KTAS) |
| **Normal / Optimal Cruise** | `CRZ` (`AT` `VNAV`) | `~86–90% N1` (FL430–450) | `0` (UP) | Gear UP / RET | Ventral Xfer `AUTO` | `M 0.80` (~445–455 KTAS) |
| **High-Speed Cruise** | `CRZ` (`AT` `VNAV`) | `~90–93% N1` (FL410–430) | `0` (UP) | Gear UP / RET | Ventral Xfer `AUTO` | `M 0.82` (up to `466 KTAS`) |
| **Enroute Descent** | `IDLE` (`VPATH` / `FLC`) | Flight Idle | `0` (UP) | Spoilers as needed (`> 160 kt`) | Anti-Ice `AUTO` | `M 0.78` → `280` → `250 KIAS` |
| **Initial / Intermediate Approach** | `AT` Speed Hold | `~45–55% N1` | `1` → `2` → `3` | Gear DOWN by FAF | `LO` / `MED` / `HI` | `180` → `160` → `140 KIAS` |
| **Final Approach (3.0° / 5.5°)** | `AT` Speed Hold | `~42–55% N1` | **`FULL`** *(or `3`)* | Gear DOWN *(5.5°: Auto-Spoilers)* | `MED` (`HI` for 5.5°/short) | $V_{APP}$ ($V_{REF} + 5$, typ. `113–121 KIAS`) |
| **Flare & Rollout** | `AT` `IDLE` (30 ft) → `REV` | `MAX REV` → `IDLE` by 60 kt | **`FULL`** | Auto Ground Spoilers | Auto-Derotate (`2°/s`) | $V_{REF}$ (`108–116 KIAS`) → `60 kt` stow rev |
| **Cool-Down & Shutdown** | `IDLE` (2–3 min) → `STOP` | `~58–62% N2` → `0%` | `0` (UP) | Gear DOWN / RET | `PARKING BRAKE SET` | `0 kt` (APU/GPU online) |

### Airspeed & Structural Limitations

| Limitation | Value | Notes |
| :--- | :--- | :--- |
| **$V_{MO}$ (Max Operating Speed)** | **`320 KIAS`** | Sea level to `29,833 ft`; Normal Mode FBW overspeed protection active |
| **$M_{MO}$ (Max Operating Mach)** | **`Mach 0.83`** | At and above `29,833 ft` (High-Speed Cruise: `466 KTAS` / `M 0.82`) |
| **$V_{FE}$ — Flaps 1 (~7°)** | **`210 KIAS`** | Standard takeoff / initial terminal configuration |
| **$V_{FE}$ — Flaps 2 (~21°)** | **`185 KIAS`** | Short-field takeoff / intermediate approach |
| **$V_{FE}$ — Flaps 3** | **`185 KIAS`** | Pre-final / reduced-flap landing configuration |
| **$V_{FE}$ — Flaps FULL** | **`170 KIAS`** | Normal & 5.5° steep-approach landing configuration (4th extended detent) |
| **$V_{LO}$ (Max Gear Operating)** | **`250 KIAS`** | Extension and retraction |
| **$V_{LE}$ (Max Gear Extended)** | **`250 KIAS`** | Flying with gear down and locked |
| **$V_A$ (Design Maneuvering)** | **`205 KIAS`** | Up to `20,000 ft` |
| **RAT Minimum Airspeed** | **`135 KIAS`** | No altitude restriction above `135 KIAS` |
| **Speedbrake Auto-Stow** | **`160 KIAS`** | Auto-retracts below 160 KIAS or at high thrust/AoA |
| **$V_{MCG}$ / $V_{MCA}$ (Approx.)** | **`98 / 103 KIAS`** | Minimum control speeds (ground / air), OEI |
| **Max Demonstrated Crosswind** | **`25 kt`** | Yaw/roll coupling suppressed below `20 ft AGL` |
| **FBW Load Factor (Normal Mode)** | **`+2.5g / -1.0g`** clean | **`+2.0g / 0.0g`** flaps extended; Active Load Alleviation above `2.0g` |
| **FBW Soft Envelope Limits** | **`33°` bank / `+30° / -15°` pitch** | Returns to limit when sidestick released (Normal Mode) |

### Weights, Fuel & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Limit |
| :--- | :--- | :--- | :--- |
| **Ramp / Takeoff Weight** | — | BOW `~25,300 lb` | MRW **`42,990 lb`** (`19,500 kg`) / MTOW **`42,858 lb`** (`19,440 kg`) |
| **Landing / Zero Fuel Weight** | — | — | MLW **`37,479 lb`** (`17,000 kg`) / MZFW **`28,660 lb`** (`13,000 kg`) |
| **Usable Fuel Capacity** | — | Wing `13,051 lb` + Ventral `3,086 lb` | **`16,138 lb`** (`7,320 kg`) total (`6,526×2` wing, `1,433` fwd, `1,653` aft) |
| **Fuel Bulk Temperature** | **`-40°C`** (Jet-A) | `-20°C` to `+40°C` | `+50°C` |
| **Engine Thrust (HTF7500E)** | — | MCT `~30.5–32 kN` | **`7,528 lbf`** (`33.49 kN`) each, flat-rated `ISA + 18°C` (5 min / 10 min OEI) |
| **Engine `N1` / `N2` Reference** | Idle `~21% N1` / `~58% N2` | `100% N1` = `10,156 RPM` | `100% N2` = `28,100 RPM` (FADEC-protected overspeed limits) |
| **Engine `ITT`** | — | `430–880°C` (idle to climb/cruise) | **`860°C`** start transient / FADEC-protected takeoff & MCT limits |
| **Engine Oil Temp / Pressure** | **`40°C`** for takeoff / `≥ 35 PSI` idle | `60–115°C` / `45–85 PSI` | `135°C` max oil temp (FADEC/CAS monitored) |
| **Hydraulic Pressure (Sys 1/2/3)** | `2,500 PSI` | **`3,000 PSI`** (`2,800–3,200 PSI`) | `3,500 PSI` relief (axial-piston pumps + PTU + accumulators) |
| **Electrical System (28V DC)** | `24.0 V` (batteries) | **`28.0–28.5 V`** (Engine/APU Gens) | Dual Engine Gens + APU Gen + 2 Batteries + Automatic/Manual RAT |
| **Pressurization / Ceiling** | `0.0 psid` (door open) | **`5,800 ft` cabin at FL450** | **`9.73 psid`** max differential / **`FL450`** (`45,000 ft`) ceiling |
| **Nosewheel Steering (SBW)** | — | `±62°` (`≤ 10 kt`) → `±3°–4°` (`≥ 68 kt`) | Rudder-pedal steer-by-wire (no cockpit tiller) |
| **Autobrake Deceleration** | `LO`: `6 ft/s²` | `MED`: `10 ft/s²` | `HI` / `RTO`: Max anti-skid carbon braking |
