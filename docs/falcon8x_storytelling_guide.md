# "Wait — Why Is There a Third Engine Hiding Inside the Tail?"
### The Physics, Fighter DNA, and Glorious History of Flying the Dassault Falcon 8X (Aerobask, X-Plane 12)

> *There is a big difference between pushing buttons because an electronic checklist lights up green and understanding what twenty thousand pounds of thrust, a sculpted S-duct, and a 12.5-millisecond fighter-jet computer are actually doing behind your back. The Dassault Falcon 8X makes flying look effortless — which is precisely why its underlying physics is so fascinating.*

---

## Prologue: Three Dead Giveaways on the Tarmac (and Charles Lindbergh's Telegram)

Before we climb the sleek curved airstair into the cockpit, walk slowly around the **Dassault Falcon 8X** on the ramp and ask three nosey questions.

First, crane your neck up at the base of the swept vertical tail. There is an oval air scoop perched right on top of the spine, swallowing sky and curving smoothly downward through the rear fuselage like a swan's neck into a hidden third turbofan buried inside the tailcone. Wait a second — almost every other modern jet on Earth abandoned three engines decades ago! Why on earth did a French aerospace house famous for supersonic delta-wing fighters keep building **trijets** in the twenty-first century?

Second, walk right behind the tail and look closely at the three exhaust nozzles. Center Engine #2 has big hinged clamshell **thrust reverser** doors bolted around its tailpipe. Now look at Engine #1 on the left and Engine #3 on the right: *completely smooth.* No reverser doors, no seams, no actuators. Did Dassault run out of budget on the side engines?

Third, crouch down by the twin nosewheels and run your fingers along the outer shoulders of the rubber tires. They have sharp little molded rubber ridges sticking straight out sideways — **chines**, like the spray rails on a speedboat hull. Why does a sixty-million-dollar stratosphere cruiser need speedboat rails on its front tires?

Every single one of those oddities has a gorgeous piece of engineering physics behind it — and we are going to unpack every last one from cold-and-dark to shutdown.

First, though, you should know how a company famous for Mach 2 combat jets ended up building the quietest, slickest ultra-long-range business jet in the sky.

It starts with **Marcel Dassault** — who famously declared, *"For an airplane to fly well, it must look beautiful."* In the 1950s and early 1960s, Dassault was building France's iconic **Mystère** and **Mirage** supersonic fighters at Bordeaux–Mérignac. Seeing an emerging market for fast executive jets, Marcel greenlit a twin-engine light transport called the **Mystère 20**, sculpted with unmistakable fighter-jet proportions and crisp aerodynamic lines.

On **Saturday, May 4, 1963**, the prototype Mystère 20 sat ready for its maiden flight at Mérignac — and then waited all afternoon. Why? Because an unexpected VIP delegation from **Pan American World Airways** had arrived to inspect the prototype. Walking slowly around the polished aluminum fuselage, wearing a quiet business hat, was Pan Am's chief technical advisor: **Charles Lindbergh**.

Lindbergh spent hours studying the airplane, the jigs, and the engineers. He later wrote that the Mystère 20 had *"extraordinarily elegant lines"* and called the Mérignac plant *"perhaps the best French establishment of this nature I have ever seen."* Only after Lindbergh departed did test pilots **René Bigand** and **Jean Dilliare** finally fire the engines just after **5:00 PM** for a flawless one-hour inaugural flight. That very day, legend records, Lindbergh wired Pan Am founder and CEO **Juan Trippe** four electric words:

> *"I've found our bird."*

Three months later, Pan Am signed a blockbuster deal for **40 aircraft with options for 120 more** (160 jets!), requested General Electric CF700 turbofans and a slightly enlarged cabin, and rebranded the French jet for American buyers as the **Fan Jet Falcon** — soon shortened simply to **Falcon 20**. Pan Am's Business Jets Division eventually became **Dassault Falcon Jet**, headquartered at Teterboro, New Jersey. And as a remarkable historical bonus, a young American entrepreneur named **Fred Smith** also spotted the Falcon 20 — and in **1973** ordered **33 cargo-door Falcon 20s** to launch an overnight package experiment called **Federal Express (FedEx)**.

Sixty years later, sitting on the ramp in front of us, is the crowning flagship of that lineage: the **Dassault Falcon 8X** — prototype **F-WWQA** first flew from Bordeaux–Mérignac on **February 6, 2015**, earned EASA and FAA type certification on **June 24, 2016**, and entered service on **October 5, 2016**. It carries three **Pratt & Whitney Canada PW307D** turbofans, flies **6,450 nautical miles** nonstop up to **FL510** at up to **Mach 0.90**, and yet drops steeply into tiny downtown and alpine runways that lock out almost every rival in its class.

Let's climb aboard.

---

## Chapter 0: Getting Your Bearings (and Four Traps That Ambush Airline Pilots)

Step inside the left seat of the **Aerobask Dassault Falcon 8X** for **X-Plane 12**. This isn't a reskinned default panel wearing a French badge: developed under an **official license from Dassault Aviation** and flight-tested alongside a real-world Dassault Falcon pilot and instructor, Aerobask completely bypassed X-Plane's stock autopilot and fly-by-wire engine. Underneath the 4K PBR glass live Aerobask's own **Primary Flight Control System (PFCS)**, custom **AFCS and autothrottle**, a genuine **ARINC 424-compliant EASy III FMS** with **I-NAV**, **VSD**, and full system synoptics, **FalconEye-style dual HUDs with conformal synthetic vision**, **SimBrief**, **Navigraph**, and **Hoppie CPDLC/DCL/OCL** integration, interactive walk-around covers/pins/GPU, and a 48 kHz 5.1 **FMOD 2** soundscape built from real Falcon 8X acoustic impulse responses.

Unlike vintage prop planes, you don't have a statute-MPH airspeed trap here — the Falcon 8X speaks pure **Knots Indicated Airspeed (KIAS)** below crossover (~FL290–FL300) and **Mach** above it. Instead, there are **four Falcon-specific traps** that ambush even seasoned Boeing and Airbus pilots on their first flight:

1. **Autothrottle (`AT`) Is Forbidden on Takeoff, Go-Around, and Landing:** Read the real Falcon 8X Airplane Flight Manual and it says it flat out — **do NOT engage the Autothrottle for takeoff, go-around, or landing**. You fly takeoff thrust, go-around thrust, and the final flare manually with your right hand on the three levers.
2. **Airbrake `AB2` + Autopilot Don't Mix (and Neither Do High-Altitude Slow Airbrakes):** **Never select Airbrake `AB2` while the Autopilot is engaged**, and **never extend airbrakes above FL250 (25,000 ft) below 250 KIAS**.
3. **Stop Pumping the Sidestick!** The 8X has **no manual trim switch on the sidestick**. Its Rafale-derived Normal Law is **path-stable** — you move the stick to aim the Flight Path Vector ("bird") where you want to go, and then you **let go**. If you keep holding aft pressure after rotation like you're flying a Cessna or a Boeing, the computer thinks you want to pitch steeper and steeper forever!
4. **Only Engine #2 Has a Thrust Reverser:** Engines #1 and #3 are pure forward thrusters. Don't panic when only the center clamshell pops open on rollout — that's by brilliant design!

