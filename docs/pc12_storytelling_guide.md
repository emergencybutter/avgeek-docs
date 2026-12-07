# "Wait—Why Does This Single-Engine Airplane Have a Pallet Door and a Stick Pusher?"
### The Physics, Swiss Engineering, and Outback History of Flying the Pilatus PC-12/47 (SimWorks Studios, MSFS 2020 / 2024)

> *There is a big difference between memorizing a turbine checklist and understanding why a single-engine Swiss airplane measures engine torque in oil-pressure PSI, shoves the yoke out of your hands before the wing can stall, couples its ailerons to its rudder with a spring, and demands Generator 1 online before Generator 2. The PC-12/47 doesn't care how fast you flip switches. It cares about Newton's first law, gearbox pressure, high-T-tail aerodynamics, and electrical current limits.*

---

## Prologue: A Forklift Door, a Towering T-Tail, and an Engine Bolted In Backward

Before you climb the forward airstair into the cockpit, take thirty seconds to walk a slow circle around the parked **Pilatus PC-12/47** on the tarmac and just *look* at how strange this airplane really is.

At first glance, it looks like someone crossed a sleek corporate King Air with a rugged Alaskan bush plane and forgot to bolt engines onto the wings. Look closer and three engineering oddities jump right off the aluminum skin.

First, walk back behind the left wing and stare at that gigantic rectangular outline cut into the aft fuselage: a **53-inch-wide by 52-inch-high** electrically actuated **pallet cargo door**! Wait a second — this is a **pressurized** airplane certified to **FL300 (30,000 feet)**. Cutting a hole big enough to roll a standard industrial cargo pallet, an air-ambulance stretcher lift, or a pair of dirt bikes straight into a pressure vessel is a structural engineer's nightmare. Every square inch of that door holds back up to **5.75 pounds of pressure** at cruise altitude — meaning more than **15,800 pounds of outward force** is constantly trying to pop that door open like a champagne cork! That single structural reality explains why the PC-12/47 is built like a Swiss bank vault around its aft doorframe — and why its maximum pressure differential tops out at **5.75 psid** instead of a small business jet's 8 or 9 psid.

Second, step back and crane your neck up at the **14-foot-tall T-tail**, then drop your eyes down to the **trailing-link main landing gear**. Why put the horizontal stabilizer way up on top of a towering fin, and why give a corporate turboprop articulated lever-arm main gear struts like an off-road trophy truck? Because Pilatus Aircraft lives in the Alps and built its reputation on the legendary PC-6 Porter bush plane. A high T-tail stays safely out of the spray of gravel, mud, and snow kicked up by a **105-inch propeller** on unpaved strips, while trailing-link struts turn rough washboard landings into soft, rolling compressions. Yet that very same high T-tail creates an aerodynamic trap if the wing ever deeply stalls — which is why Pilatus installed a servo-driven **Stick Pusher** to physically shove the nose down before a stall can ever happen!

Third, walk up to the nose and notice the pair of swept-back stainless-steel exhaust stacks jutting out *right behind the propeller spinner*, miles ahead of the firewall. Why are the exhaust pipes at the *front* of the engine? Because the **Pratt & Whitney Canada PT6A-67B** inside that cowling is installed **backward** — air enters near the rear, travels forward through the compressor and turbines, and exhausts out the nose.

How on earth did a small Swiss manufacturer of military trainers and alpine bush planes dream up one of the most successful civilian turbine airplanes in history?

> **Historical Detour — Secret Blueprints in Stans & the Wing That Saved `HB-FOA` (1989–1994):**
> In 1987, **Pilatus Aircraft Ltd.** in **Stans, Switzerland** quietly launched its first-ever clean-sheet civilian flagship. The premise sounded borderline crazy to an aviation industry raised on twin-engine turboprops: build a **single-engine** pressurized turbine airplane with a cabin wider than a Beechcraft King Air 200, a forklift-sized aft cargo door, short rough-field runway capability, and half the fuel burn of a twin. Secrecy was so tight that when Pilatus stunned the industry by unveiling the PC-12 at the **October 1989 NBAA Convention**, prototype `P.01` (**`HB-FOA`**) was already being riveted together back in Stans.
>
> **`HB-FOA`** lifted off on its maiden flight on **May 31, 1991**. Early flight tests quickly hit a sobering reality: the original wing fell short of Pilatus's aggressive range and short-field guarantees. Rather than compromise the airplane, Pilatus engineers swallowed a painful certification delay, stretched the wingspan to **53 feet 3 inches**, and added distinctive upturned **winglets** paired with high-lift **NASA LS(1)-0417MOD / -0313** airfoils. The redesigned wing transformed the aircraft — giving it an astonishing **16:1 glide ratio** and docile slow-flight handling. Swiss FOCA type certification arrived on **March 30, 1994**, followed by FAA approval on **July 15, 1994** — launching a Swiss icon that has since passed **2,000 deliveries** worldwide.

Now let's climb the airstair, duck into the left seat, and see how all this physics feels at your fingertips in the **SimWorks Studios (SWS) PC-12 Legacy**.

---

## Chapter 0: Getting Your Bearings in the SimWorks Studios Cockpit

Settle into the left seat and scan the flight deck. Before Pilatus moved to the Honeywell Primus Apex all-glass cockpit on the PC-12 NG in 2008, the **Legacy PC-12/47 (Series 10)** sat in a wonderful golden era of turbine avionics: twin glowing **Bendix/King EFIS 50** CRT displays (EADI and EHSI) driven by **CP467** control panels, a central stacked **Engine Instrument System (EIS)**, an 8×6 **Central Advisory Display Unit (CADU)** with synthesized voice callouts, a precision Swiss **Revue Thommen DC20** chronometer, a **Bendix/King KFC 325** 3-axis digital autopilot (**KMC 321** glareshield controller + **KAS 297C** altitude preselector), and a purely manual **Cabin Pressurization Control System (CPCS)** down on the First Officer's knee panel.

Before we wake a single bus, lock in the **two biggest mental shifts** required to fly this machine properly:

1. **Airspeed Is in KIAS, Guarded by a Dynamic Barber Pole:** Your Airspeed Indicator reads in **Knots Indicated Airspeed (KIAS)**. Down low, **$V_{MO} = 236\text{ KIAS}$**. Climbing past ~FL200–FL220, the red-and-white barber pole creeps downward to protect **$M_{MO} = 0.48$**.
2. **Engine Torque Is Measured in PSI (Direct Hydraulic Oil Pressure!):** Look at the top window of the **EIS** on the Center Panel. Instead of percentage (`%`) or foot-pounds, torque reads in **PSI** — literal hydraulic oil pressure squeezed out by a helical torquemeter inside the reduction gearbox:
   - **Takeoff (5-minute limit):** **44.34 PSI** (**1,200 SHP** @ 1,700 RPM) | Max ITT **800°C**
   - **Max Continuous / Max Climb / Max Cruise:** **36.95 PSI** (**1,000 SHP** @ 1,700 RPM) | Max ITT **760°C**
   - Down low, you are **torque-limited** (a hydropneumatic limiter guards the gearbox up to 44.34 PSI). Up high in thin, warm air, you transition smoothly to being **ITT-limited (760°C)** or **$N_g$-limited (104.0%)**.