A few quick Aerobask X-Plane 12 tips before we wake the jet up:
- **Touchscreen + Pop-Outs:** Real 8X pilots point and click using the center-console trackball **CCDs** and **MKBs**. Aerobask models those faithfully *and* lets you click directly on the **PDU**, **MDU**, and **EFB** screens like touchscreens — or pop them out as detachable 2D windows. Watch for the lit mouse-wheel ring on active EASy fields, and click to type with either the 3D MKB or your physical keyboard.
- **Map Custom Commands:** Because X-Plane's native autopilot is disconnected, bind Aerobask's custom Falcon 8X commands for **`AP/PTY`**, **`TCS`**, **`TOGA`**, **`AT` Disconnect**, and **Engine #2 Reverse**.
- **Put the Headset On:** Click the headset hanging on the side console — Aerobask's FMOD 2 engine muffles the cabin just like real noise-cancelling earcups while piping ATC radios and aural callouts crisply into your ears.
- **v1.0x Release Scope:** Normal operations from Cold & Dark to Shutdown are complete; **VR is not supported** in v1.0x, while the Pedestal Emergency Panel, Ram Air Turbine (RAT), and custom failures are planned for later updates.

---

## Chapter 1: Cold & Dark — Weight Magic, 28-Volt Power, and Why There's No Airline CDU

Before we flip a single switch, open the **Pilot EFB** (or step outside around the aircraft) and do your walk-around:
1. Pull the **Engine Inlet & Exhaust Covers** off all three PW307Ds (listen closely — in Aerobask's FMOD soundscape, the fans start gently **windmilling** in the ramp breeze only after those covers come off!).
2. Pull the **Pitot / Static / AOA Covers** and **Landing Gear Pins**; leave **Wheel Chocks** IN until pushback/taxi.
3. Connect the **28V DC Ground Power Unit (GPU)** — notice how its rumble changes pitch dynamically as you add electrical load!
4. Import your **SimBrief OFP** on the EFB (or load fuel via the **3D exterior refueling panel**): stay within **MRW 73,200 lb**, **MTOW 73,000 lb**, **MZFW 41,000 lb**, **Max Payload 4,900 lb**, and **Max Usable Fuel 35,141 lb (5,245 US gal)**. Verify the **Aft Baggage Door** and servicing hatches are latched.

Pause for a second on those weight numbers, because they hide a stunning piece of structural physics. The Falcon 8X's Basic Operating Weight is **~36,800 lb** — almost **exactly half** of its **73,000 lb** MTOW! Even though Dassault stretched the cabin by **3.5 feet (1.1 m)** over the Falcon 7X and added an extra center-fuselage fuel tank for 3,200 lb more fuel, their engineers numerically milled the solid aluminum wing skins to shave **600 lb (270 kg)** out of the wing structure while keeping it *more* flexible for a smoother ride. And look at the **Maximum Landing Weight: 62,400 lb — 85.5% of MTOW!** Most ultra-long-range jets have much lower landing-weight ratios; the 8X's rugged landing gear lets you launch heavy, make a short 200-mile hop to pick up passengers (say, Washington to New York), land legally at 62,400 lb, and immediately blast off on a **4,500+ NM** oceanic crossing without ever calling a fuel truck.

### Waking Up the 28-Volt Nervous System
Verify your mechanical safety state first: **Parking Brake SET**, **Landing Gear DOWN**, **Slats/Flaps `SF0`**, **Airbrakes `AB0`**, **Throttles IDLE** (**#2 Reverse STOWED**), and **Fuel Switches 1/2/3 OFF**.

Now look up at the Overhead Panel — designed around Dassault's **"dark cockpit"** philosophy, where normal in-flight switches stay completely dark so any glowing light immediately demands your eye:
1. Press **`BAT 1` & `BAT 2` ON** (check ≥ 23.5–24.0 V on `ELEC` synoptic).
2. Confirm **`EXT PWR` (`AVAIL`)**, then press **`EXT PWR` ON**.
3. Verify **`GEN 1`, `GEN 2`, `GEN 3` ON** (armed), **`NAV` Lights ON**, and **`EMER LIGHTS` ARM**.
4. Wait for the four 14-inch portrait **Honeywell Primus Epic / EASy III** screens (Left/Right **PDUs**, Upper/Lower **MDUs**) to boot, confirm **IRS 1/2/3** are aligning to `NAV`, and pull up the **Electronic Checklist (ECL)** on the Lower MDU (or **Do-Lists** on the EFB).

Wait — why is a 6,450-nautical-mile jet built around **28-volt DC** instead of big-airliner 115-volt AC? Simplicity, weight, and rock-solid parallel redundancy! Three **12 kW (400 A)** engine-driven starter-generators, two onboard **batteries**, and a **9 kW Ram Air Turbine (RAT)** give the 8X **six** independent electrical sources. Drop the RAT in a total triple-engine flameout and it spins in the slipstream to power your essential flight-control computers and avionics down to **140 KIAS** solo — and shares the load with the batteries all the way down to **98 KIAS** (certified for up to **3 hours 45 minutes**!). Only specialized components like the submerged fuel boost pumps convert 28V DC locally into 115V AC 400 Hz inside sealed, explosion-proof housings.

### Programming EASy III — Goodbye, 1970s Airline CDU
Look down at the lower pedestal. Where are the classic monochrome airline CDUs with rows of tiny green line-select keys? **Gone.** Dassault and Honeywell looked at modern desktop computing and asked: *Why are pilots typing cryptic scratchpad codes when they could point-and-click directly on a synchronized map?*

So you get dual palm-rest **Cursor Control Devices (CCDs)** with silky trackballs, paired with **Multifunction Keyboards (MKBs)** (and Aerobask's clickable touchscreen/pop-outs):
1. Verify **FMS 1/2/3** are in **`SYNC`** mode (common crew workspace).
2. Import your **SimBrief** flight plan via the EFB (or build it on the Upper MDU `FPLN` / graphical **I-NAV** map), load your **SID**, enroute route/NAT tracks, and anticipated **STAR / Approach**, and close any discontinuities.
3. On **`INIT` / `PERF`**, verify **ZFW**, **FOB**, and **Gross Weight**, select **`SF1`** (slats + 9° flaps) or **`SF2`** (slats + 20° flaps for short fields / MTOW), and accept the computed **$V_1$, $V_R$, $V_2$, $V_{FT}$** bugs onto the PDU speed tape.
4. Open **`Auto Speeds`** and verify your climb (**250 KIAS < 10k / 300 KIAS / M0.80**), cruise (**M0.80–M0.85**), and descent profiles.
5. Flying online? Open **`DTLK MGR`** to log onto **Hoppie** for **DCL**, **OCL**, **D-ATIS**, and **FANS 1/A CPDLC**, and load **Navigraph** charts on the EFB/MDU.
6. On the **Guidance Panel**: set initial cleared altitude in **`ASEL`**, align heading bug to runway heading, set local **QNH (`BARO`)**, lower the **FalconEye HUD** combiner, turn it **ON**, and tune symbology and SVS brightness independently.

---

## Chapter 2: Waking Up Three PW307Ds — The Physics of the S-Duct and Why Three Beats Two

Now let's answer the biggest question we asked out on the tarmac: **Why three engines?**

Think about **One-Engine-Inoperative (OEI)** physics. Suppose an engine quits at $V_1$ on a heavy takeoff, or halfway across the North Pacific.
- On a **twin-jet**, losing one engine instantly destroys **50% of your total thrust**. That means every twin-jet has to carry *two massively oversized engines* — each strong enough to lift the entire aircraft solo — plus a huge, draggy vertical tail fin and rudder to hold the nose straight against half the ship's thrust pulling wildly off to one side! And over remote oceans, twin-jets live under **ETOPS** diversion-ring rules.
- On a **tri-jet**, losing one engine only costs you **33.3% of your thrust**! You still have **two-thirds** of your power running smoothly. Because each PW307D only needs to produce **6,722 lbf (29.90 kN)** (flat-rated to **ISA + 17 °C**), Dassault can bolt on three smaller, lighter, fuel-sipping turbofans, shrink the vertical fin, fly direct great-circle oceanic tracks exempt from twin-engine ETOPS constraints, and climb aggressively out of hot-and-high mountain valleys even if an engine fails right after liftoff!

Now look at the aerodynamic headache Dassault had to solve to pull that off: **the S-duct**. Air entering the dorsal scoop above the rear cabin has to bend downward, then bend *back* horizontally to hit the spinning titanium fan blades of Center Engine #2 squarely. Bend high-speed air around an S-curve and two sneaky fluid-dynamics monsters wake up:
1. **Boundary-Layer Ingestion (BLI):** Slow, tired air dragging along the top of the fuselage skin wants to tumble into the bottom lip of the intake.
2. **Secondary Swirl & Pressure Distortion:** As air curves down the first bend, centrifugal force flings higher-pressure air toward the outer wall while low-momentum boundary-layer air curls into twin counter-rotating vortices (*Dean vortices*) at the **Aerodynamic Interface Plane (AIP)** right in front of the fan! Too much pressure distortion across the fan face, and compressor blades stall.

Dassault's aerodynamicists — honed on decades of supersonic Mirage and Rafale fighter inlets! — sculpted the 8X's S-duct cross-section and diffuser curvature using Computational Fluid Dynamics so the pressure recovery stays silky-smooth from static sea-level takeoff all the way to **Mach 0.90 at FL510**.

> **Historical Detour — Why Dassault Never Abandoned Three Engines (1976–2016)**
> In 1974, American Falcon 20 operators told Marcel Dassault they loved the jet's handling, *if only* it could cross the United States or the Atlantic nonstop. Back then, twin-engine jets were hemmed in by strict 60-minute overwater diversion rules — long before modern ETOPS existed. Dassault's engineers kept the Falcon 20 fuselage cross-section, added a third Honeywell/Garrett TFE731 engine inside an S-duct tailcone, and flew the **Falcon 50** from Bordeaux–Mérignac on **November 7, 1976** (pilots Hervé Leprince-Ringuet and Gérard Joyeuse). Months later, on **May 6, 1977**, they flew the prototype with a radical new wing — making the Falcon 50 the **world's first civil aircraft with a supercritical wing**! Dassault built **352** Falcon 50s (1976–2008), scaled the trijet into the widebody **Falcon 900**, revolutionized business aviation with the all-digital, CATIA-designed, fly-by-wire **Falcon 7X** (maiden flight May 5, 2005; ~300 built), and crowned the trijet dynasty with the stretched **Falcon 8X** (**F-WWQA**, February 6, 2015; first delivered October 5, 2016 to Amjet Executive of Greece). For years, Dassault stood alone as the *only* manufacturer on Planet Earth still producing trijet aircraft!

### Starting the Honeywell 36-150 APU & Three PW307Ds
First, verify fire-loop tests normal and check the **`FUEL`** synoptic: **TANK 2 (Center fuselage)** feeds both **Engine #2 and the APU**. Verify Fuel Boost Pumps are **AUTO/ON**:
1. **APU Start *(Overhead)*:** Press **`APU MASTER` ON** (opens the intake flap and fuel valve), pause 2–3 seconds, then press **`APU START/STOP`**. Watch RPM climb to **100%** and EGT settle smoothly (~500–650 °C; transient limit **820 °C** for 4 s / **975 °C** for 1 s).
2. **Transfer to APU:** Confirm **`APU GEN`** online (**400 A / 28V DC**), switch **`EXT PWR` OFF**, disconnect the **GPU** on the EFB, and switch **`APU BLEED` ON**. Close and verify the **Main Airstair Door** green, **Seat Belts ON**, and **`BEACON` ON**.
3. **Engine Start Sequence — `#2 → #1 → #3`:**
   - Why light **Center Engine #2 FIRST**? Pure hydraulic smarts! Look at the Falcon 8X's three independent **3,000 ± 50 PSI** hydraulic systems:
     - **System A:** Driven by **EDP A1 (Engine #1)** and **EDP A3 (Engine #3)** (450 cu in reservoir).
     - **System B:** Driven by **EDP B2 (Engine #2)** and **EDP B3 (Engine #3)** (575 cu in reservoir) + the **2,900 PSI Electric Backup Hydraulic Pump (BUHP)**. Powers the **Parking/Emergency Brake Accumulator**, flaps, and Engine #2's thrust reverser.
     - **System C:** Driven by **EDP C2 (Engine #2)** (dedicated flight-control redundancy).
   - Starting **Engine #2 first** immediately brings **two of the three hydraulic systems (B and C)** to **3,000 PSI**, recharges your emergency brake accumulator, and keeps the side nacelles cold while ground crew clear the wings!
4. **Watch the FADEC Do Its Magic:** Confirm oil temp > **-40 °C** (minimum takeoff ambient **-31 °C**), throttle at **IDLE**, select **`START`** and move **Fuel Control Switch #2 ON** (then repeat for **#1**, then **#3**):
   - Pneumatic bleed air spins the high-pressure **$N_2$** core; meanwhile, the engine's EEC automatically triggers an electrical **depressurization valve** on the System A/B hydraulic pumps (dropping pump pressure under 1,000 PSI during cranking) so the starter isn't fighting 3,000 PSI of hydraulic drag!
   - Fuel and spark light smoothly around ~15–20% $N_2$. Monitor **ITT** rising cleanly, **Oil Pressure** entering the green, and starter cutout around ~45–50% $N_2$.
   - Ground idle stabilizes around **~$N_1$ 20–24%**, **$N_2$ 54–58%**, **ITT ~420–480 °C**.
   - As **#1** and **#3** come online, **GEN 1/2/3** take the electrical bus, **System A** joins **B & C** at **3,000 ± 50 PSI**, and automatic bleed air from Engines #1/#3 pressurizes the fuel tanks to **2.9 PSI**.

---

## Chapter 3: After Start, the Flashing APU Secret, and Speedboat Tires on the Taxiway

Before rolling an inch, let's shut down the APU — and watch out for a classic Falcon quirk modeled right inside Aerobask's overhead panel:

1. Verify **Engine Bleeds 1/2/3 ON** (dark overhead), **`APU BLEED` OFF**, and **`ECS` packs AUTO**.
2. **Shutting Down the Honeywell 36-150 APU:** Give **`APU START/STOP`** a **long push**. Immediately, the **`APU MASTER`** button begins **flashing rapidly**. *Do NOT punch `APU MASTER` off yet!* That fast flash means the APU is running its automatic ~60-second unloaded **cool-down cycle** so heat doesn't soak back into the turbine bearings after you remove electrical and pneumatic load. Wait patiently until the **`APU MASTER`** light shifts to a **slow flash** — *now* press **`APU MASTER` OFF** to close the fuel shutoff valve and intake flap!
3. **Anti-Ice Check *(If OAT ≤ 10 °C with visible moisture)*:** Select **`ENG 1/2/3` Anti-Ice ON** (Engine #2 also heats the dorsal S-duct lip) and **wait at least 20 seconds** to verify no amber CAS caution triggers. Select **`WING` Anti-Ice** as needed.
4. **Select Takeoff Configuration (`SF1` or `SF2`):** Move the Slats/Flaps lever to **`SF1`** (all **6 leading-edge slats** + **9°** trailing-edge flaps) or **`SF2`** (slats + **20°** flaps for short-field / MTOW). Look down at the **`FCS`** synoptic: the instant you select `SF1`, the DFCS reads your exact loaded weight and Center of Gravity and **automatically drives the horizontal stabilizer into the green takeoff trim band**!
5. **Warm-Up & Flight Control Check:** Allow **3–4 minutes** of idle/taxi warm-up so PW307D turbine cases and oil temperatures equalize before takeoff power. Pull chocks on the EFB, sweep the sidestick and rudder through full travel while watching the **`FCS`** synoptic confirm smooth, symmetrical travel of ailerons, elevators, rudder, roll spoilers, and a quick `AB1 → AB2 → AB0` airbrake check in **Normal Law**.

### Hydraulics Without Bleed Air & Why Nose Tires Have Chines
While you're glancing at the **`HYD`** synoptic, notice two clever pieces of Dassault plumbing:
- Most hydraulic reservoirs use engine bleed air to keep positive head pressure on the fluid so pumps don't cavitate. Dassault hates unnecessary bleed taps, so the Falcon 8X uses **bootstrap reservoirs** — the 3,000 PSI discharge line itself pushes a stepped piston against the low-pressure fluid tank, pressurizing it purely mechanically! And if System A or B fluid ever gets hot (**92 °C**), the system automatically depressurizes **EDP A3** or **EDP B2** while its partner pump carries the load, cutting heat rejection in half. Even if all three hydraulic systems somehow vanished, the wing spoilers still carry local **Electrical Backup Hydraulic Actuators (EBHAs)**!

Now turn **`TAXI` Lights ON**, release the **Parking Brake**, and roll forward:
- With **20,166 lbf** of installed thrust, **idle power alone** will often roll the 8X briskly along a flat taxiway! Break away with a tiny whisper of throttles, then pull straight back to idle.
- Steer tight corners with the left-console **Nosewheel Steering Tiller** and straight taxiways with rudder pedals.
- Tap the toe brakes once early to verify the dual-channel **Brake Control Unit (BCU)** — **EBCM 1** operates pistons on **Hydraulic A** while **EBCM 2** operates pistons on **Hydraulic B** (with **anti-skid disabling automatically below 10 knots**). Use brief, decisive brake presses instead of riding the three-rotor carbon brakes.
- And remember our third tarmac mystery — those **chined nose tires**? Because Engines #1 and #3 sit tucked against the aft fuselage behind the wing, a standard round nose tire rolling through standing rain would fling twin rooster-tails of water right up the fuselage sides into the compressor intakes! Molded lateral rubber **chines** deflect runway spray flat and outward, keeping clean air flowing into the side engines on soaked runways.

---

## Chapter 4: Before Takeoff — Checking the Orchestra Before Uncaging 20,166 Pounds of Thrust

Holding short of the runway, run the **Before Takeoff ECL**:
1. **Configuration:** Slats/Flaps **`SF1`** (or **`SF2`**), Airbrakes **`AB0`** (auto ground deploy armed), Pitch Trim in the green takeoff band (auto-set by DFCS), **CAS completely clear** of red/amber warnings.
2. **Systems:** **`FUEL`** balanced across **TANK 1, TANK 2, TANK 3**, boost pumps **AUTO/ON**, `X-BP` & `X-TK` closed/auto; **`HYD`** Systems A, B, and C rock-solid at **3,000 ± 50 PSI** with Backup Pump (BUHP) armed to **System B**.
3. **Guidance Panel:**
   - Flight Director **`FD` ON**.
   - Press the **`TOGA`** button on the throttle grip — confirm **`TO` / `TO`** lateral and pitch bars appear on both PDUs and the FalconEye HUD.
   - Arm **`LNAV`** (or `HDG`), confirm **`ASEL`** set to your initial cleared altitude with **`VNAV`** armed if flying a SID, verify **`FMS` Auto Speeds** active, and confirm **Autothrottle (`AT`) is OFF**!
   - Transponder **`TA/RA`**, Weather Radar **`RDR-4000`** ON/STBY as needed.
4. **Cleared for Takeoff:** **`LANDING` Lights ON**, **`STROBE` Lights ON**, **`TAXI` Light OFF**, cabin advised.

---

## Chapter 5: Takeoff & the 12.5-Millisecond Fighter Brain

Line up on centerline. Advance all three **Throttle Levers** smoothly to **~50% $N_1$**, verify all three PW307Ds accelerate symmetrically (confirming Center Engine #2 behind the S-duct is breathing cleanly), then push smoothly to **Takeoff Thrust** — **6,722 lbf** per engine, FADEC-governed within **101.0% $N_1$ (11,110 rpm)**, **100.0% $N_2$ (28,500 rpm)**, and **920 °C (1,688 °F) ITT** (5-minute takeoff limit). Remember: **manual thrust only — no Autothrottle on takeoff!**

Track centerline with crisp rudder pedals (max demonstrated crosswind **30 kt steady / 40 kt gusts**). At **$V_R$** (~118–132 KIAS depending on weight), pull smoothly aft at ~3°/second toward the **`TO` pitch bar (~12°–15° nose-up)** targeting **$V_2 + 10$ KIAS** ($V_2$ ≈ **138 KIAS** at MTOW).

Now comes the single most illuminating moment of your Falcon education.

### The Physics of "Closing Both Loops" (Why You Let Go of the Stick)
In a conventional cable-and-pulley airplane, flying requires closing **two** control loops inside your own head:
1. **Inner Loop (Attitude):** You pull the yoke to deflect the elevator, pitching the nose to an attitude — and fighting trim changes every time airspeed, thrust, gear, or flaps change.
2. **Outer Loop (Trajectory):** You cross-check your altimeter, VSI, and horizon to see whether that attitude actually produces the flight path you wanted, then tweak attitude again.

Even in an Airbus fly-by-wire airliner ($C^*$ load-factor demand), neutral stick commands **1g** flight (essentially holding *pitch attitude* at constant speed), so a gust or speed change still nudges your flight path angle.

Dassault took a different road — straight out of the **Rafale** supersonic fighter! The Falcon 8X's **Digital Flight Control System (DFCS)** closes **both** loops using inertial flight-path velocity from its three IRS units. When you deflect the sidestick, you are directly commanding a change in **trajectory** — moving that little winged circle on your PDU and HUD, the **Flight Path Vector (FPV / "bird")**. The instant the bird sits on the climb angle you want, **you let go of the stick!**

Once the stick returns to neutral, the DFCS moves elevators, trims the horizontal stabilizer, and adjusts surfaces every **12.5 milliseconds** — four times faster than the 50-millisecond threshold needed to completely eliminate pilot-induced oscillations (APC/PIO) — to keep the airplane glued to that exact flight path through gear retraction, flap cleanup, and bumpy air!

Check out the rest of Normal Law's clever physics:
- **Bank-Angle Feel:** From **0° to 35° bank**, lateral stick commands roll rate; release the stick and the jet holds your exact bank angle (**neutral spiral stability**). Push past **35° bank**, and the computers re-introduce **positive spiral stability**: you feel gentle spring resistance and releasing the stick smoothly rolls you back to **35°** — *without* locking you behind an artificial hard bank wall if an emergency ever demands steeper evasive maneuvering!
- **Envelope Protections:** Normal Law guards load factor (**+2.5g to -1.0g** clean; **+2.0g to 0.0g** flaps down), prevents stalling via **High-AOA protection** (transitioning to AOA-command and even auto-extending slats/flaps if needed!), and applies smooth nose-up recovery at **$V_{MO}$ (370 KIAS) / $M_{MO}$ (Mach 0.90)**. (Degrade to Alternate or Direct Law, and maneuvering speed $V_A$ becomes **218 KIAS**; in Direct Law you fly raw surfaces and trim manually on the center pedestal.)
- **Haptic Dual-Input Alert:** Because the two passive sidesticks aren't mechanically linked by steel rods, if both pilots move their sticks simultaneously, the cockpit calls **"DUAL INPUT"** and **vibrates both sidesticks haptically**! Pressing the red **`AP/PTY`** thumb button seizes exclusive control.

> **Historical Detour — Fighter DNA in a Bespoke Suit (Mirage, Rafale & the Military Falcon 8X Archange)**
> No business jet maker in history brought deeper fly-by-wire DNA to civil aviation than Dassault. Starting in the 1970s on the delta-wing **Mirage 2000** and perfecting path-stable digital control laws on the carrier-capable **Rafale**, Dassault spent four decades learning how to make an unstable combat jet feel telepathic in a pilot's hand. When the Falcon 7X debuted in 2005 and the 8X refined the formula in 2015, Dassault literally ported the Rafale's **12.5-millisecond** control loop into an executive flight deck. And in a delightful twist of aerospace karma, the fighter DNA eventually marched right back into uniform: in December 2019, the French Air and Space Force launched the **Falcon 8X Archange** strategic SIGINT and electronic-warfare program — its militarized 8X airframe took its maiden flight on **July 17, 2025**!

### Clean-Up & Climb-Out
1. **Positive Rate:** Raise **Landing Gear UP** — well below **$V_{LO}$ = 200 KIAS**. Inside the wheel wells, the BCU automatically pulses the carbon brakes to spin down the heavy rotating main tires before they nestle into the bays!
2. **Acceleration Altitude (1,000–1,500 ft AGL):** Nudge the FPV smoothly down (or engage **Autopilot `AP`**), engage **Autothrottle (`AT`)** now that takeoff is complete (or manually set **MAX CLB** before the 5-minute takeoff limit expires), and verify **`FMS` Auto Speeds** commands **250 KIAS** below 10,000 ft.
3. **Retract Slats/Flaps:** If in **`SF2`**, select **`SF1`** passing $V_2$ + 10–15 KIAS ($V_{FE}$ 190); select **`SF0` (Clean)** passing $V_{FT}$ (~160–175 KIAS, $V_{FE}$ 200). Notice you never touch a trim wheel — the DFCS cancels the nose-down flap pitching moment seamlessly!

---

## Chapter 6: Climbing to the Edge of Space (FL510, 10.2 PSI, Boiling Kerosene & Auto-CG)

Passing 10,000 ft, turn **`LANDING` Lights OFF** and watch **Auto Speeds** accelerate smoothly to **300 KIAS**, transitioning to **Mach 0.80** around crossover (~FL290–FL300). Even loaded heavy, those three PW307Ds hoist the 8X through **FL370 in ~20 minutes**, with initial cruise at **FL410–FL430** and step-climbs up to **FL510** as fuel burns away. Press **`STD`** on the baro knob passing Transition Altitude.

Need to dodge a cumulus turret or tweak your climb path without disconnecting the autopilot? Press and hold **`TCS` (Touch Control Steering)** on the sidestick, aim the bird where you want it, and release **`TCS`** — the autopilot glides smoothly back online locked onto your brand-new trajectory!

### Why Climb to FL510? (And Why You Can't Fetch Your Suitcase Above FL400)
Up at **51,000 feet**, you are flying well above commercial airliners and almost all weather, in air whose density $\rho$ is barely **14% of sea-level air**! Because aerodynamic drag scales with dynamic pressure $q = \frac{1}{2}\rho V^2$, thin stratospheric air lets the Falcon 8X slice through space at **485–492 KTAS** (**Mach 0.85–0.88**) — or stretch all the way to **6,450 NM** (~14 hours nonstop) at **Mach 0.80 (~463 KTAS)** burning roughly **2,150–2,350 lb/hr (~347 gph)** across all three engines combined!

Flying at FL510 creates two fascinating thermodynamic engineering challenges inside the aluminum tube:
1. **Keeping Humans Fresh (10.2 PSI Cabin Differential):** At FL410, outside pressure is ~2.6 psi; at FL510, it's just **1.6 psi** — near-vacuum where unprotected blood practically boils and consciousness vanishes in seconds. The Falcon 8X fuselage is structurally reinforced to hold a massive **10.2 psi** pressure differential — keeping a **sea-level cabin all the way to 30,300 ft**, a whisper-quiet (**49 dB**) **3,900 ft cabin altitude at FL410**, and well under **6,000 ft** even at **FL510**! And notice one strict AFM safety rule passing FL400: **the aft baggage compartment access door must stay closed and latched above 40,000 ft** (zero in-flight baggage access above FL400).
2. **Keeping Kerosene From Boiling (2.9 PSI Fuel Pressurization):** Wait — what happens to warm Jet A sitting in wing tanks when outside pressure drops to 1.6 psi? Dissolved air comes fizzing out of solution like opening a warm soda bottle, and kerosene itself begins vaporizing inside pump inlets (**vapor lock**)! So whenever Engine #1 or #3 is running, the Falcon 8X automatically feeds regulated air into the fuel tanks at **2.9 PSI** above ambient, forcing liquid Jet A to stay solid and bubble-free all the way to FL510! (Monitor tank temperature on the `FUEL` synoptic: keep fuel above **-40 °C** and at least **+3 °C** above Jet A / Jet A-1 freeze point. If dual booster pumps ever fail without `X-BP` crossfeed, descend to **FL250 or below**.)

### Fuel, Auto-CG & Oceanic Freedom
Check the **`FUEL`** synoptic: **TANK 1** (left wing + left fwd fuselage) feeds **Engine #1**; **TANK 2** (center front + center rear + central feeder fuselage tanks) feeds **Engine #2** (and APU); **TANK 3** (right wing + right fwd fuselage) feeds **Engine #3**.

Here is a sneaky bit of aerodynamic elegance: on any conventional aircraft, the center of lift sits slightly behind the center of gravity for static stability, which forces the horizontal tail to push **downward** ($L_{\text{tail}}$) to keep the nose up. Pushing down with the tail forces the wing to make *extra* lift ($L_{\text{wing}} = W + L_{\text{tail}}$), which creates extra induced **trim drag**! Over a 14-hour flight, trim drag steals hundreds of miles of range. So the 8X's dual-channel **Fuel Quantity Management Computer (FQMC)** automatically sequences fuel burn across the wing and fuselage sub-cells to migrate the **Center of Gravity gently aft** in cruise, slashing tail downforce and letting the DFCS handle stability effortlessly! (Although the AFM has **no fuel imbalance limitation**, tap the overhead **`FUEL BALANCE`** switchlight if Tanks 1 and 3 ever drift apart.)

Flying across the pond or over the Pole?
- Pull up the **NAT (North Atlantic Tracks)** layer on **I-NAV** and manage **OCL / CPDLC** messages over **Hoppie** in **`DTLK MGR`**.
- Use **`Step Climb`** and **`What If`** on the FMS to climb higher as weight drops.
- **Polar Limit:** Certified to **85° N / 85° S** — switch the HSI to **`TRUE`** heading passing **73° N** northbound or **60° S** southbound!

---

## Chapter 7: VNAV Descent, FalconEye Optics & the Trigonometry of a 5.5° Steep Approach

Ten to fifteen minutes before the green **TOD (Top of Descent)** circle on **I-NAV** and the **VSD**, program your **STAR** and **Instrument Approach** (ILS, LPV, or VGP RNAV) on the Upper MDU:
- **Minimums Trap!** Per the Falcon AFM, **inserting or activating a new approach or flight plan resets your Minimums selection** — *always* re-enter and cross-check `DA`/`MDA` afterward, and verify any FMS-proposed **VGP** descent angle against your Navigraph chart!
- Compute landing **$V_{REF}$** (typically **~107 KIAS**, ranging ~102–118 KIAS up to **62,400 lb MLW**) on FMS `TOLD`, dial your cleared altitude into **`ASEL`**, and let **`VNAV` (`VPATH`)** + **Auto Speeds** glide you down smoothly (**M0.80 / 300 KIAS → 250 KIAS below 10,000 ft**).
- **Airbrake Physics in Descent:** The 8X is slippery — if ATC keeps you high, pull **`AB1`** smoothly. **Never select `AB2` with the Autopilot ON**, and **never extend airbrakes above FL250 below 250 KIAS** (at high altitude and low IAS, wing spoilers disturb airflow near the buffet boundary and eat into your stall margin).
- **Three Hard FMS Approach Abort Rules:** Immediately go around on any FMS/RNAV approach if you see **`UNABLE RNP`** on I-NAV, if green **`APPR`** is missing on the ADI prior to the FAF, or if amber **`DGR`** appears on the HSI! And avoid **`VDTO` (Vertical Direct-To)** onto an altitude-constrained FAF, which can pitch the jet down as steeply as **-10°**.
- Passing Transition Level, exit `STD` and set local **QNH**; at **10,000 ft**, turn **`LANDING` Lights ON**, **Seat Belts ON**, and check Anti-Ice if descending into freezing clouds.

### Seeing Through Fog — How FalconEye Works
Glance through your **FalconEye Dual HUD** combiner as you drop into murky weather. Developed with **Elbit Systems**, the real FalconEye packs **six multispectral sensors** inside a streamlined nose fairing: **four** visible/near-infrared cameras to capture daytime runway LEDs and approach lights, **one** near-infrared camera for night vision, and **one** thermal-infrared camera to glow-map warm terrain, tarmac, vehicles, and wildlife — fused seamlessly with a Jeppesen **Synthetic Vision (SVS)** terrain mesh! That combined view earned FAA/EASA approval for **EFVS approaches down to 100 ft AGL**. In Aerobask's X-Plane 12 implementation, you watch the airport runway pole pop in from **80 NM** out, a **20 NM extended centerline** anchor your intercept the moment you select a landing runway, and a crisp **conformal synthetic runway** (with displaced threshold, aiming bars, and crossbars) materialize directly over the real pavement below **1,200 ft AGL and 5 NM**!

### Standard Approach Configuration Schedule *(Never Extend Slats/Flaps Above FL200)*

| Segment | Target Airspeed | Slats / Flaps | Landing Gear | Airbrakes | Thrust / Guidance Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **Terminal / Initial** | **210–200 KIAS** | `SF0` (Clean) | UP | `AB0` | Arm `APP`; verify ILS auto-tuned / course set |
| **Base / Prior to IAF** | **≤ 190 KIAS** | **`SF1`** (Slats + 9°; $V_{FE}$ 200) | UP | `AB0` | DFCS auto-trims seamlessly; verify HUD SVS active |
| **LOC Intercept / 10 NM** | **≤ 170 KIAS** | **`SF2`** (Slats + 20°; $V_{FE}$ 190) | UP | `AB0` | Localizer / LNAV captured; green `APPR` armed |
| **1 Dot Below GS / 6 NM** | **≤ 150 KIAS** | `SF2` | **DOWN** ($V_{LO}$ 200 / $V_{LE}$ 245) | `AB0` | Verify **3 Green**; arm auto-airbrake ground deploy |
| **GS Capture / FAF (5 NM)** | **$V_{APP}$ ($V_{REF}$ + 5–10)** | **`SF3`** (Slats + 40°; $V_{FE}$ 180) | DOWN | `AB0` *(Standard 3°)* | Typical $V_{REF}$ **~107 KIAS**; conformal HUD runway < 1,200 ft & 5 NM |
| **Steep Approach (5.5° EGLC)** | **$V_{APP}$ (~112–117 KIAS)** | **`SF3`** (Full 40°) | DOWN | **`AB2` (Manual, AP OFF)** | Configured *before* FAF; ~1,050–1,150 fpm; engines stay spooled up! |
| **Short Final (500 ft AGL)** | **$V_{REF}$ to $V_{APP}$** | `SF3` | DOWN | `AB0` *(or Steep `AB2`)* | **Disconnect Autothrottle (`AT` OFF)** before flare; fly HUD **FPV**! |

### The Pure Physics of a 5.5° Steep Approach (London City Airport, EGLC)
Why can't a normal 6,500-mile heavy jet drop down a **5.5°** glideslope into downtown London? Look at the trigonometry of gravity pulling an airplane downhill:

$$F_{\text{gravity, forward}} = mg \sin(\gamma)$$

On a standard **3.0°** glideslope, $\sin(3.0^\circ) = 0.0523$. On London City's **5.5°** glideslope, $\sin(5.5^\circ) = 0.0958$ — **1.83 times** more forward gravitational pull and nearly **double** the descent rate (**~1,050–1,150 fpm** at 112 KTAS instead of ~580 fpm)! On a slick long-range jet, gravity pushes you downhill so hard that even at **flight idle** ($N_2$ 60%), the airplane wants to accelerate right past $V_{APP}$ — and worse, a jet engine sitting at flight idle takes several precious seconds to spool up if you suddenly need a **go-around**!

Dassault's answer is pure drag-and-thrust physics:
1. Configure **early** — **Gear DOWN** and **`SF3` (all 6 slats + 40° flaps)** *before* intercepting the 5.5° path.
2. **Disconnect the Autopilot** (remember: **`AB2` is prohibited with AP ON**!) and hand-fly with the path-stable DFCS and the HUD Flight Path Vector pinned to the threshold bars.
3. Pull **Airbrakes to `AB2`** on final! Adding deliberate aerodynamic drag balances that extra $mg \sin(5.5^\circ)$ gravity push — which forces you to carry **45–55% $N_1$** all the way down the chute! Your PW307Ds stay warm, spooled, and hair-trigger ready: if you have to abort, pushing **`TOGA` + Max Thrust** while retracting `AB2 → AB0` turns the jet into a homesick angel instantaneously!

> **Historical Detour — Conquering London City, Gstaad, Lugano & St-Tropez**
> On **April 28, 2017** — barely seven months after entering service — the Falcon 8X earned certification for **London City Airport (EGLC)**, with its dramatic **5.5° steep approach**, tight **4,948 ft (1,508 m)** runway (**4,327 ft** landing distance available), and ferocious downtown noise limits. That milestone made Dassault the *only* business jet builder whose entire production lineup could operate at LCY! The 8X promptly proved it wasn't just a stunt: in **2018**, it blasted off London City's short tarmac and flew nonstop across the Atlantic to Beverly, Massachusetts in **6 hours 44 minutes**, setting a city-pair record. And in **2019**, Dassault test crews swooped a Falcon 8X down into high-elevation Swiss alpine strips — **Les Éplatures (3,366 ft elevation)** and cliff-hemmed **Gstaad-Saanen** — stopping in roughly **500 meters (~1,640 ft)**! Thanks to its **33.1-tonne MTOW**, it even slips underneath the 35-tonne weight barrier at **Cannes-Mandelieu** (where heavier Gulfstreams and Globals are turned away to Nice) while regularly serving **Aspen (KASE)**, **Lugano (LSZA)**, and **La Môle–St-Tropez (LFTZ)**.

---

## Chapter 8: Landing — Pin the Bird, Auto De-Rotation & One Symmetrical Reverser

Before short final, run your **Before Landing** check: **Gear DOWN (3 Green)**, **`SF3`**, **Airbrakes `AB0` (Auto Armed)** on standard 3° approaches (or briefed steep setting), **Autothrottle `AT` OFF**, missed-approach altitude set in `ASEL`.

Press the red **`AP/PTY`** sidestick button and hand-fly through the **FalconEye HUD**. This is where the Falcon 8X spoils you for every other airplane: put the **Flight Path Vector ("bird")** right on the conformal aiming bars, let go of the stick between tiny micro-nudges, and watch the DFCS hold your exact glidepath rock-steady through crosswinds while you cross the fence smoothly on **$V_{REF}$ (~107 KIAS)**.

1. **Flare at 50 ft Radio Altimeter:** Pull smoothly aft to lift the nose and shallow your path from **-3.0° to -1.0° / -1.5°**, retarding all three **Throttle Levers to IDLE** passing **30–20 ft AGL**.
2. **Firm Main-Wheel Touchdown:** Plant the mains cleanly in the touchdown zone — don't waste short runway floating for a zero-fpm kiss!
3. **Automatic De-Rotation (Normal Law):** The instant Weight-on-Wheels triggers, Normal Law smoothly lowers the nosewheel onto the runway for you! *(Remember: if you ever land in Direct Law, there is NO automatic de-rotation — fly the nose down gently yourself.)*
4. **Auto-Airbrakes & Friction Physics:** Simultaneously, the BCU pops all wing airbrake/spoiler panels upright. Why does that matter so much more than aerodynamic drag alone? Remember high-school physics: tire braking friction is $F_{\text{brake}} = \mu N$, where $N$ is the downward normal force pressing rubber onto asphalt. At 105 knots, a wing still produces huge residual lift, making the jet feel light on its tires! Dumping lift with full ground spoilers slams the full weight of the aircraft onto the main wheels, multiplying $N$ so the dual-channel BCU carbon brakes bite immediately!
5. **The Mystery of the Single Thrust Reverser — Answered!** Once the nosewheel is down, lift the **Engine #2 Reverse Lever** to **IDLE REVERSE**, confirm green **`REV`** on the `ENG` synoptic, and pull smoothly to **MAX REVERSE** (limited to **30 seconds** continuous; reduce to idle reverse by **60 KIAS** and stow cleanly before taxi speed to avoid hot-gas re-ingestion and FOD).
   - **Why ONLY Engine #2?** Bolting three hydraulic thrust reversers onto the tail adds hundreds of pounds of heavy clamshell steel right behind the CG, wrecking cruise balance and stealing hundreds of miles of range. Putting **one** reverser exclusively on **Center Engine #2** aligns reverse thrust **dead down the fuselage centerline** — zero asymmetric yaw pull on icy runways! Combined with full-wing lift-dumpers and carbon brakes (anti-skid active down to **10 kt**), the Falcon 8X halts routinely in **2,220 ft (677 m)**!

---

## Chapter 9: Cool-Down, Thermal Soakback & Putting the Flagship to Bed

Roll off the active runway and clean up cleanly:
1. **After Landing:** Verify **Airbrakes `AB0`**, retract **Slats/Flaps `SF0`**, **`LANDING` & `STROBE` Lights OFF**, **`TAXI` Light ON**, Weather Radar **OFF/STBY**, Transponder **STBY/GND**, Anti-Ice **OFF**.
2. **Start the APU on Taxi-In (`APU MASTER` ON → `APU START/STOP`)** so power and cabin air conditioning transfer seamlessly at the ramp.
3. **Why Wait 2–3 Minutes at Idle Before Shutdown?** Just seconds ago, Engine #2's hot section was glowing near 700–850 °C in reverse thrust. Shutting a jet engine off immediately halts both oil circulation and cooling airflow while the massive turbine disk is still furnace-hot — a phenomenon called **thermal soakback** that can bake ("coke") stagnant synthetic oil into hard carbon grit inside the main bearings! Running all three PW307Ds at ground idle for **2–3 minutes** (which taxi-in normally covers) flushes cool oil and air through the core and lets metal shrink evenly.
4. **Ramp Shutdown:**
   - Stop at the stand, pull the **Parking Brake**, place **Wheel Chocks** via the Pilot EFB, confirm **`APU GEN`** (or **GPU / `EXT PWR`**) online and **`APU BLEED` ON**.
   - Confirm Throttles at **IDLE**, switch **Engine Fuel Control Switches 1, 2, 3 OFF**, and watch $N_1$, $N_2$, and ITT spool down smoothly.
   - Switch **`BEACON` OFF** once fans slow safely, **Seat Belts OFF**, and lower the **Main Airstair Door** so your passengers can step off feeling like they never left a quiet living room.
5. **Securing Cold & Dark:**
   - Exterior lights **OFF**, **`EMER LIGHTS` OFF**, **FalconEye HUDs OFF & stowed**, **Headset** stowed.
   - **APU Cool-Down Sequence:** **`APU BLEED` OFF** → **long push** on **`APU START/STOP`** → watch **`APU MASTER` flash fast** until it shifts to a **slow flash** → press **`APU MASTER` OFF**!
   - Disconnect **GPU** (`EXT PWR` OFF), turn **`BAT 1` & `BAT 2` OFF**, and step outside via the EFB to slip the **engine inlet/exhaust covers**, **pitot covers**, and **landing gear pins** back on. The breeze stops spinning those three PW307D fans — until your next 6,450-mile flight across the planet.

---

## Pocket Reference: All the Numbers on One Napkin

### Power & Configuration Schedule (3 × P&WC PW307D)

| Flight Phase | Thrust / Power Setting | Slats / Flaps | Airbrakes | Autothrottle (`AT`) | Target Airspeed / Mach | Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Ground Idle / Taxi** | Idle (~20–24% $N_1$, 54–58% $N_2$) | `SF0` → `SF1`/`SF2` | `AB0` | OFF | ≤ 15–20 kt GS | Idle often sustains taxi; 3–4 min warm-up before takeoff |
| **Takeoff (5-min limit)** | **Max TO** (6,722 lbf ea; ITT ≤ 920 °C) | **`SF1`** (9°) or **`SF2`** (20°) | `AB0` | **OFF (Prohibited)** | $V_R$ ~118–132 / $V_2$ ~138 KIAS | Manual thrust; DFCS auto-trims pitch on `SF1`/`SF2` selection |
| **Initial Climb (< 10,000 ft)** | **MAX CLB** (FADEC) | Clean (`SF0`) above $V_{FT}$ | `AB0` | ON (after TO) | **250 KIAS** | Gear UP < 200 KIAS; retract `SF1` → `SF0` passing $V_{FT}$ |
| **Enroute Climb** | **MAX CLB** | `SF0` | `AB0` | ON (`FMS`) | **300 KIAS / M0.80** | Crossover ~FL290–FL300; FL370 in ~20 min |
| **Long-Range Cruise (LRC)** | Cruise (AT / FMS) | `SF0` | `AB0` | ON (`FMS`) | **Mach 0.80** (~463 KTAS) | **6,450 NM** max range; ~2,150 lb/hr total burn |
| **Normal Cruise** | Cruise (AT / FMS) | `SF0` | `AB0` | ON (`FMS`) | **Mach 0.85** (~485 KTAS) | ~2,350 lb/hr (~347 gph); FL410–FL490 typical |
| **High-Speed Cruise** | High Cruise | `SF0` | `AB0` | ON (`FMS` / `MAN`) | **Mach 0.87–0.88** (~492 KTAS) | Stay clear of **$M_{MO}$ 0.90** |
| **Descent** | Idle / `VPATH` | `SF0` | `AB0` or `AB1` | ON (`VPATH`) | **M0.80 / 300 KIAS** → **250 < 10k** | **NO `AB2` with AP ON**; no AB > FL250 below 250 KIAS |
| **Approach (Standard 3°)** | Modulated (~45–60% $N_1$) | `SF1` → `SF2` → **`SF3`** (40°) | `AB0` (Auto Armed) | ON → **OFF before flare** | $V_{REF}$ **~107 KIAS** (+5–10 gust) | Gear DOWN ≤ 200 KIAS; stabilized by 1,000 ft IMC |
| **Steep Approach (5.5° EGLC)** | Modulated (~45–55% $N_1$) | **`SF3`** (40°) | **`AB2` (Manual, AP OFF)** | **OFF** | $V_{APP}$ **~112–117 KIAS** | ~1,050–1,150 fpm; configured prior to FAF |
| **Landing & Rollout** | Idle → **#2 Reverse** (≤ 30 s) | `SF3` | **Auto Ground Deploy** | **OFF** | Touchdown ~$V_{REF}$; stow Rev **60 KIAS** | Auto de-rotation (Normal Law); typical stop **2,220 ft** |
| **Cool-Down & Shutdown** | Ground Idle (2–3 min) → Cutoff | `SF0` | `AB0` | OFF | 0 kt | Long-push APU Stop → wait fast-to-slow flash → Master OFF |

---

### Airspeed, Weight & Structural Limitations

| Limitation | Value | Operational Notes |
|:--- |:--- |:--- |
| **$V_{MO}$ (Max Operating Speed)** | **370 KIAS** | Normal Law (reduced limits in Alternate/Direct Law) |
| **$M_{MO}$ (Max Operating Mach)** | **Mach 0.90** | Never deliberately exceed in climb, cruise, or descent |
| **$V_A$ (Maneuvering Speed — Alt/Direct)** | **218 KIAS** | Normal Law protects full single-axis input at any speed; avoid simultaneous multi-axis full inputs |
| **$V_{FE}$ — `SF1` (Slats + 9° Flaps)** | **200 KIAS** | Max altitude with slats/flaps extended: **FL200 (20,000 ft)** |
| **$V_{FE}$ — `SF2` (Slats + 20° Flaps)** | **190 KIAS** | Standard short-field / MTOW takeoff & intermediate approach |
| **$V_{FE}$ — `SF3` (Slats + 40° Flaps)** | **180 KIAS** | Standard landing & steep-approach configuration |
| **$V_{LO}$ / $M_{LO}$ (Gear Operating)** | **200 KIAS / M0.70** | Max speed to extend or retract landing gear |
| **$V_{LE}$ / $M_{LE}$ (Gear Extended)** | **245 KIAS / M0.75** | Max speed with gear down & locked and main doors closed |
| **Max Certified Ceiling** | **51,000 ft (FL510)** | Baggage door access prohibited above **40,000 ft** |
| **Airport Elevation Envelope** | **-1,000 ft to +14,000 ft** | Paved, hard-surfaced runway; chined nose tires required |
| **Max Demonstrated Crosswind** | **30 kt (40 kt gusts)** | Takeoff and landing |
| **Maneuvering Load Factors** | **+2.5g to -1.0g** (Clean) | **+2.0g to 0.0g** with Slats/Flaps extended |
| **Weights (MRW / MTOW / MLW / MZFW)** | **73,200 / 73,000 / 62,400 / 41,000 lb** | Max Usable Fuel: **35,141 lb (5,245 US gal)**; Typical BOW: **36,800 lb** |

---

### Engine & Systems Operating Limits

| Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **PW307D $N_1$ (LP Spool)** | ~20% (Ground Idle) | 60–96% | **101.0%** (11,110 rpm; 100% = 11,000 rpm) |
| **PW307D $N_2$ (HP Spool)** | **60.0%** Flight Idle (17,100 rpm) | 60–98% | **100.0%** (28,500 rpm) |
| **PW307D ITT (Takeoff — 5 min)** | — | 650–860 °C (Climb/Cruise) | **920 °C (1,688 °F)** (5-minute takeoff limit) |
| **PW307D Start Oil Temp** | **-40 °C** | Stabilized green arc | Per `ENG` synoptic redline (min TO ambient **-31 °C**) |
| **Engine #2 Max Reverse Thrust** | — | Idle to Max Reverse | **30 seconds** continuous; stow by **60 KIAS** |
| **Honeywell 36-150 APU EGT** | — | ~500–650 °C steady | **820 °C** (4 s) / **975 °C** (1 s transient) |
| **Hydraulic Pressure (Sys A, B, C)** | — | **3,000 ± 50 PSI** (207 bar) | Backup Electric Pump (BUHP): **2,900 PSI** (limit > 15,000 ft) |
| **Hydraulic EDP Thermal Shed** | — | Normal < 90 °C | **92 °C** (EDP A3 / B2 auto-depressurizes if partner running) |
| **Electrical System (Main DC)** | 23.5 V (Bat) | **28V DC** (3 × 12 kW / 400 A) | **400 A** per Gen / APU Gen; RAT **9 kW** (down to 140 KIAS solo / 98 KIAS w/ Bat; max 3 hr 45 min) |
| **Fuel Tank Pressurization** | — | **2.9 PSI** (auto from Eng 1/3) | Dual boost-pump failure w/o `X-BP`: max **FL250** |
| **Fuel Tank Temperature** | **-40 °C** (and +3 °C above freeze pt) | -20 °C to +30 °C | Low-level alert at **1,000 lb** per tank group |
| **Cabin Pressurization Differential** | -0.5 psi | Up to **10.2 psi** | Sea-level cabin to **30,300 ft**; **3,900 ft** cabin at **FL410** |
| **Polar Operations** | — | Magnetic Heading | **85° N / 85° S** (`TRUE` ref passing **73° N** / **60° S**) |