And before touching any switches, keep these **SimWorks Studios (SWS) MSFS 2020 & MSFS 2024 quirks and setup rules** in mind:
- **Four Distinct Airframes & Two Propellers:** SWS splits the fleet into **4-Bladed (Cargo/Commuter)**, **4-Bladed Executive**, **5-Bladed (Cargo/Commuter)**, and **5-Bladed Executive** (plus Air Ambulance configurations in the MSFS 2024 native edition) because Executive and Cargo/Commuter interiors carry distinct weight-and-balance flight models. The **5-blade carbon-composite Hartzell** (`HC-E5A-3A`) has its own thrust curve and soundscape — noticeably quieter, quicker off short strips, and snappier in Beta/Reverse than the classic **4-blade aluminum Hartzell** (`HC-E4A-3D`).
- **Avionics & Tablet Options:** Default aircraft run **Working Title GNS 530W + GNS 430W** (upgraded to GNS v2 with MSFS EFB flight-plan loading in MSFS 2024). PC pilots can configure **PMS50 GTN 750/650** or **TDS GTNXi 750/650** plus **Sky4Sim** via the SWS Installer/mods or the built-in **SWS Tablet** (click the shelf beneath the **Pilot Sidewall Circuit Breaker Panel** to unstow it; press the 3rd tablet button to wake or lock the display).
- **Strictly Linear Control Curves:** SWS built the PC-12's aerodynamics and **Aileron-Rudder Interconnect (ARI)** for **0% sensitivity curves (linear response)**. Curved joystick axes make the ARI and landing flare feel twitchy and unpredictable.
- **Turn OFF FSRealistic:** SWS officially warns that **FSRealistic** injects external accelerations that fight the PC-12's custom ground-contact and yaw physics, causing parked jittering or backward crosswind weathervaning.
- **Hardware Mapping (Condition Lever & Beta/Reverse):**
  - *Condition Lever:* Map to MSFS **`Condition Lever`** or **`Mixture`** axes — custom SWS gating prevents accidental in-flight cutoffs.
  - *Power Control Lever (PCL):* Bind **`Toggle Throttle Reverse Thrust`** or **`Hold Throttle Reverse Thrust`** (or a physical reverse detent on your quadrant) to step across the Idle gate into ground **Beta** and **Reverse**.
- **MSFS 2024 Walkaround Trap & LOD Clickspot Fix:**
  - In the MSFS 2024 native update (which brings native CFD flight modeling, Career mode support, and a full exterior walkaround), **always unplug the Static Port covers** along with pitot, AoA, and engine covers! Forget the static plugs and your airspeed indicator will sit dead on `0 KIAS` halfway down the runway.
  - If cockpit clickspots ever vanish after zooming far away in external camera, zoom close in externally and then jump back inside to force MSFS back to the high-detail cockpit LOD.
- **What Fails (and What Doesn't) in Base SWS:** The base SWS PC-12 simulates **hot starts** (real ITT spike without permanent engine destruction), **working circuit breakers**, **torque limiting**, **stick shaker/pusher**, and **pressurization/temperature alerts**. Random component failures and persistent engine wear were intentionally left out of the base release for a planned payware failures expansion so VATSIM and routine flights stay stress-free.

---

## Chapter 1: Cold & Dark — Gust Locks, Dual Generators, and Cracking Commercial IFR

Before we push a single amp through the wiring harnesses, let's check the physical airplane, the cabin load, and every mechanical lever between your knees.

### Walkaround, Payload, Doors & The Gust Lock Rule
1. **Exterior Covers & Plugs:** Confirm **Engine Intake Covers**, **Exhaust Covers**, **Pitot Covers**, **AoA Vane Covers**, **Static Port Plugs**, and **Wheel Chocks** are **REMOVED** (you may leave chocks until taxi, but never crank with intake covers in or roll with static plugs fitted).
2. **Weight, Fuel & CG Geometry:** Open the **SWS Tablet** (left cockpit shelf) or MSFS Weight & Balance menu:
   - Respect the PC-12/47 structural envelope: **Max Ramp 10,495 lb**, **MTOW 10,450 lb (4,740 kg)**, **Max Landing 9,920 lb (4,500 kg)**, **Max Zero Fuel 9,039 lb (4,100 kg)**.
   - Check Center of Gravity sits inside **12.8% to 52.9% MAC** — and remember whether your CG is **> 39% MAC** (we'll use that for takeoff pitch trim!).
   - Load Jet-A evenly across the two integral wing tanks: **402 US gal (1,521 L / ~2,704 lb) total usable**, or **201 US gal (~1,352 lb) per wing**. Notice that adding passenger or cargo weight automatically places visible passengers and crates in the cabin behind you.
3. **Close & Lock Both Exits (Two-Step SWS Mechanics):**
   - **Forward Passenger Airstair:** Click the **red handle** to unlock/latch, then click the **center of the door** to close and seal.
   - **Aft Pallet Cargo Door:** Click **under the cargo door window** to close, then click the **center handle** to lock. (If either latch isn't locked, the red `PASS DOOR` or `CAR DOOR` CADU warning will remind you — and the cabin won't hold pressure!)
4. **Sunshade & Gust Lock (Pilot Yoke & Left Cockpit Wall):**
   - Click the **forward windshield** to remove the reflective sunshade, then click each visor's **outboard glareshield pivot** to fold them up.
   - Click **above the Pilot Yoke** to pull the **Gust Lock** free — and **immediately click the stow bracket on the Left Cockpit Wall** beside your seat! *(Why does SWS punish you if you forget? Because if you leave the gust lock "in hand," an errant click near the yoke in flight can re-insert it and lock your controls solid — an intentional lesson in real cockpit discipline!)*
5. **Mechanical Lever Sanity Check:**
   - **Parking Brake (Lower Left Subpanel):** **SET**.
   - **Landing Gear Lever (Pilot Knee Panel):** **DOWN**.
   - **Center Pedestal:** **PCL** at **IDLE**, **Condition Lever** at **`CUT-OFF / FEATHER`**, **Manual Override (`MOR`)** **FULL AFT (OFF)** and guarded, **Flap Lever** at **0° (UP)**, **`TRIM INTR`** and **`FLAP INTR`** **NORM** (guards closed).
   - **Aft Pedestal:** Confirm red **`FUEL EMERG SHUT OFF`** and **`ECS EMERG SHUT OFF`** paddles are stowed **DOWN / NORMAL**.
   - **Oxygen Lever (Pilot Knee Panel):** **ON**.
   - **Sidewall Circuit Breaker Panels (Left & Right):** Confirm all circuit breakers are **IN**.

### Waking Up the Dual-Generator 28V DC Electrical Architecture
Look up at the **Overhead Panel** and notice there aren't just one battery and one alternator — there are **two 24V / 42 Ah lead-acid batteries** (`BAT 1` and `BAT 2`, tucked way back in the tail compartment for CG balance), a **300 A Starter-Generator (`GEN 1`)**, a **115 A Secondary Generator (`GEN 2`)**, **two 26V 400 Hz AC inverters**, a **5 Ah Emergency Power Supply (`EPS`)** battery dedicated solely to the standby attitude indicator, and an automatically shedding **`NON-ESSENTIAL BUS`**.

Wait — *why* does a single-engine airplane have an electrical bus architecture worthy of a regional airliner?

> **Historical Detour — How One Swiss Airplane Broke the Two-Engine Rule (SEIFR):**
> When Pilatus unveiled the PC-12 in 1989, commercial aviation law in the United States and Europe was blunt: you could **not** carry paying passengers in instrument meteorological conditions (IMC) or at night with only one engine. Regulators assumed that if the single engine quit — or its lone alternator died — you were helpless in the clouds.
>
> Pilatus attacked the problem with ruthless systems engineering and hard statistical data. The Pratt & Whitney Canada PT6A family had already logged tens of millions of hours with an in-flight shutdown rate far lower than piston twins (where losing one engine on takeoff often proved *more* fatal than losing the sole engine on a docile single!). By giving the PC-12 dual independent generators (**300 A + 115 A**), dual batteries plus an isolated **EPS** standby gyro battery, dual pitot/static/AoA probes, and dual attitude systems, Pilatus handed regulators an airtight safety case. **Transport Canada** approved commercial Single-Engine IFR (SEIFR) in **1993**, **Australia's CASA** followed in **1994**, and the **FAA amended FAR Part 135 (14 CFR § 135.163)** in **1998** — literally rewriting the aviation rulebook so a single-engine turboprop could carry charter, fractional, and regional airline passengers through the clouds!

Let's bring that architecture online cleanly:
1. **Overhead Pre-Check:** Verify Starter **OFF**, Ignition **`AUTO`**, `GEN 1` & `GEN 2` **OFF**, `AVIONICS 1` & `2` **OFF**, `NON-ESSENTIAL BUS` **`AUTO`**, `ECS` **OFF**, De-Ice **OFF**, External Lights **OFF**, and **LH & RH Fuel Boost Pumps `AUTO`**.
2. **Master Power Switch (Overhead Panel, Red Guard):** **ON**.
3. **`BAT 1` & `BAT 2` (Overhead Panel):** **ON**. Check the overhead volt/amp indicators: confirm **≥ 24.0 V** on both batteries. *(Never crank below 23.5–24.0 V!)*
4. **`EPS` Test (Pilot Knee Panel):** Hold to **TEST** until the green **`BAT TEST`** lamp lights, then set **`ARMED`** (amber `EPS ON` stays off while main buses are live).
5. **CAWS & Fire Test (Overhead Panel):** Press **`LAMP TEST`** (verify all 45 active **CADU** windows, Master `WARNING`/`CAUTION` pushbuttons, overhead bus lights, flap light, and 3 green gear lights illuminate) and **`FIRE TEST`** (verify `ENG FIRE` red annunciation). *(Remember: voice callouts stay politely muted on the ground until 60 seconds after the engine crosses 50% $N_g$.)*
6. **EIS `FUEL RESET` & Boost Pump Test:**
   - Check fuel bar graphs on the **EIS** (Center Panel) and press **`FUEL RESET`** at the bottom of the EIS after refueling so the digital fuel totalizer (`FUEL` lbs/kg and `FUEL USED`) matches physical tank contents.
   - Briefly toggle **LH & RH Fuel Boost Pumps** (Overhead Panel) to **`ON`**: confirm `L FUEL PUMP` / `R FUEL PUMP` green advisories light and amber `FUEL PRESS` goes out (pressure > **3.5 psi**; caution triggers below **2.0 psi**). Return both to **`AUTO`**.
7. **Inertial Separator (`INERT SEP`, Overhead Panel):** **OPEN / ON**!
   - *Wait — how does an inertial separator filter rocks and ice without a mesh screen?* Pure **Newton's First Law** ($\vec{F} = m\vec{a}$)! You can't put a fine air filter in front of a 1,200-SHP turbine inhaling dozens of pounds of air per second — freezing rain would seal it shut in three seconds. Instead, opening **`INERT SEP`** drops an internal baffle into the intake duct and opens a bypass chute out the lower cowling. Lightweight air molecules whip easily around the hairpin bend into the compressor, while dense pebbles, sand, slush, and supercooled water droplets carry too much **momentum** to make the corner — they shoot straight out the bypass door overboard!
8. **External Lights (Overhead Panel):** **NAV** ON and **BEACON** ON.

---

## Chapter 2: Waking the Backward Turbine (Thermodynamics at 37,468 RPM)

Before you tap the **Starter** switch on the Overhead Panel, picture what is about to happen inside the cowling three feet ahead of your pedals.

The **Pratt & Whitney Canada PT6A-67B** is a **reverse-flow, free-turbine** turboprop. Air ducks through the cowling intake, travels *aft* to the firewall end of the engine, gets squeezed forward through **four axial compressor stages plus one centrifugal impeller**, reverses 180 degrees into an annular combustor where atomized Jet-A burns at ~2,000°C, spins a single-stage **gas-generator turbine ($N_g$)** (where **100% $N_g$ = 37,468 RPM**), and then rushes forward across an **independent two-stage free power turbine ($N_p$)** (where **100% $N_p$ = 29,894 RPM**) that has **no mechanical shaft connection** to the gas generator! That power turbine drives a two-stage planetary reduction gearbox (~17.58:1 ratio) turning your **105-inch Hartzell propeller** at a hushed, authoritative **1,700 RPM** — before dumping exhaust out those twin stacks right behind the spinner.

Wait a second — look down at the **Center Pedestal**. Where is the blue **Propeller RPM lever**?!
**There isn't one!** Pilatus paired the PT6A-67B with a **single-lever power control** system. The hydropneumatic governor holds the propeller rock-steady at **1,700 RPM** throughout forward flight (and **1,650 RPM** in max reverse), while the **Condition Lever** simply selects **`CUT-OFF / FEATHER`**, **`GROUND IDLE`**, or **`FLIGHT IDLE`**.

And why did we obsess over **≥ 24.0 V** battery voltage a moment ago? Because in a turbine start, **voltage equals cooling air**! Only about a quarter of the air pumped by the compressor is actually burned with Jet-A; the other **three-quarters wraps around the flame core as a cooling jacket** so the interstage turbine blades survive at ~700–800°C instead of melting at 2,000°C. A sluggish battery cranks $N_g$ too slowly, starving that cooling jacket — introduce fuel too early and ITT explodes past **1,000°C** in two heartbeats. SWS models that exact hot-start excursion!

### Starting the PT6A-67B
1. **Confirm Area & Levers:** **CLEAR PROP** visually; **PCL** at **IDLE**; **Condition Lever** at **`CUT-OFF / FEATHER`**; **`ECS` / Air Conditioning** **OFF** (so zero cooling air is bled away during start); **Ignition** **`AUTO`**.
2. **Engage Starter (Overhead Panel):** Press **`STARTER`** momentarily (it latches automatically — no need to hold it).
   - Watch **$N_g$** climb on the **EIS** and confirm oil pressure begins nudging upward.
   - Wait patiently until **$N_g \ge 13\%$** (13–15% $N_g$ accelerating smoothly).
3. **Introduce Fuel:** Advance the **Condition Lever** smoothly from `CUT-OFF / FEATHER` to **`GROUND IDLE`**.
   - **Eyes glued to ITT!** Light-off should appear within **10 seconds** (typically 2–5 seconds).
   - **Redline:** **1,000°C maximum for 5 seconds** (healthy starts peak around **650–780°C** and settle back to **520–620°C**).
   - Watch **$N_p$** begin spinning as engine oil builds pressure and smoothly unfeathers the massive 105-inch blades.
4. **Automatic Cutout & Stabilization:**
   - Passing **~50% $N_g$**, the starter-generator disengages starter mode and ignition switches off automatically.
   - Verify clean **Ground Idle** numbers on the **EIS**:
     - **$N_g$:** **~62–65%** (POH minimum idle range 50.7–61.4%+)
     - **ITT:** **≤ 750°C**
     - **Oil Pressure:** **90–135 PSI** (up to **200 PSI** for 20 sec allowed on cold oil; ≥ 60 PSI minimum)
     - **Oil Temperature:** Rising toward **≥ 10°C** (min **-40°C** for start).
   - *Abort Immediately* (`CUT-OFF / FEATHER` + dry motor 15–20 sec) if ITT rockets toward **1,000°C**, no light-off occurs within **10 seconds**, $N_g$ hangs below **50%** with rising ITT, or oil pressure fails to rise. Always respect starter cooling pauses (**30 sec ON / 60 sec OFF**; 30-min cooldown after 3 cycles).

---

## Chapter 3: After Start, the Stick Pusher Dance & Taxiing on Flat Blades

Now comes one of the PC-12/47's most famous electrical rules — and one of its most unusual preflight tests.

### The Strict `GEN 1` Before `GEN 2` Rule
Look up at the Overhead Panel. **Why must you turn `GEN 1` ON *before* `GEN 2` (and turn `GEN 2` OFF *before* `GEN 1` at shutdown)?**
Simple current math! Your two 42 Ah batteries just dumped massive cranking amps into the starter-generator, so the moment a generator comes online, the batteries hungrily gulp high recharge current *on top* of all the cockpit buses. **`GEN 1`** is a **300-amp** monster designed to swallow that surge effortlessly, closing the `BUS TIE` relay (which only trips above 220 A) to power the `GEN 1`, `BATTERY`, `AVIONICS 2`, and `NON-ESSENTIAL` buses while charging `BAT 1`. **`GEN 2`** is only a **115-amp** backup generator. Flip `GEN 2` on alone first and aircraft + battery recharge demand instantly blows past **115 A** — `GEN 2` voltage progressively collapses and your batteries actually *discharge*!

1. **`GEN 1` (Overhead Panel):** **ON FIRST** — verify **~28.0–28.5 V** on the **EIS**, `GEN 1 OFF` clears, and `BAT 1` ammeter swings positive.
2. **`GEN 2` (Overhead Panel):** **ON SECOND** — verify **~28.0–28.5 V**, `GEN 2 OFF` clears, and `BAT 2` ammeter swings positive.
3. **`AVIONICS 1` & `AVIONICS 2` (Overhead Panel):** **ON**. Wait for **EFIS 50** (EADI/EHSI), **AHRS 1/2**, **GNS 530/430** (or **GTN 750/650**), **KMC 321**, and **KAS 297C** to initialize. Press **EIS `FUEL RESET`** if not yet zeroed.
4. **`ECS` (Overhead Panel):** Set to **`AUTO`** and select comfortable cockpit/cabin temperature; set passenger signs as needed. Set local QNH on the **AM-250** and **Standby Altimeter**, load your flight plan, bug departure heading on **EHSI**, and dial initial cleared altitude on **KAS 297C**.

### Why You Must Shake and Push Your Own Yoke Before Taxi
Notice that glowing amber **`PUSHER`** caution on the **CADU**? Remember our walkaround discovery of that towering 14-foot **T-tail**? On a low-tail airplane, when the wing stalls, the nose drops cleanly because the tail stays in undisturbed air. On a high-T-tail airplane with massive Fowler flaps, a full aerodynamic stall can throw a thick sheet of dead, turbulent wake straight over the high horizontal stabilizer, blanketing the elevator in a **deep stall**.

Pilatus eliminated that hazard with **dual outboard wingtip Angle-of-Attack (AoA) vanes** feeding two independent stall-warning computers, a yoke **Stick Shaker**, and an electric servo **Stick Pusher** that physically shoves the yoke forward *before* the wing can reach stall AoA. That means **every published PC-12 "stall speed" (**86–93 KIAS** clean; **51–65 KIAS** Flaps 40°) is really a Stick Pusher activation speed**, not a true wing stall! And because your life depends on that servo working — *and* on your ability to disconnect it if it ever misfires — the computer refuses to extinguish amber **`PUSHER`** until you prove both channels and the interrupt button work right now:

1. **Parking Brake:** Firmly **SET**.
2. **Flaps (Center Pedestal):** Select **15°**.
3. **PCL:** Advance smoothly until EIS torque reads **≥ 5 PSI** (trips the throttle microswitch enabling the test).
4. **`PUSHER TEST` (Overhead Panel):** Press and **HOLD**.
5. **Verify Two Shakes & One Push:** Feel **Stick Shake #1** (Computer 1), then **Stick Shake #2** (Computer 2), immediately followed by the **Stick Pusher** driving the yoke firmly **forward**.
6. **Verify Interrupt (`PUSHER INTR` / `AP DISC` on Yoke):** Press and **HOLD** the yoke interrupt button while pulling aft — the shaker/pusher must stop instantly.
7. **Verify Stuck-Switch Detection:** Release overhead **`PUSHER TEST`** while *still holding* **`PUSHER INTR`** — confirm amber **`PUSHER`** illuminates on CADU. Then release **`PUSHER INTR`** — confirm amber **`PUSHER`** **extinguishes**!
8. **Return PCL to IDLE** (keep Flaps 15° on paved ramps, or retract to 0° if taxiing over loose gravel/mud).

### Taxiing on Flat Blades (Beta Range & Free-Castering Nosewheel)
Even at **`GROUND IDLE`**, a 1,200-SHP turboprop turning a 105-inch fan wants to accelerate past 20 knots on flat asphalt. If you fight it with wheel brakes, you convert shaft horsepower into scorching brake rotors. Instead, release the **Parking Brake** (checking toe brakes immediately), confirm **TAXI** light ON and **`INERT SEP` OPEN / ON**, and gently dip the **PCL aft of Idle into the Beta range**. In Beta, the propeller governor hands blade-angle control directly to your hand — flattening the blades toward zero or slightly negative pitch so the spinning prop acts like a silky aerodynamic brake, holding **10–15 knots** effortlessly! (Avoid strong Reverse on loose dirt/gravel so you don't sandblast your own blade tips.)

Feel SWS's custom **nosewheel steering** as you turn: smooth rudder pedals steer the nosewheel through spring linkages, and dabbing an inside toe brake lets the nosewheel **free-caster** into a tight, crisp pivot on cramped bush ramps.

---

## Chapter 4: Before Takeoff — Spring-Linked Controls, Pressurization & Line-Up

Pull up to the hold-short line and run your hands through the controls. Wait a second — turn the yoke left and right and glance down at the rudder pedals. **The pedals are moving all by themselves!**

### The Physics of the Aileron-Rudder Interconnect (ARI)
With a **53-foot-3-inch** wingspan, deflecting the ailerons creates big asymmetric induced drag: the downward-moving aileron on the rising wing generates extra lift *and* extra induced drag, pulling the nose *away* from your turn (**adverse yaw**). To make this massive wing feel harmonious and easy to coordinate, Pilatus connected the aileron and rudder control runs with a calibrated **spring package** — the **Aileron-Rudder Interconnect (ARI)**.

Here is the clever aerodynamic part: the spring exerts a fixed force, while the rudder's aerodynamic hinge moment resists deflection proportionally to **dynamic pressure**, $q = \frac{1}{2}\rho V^2$! So without a single computer chip, the ARI automatically delivers **100% (1:1)** rudder coupling at taxi/low speeds (**≤ 25 KIAS**), then gracefully tapers as airspeed builds: **63% at 50 KIAS**, **43% at 100 KIAS**, **30% at 150 KIAS**, **21% at 200 KIAS**, and just **17% at 230 KIAS**! Because your desktop joystick has no physical force feedback, remember this on crosswind approaches later: banking into a crosswind via aileron will nudge the simulated rudder the same way, so flying a wing-low sideslip requires deliberate **opposite rudder pedal input**.

### Pre-Departure Configuration & Line-Up
1. **Triple Trim Indicators (Forward Center Pedestal):**
   - **Pitch (Stabilizer) Trim:** Inside the **green takeoff band** — and **if CG > 39% MAC, dial specifically to the green diamond** (extra nose-down trim so the tail-heavy aircraft doesn't leap off prematurely). Verify red **`STAB TRIM`** is extinguished (the ground 60-second timer shouts *"Warning, Trim"* if you miss it!).
   - **Rudder Trim:** Inside the **green takeoff band** (pre-loaded right trim to fight takeoff torque; add slightly **more right** for a left crosswind, or **more left** for a right crosswind).
   - **Aileron Trim:** **Centered** in the green band.
2. **Flaps (Center Pedestal):** **15°** for standard departures (**25 kt** max demo crosswind), or **30°** for short/soft-field strips (**20 kt** max demo crosswind).
3. **Manual Pressurization (`CPCS`, First Officer Knee Panel):**
   - Confirm **`CABIN PRESS`** is **`AUTO`** (`DUMP` guarded NORMAL).
   - Turn the **Cabin Altitude Selector** outer scale to **Planned Cruise Altitude + 500–1,000 ft** (e.g., 28,500–29,000 ft for FL280).
   - Set the **Rate Knob** to the **1 o'clock / index mark** (~500 fpm cabin climb).
4. **Probes & Ice Protection (Overhead Panel):**
   - **`PROBES` (Pitot 1 & 2, Static, AoA Heat):** **ON** (leaving them off triggers an `AOA DE ICE` caution after 3 minutes).
   - **Windshield Heat (LH & RH):** **`LIGHT`** if OAT ≤ 5°C or visible moisture (skip `HEAVY` while parked).
   - **`INERT SEP`:** Confirm **OPEN / ON** for takeoff; **Prop De-Ice** ON only if icing exists on departure.
5. **Autopilot & Yaw Damper (`KMC 321` Glareshield):**
   - **`AP` OFF** and **`YD` OFF**! *(Never take off with the Yaw Damper on — it interprets your deliberate torque/crosswind pedal inputs as unwanted yaw excursions and actively fights you!)*
   - Confirm **EIS** all green (**Oil Temp ≥ 10°C**, **Oil Press 90–135 PSI**, fuel balanced within 2 LCD segments) and **CADU** clean.
6. **Line-Up on the Runway:**
   - Advance **Condition Lever** smoothly to **`FLIGHT IDLE`** ($N_g$ jumps to **~66–70%** — instantaneous spool-up and full bleed pressure for the cabin!).
   - **STROBE** ON, **LANDING** ON, **RECOG** as desired, **TAXI** OFF (or off after gear up), **Transponder** **ALT/ON**.

---

## Chapter 5: Takeoff & Climb — 44.34 PSI of Swiss Thrust & Outback Red Dirt

Release the brakes and smoothly push the **Power Control Lever** forward over three to four seconds.

Wait a second — *how* can an oil pressure gauge reading **44.34 PSI** tell you that your engine is producing **1,200 shaft horsepower**?
Inside the PT6A-67B's planetary reduction gearbox, the ring gear is machined with **helical (angled) teeth** and allowed to float slightly fore-and-aft against a calibrated hydraulic piston. The harder the power turbine twists the propeller shaft, the harder those angled teeth shove the ring gear forward, squeezing engine oil inside the torquemeter chamber. Because shaft horsepower obeys

$$\text{SHP} = \frac{\text{Torque} \times N_p}{5{,}252}$$

and your propeller governor locks **$N_p$ rigidly at 1,700 RPM**, shaft horsepower is **strictly proportional to torquemeter oil pressure**! That's why **44.34 PSI** equals exactly **1,200 SHP** (5-minute takeoff limit) and **36.95 PSI** equals exactly **1,000 SHP** (max continuous)!

### Rolling, Rotating & The Surprise Rudder Reversal
1. **Set Takeoff Power:** Stop advancing the **PCL** at **44.34 PSI** torque **or 800°C ITT** (whichever hits first — on hot/high strips, ITT reaches 800°C before 44.34 PSI!), confirming **$N_p$ = 1,700 RPM**, **$N_g$ ≤ 104.0%**, and **Airspeed Alive!** *(Again, in MSFS 2024: dead airspeed = static port plugs still in — abort immediately!)*
2. **Track the Centerline (The PC-12 Rudder Dance):** At slow speed, 1,200 SHP of spiraling slipstream slams the left side of the vertical fin — hold firm **right rudder** to stay straight. Then watch what happens as you accelerate past 50–60 knots: airflow over the big vertical tail wakes up your pre-set **right rudder trim**, so you **progressively relax right rudder**, and right before liftoff you may actually tap a feather of **left rudder**!
3. **Rotate ($V_R$):**
   - **Flaps 15°:** Smoothly pitch up to ~8–10° at **75–80 KIAS** (75 light, 78–80 near MTOW).
   - **Flaps 30° (Short Field):** Lift off cleanly at **70–75 KIAS**.
4. **Clean-Up & Power Reduction:**
   - **Positive Rate:** **Landing Gear UP** (well below $V_{LO} = 177\text{ KIAS}$).
   - **Immediately Click `YD` ON** on the **KMC 321** glareshield! Feel the fuselage instantly snap onto rails as the yaw damper tames torque-induced yaw.
   - **Passing 400 ft AGL & ≥ 100 KIAS:** Retract **Flaps to 0° (UP)** (from 30°, pause at 15° past 90 KIAS, then UP past 100 KIAS), trimming nose-down as lift redistributes.
   - **Before 5 Minutes Expire:** Pull **PCL** smoothly back to **36.95 PSI** (**1,000 SHP**) or **760°C ITT** max continuous climb power.
   - **Climb Speeds:** **$V_X = 110\text{ KIAS}$** for obstacle clearance; **$V_Y = 120\text{ KIAS}$** (< 10,000 ft) → **115 KIAS** (15,000 ft) → **110 KIAS** (≥ 20,000 ft); or standard **130–140 KIAS** cruise climb (tapering to **120 KIAS** above FL200).
   - **Clean Air (1,000–3,000 ft AGL, clear of dust/moisture/icing):** Flip **`INERT SEP` OFF** — watch **ITT drop ~10–15°C** and torque jump **2–4 PSI** instantly as the intake air stops making that sharp S-turn! Turn **Landing/Taxi lights OFF** passing 10,000 ft.

> **Historical Detour — Australia's Royal Flying Doctor Service (RFDS): From Launch Customer to Gold #1,500:**
> Nobody ever stress-tested the PC-12's rough-field trailing-link gear, inertial separator, and short-field climb harder than the **Royal Flying Doctor Service of Australia (RFDS)**, which became the aircraft's **launch customer in 1994**. Operating over 30 PC-12s across millions of square kilometers of scorching red-dirt Outback, RFDS pilots drop onto unlit, corrugated bush strips barely 2,000 feet long — often illuminated only by kerosene flares or headlights of cattle-station trucks! Medical crews load critical-care stretcher patients straight through the **53 × 52 inch aft cargo door** while the single pilot slips in and out of the forward airstair without ever disturbing the flying intensive-care unit. Transporting roughly **18,000 patients every year**, the RFDS proved the PC-12's mettle so thoroughly that on **June 30, 2017**, in front of nearly 2,000 employees in Stans, Pilatus delivered the commemorative gold-painted **1,500th PC-12 (`VH-FXZ`)** to the Flying Doctors.

---

## Chapter 6: High-Altitude Cruise, 5.75 psid & The 2,000-Airframe Swiss Army Knife

Climbing past 10,000 feet into the flight levels is where a **flat-rated** turboprop reveals its true thermodynamic superpower.

### Why a 1,605-SHP Core Flat-Rated to 1,000 SHP Feels Like Magic
A naturally aspirated piston engine starts gasping for breath the second it leaves sea level. Not the PT6A-67B! Its thermodynamic core can actually produce **~1,605 SHP** at sea level, but Pilatus and Pratt & Whitney intentionally capped the reduction gearbox at **1,200 SHP takeoff (44.34 PSI)** and **1,000 SHP continuous (36.95 PSI)**. Why carry around 600 horsepower you aren't allowed to use at sea level? Because **as you climb into thinner air, you simply open the fuel tap wider to keep mass flow up**, holding full **36.95 PSI (1,000 SHP)** all the way up into the mid-teens!

Somewhere around **14,000–18,000 ft** (lower on hot ISA+ days, higher in crisp winter air), you finally cross the **Torque-to-ITT Crossover**: the compressor can no longer pack enough cool air into the burner to keep ITT below **760°C** at 36.95 PSI. From there up to **FL300**, **ITT (760°C)** becomes your redline and torque gently rolls back (~26–32 PSI in the mid-20s, ~20–24 PSI at FL280–FL300). Dial **29.92 inHg (1013 hPa)** passing Transition Altitude, and nudge the PCL back whenever ITT kisses 760°C.

### Pressurization Math & The 5.75 psid Ceiling
Check the **CPCS** dial on the First Officer's Knee Panel as you level off at **FL240–FL280** (or up to **FL300**). At **5.75 psid** normal maximum differential pressure, the PC-12/47 holds a **sea-level cabin up to ~13,200 ft** and a **~10,000 ft cabin at FL300**. Safety relief prevents overpressurization around **6.0–6.35 psid**, while the CADU shouts *"Warning, Cabin Pressure"* if differential exceeds **6.35 psid**, drops below **-0.25 psid**, or cabin altitude climbs above **10,700 ft**.

### Cruise Power, Fuel Symmetry, Icing & The KFC 325 Autopilot
1. **Set Cruise Power (2–3 minutes after level-off):**
   - **High-Speed Cruise:** Up to **36.95 PSI** or **760°C ITT** (**730–750°C** recommended for hot-section longevity) → **260–269 KTAS** at FL200–FL250, burning **~380–420 lb/hr (~57–63 US gph)**.
   - **Normal Economy Cruise (FL260–FL280):** **24–28 PSI** / **700–730°C ITT** → **245–258 KTAS**, burning **~320–360 lb/hr (~48–54 US gph)**.
   - **Long-Range Cruise (FL280–FL300):** **18–22 PSI** / **660–700°C ITT** → **220–235 KTAS**, stretching legs past **1,500–1,800 NM**. Always stay below **$V_{MO} = 236\text{ KIAS}$ / $M_{MO} = 0.48$**.
2. **Automatic Fuel Balancing:** Leave **LH & RH Boost Pumps** in **`AUTO`**. Whenever wing quantities drift apart by **> 10.5 US gal**, the fuller wing's boost pump automatically kicks on (`L FUEL PUMP` or `R FUEL PUMP` green advisory) to burn preferentially from the heavy wing. Keep the EIS analog bars within **2 LCD segments** (if a **3-segment split** ever appears, manually press the heavier wing's boost pump **`ON`** until even, then return to `AUTO`). Watch for amber `L/R FUEL LOW` at **≤ 20 US gal (75 L)** per tank.
3. **FIKI Icing Protocol (Visible Moisture @ OAT ≤ +5°C):**
   - Turn **`INERT SEP` OPEN / ON**, confirm **`PROBES` ON**, turn **`PROP DE ICE` ON**, and set **LH & RH `WSHLD HEAT`** to **`LIGHT`** (or **`HEAVY`** in moderate/heavy ice).
   - Cycle the **Wing & Horizontal Stabilizer Pneumatic De-Ice Boots** (`3 MIN` light / `1 MIN` moderate–heavy) once ~¼ inch of ice forms — confirm green **`DE ICE BOOTS`** advisory cycles cleanly.
   - **Respect `PUSHER ICE MODE`!** Activating airframe ice protection tells the stall computers that ice may roughen the airfoil, automatically lowering the AoA trigger and raising Stick Pusher activation speeds by **10–15 KIAS**. Keep clean airspeed **≥ 130 KIAS** (and Flaps 15° approach speed **≥ 108–115 KIAS**).
4. **Flying the Bendix/King KFC 325 + KAS 297C + EFIS 50:**
   - Verify active nav source on the **GNS 530W / GTN 750** (`GPS` magenta vs. `VLOC` green on the EHSI) and configure display/heading/course via the **CP467** panel on the Pilot Knee Panel.
   - Press **`AP`** on the **KMC 321** glareshield (`YD` engages automatically). Use **`HDG`**, **`NAV`** (intercept ≤ 30° for crispest SWS tracking), **`APR`** (ILS/LPV), and **`HALF BANK`** above FL200.
   - Always dial your target altitude on the **KAS 297C** and press **`ARM`**. Climb in **`IAS`** mode (holds your safe airspeed automatically as air thins — no accidental high-altitude stall!) and descend in **`VS`** mode (**-1,200 to -1,500 fpm**).

> **Historical Detour — "The Swiss Army Knife of the Skies": 2,000+ Deliveries & 10 Million Hours:**
> When the PC-12 debuted, Wall Street skeptics scoffed that corporate executives would never board a single-engine airplane with a freight door. Reality delivered a masterclass in aviation economics: matching a twin turboprop's cabin volume on roughly half the fuel burn and single-engine maintenance, the PC-12 routinely retains **80–85% of its purchase value after a decade**. Fractional giant **PlaneSense** built North America's largest commercial PC-12 fleet and took delivery of the milestone **2,000th PC-12** on **May 12, 2023** — the same month the global fleet roared past **10 million flight hours** and **9.3 million landings**, with **71 airframes past 20,000 hours** and the fleet leader beyond **35,000 hours**! From **Tradewind Aviation** threading short island strips in Nantucket and St. Barths to **USAF Special Operations Command** flying stealthy **U-28A Draco** reconnaissance missions, the little Swiss single conquered every corner of the sky.

---

## Chapter 7: Descent, Approach & The Mechanical Safety Net (`MOR`)

An airplane with a **16:1 glide ratio** does not like going down *and* slowing down at the same time — unless you plan ahead and harness a bit of aerodynamic cleverness.

### Top-of-Descent Math & The 150-Knot Pitch Trick
1. **TOD Planning:** For a smooth **-1,500 fpm** descent (~230–250 KTAS), use the 3:1 rule plus 10 NM for slowing down:
   $$\text{TOD Distance (NM)} \approx \frac{\text{Altitude to Lose (ft)}}{1{,}000} \times 3 + 10$$
2. **Dial the Cabin Down FIRST (`CPCS`, First Officer Knee Panel):** Before leaving cruise altitude, spin the **Cabin Altitude Selector** to **Landing Field Elevation (LFE) + 500 ft** and keep the **Rate Knob** at **1 o'clock** (~300 fpm cabin descent). That lands the cabin gently at ambient pressure ~1,000 ft above the runway so nobody's ears pop on touchdown.
3. **Descend at `FLIGHT IDLE`:** Dial cleared altitude on the **KAS 297C** (`ARM`), select **`VS`** (**-1,200 to -1,500 fpm**), and pull **PCL** back to **~18–22 PSI** (holding **210–225 KIAS**, well under $V_{MO} = 236\text{ KIAS}$ and **≤ 158 KIAS** in bumps). **Never pull the Condition Lever to `GROUND IDLE` in flight** — you'll starve the ECS bleed valve and depressurize the cabin!
4. **Passing Transition Level & 10,000 ft:** Set destination QNH on **AM-250** and **Standby Altimeter**, switch **LANDING / RECOG** lights **ON**, verify **FASTEN SEAT BELTS** ON, and open **`INERT SEP` ON** entering the terminal area.
5. **The Magic 150-Knot Configuration Tricks:**
   - **Clean & Level:** **15 PSI torque ≈ 150 KIAS**.
   - **Flaps 15°, Gear Up, Level:** **20 PSI torque ≈ 150 KIAS**.
   - **Zero-Pitch-Change Drop:** Right around **150 KIAS**, extending the **Landing Gear** (≤ $V_{LO} = 177\text{ KIAS}$) creates a **nose-down drag moment** that almost *exactly* cancels the **nose-up ballooning** of extending **Flaps 15°** (≤ $V_{FE} = 163\text{ KIAS}$). Drop them together and watch the EADI horizon barely twitch!
6. **Approach Rudder Trim:** As power comes back to **9–10 PSI** on approach, trim **Rudder Trim one line LEFT of the green takeoff band** (then adjust for crosswind) so the ball stays centered once `YD` comes off.

### Approach & Pattern Configuration Table

| Flight Segment | Flap Setting | Landing Gear | Target Torque (PSI) | Target Airspeed (KIAS) | Max Demo Crosswind | Key Actions |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Terminal / Downwind (Clean)** | `0°` | UP | `15 PSI` | `150 KIAS` | `30 kt` | Level flight; `INERT SEP` ON; verify `CPCS` = LFE + 500 ft |
| **Base / 3 NM Before FAF** | `15°` (≤ 163 KIAS) | UP → DOWN (≤ 177 KIAS) | `15–20 PSI` (level) / `9–10 PSI` (desc) | `120–140 KIAS` | `25 kt` | Drop Gear + Flaps 15° near 150 KIAS; verify **3 Green** |
| **Final — Flaps 15° (ILS / Gusty / Ice)** | `15°` | DOWN (3 Green) | `9–10 PSI` | `110–120 KIAS` | `25 kt` | 500 fpm descent; min **108–115 KIAS** in `PUSHER ICE MODE` |
| **Final — Flaps 30° (Windy / Standard)** | `30°` (≤ 130 KIAS) | DOWN (3 Green) | `9–10 PSI` | `95–105 KIAS` | `20 kt` | 500 fpm descent; trim nose-up smoothly as speed settles |
| **Final — Flaps 40° (Normal / Short Field)** | `40°` (≤ 130 KIAS) | DOWN (3 Green) | `9–10 PSI` | `80–90 KIAS` | `15 kt` *(landing only)* | 500 fpm descent; cross threshold **80–85 KIAS** |
| **Short Final / Threshold** | `15° / 30° / 40°` | DOWN (3 Green) | `9–10 PSI` → `IDLE` | `V_REF` → `V_REF - 10` | Per flap setting | **`AP` & `YD` OFF** by 200–500 ft AGL; anticipate nose-down sight picture |

Complete your **Before Landing Checklist** by the Final Approach Fix: **Condition Lever `FLIGHT IDLE`**, **`INERT SEP` ON**, **Gear DOWN — 3 GREEN**, **Flaps set for wind/runway**, **Rudder Trim one line left of green**, **CPCS near 0.0 psid** (≤ 0.7 psid max), **Fuel Pumps `AUTO`**, **Lights ON**, and **`AP` + `YD` OFF** by 200–500 ft AGL.

> **Historical Detour — The FCU Bellows Lesson & Why You Never Taxi on the `MOR` Lever:**
> Glance down beside the PCL at that red-guarded **Manual Override (`MOR`)** lever. Normally, the PT6A-67B's hydropneumatic Woodward Fuel Control Unit (FCU) meters fuel by sensing **compressor discharge pressure ($P_3$ / CDP)** through a delicate metallic bellows. During early PC-12 operations — notably an NTSB-investigated 2004 incident (`CHI05LA045`) — a microscopic leak in that CDP bellows fooled the FCU into rolling the engine back to minimum Flight Idle fuel flow regardless of where the pilot pushed the PCL. That event triggered a fleet-wide Woodward bellows redesign *and* reinforced two golden rules every PC-12 pilot drills in recurrent simulator training:
> 1. Pushing `MOR` forward (always with **PCL at IDLE first**) mechanically meters fuel straight into the burner with **no torque limiter and no acceleration schedule** — jerk it too fast and ITT spikes off the scale.
> 2. **NEVER use `MOR` to taxi after landing!** On rollout, as forward ram airflow drops, $N_g$ decays while fixed manual fuel keeps pouring in — causing ITT to skyrocket. The instant you are safely on the runway on `MOR`, shut the engine down with the **Condition Lever (`CUT-OFF`)**!

---

## Chapter 8: Landing — The Nose-Low Sight Picture & Trailing-Link Magic

Disconnect the Autopilot and Yaw Damper by 200–500 ft AGL and feel the airplane come alive in your hands.

Notice two things right away on short final:
1. **The Nose Is Pointed Down!** With those enormous Fowler flaps cranked out to **30° or 40°**, the high-lift wing generates so much lift at small angles of attack that the PC-12 flies down a 3° glideslope noticeably **nose-low**. If you wait until 10 feet off the pavement to flare, you will wheel-barrow straight onto the nosewheel!
2. **Power Equals Yaw, and Aileron Equals Rudder:** With `YD` off, every tiny tweak of the PCL nudges the nose left (power up) or right (power down) — make silky 1–2 PSI adjustments. And in a crosswind, remember the **ARI**: banking into the wind automatically pulls the rudder into the wind, so hold **opposite rudder** to keep the nose aligned straight down the stripes! (And if you ever have to **Go Around** with Flaps 40° trimmed nose-up, push forward hard on the yoke as you add **44.34 PSI** — the nose will pitch up aggressively until you trim down and retract flaps **40° → 30° → 15°**!)

### Touchdown & Reversing Out of the Short Strip
1. **Cross the Fence / Threshold:** Begin smoothly easing the **PCL** toward **IDLE**. Start your flare **earlier than usual** (~20–30 ft AGL) because you have a larger pitch angle to sweep through to reach a gentle 3–5° nose-up landing attitude.
2. **Over the Numbers:** **PCL at IDLE**, airspeed **~10 KIAS below approach speed** (~**70–75 KIAS** with Flaps 40°). Hold the mains inches off the asphalt as energy bleeds away — **just as the stall warning horn gives its first gentle chirp**, those trailing-link main struts swing upward and swallow your sink rate into pure butter!
3. **Nosewheel Down & Reverse:** Lower the nosewheel gently and confirm solid **directional control** *before* pulling through the Idle gate into **Beta / Reverse** (up to **34.25 PSI / 900 SHP**, **760°C ITT**, **1,650 RPM** max for short strips; gentle Beta suffices on long runways). Be ready with smooth **right rudder** to counter the crisp leftward yaw pull of reverse thrust!
4. **Exit Reverse by 50 KIAS:** Smoothly slide the **PCL back to IDLE / light Beta** passing **50 KIAS** so the spinning blades don't suck scorching exhaust back into the intake or kick gravel into the prop tips, then roll onto the turnoff using light toe brakes.

---

## Chapter 9: Cool-Down, Heat Soak & Putting the Swiss Watch to Bed

Clear the runway, slide the **Condition Lever** from `FLIGHT IDLE` down to **`GROUND IDLE`**, retract **Flaps to 0°**, switch off **De-Ice Boots / Prop De-Ice / Windshield Heat / `PROBES`** (keeping **`INERT SEP` OPEN / ON** for taxi!), kill **LANDING** and **STROBE** lights, switch **TAXI** ON, set Transponder to **STBY/GND**, and modulate your taxi back to the ramp in smooth **Beta**.

### Beating Thermal Soak & Reversing the Electrical Dance
Set the **Parking Brake** at your tie-down spot — and **don't kill the engine yet!**

Why do turboprop pilots sit at **`GROUND IDLE`** for **1 to 2 minutes** watching **ITT** settle to its lowest steady value (~500–580°C)? **Thermal soak.** Inside that steel case, the combustor liner, turbine wheel, and rear bearings are still glowing from flight. While the core spins at ~63% $N_g$, cool compressor air and pressurized oil continuously scrub heat away. Cut fuel while the hot section is scorching hot and airflow drops to zero instantly — radiant heat pours into the stationary bearing housings, baking oil into carbon ("coking") and warping tight turbine-tip clearances. One patient minute at Ground Idle saves hundreds of thousands of dollars in overhaul bills.

Once ITT is rock-steady:
1. **`ECS` / Air Conditioning (Overhead Panel):** **OFF**.
2. **`AVIONICS 1` & `AVIONICS 2` (Overhead Panel):** **OFF** (protects EFIS 50 CRTs and GPS units from bus transients).
3. **Generators — STRICT REVERSE SEQUENCE (Overhead Panel):**
   - **`GEN 2`:** **OFF FIRST!**
   - **`GEN 1`:** **OFF SECOND!** *(Never dump the remaining bus load onto little 115 A GEN 2 alone!)*
4. **Cut Fuel & Feather:** Pull the **Condition Lever (Center Pedestal)** smoothly to **`CUT-OFF / FEATHER`**. Watch ITT drop instantly, $N_g$ spin down cleanly, and the **105-inch Hartzell blades** rotate majestically into feather via internal springs and counterweights as oil pressure fades away.
5. **Secure the Flight Deck (Once Prop Stops):**
   - **`EPS` (Pilot Knee Panel):** **OFF**.
   - **Oxygen Lever (Pilot Knee Panel):** **OFF**.
   - **External Lights:** **BEACON**, **TAXI**, **NAV** **OFF**.
   - **`BAT 1` & `BAT 2` (Overhead Panel):** **OFF**, and **Master Power Switch** **OFF**.
   - **Gust Lock & Sunshade:** Grab the **Gust Lock** from the Left Cockpit Wall, click **above the centered Pilot Yoke** to lock the flight controls against ramp wind gusts, and click the forward windshield to pop the sunshade back in place.
   - **Exits & Walkaround:** Unlock and open the airstair (and that glorious 53 × 52 in cargo door if you're unloading pallets or stretchers!), and install chocks, covers, and static plugs via the **SWS Tablet** or exterior walkaround.

You just flew a pressurized, FIKI-certified, rough-field Swiss turboprop from tarmac to FL300 and back — not by blind button-mashing, but by understanding every PSI, amp, and degree Celsius under the cowling.

---

## Pocket Reference — "All the Numbers on One Napkin" (Pilatus PC-12/47 SWS Legacy)

### 1. Power & Configuration Schedule

| Flight Phase | Torque (PSI) | Max ITT (°C) | Prop $N_p$ (RPM) | Condition Lever | Flaps / Gear | Aux / Ice / `YD` | Target Airspeed |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Engine Start** | — | `1,000°C` *(5s)* | Unfeathering | `CUT-OFF` → `GI` @ ≥13% $N_g$ | `0°` / DOWN | `INERT SEP` ON, `ECS` OFF | `0 KIAS` |
| **Taxi** | Beta / Idle | `≤ 750°C` | ~1,000–1,150 | `GROUND IDLE` | `0°` (or `15°`) / DOWN | `INERT SEP` ON, `YD` OFF | `10–15 kt` |
| **Pusher Test** | `≥ 5 PSI` | `≤ 750°C` | ~1,100–1,300 | `GROUND IDLE` | `15°` / DOWN | Hold `PUSHER TEST` → `INTR` | `0 KIAS` |
| **Takeoff (5 min)** | `44.34 PSI` *(1,200 SHP)* | `800°C` | `1,700 RPM` | `FLIGHT IDLE` | `15°` (or `30°`) / DOWN | `INERT SEP` ON, `PROBES` ON, `YD` OFF | $V_R$ `75–80 KIAS` |
| **Max Climb** | `36.95 PSI` *(1,000 SHP)* | `760°C` | `1,700 RPM` | `FLIGHT IDLE` | `0°` / UP | `INERT SEP` OFF (clean), `YD` ON | `120–140 KIAS` |
| **High-Speed Cruise** | `≤ 36.95 PSI` | `≤ 760°C` *(730–750 rec)* | `1,700 RPM` | `FLIGHT IDLE` | `0°` / UP | `CPCS` ≤ 5.75 psid, `YD` ON | `260–269 KTAS` |
| **Economy Cruise** | `24–28 PSI` | `700–730°C` | `1,700 RPM` | `FLIGHT IDLE` | `0°` / UP | `FUEL PUMPS` AUTO, `YD` ON | `245–258 KTAS` |
| **Descent** | `18–22 PSI` | `≤ 760°C` | `1,700 RPM` | `FLIGHT IDLE` | `0°` / UP | `CPCS` = LFE + 500 ft, `YD` ON | `210–225 KIAS` |
| **Downwind (Clean)** | `15 PSI` | `≤ 760°C` | `1,700 RPM` | `FLIGHT IDLE` | `0°` / UP | `INERT SEP` ON, `YD` ON | `150 KIAS` |
| **Final (Flaps 15°)** | `9–10 PSI` | `≤ 760°C` | `1,700 RPM` | `FLIGHT IDLE` | `15°` / DOWN | `YD` OFF (short final) | `110–120 KIAS` |
| **Final (Flaps 30°)** | `9–10 PSI` | `≤ 760°C` | `1,700 RPM` | `FLIGHT IDLE` | `30°` / DOWN | `YD` OFF (short final) | `95–105 KIAS` |
| **Final (Flaps 40°)** | `9–10 PSI` | `≤ 760°C` | `1,700 RPM` | `FLIGHT IDLE` | `40°` / DOWN | `YD` OFF (short final) | `80–90 KIAS` |
| **Reverse Rollout** | `≤ 34.25 PSI` *(900 SHP)* | `≤ 760°C` | `1,650 RPM` | `FLIGHT IDLE` | `40°` / DOWN | Exit Reverse by `50 KIAS` | `< 75 → 50 KIAS` |
| **Cool-Down / Shut** | `IDLE` | Stabilized `≤ 750°C` | Idle → Feathered | `GI` (1–2 min) → `CUT-OFF` | `0°` / DOWN | `GEN 2` OFF → `GEN 1` OFF | `0 KIAS` |

---

### 2. Airspeed & Weight Limitations (PC-12/47 POH)

| Symbol / Parameter | Speed / Value | Notes & Operational Limits |
| :--- | :--- | :--- |
| **$V_{MO} / M_{MO}$** | **236 KIAS / M0.48** | Maximum operating speed (whichever is lower; barber pole drops above ~FL200) |
| **$V_{LE}$** | **236 KIAS** | Maximum landing gear extended speed (useful as an emergency speedbrake) |
| **$V_{LO}$** | **177 KIAS** | Maximum landing gear operating speed (extension and retraction) |
| **$V_{FE}$ (Flaps 15°)** | **163 KIAS** | Maximum speed with Flaps 15° (POH limit; SWS overspeed caution ~164–165 KIAS) |
| **$V_{FE}$ (Flaps 30° / 40°)** | **130 KIAS** | Maximum speed with Flaps > 15° (Flaps 40° is landing only) |
| **$V_A$** | **158 KIAS** | Design maneuvering speed at MTOW (decreases at lighter weights) |
| **$V_Y$ (Best Rate)** | **120 / 115 / 110 KIAS** | < 10,000 ft: 120 KIAS; 15,000 ft: 115 KIAS; ≥ 20,000 ft: 110 KIAS (Flaps 0°) |
| **$V_X$ (Best Angle)** | **110 KIAS** | Flaps 0° obstacle-clearance climb |
| **$V_{BG}$ (Best Glide)** | **112–115 KIAS** | Clean, prop feathered — **16:1 glide ratio** (~2.6–3.0 NM per 1,000 ft lost) |
| **$V_R$ (Rotation)** | **75–80 KIAS** | Flaps 15° standard (70–75 KIAS for Flaps 30° short-field takeoff) |
| **$V_{S1}$ (Clean Pusher)** | **86–93 KIAS** | Stick Pusher activation speed, Flaps 0° (varies with weight, torque & ice mode) |
| **$V_{S0}$ (Full-Flap Pusher)** | **51–65 KIAS** | Stick Pusher activation speed, Flaps 40° (idle to high torque; +10–15 kt in Ice Mode) |
| **Max Demo Crosswind** | **30 / 25 / 20 / 15 kt** | Flaps 0°: 30 kt \| Flaps 15°: 25 kt \| Flaps 30°: 20 kt \| Flaps 40°: 15 kt |
| **Certified Weights** | **10,495 / 10,450 / 9,920 / 9,039 lb** | Max Ramp / MTOW (4,740 kg) / MLW (4,500 kg) / MZFW (4,100 kg) |
| **CG Envelope (SWS)** | **12.8% – 52.9% MAC** | Set pitch trim to green diamond if CG > 39% MAC |

---

### 3. Engine & Systems Operating Limits (PT6A-67B & PC-12/47)

| Parameter | Minimum | Normal Operating | Maximum / Redline |
| :--- | :--- | :--- | :--- |
| **Torque — Takeoff (5 min)** | — | `≤ 44.34 PSI` (1,200 SHP) | `44.34 PSI` (steady) / `61.00 PSI` *(20 sec transient)* |
| **Torque — Max Cont / Climb / Cruise** | — | `≤ 36.95 PSI` (1,000 SHP) | `36.95 PSI` (`23.9 PSI` max below 1,000 prop RPM) |
| **Torque — Max Reverse** | — | `≤ 34.25 PSI` (900 SHP) | `34.25 PSI` |
| **ITT — Starting** | — | `650–780°C` peak | `1,000°C` *(5 seconds max — abort immediately!)* |
| **ITT — Takeoff (5 min)** | — | `≤ 800°C` | `800°C` |
| **ITT — Max Cont / Climb / Cruise** | — | `660–750°C` | `760°C` (Idle max: `750°C`) |
| **Gas Generator ($N_g$)** | `50.7%` (min idle) | `62–70%` idle / `≤ 104.0%` | `104.0%` (100% = 37,468 RPM) |
| **Propeller ($N_p$)** | — | `1,700 RPM` (±30 RPM) | `1,700 RPM` cont / `1,870 RPM` *(20 sec transient)* / `1,650 RPM` rev |
| **Oil Pressure** | `60 PSI` *(emerg ≤ 23.9 PSI TRQ)* | `90–135 PSI` *(≥ 72% $N_g$)* | `135 PSI` cont / `200 PSI` *(20 sec cold start)* |
| **Oil Temperature** | `-40°C` (start) / `10°C` (T/O) | `60–80°C` recommended | `105°C` cont / `110°C` *(10 minutes max)* |
| **Usable Fuel** | `20 US gal` / wing (`FUEL LOW`) | `402 US gal` (`2,704 lb`) total | `201 US gal` / wing; auto-balance > `10.5 US gal` split |
| **Fuel Pressure** | `2.0 PSI` (`FUEL PRESS` amber) | `> 3.5 PSI` | Boost pumps `AUTO` (auto-on if < 2.0 PSI or imbalance) |
| **Electrical System (28V DC)** | `24.0 V` min battery start | `28.0–28.5 V` (`22.0 V` bus warn) | `GEN 1`: `300 A` \| `GEN 2`: `115 A` \| `BAT 1/2`: `42 Ah` \| `EPS`: `5 Ah` |
| **Cabin Pressurization (`CPCS`)** | `-0.25 psid` warn | `0.0–5.75 psid` (SL to ~13,200 ft) | `5.75 psid` normal / `6.35 psid` warn / Cabin Alt `10,700 ft` warn |
| **Service Ceiling** | — | `FL240–FL280` optimal | `FL300` (`30,000 ft` — ~10,000 ft cabin @ 5.75 psid) |
