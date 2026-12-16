# "One Cockpit, Three Lengths, Two Souls: How Airbus Stretched a Jet Without Changing the Type Rating"
### The Physics, Quirks, and Engineering Story of Flying the Airbus A320ceo Family — A319, A320 & A321 (Fenix Simulations, MSFS 2020 / 2024)

> *Walk off a stubby 33.8-meter A319 and step straight onto the flight deck of a 44.5-meter, 93-tonne A321, and not a single FCU knob or overhead switch has moved an inch. Yet underneath that identical glass live two wildly different engines, two completely different fuel architectures, single-slotted vs. double-slotted wings, and a tailstrike margin that shrinks by more than four full degrees. Understanding the physics behind those differences turns a generic checklist into genuine mastery of the entire Airbus single-aisle family.*

---

## Prologue: Three Airplanes Parked Side by Side on the Same Ramp

Stand out on the tarmac looking down a row of three **Airbus A320ceo** gates parked nose-to-nose: an **A319-100**, an **A320-200**, and an **A321-200**.

At first glance, they look like the exact same airplane photocopied at three zoom levels—the same **3.95-meter** wide fuselage, the same **11.76-meter** tailfin, the same **34.10-meter** classic wingtip-fence span (or **35.80-meter** Sharklet span), and the exact same cockpit nose. Now walk down the line and look like an engineer:
1. **Count the emergency exits over the wing:** On the **A319** (**33.84 m** long—3.73 m shorter than the A320), you see just **one** overwing window exit per side (two on high-density >145-seat cabins). On the **A320** (**37.57 m**), there are **two** overwing window exits per side. On the **A321** (**44.51 m**—stretched **4.27 m ahead** of the wing and **2.67 m behind**), the overwing windows vanish completely, replaced by **four full-size cabin doors per side** so 220 passengers can clear the cabin within the 90-second evacuation rule!
2. **Look at the flaps hanging behind the A321's wing:** The A319 and A320 use clean **single-slotted Fowler flaps** across a **122.6 m²** wing. The A321 uses heavier, multi-piece **double-slotted Fowler flaps** stretching the effective wing area to **128.0 m²**—necessary to lift **93.5 tonnes** off the same runways without crazy takeoff speeds!
3. **Peer into the engine intakes:** One jet carries **CFM56-5B** engines with a gleaming **68.3-inch** 36-blade titanium fan and short unmixed bypass cowl; the jet next door carries **IAE V2500-A5** engines with a slightly tighter **63.5-inch** wide-chord hollow fan and a long, sleek, mixed-exhaust nacelle that growls like a buzzsaw on takeoff!

How on earth did Airbus make three mechanically distinct airliners—and two radically different engines—legally flyable on a **single pilot type rating**?

> **Historical Detour — The Common Type Rating Revolution (A320 -> A321 -> A319)**
>
> After the baseline **A320** debuted with Air France on **April 18, 1988**, Airbus realized its digital fly-by-wire computers unlocked an economic superpower Boeing's cable-and-pulley 737 couldn't match cleanly: **Cross-Crew Qualification (CCQ) and a single Common Type Rating**. Because flight-control computers could retune pitch and roll gains in software so a short jet and a stretched jet *felt* closely harmonized on the sidestick, Airbus launched the stretched **A321** first—making its maiden flight on **March 11, 1993**, and entering service with **Lufthansa on January 27, 1994** (followed by the longer-range **93-tonne A321-200** with Monarch Airlines in April 1997).
>
> Next came the shortened **A319**, launched in June 1993 at lessor ILFC's urging: it first flew on **August 25, 1995**, and entered service with **Swissair on April 25, 1996** (followed later by the ultra-short A318 in 2003). Airlines suddenly discovered a pilot could fly a 124-seat A319 morning shuttle, grab lunch, and fly a 220-seat A321 afternoon trunk flight on the exact same license—saving carriers billions in simulator training, reserve-crew staffing, and spare parts while propelling the A320 family to become the most-delivered commercial jetliner family in aviation history!

Let's climb aboard the Fenix flight deck and see how every single one of those engineering choices comes alive from Cold & Dark to Shutdown.

---

## Chapter 0: Getting Your Bearings in the Fenix Simulations A320 Family

The study-level **Fenix Simulations A320 Base & A319/A321 Expansion** (native **MSFS 2024 Modular SimObjects** + **MSFS 2020**, including the **Version 3 / Big Fenix Update** overhaul) models all three CEO siblings (**A319, A320, A321**), both **CFM56-5B** and **IAE V2500-A5** engines, both **Wingtip Fences (`WTF`)** and **Sharklets (`SL`)** (complete with LED exterior lighting—halogen beacon preserved—and newer-software `STOP RUDDER INPUT` logic), plus **0 / 1 / 2 Additional Center Tanks (`ACT`s)** on the A321!

Its Version 3 architecture runs systems outside the simulator in the **Fenix App**, pairing MSFS 2024 **inertia-tensor** flight dynamics and custom externalized ground effect with independent per-engine FADECs (including **AutoTOGA** and `TOS1` takeoff config validation), over **200 working circuit breakers**, binaural audio with an interactive **Active Noise Cancellation (ANC)** headset toggle (click the headset on the cockpit side pocket!), and an **Enhanced Flight Attendant Panel (FAP)** with **Virtual Purser** that even tracks passenger water usage and waste production into live weight and balance!

Before powering up, nail **three Fenix golden rules**:
1. **Calibrate Throttles Inside the MCDU (Not the EFB!):** Set MSFS throttle sensitivities to **0% (purely linear)** with **100% reactivity**, then open **`MCDU MENU -> CONFIG -> CONTROL CONFIG`** and calibrate `REV FULL`, `REV IDLE`, `IDLE`, `CL`, `FLX/MCT`, and `TOGA`.
2. **Use the Fenix App & Fenix EFB Exclusively for Loading:** Verify the external Fenix App is running (pick CPU or GPU display rendering there). Never touch the stock MSFS Weight & Balance menu—always import your **SimBrief OFP** (matching your exact airframe, engine, wingtip, and A321 ACT count!) into **Fenix EFB -> Mass & Balance** (with automatic **GSX Pro** boarding/refueling if owned). Remember the classic unit check: **MCDU `INIT B` expects metric tonnes** (`kg / 1,000`, e.g., `58.5`).
3. **Handy Fenix Cockpit Tricks:** Open the Fenix EFB or **External FAP** on a real tablet via the local URL in the Fenix App; in MSFS 2024 press **`Shift + C`** to step from walkaround into the cockpit; bind **`Water Rudder Toggle`** for hands-free **`PEDAL DISC`** rudder checks; click the **top half (UP)** of an FCU knob to **Push** (*Managed*) and **bottom half (DOWN)** to **Pull** (*Selected*); and customize **Virtual Purser `CABIN READY`** behavior in EFB Sim Settings.

---

## Chapter 1: Cold & Dark — Classic 400 Hz Power, A321 Plumbing & `DIFRIP`

Sit down in the quiet cockpit and run your safety sweep (**ENG MASTER 1 & 2 OFF**, **ENG MODE NORM**, **Thrust Levers IDLE**, **Parking Brake ON** with `ACCU PRESS` in the green band, **Speedbrake RETRACTED**, **Flaps `0`**, **Gear DOWN**, **Weather Radar & Wipers OFF**, quick scan of overhead/rear **circuit breakers**).

1. **Batteries, External Power & The 3-Second Honeywell APU Pause:** Press **BAT 1 & BAT 2 `ON`** (> **25.5 V**), connect GPU via **Fenix EFB** if needed, and press **EXT PWR `ON`** (watch Fenix V3's realistic electrical transient flicker across the six LCDs!). Run **APU, ENG 1, and ENG 2 FIRE TESTS**. Then press **APU MASTER SW `ON`**—and **wait ~3 seconds** for the classic **Honeywell 131-9(A)** air intake flap to open (`FLAP OPEN` on `SD APU`) before pressing **APU START `ON`**. Once **`AVAIL`** lights green at 100% $N$ (EGT < 1,090°C start / < 675°C running), turn **APU BLEED `ON`** and confirm **PACK 1 & 2 `ON`** (90 kVA 115V/400 Hz electrical power + pneumatic air).
2. **Fenix EFB Dispatch & Departure Performance:** Import your **SimBrief OFP** on the Fenix EFB, load PAX/cargo/fuel (and A321 **ACTs**) via **Mass & Balance** (or GSX Pro auto-sequence), and open **Departure Performance** (`Sync Loadsheet` + `Sync Weather`) to calculate exact **`V1`, `VR`, `V2`, `FLAPS/THS`, and `FLEX TEMP`** (notice how Fenix automatically adjusts for runway slope, Sharklets, A321 double-slotted flaps, and CFM vs. IAE flat-rated thrust!).
3. **Overhead Scan (Left -> Center -> Right, Bottom -> Top):**
   - **Left:** Twist **`IR 1`, `IR 2`, `IR 3`** to **`NAV`** (spinning ring-laser gyros sensing Earth's 15°/hr rotation via the Sagnac effect), confirm **`ELAC 1 / SEC 1 / FAC 1` ON**, press **`CREW SUPPLY` (OXYGEN) `ON`**.
   - **Center:** **STROBE `AUTO`**, **BEACON `OFF`**, **NAV & LOGO `1`**, **LAND `RETRACT`**, **NOSE `OFF`**, **SEAT BELTS `ON`** (after refueling), **NO SMOKING `AUTO`**, **EMER EXIT LT `ARM`**, **CABIN PRESS / PACKS / BLEEDS `AUTO`/`ON`** (use `PACK FLOW HI` on a full hot A321!), **PROBE/WINDOW HEAT `AUTO`**, **HYD `AUTO`/`ON`** (`YELLOW ELEC PUMP OFF`).
   - **FUEL Panel — Spot the A321 Difference!** On the **A319 & A320**, push all **six** fuel pumps (`L 1&2`, `CTR 1&2`, `R 1&2`) **ON** (`MODE SEL AUTO`, `X FEED OFF`). Look up on the **A321**: there are **no electric Center Tank booster pumps**—instead you push **L TK 1&2** and **R TK 1&2 `ON`**, and verify **`L XFR` / `R XFR` (jet-pump transfer valves)** and **`ACT` transfer switches** are dark (`AUTO`)!
   - **Right & Main/Pedestal:** **`ELAC 2 / SEC 2&3 / FAC 2` ON**, **SWITCHING `NORM`**, **ISIS** synced, **A/SKID & N/W STRG `ON`**, **RMP 1 & 2 `ON`**, **ATC/TCAS `STBY` + `ALT RPTG ON`** with squawk dialed.
4. **MCDU `DIFRIP` Setup:** Verify variant/engine/AIRAC on **`DATA -> A/C STATUS`**, pull SimBrief on **`INIT A`** (`INIT REQUEST*`, `ALIGN IRS*`, `WIND REQUEST*`), enter **`F-PLN`** Departure/Airways/Arrival (review on `ND PLAN`, clear non-`MANUAL` discontinuities), check **`RAD NAV`**, enter **`ZFW/ZFWCG`** and **`BLOCK`** in **metric tonnes** on **`INIT B`** (confirming variant MTOW/MLW: **75.5/62.5 t** A319, **77–78/66 t** A320, **89–93.5/77.8 t** A321), and enter EFB Takeoff Performance on **`PERF TAKE OFF`** (heavy A321s often use **`CONF 2`** for better tailstrike margin!). Match **QNH**, verify **`1FD2`**, managed dashes (`---`), dial **Initial Cleared Altitude**, lock windows, and brief!

---

## Chapter 2: Pushback & Two Totally Different Engine Souls (CFM56 vs. IAE V2500)

Verify doors **CLOSED / SLIDES ARMED** on `SD DOOR` (four full-size doors per side on the A321!), confirm **APU `AVAIL` + `APU BLEED ON`**, deselect **EXT PWR**, disconnect GPU/jetway/chocks, flip **BEACON `ON`**, connect the pushback tug (`NW STRG DISC`), release **Parking Brake**, and push back.

Rotate **`ENG MODE`** to **`IGN/START`** (packs close, duct pressure **30–40 PSI**), start **Engine 2 first** (pressurizing **Yellow hydraulics** for parking/alternate brakes), then **Engine 1** (listen for the iconic **500 PSI PTU "barking dog" self-test** underneath the floor!).

Now stare at the Upper ECAM E/WD—because depending on which Fenix engine hangs beneath your wings, you are watching **two completely different philosophies of jet propulsion**:

- **The CFM56-5B ($N_1$ Controlled):**
  - Derived from a supersonic bomber core, the **CFM56-5B** pairs a **68.3-inch** 36-blade titanium fan and 4-stage booster with a 9-stage HP compressor, 1-stage HPT, and 4-stage LPT (~5.7–6.0:1 BPR).
  - At **~16% $N_2$**, FADEC fires one alternating igniter and introduces fuel; starter cuts out at **50% $N_2$**.
  - Watch **EGT stay below 725°C** (ground start; **915°C** MCT / **950°C** 5-min TOGA), **Oil Pressure ≥ 13 PSI**, **$N_1 \le 104\%$**, **$N_2 \le 105\%$**, settling at ISA idle around **$N_1$ ~20%**, **$N_2$ ~61%**, **EGT ~420°C**, **FF ~240–300 kg/h**.
- **The IAE V2500-A5 (EPR Controlled):**
  - Built by five nations, the **V2500-A5** pairs a **63.5-inch** Rolls-Royce wide-chord hollow titanium fan and 4-stage JAEC booster with a 10-stage HPC, Pratt & Whitney combustor + 2-stage HPT, and MTU 5-stage LPT (~4.5–4.8:1 BPR).
  - Instead of $N_1$ fan speed, its primary thrust dial is **EPR (Engine Pressure Ratio = $P_{t5}/P_{t2}$)**—measuring the actual total-pressure boost across the entire engine!
  - Wait a second—**why is the V2500's EGT redline just 635°C (610°C MCT) when the CFM56 runs all the way to 950°C?!** Isn't the fire inside both combustors equally hot?
  - **Thermocouple location!** On the CFM56, the EGT probes sit *between* the HP and LP turbines where gas is still scorching hot. On the IAE V2500, the probes sit further downstream *behind* the 5-stage LP turbine—after five rows of spinning blades have already extracted hundreds of degrees of thermal energy as shaft work! And look at oil pressure: the V2500's minimum oil pressure is **60 PSI** (amber/red warning below 60 PSI—nearly five times the CFM56's 13 PSI floor!), settling at ISA idle around **EPR ~1.01**, **$N_1$ ~23%**, **$N_2$ ~60%**, **EGT ~400°C**, **FF ~280–340 kg/h**! *(Observe starter cycles—2 min ON max, 20 s pause, 15 min cool after 3–4 tries—and allow 2–3 minutes warm-up if cold!)*

> **Historical Detour — May 1973 in Reykjavik & The Five-Flag V2500**
>
> Both engines under the A320ceo wing were born from extraordinary geopolitics. In 1972, France's **Snecma** wanted to partner with **General Electric** on a quiet, high-bypass "10-ton" commercial turbofan, using the high-pressure core from GE's top-secret **F101** engine built for the supersonic **B-1 Lancer** bomber. The U.S. State Department flatly blocked the export license on national security grounds! It took a Cold War summit in **Reykjavik, Iceland, in May 1973** between President **Richard Nixon** and French President **Georges Pompidou** to strike a historic deal: GE could ship sealed F101 cores to France, launching **CFM International** in 1974. Even then, the **CFM56** went **five straight years without a single order**—standing literally **two weeks from dissolution in April 1979** before Delta, United, and Flying Tigers picked it to re-engine DC-8 Super 70s, sparking a run of over **32,600 engines**!
>
> Determined not to hand CFM a monopoly on the new A320, five global aerospace rivals formed **International Aero Engines (IAE)** in **1983**—**Pratt & Whitney** (USA), **Rolls-Royce** (UK), **Japanese Aero Engines Corporation (JAEC)**, **MTU** (Germany), and **FiatAvio** (Italy). The engine's very name encodes its birth certificate: Roman numeral **V** for its **five** founding partners, and **2500** for its original 25,000-lbf thrust class! After early compressor-surge teething troubles on the original V2500-A1, IAE added a fourth booster stage to create the bulletproof **V2500-A5**—stretching up to **33,000 lbf** for the heavy A321 and racking up over **200 million flight hours**!

---

## Chapter 3: After Start, A321 Tail Swing & Carbon Brake Craft

Rotate **`ENG MODE`** back to **`NORM`**, switch **`APU BLEED OFF`**, **ENG ANTI-ICE** as required, and **`APU MASTER SW OFF`**. Arm **GROUND SPOILERS**, hit **RUDDER TRIM `RESET` (`0.0`)**, select takeoff **FLAPS** (`1+F` standard A319/A320; `1+F` or `2` heavy A321), roll the **Pitch Trim Wheel** to your `THS` setting, check **`SD STS` (`NORMAL`)**, disconnect the tug (`NW STRG DISC` gone), and run your **Flight Controls Check (`SD F/CTL`)** holding **`PEDAL DISC`** (`Water Rudder Toggle`) during full rudder sweeps.

Switch **NOSE `TAXI`** and **RWY TURN OFF `ON`**, release **Parking Brake**, and tap the toe brakes for a **Brakes Check** (confirm triple-indicator `BRAKE PRESS` drops to zero = Green normal brakes online). Notice two vivid Fenix physical sensations immediately:
1. **IAE vs. CFM Idle Roll:** Because IAE V2500 engines produce higher idle thrust, a light A319/A320 IAE rolls away effortlessly at idle—while a 93-tonne A321 needs a smooth breakaway nudge (~25–30% $N_1$ / ~1.04 EPR) before returning to idle.
2. **A319 Agility vs. A321 Tail Swing:** Compare turning geometry! The short **A319** pivots inside a tight **20.5-meter** minimum turning radius (and the A320 inside ~**22.0 m**)—its wingtip traces the widest arc. Stretch the fuselage to the **A321's 44.51 meters** (+4.27 m ahead of the main gear, +2.67 m behind!), and the minimum turning radius explodes to **27.5 meters**—**and the tail now swings wider than the wingtips!** Wait until taxiway intersections pass squarely beneath your cockpit seat before cranking the ±75° tiller, keep turns slow (**8–10 kt**; max **20 kt** above 76 t), and protect your carbon brakes by letting straight speed build to **25–30 kt** before making **one firm application down to ~10 kt** (`SD WHEEL` < **300°C** before takeoff; use `BRAKE FAN` if needed, then `OFF` before entering the runway).

---

## Chapter 4: Before Takeoff, `TOS1` & Line-Up

At the holding point, arm **`AUTO BRK MAX`** (arms automatic maximum RTO braking above **72 kt**), verify Flaps, Pitch Trim, FCU Altitude, `V1 / VR / V2`, `FLEX TEMP`, `FD ON` (`1FD2`), Brake Temps < 300°C (`BRAKE FAN OFF`), and **`CABIN READY`** (handled automatically by Fenix V3's Virtual Purser). Press **`T.O CONFIG`** and confirm **E/WD `T.O MEMO` is 100% green, zero blue**—Fenix V3 enforces authentic **`TOS1`** takeoff configuration checks, catching any mismatch between physical flap lever and MCDU `PERF`!

Cleared to line up: Radar **`SYS 1`** and **`PWS AUTO`**, **TCAS `TA/RA` (`ABV`)**, **XPDR `AUTO`/`ON`**, **STROBE `ON`**, **LANDING `ON`**, **NOSE `T.O`**, **RWY TURN OFF `ON`**, **PACKS** per EFB Calc, ND **`ARC` 10–20 NM** with **`CSTR`**, check final clear, and center up on the runway stripes.

---

## Chapter 5: Takeoff — The Buzzsaw Growl & The 9.7° Tailstrike Math

Start **`CHR`**, hold **half-forward sidestick**, and stabilize both engines smoothly for ~2 seconds at **~50% $N_1$ (CFM56)** or **~1.05 EPR (IAE V2500)** before sliding cleanly into **`FLX/MCT`** (or **`TOGA`**). If you are flying an **IAE V2500**, listen as the hollow wide-chord fan tips break Mach 1 inside the intake duct—filling the cabin with that legendary, unmistakable resonant **V2500 buzzsaw growl**! *(If you entered an invalid FLEX temp, Fenix V3's **AutoTOGA** logic automatically escalates thrust to full `TOGA`!)*

Verify FMA (**`MAN FLX +XX`** / **`MAN TOGA`** | **`SRS`** / **`CLB`** | **`RWY`** / **`NAV`** | **`A/THR`** blue | **`1FD2`**), watch **CFM EGT ≤ 950°C** ($N_1 \le 104\%$, $N_2 \le 105\%$) or **IAE EGT ≤ 635°C** ($N_1/N_2 \le 100\%$, Oil ≥ **60 PSI**), steer with rudder pedals only, release forward stick from **80 to 100 kt**, and take your hand off the thrust levers at **`V1`**.

Now watch how **pure geometry** separates the three siblings at **`VR`**:
- The fuselage pivots around the main landing gear bogies. The farther the tailcone extends behind the main gear ($L_{\text{aft}}$) for a given gear strut height ($h$), the smaller the geometric contact angle: $\theta_{\text{strike}} = \arctan(h / L_{\text{aft}})$!
  - **A319 (`L_aft` shortest):** Tailstrike at **13.9° struts compressed / 15.5° extended**! Rotate smoothly at ~3°/s and enjoy rocket-ship acceleration!
  - **A320 (baseline):** Tailstrike at **11.7° compressed / 13.5° extended**. Rotate smoothly at ~3°/s to ~15° tracking SRS ($V_2 + 10$).
  - **A321 (+2.67 m extra aft fuselage!):** Tailstrike drops all the way to **9.7° compressed / 11.2° extended**! Rotate gently at **2° to 2.5°/s**, pause momentarily around **10°** until the main tires unstick cleanly, and *then* pitch up to the SRS bar (~15°)!

Confirm positive climb and raise **GEAR UP** well below **$V_{LO}$ retraction (220 KIAS / M0.54)** (remember extension is **250 kt**, retraction **220 kt** due to gear-door aerodynamic hinge loads!). At **Thrust Reduction Altitude (~1,500 ft AGL)**, FMA flashes **`LVR CLB`** -> pull levers into **`CL`** (`THR CLB` + white **`A/THR`**), engage **`AP1`** above 100 ft AGL, clean up flaps on the speed tape (**`F`** -> `FLAPS 1`, **`S`** -> `FLAPS 0`; auto-retract from `1+F` to `1` occurs at **210 KIAS** across all three variants), disarm **GROUND SPOILERS**, and extinguish **NOSE** and **RWY TURN OFF** lights.

---

## Chapter 6: Climb, Cruise, Pocket Rockets & The A321's Secret Fuel Plumbing

Climb cleanly in **Managed `CLB`** (push `ALT`), **Open `OP CLB`** (pull `ALT`), or **`EXPED`** (best rate at Green Dot—never climb high in `V/S`!). Pull Baro to **`STD`** at Transition Altitude; passing **10,000 ft**, retract **LANDING** lights, release **SEAT BELTS**, accelerate to **290–300 KIAS / Mach 0.78** (below **$V_{MO}$ 350 KIAS / $M_{MO}$ 0.82**), and engage **ENG ANTI-ICE** when TAT ≤ +10°C / SAT > −40°C with visible moisture (adding **WING ANTI-ICE** if ice accretes).

Notice how wing loading ($W / S$) gives each sibling its own cruise personality:
- **A319:** Lightest airframe sharing the full **122.6 m²** wing -> leaps effortlessly to **FL370–FL390** (ceiling **FL398**; **FL410** on mod-certified frames).
- **A320:** Balanced sweet spot at **FL340–FL380** at **Mach 0.78** (~445–455 KTAS).
- **A321:** Departing near **93.5 tonnes** means high wing loading—begin cruise around **FL300–FL340** (`MCDU PROG` **`OPT`** / **`REC MAX`**) and step-climb as fuel burns!

> **Historical Detour — The A319 "Pocket Rocket" & Presidential `ACJ319`**
>
> Why do pilots who fly all three variants grin whenever they see an **A319** on their roster? Do the physics! When Airbus chopped **3.73 meters** out of the A320 fuselage (four frames ahead of the wing, three behind), it kept the **entire 122.6 m² wing** and the **exact same 23,724-liter fuel tanks**! Lower empty weight plus big wings and huge fuel volume turned the A319 into a high-altitude, hot-and-high performer (climbing out of Denver, Mexico City, or Lhasa with ease) and gave it **3,700 NM** of range—longer than the standard A320ceo! Better yet, Airbus realized that bolting removable Additional Center Tanks inside an A319's belly turned it into a **6,000-nautical-mile** ultra-long-range corporate jet: the **ACJ319**, quickly adopted as the flying presidential office by the governments of **Italy, Germany, Brazil, and the Czech Republic**!

### Two Completely Different Fuel Architectures (`SD FUEL`)
Press **`FUEL`** on the ECP and inspect what is happening inside the wings:
- **On the A319 & A320 (5 Integral Tanks — ~23,724 L / ~18.7 t):** Center Tank burns first (pausing when slats are extended on takeoff), Inner Wing Tanks feed second, and **Outer Wing Tanks** stay full for **wing-root bending relief** (also receiving hot IDG-cooling return fuel!) until **either Inner Tank drops to 750 kg**, when all four transfer valves latch open automatically to gravity-drain both outer cells inward.
- **On the A321 (3 Integral Tanks + 0 / 1 / 2 ACTs — up to 30,030 L / ~23.7 t):** Wait—**where did the A321's Outer Wing Tanks go?!** Because the A321 carries stronger wing spars and heavier double-slotted flap machinery, Airbus simplified each wing into a **single unified Wing Tank** feeding its engine via two electric pumps—and **deleted the electric Center Tank booster pumps completely**! Instead, pressurized motive fuel tapped off the running wing pumps drives **Venturi jet pumps** (`L XFR` / `R XFR` valves) that siphon Center Tank fuel smoothly into the Left and Right Wing Tanks! And if your Fenix A321 carries **1 or 2 Additional Center Tanks (`ACT 1` / `ACT 2`, ~2,992 L each)** tucked inside the aft cargo hold, bleed/cabin air pressurization pushes ACT fuel **into the Center Tank first**, which then jet-pumps into the Wing Tanks (`ACT -> Center -> Wings`)! *(Always keep fuel temp > −47°C Jet A-1 / −40°C Jet A—and on IAE V2500 jets, remember if an iced $P_2/T_2$ probe drops FADEC out of EPR into **`N1 MODE`**, fly $N_1$ limits carefully via the overhead `ENG N1 MODE` switches!)*

---

## Chapter 7: Descent, Double-Slotted Aerodynamics & The Variant Approach Ladder

Ten to fifteen minutes before **Top of Descent**, pull destination weather on the **Fenix EFB**, run **Arrival Performance** (verifying landing weight ≤ **62.5 t** A319 / **66.0 t** A320 / **77.8 t** A321, winds within **38 kt** dry crosswind / **10 kt** tailwind, and **AUTO BRK `LO` vs. `MED`**), verify **`F-PLN`** and **`RAD NAV`**, and fill **`PERF -> APPR`** (`QNH`, `TEMP`, `MAG WIND`, `TRANS FL`, `BARO`/`RADIO` mins, and **`CONF FULL`** standard—only use **`CONF 3`** + overhead **`GPWS -> LDG FLAP 3`** on an A321 when gusts/windshear specifically require it, as `CONF 3` raises pitch ~1.5°–2° closer to that 9.7° tailstrike floor!).

Cross-check `(T/D)` via the 3-to-1 + 10 NM rule ($\text{NM} \approx \frac{\Delta h}{1{,}000} \times 3 + 10$), push `ALT` for **Managed `DES`** (or pull for **`OP DES`**), use **Speedbrakes ≤ ½ (`HALF`)** if high (noting IAE V2500s and Sharklets shed energy more slowly—never use speedbrakes in `CONF FULL` or below 1,000 ft AGL), push Baro to **QNH** at Transition Level, and at **10,000 ft** switch **LANDING `ON`**, **SEAT BELTS `ON`**, press **`LS`** for ILS (leave `LS` **OFF** for RNAV **`FINAL APP`**!), decel to **250 KIAS**, and set **TCAS `BLW`**.

### Why Does the A321 Land With 25° of Flap While the A320 Uses 40°?
Look at the **Approach Ladder** below as you pass the **`(D)` Decel Point** (~15–20 NM out). Notice something wild: at `CONF FULL`, the **A319 and A320** deflect their flaps to **40°** (max **177 KIAS**), while the much heavier **A321** only deflects its flaps to **25°**—yet carries a **13-knot higher $V_{FE}$ (190 KIAS)**!

**Boundary-layer physics!** On a single-slotted flap (A319/A320), deflecting to 40° creates huge drag and camber, but pushing air past one slot at high weight risks airflow separation. On the **A321**, Airbus engineered **double-slotted Fowler flaps**: two hinged flap elements opening **two successive high-energy slots** that shoot fast under-wing air across the upper surface twice in a row! That re-energized boundary layer stays glued to the airfoil, generating massive maximum lift ($C_{L,\max}$) at just **25° deflection**—while keeping drag manageable for go-arounds and letting Airbus certify higher $V_{FE}$ speeds (`235 / 225 / 215 / 195 / 190 kt`) so a heavy 77-tonne A321 can configure smoothly at its faster approach speeds!

| Approach Gate / Distance | Target Speed | Flap Lever | A319 / A320 (Single-Slotted) | A321ceo (Double-Slotted) | Gear / Notes |
|:--- |:--- |:--- |:--- |:--- |:--- |
| **~15–20 NM (`(D)` Point)** | **Green Dot** (~200–225 kt) | `0` (Clean) | Slats 0° / Flaps 0° | Slats 0° / Flaps 0° | Verify `APPR PHASE`; **`LS` ON** (ILS); arm **`LOC`** |
| **~10–12 NM (LOC Intercept)** | **Decel to `S` Speed** | **`1`** (`CONF 1`) | Slats 18° / Flaps 0° (**max 230 kt**) | Slats 18° / Flaps 0° (**max 235 kt**) | Press **`APPR`** once cleared (`G/S` + `LOC` armed) |
| **~7–8 NM (1 dot below G/S)** | **Decel to `F` Speed** | **`2`** (`CONF 2`) | Slats 22° / Flaps 15° (**max 200 kt**) | Slats 22° / Flaps 14° (**max 215 kt**) | `G/S` capture; engage **`AP1 + AP2`** for CAT II/III |
| **~5–6 NM (2,000–2,500 ft)** | **≤ 180–190 KIAS** | **GEAR DOWN** | Max **250 kt** ext | Max **250 kt** ext | Arm **SPOILERS**; **NOSE `T.O`**, **RWY TURN OFF `ON`** |
| **~4–5 NM (~1,800 ft AGL)** | **Decel toward $V_{APP}$** | **`3`** (`CONF 3`) | Slats 22° / Flaps 20° (**max 185 kt**) | Slats 22° / Flaps 21° (**max 195 kt**) | Alternate landing config (press `LDG FLAP 3` if used) |
| **≥ 1,000 ft IMC / 500 VMC** | **$V_{APP}$** | **`FULL`** | Slats 27° / Flaps 40° (**max 177 kt**) | Slats 27° / Flaps 25° (**max 190 kt**) | **Stabilized!** Set **Missed Approach Alt** on FCU |

Confirm **E/WD `LDG MEMO` is ALL GREEN, ZERO BLUE** (`LDG GEAR DN`, `SIGNS ON`, `CABIN READY`, `SPLRS ARM`, `FLAPS FULL`).

---

## Chapter 8: Flare Law, Shallow A321 Touchdowns & Landing Sideways on Live TV

Disconnect Autopilot at **500–1,000 ft AGL** (leaving **`A/THR` ON** in `CL` for **Ground Speed Mini** gust protection!). Passing **50 ft RA**, the ELACs freeze autotrim and enter **Flare Law**, adding a gentle **−2° nose-down bias** below **30 ft RA** so your hand feels a crisp, tactile flare.

Respect how differently the two ends of the family meet the asphalt:
- **A319 (~122–135 kt $V_{APP}$) & A320 (~130–142 kt):** Crisp flare at 25–30 ft RA to ~5°–7° pitch, pull levers to **`IDLE`** at **20 ft `RETARD`**, touch down smoothly!
- **A321 (~140–155 kt $V_{APP}$):** Higher mass, stronger ground-effect cushion, and a **9.7° compressed tailstrike ceiling**! Target a disciplined **4.5°–5.5°** touchdown attitude (never > 7.5°; heed any **`PITCH PITCH`** callout!), pull levers smoothly to **`IDLE`** right around **20–30 ft** so it doesn't float half the runway, and if you ever bounce slightly, **never yank aft stick trying to salvage a "grease job"**—hold pitch steady or punch **`TOGA`** immediately!

On touchdown, **Ground Spoilers** pop automatically to dump wing lift onto the tires ($F_f = \mu N$), engaging **Autobrake (`LO`/`MED`)**. Gently lower the nosewheel, pull **`REV MAX`** (green **`REV`**), stow reversers to **`REV IDLE`** at **70 kt** and **`IDLE`** by **60 kt**, tap manual brakes to disconnect Autobrake, and vacate at **≤ 15 kt** (≤ 8–10 kt tight turns—watch that **A321 tail swing**!). *(In CAT III zero-vis fog, dual **`AP1 + AP2`** within **30 HW / 20 XW / 10 TW** flies **`LAND`** -> **`FLARE`** -> pull `IDLE` at **10 ft `RETARD`** -> **`ROLL OUT`** automatically!)*

> **Historical Detour — September 21, 2005: JetBlue Flight 292 (`N536JB`) Lands Sideways on Live TV**
>
> You normally lower the nosewheel promptly after touchdown so four carbon brakes can do their job. On **September 21, 2005**, Captain **Scott Burke** had to do the exact opposite—while **140 passengers** watched their own airplane on live satellite TV in their seatback screens! Shortly after departing Burbank for New York JFK in **JetBlue Flight 292**—an **IAE V2527-A5 Airbus A320-232 (`N536JB`, *Canyon Blue*)**—worn strut seals and a Brake Steering Control Unit glitch locked the **nose landing gear 90 degrees sideways**!
>
> Because an A320 has no fuel-dump valves, Burke orbited off the California coast for three hours burning down to a featherlight landing weight before lining up on LAX's 11,095-foot Runway 25L. Touching down softly on the main gear, Burke intentionally **skipped Ground Spoilers, Autobrake, and Reverse Thrust**—all three pitch the nose down sharply and slam weight onto the nose strut! Instead, using Normal Law / Flare Law's surgical pitch precision, he held the nose gracefully aloft through aerodynamic drag all the way down to ~65–75 knots before flying the sideways nose wheels gently onto the concrete in a dramatic shower of magnesium sparks—stopping **just 8 centimeters off the centerline** with zero injuries! *Canyon Blue* was repaired and returned to commercial service, and Airbus updated the BSCU steering software fleet-wide.

---

## Chapter 9: Cool-Down, Variant Stop Bars & Putting the Fleet to Bed

Clear of the runway: **GROUND SPOILERS `DISARM`**, **FLAPS `0`**, **STROBE `AUTO`**, **LANDING `RETRACT`**, **NOSE `TAXI`**, **Weather Radar `SYS OFF` / `PWS OFF`**, **TCAS `STBY`**, **ANTI-ICE `OFF`**, and wake up the **Honeywell 131-9(A) APU** (`APU MASTER SW ON`, wait **~3 seconds**, `APU START ON`). Watch **`SD WHEEL`** brake heat soak (turn **`BRAKE FAN ON`** if ≥ **300°C**, especially on a heavy A321!), and run your **3-minute idle cool-down clock** after stowing reversers.

Kill **NOSE** and **RWY TURN OFF** lights turning into the stand, stop squarely on your **A319, A320, or A321** stop bar, set **PARKING BRAKE `ON`**, and place **Chocks** via Fenix EFB / GSX (release Parking Brake once Chocks are set if any brake is **> 500°C**!). Confirm **APU `AVAIL`** (or **EXT PWR `ON`**), switch **APU BLEED `ON`**, verify **3-minute cool-down** complete, and flip **ENG MASTER 1 & 2 `OFF`**. Below 10% $N_1$, kill **BEACON `OFF`**, **SEAT BELTS `OFF`**, turn all **FUEL PUMPS `OFF`**, turn **BRAKE FAN `OFF`** once cooled (< 150°C), and open doors / start GSX deboarding.

Securing Cold & Dark: **ADIRS `IR 1–3` `OFF`**, **CREW OXYGEN `OFF`**, **EMER EXIT LT `OFF`**, **NO SMOKING `OFF`**, **NAV & LOGO / Exterior Lights `OFF`**, **APU BLEED `OFF`**, and **APU MASTER SW `OFF`** *(wait ~2 minutes for cool-down and flap closure!)*. Disconnect **EXT PWR**, press **BAT 1 & BAT 2 `OFF`**, and take off your ANC headset. Whether you just flew a nimble A319 pocket rocket, a balanced A320, or a 93-tonne double-slotted A321—you just commanded all three personalities of aviation's most versatile narrowbody family!

---

## Pocket Reference — All the Numbers on One Napkin (A320ceo Family: A319 / A320 / A321)

### 1. Power, Thrust Detent & Configuration Schedule

| Flight Phase | Thrust Lever Detent | CFM56-5B ($N_1$) / IAE V2500 (EPR) | EGT Target (CFM / IAE) | Flap / Slat Config | Gear / Spoilers | Target Airspeed / Mach |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Ground Idle / Warm-Up** | `IDLE` | ~20% $N_1$ / ~1.01 EPR (~23% $N_1$) | ~420°C / ~400°C | `CONF 0` | DOWN / Disarmed | 0 kt (2–3 min warm-up if cold) |
| **Taxi (Straight / Turn)** | `IDLE` (≤ 30% breakaway) | ~20–30% $N_1$ / ~1.01–1.05 EPR | ~430–500°C / ~400–450°C | `1+F` (A319/320) or `1+F`/`2` (A321) | DOWN / ARMED | ≤ 30 kt straight / 8–10 kt turns |
| **Takeoff Roll** | `FLX/MCT` or `TOGA` | 85–104% $N_1$ / 1.35–1.60 EPR | ≤ **950°C** / ≤ **635°C** (5-min) | `1+F` / `2` / `3` | DOWN / ARMED (`MAX`) | $V_1$ / $V_R$ -> $V_2 + 10$ |
| **Initial Climb (> THR RED)** | `CL` (`A/THR` Active) | `THR CLB` (~84–94% $N_1$) | ≤ 880°C / ≤ 590°C | Retract at `F` -> `1`, `S` -> `0` | UP / Disarmed | 250 KIAS (< 10,000 ft) |
| **En Route Climb** | `CL` (`A/THR` Active) | `THR CLB` | ≤ 880°C / ≤ 590°C | `CONF 0` (Clean) | UP / Disarmed | 290–300 KIAS / M0.78 |
| **Normal Cruise (FL300–398)** | `CL` (`A/THR` Active) | `MACH` (~80–88% $N_1$) | ~650–800°C / ~460–550°C | `CONF 0` (Clean) | UP / Disarmed | **M0.78** (~445–455 KTAS) |
| **Descent (TOD -> 10,000 ft)** | `CL` (`A/THR` Active) | `THR IDLE` (~24–35% $N_1$) | ~400–520°C / ~360–440°C | `CONF 0` (Spdbrk ≤ ½) | UP / Retracted | M0.78 -> 280–300 KIAS -> 250 KIAS |
| **Intermediate Approach** | `CL` (`A/THR` Active) | `SPEED` (~35–55% $N_1$) | ~460–600°C / ~390–470°C | `CONF 1` -> `CONF 2` | UP -> DOWN (2,000–2,500 ft) | Green Dot -> `S` -> `F` Speed |
| **Final Approach (Stabilized)** | `CL` (`A/THR` Active) | `SPEED` (~45–60% $N_1$) | ~500–650°C / ~420–500°C | `CONF FULL` (or `CONF 3`) | DOWN / ARMED (`LO`/`MED`) | **$V_{APP}$** (~122–135 A319 / ~130–142 A320 / ~140–155 A321) |
| **Flare & Rollout** | `IDLE` (20 ft) -> `REV` | Idle -> Reverse | ≤ 850°C / ≤ 590°C | `CONF FULL` | Auto-Spoilers + Autobrk | Stow Rev 60–70 kt; vacate ≤ 15 kt |
| **Gate Cool-Down & Cutoff** | `IDLE` -> `MASTER OFF` | ~20% $N_1$ / ~1.01 EPR | ~420°C / ~400°C | `CONF 0` | Chocks / Park Brk | Min **3 min** idle before cutoff |

---

### 2. Airspeed, Flap, Tailstrike & Structural Limitations (A319 / A320 / A321ceo)

| Limitation / Parameter | A319 / A320ceo Limit | A321ceo Limit | Operational / Engineering Notes |
|:--- |:--- |:--- |:--- |
| **$V_{MO}$ / $M_{MO}$** (Max Operating) | **350 KIAS / Mach 0.82** | **350 KIAS / Mach 0.82** | Clean configuration; crossover near FL245 ISA |
| **$V_{FE}$ — CONF 1** (Slats Only) | **230 KIAS** (18° / 0°) | **235 KIAS** (18° / 0°) | Holding & initial approach |
| **$V_{FE}$ — CONF 1+F** (Takeoff) | **215 KIAS** (18° / 10°) | **225 KIAS** (18° / 10°) | Flaps auto-retract to `CONF 1` at **210 KIAS** on all variants |
| **$V_{FE}$ — CONF 2** | **200 KIAS** (22° / 15°) | **215 KIAS** (22° / 14°) | A321 uses **double-slotted** Fowler flaps |
| **$V_{FE}$ — CONF 3** | **185 KIAS** (22° / 20°) | **195 KIAS** (22° / 21°) | Intermediate approach / alternate landing config |
| **$V_{FE}$ — CONF FULL** | **177 KIAS** (27° / 40°) | **190 KIAS** (27° / 25°) | Speedbrakes inhibited in `CONF FULL` |
| **$V_{LO}$** (Gear Ext / Ret) | **250 kt (M0.60)** / **220 kt (M0.54)** | **250 kt (M0.60)** / **220 kt (M0.54)** | Retraction lower due to gear-door airloads |
| **$V_{LE}$ / $M_{LE}$** (Gear Extended) | **280 KIAS / Mach 0.67** | **280 KIAS / Mach 0.67** | Maximum flight speed with gear locked down |
| **Max Tire / Wiper / Window Speed** | **195 kt** / **230 kt** / **200 kt** | **195 kt** / **230 kt** / **200 kt** | Tire ground speed / windshield wiper / open sliding window |
| **Max Operating Altitude** | **FL398** clean / **FL200** flaps | **FL398** clean / **FL200** flaps | Legacy FM FL391; mod-certified A319 up to FL410 |
| **Maneuver Load Factor (Normal Law)** | **−1.0g to +2.5g** clean / **0 to +2.0g** flaps | **−1.0g to +2.5g** clean / **0 to +2.0g** flaps | Automatically enforced by ELAC/SEC computers |
| **Tailstrike Pitch Limit (Comp / Ext)** | **A319: 13.9° / 15.5°** · **A320: 11.7° / 13.5°** | **A321: 9.7° / 11.2°** | A321 normal touchdown pitch is **4.5°–5.5°** (never > 7.5°) |
| **Crosswind / Tailwind / Autoland** | **38 kt** XW (35 TO) / **10 kt** TW | **38 kt** XW (35 TO) / **10 kt** TW | Autoland: **30 kt HW / 20 kt XW / 10 kt TW** |
| **Nosewheel Steering / Turn Radius** | **±75°** Tiller · **20.5 m** (319) / **~22 m** (320) | **±75°** Tiller · **27.5 m** (tail-swing!) | Rudder pedals ±6°; taxi ≤ 30 kt straight / ≤ 20 kt turns > 76 t |

---

### 3. Weights, Fuel, Engine & Systems Operating Limits

| System / Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **A319 Weights (MTOW / MLW / MZFW)** | — | OEW ~40.8–44.2 t | **75.5 t** / **62.5 t** / **58.5 t** *(MRW 75.9 t)* |
| **A320 Weights (MTOW / MLW / MZFW)** | — | OEW ~42.6–45.0 t | **77.0–78.0 t** / **66.0 t** / **62.5 t** *(MRW 77.4–78.4 t)* |
| **A321 Weights (MTOW / MLW / MZFW)** | — | OEW ~48.5–51.5 t | **89.0–93.5 t** / **77.8 t** / **73.8 t** *(MRW 89.4–93.9 t)* |
| **Usable Fuel (A319/320 vs. A321)** | Final Res (30 min) | 5 tanks (319/320) vs. 3 tanks + 0–2 ACTs (321) | **~23,724 L (~18.7 t)** (319/320) · **~30,030 L (~23.7 t)** (A321 w/ 2 ACTs) |
| **Fuel Temperature (Jet A-1 / Jet A)** | **−47°C** (Jet A-1) / **−40°C** (Jet A) | −35°C to +35°C | **+54°C** |
| **CFM56-5B Rotor & EGT Limits** | Idle: ~20% $N_1$ / ~61% $N_2$ | MCT EGT **915°C** | **104% $N_1$ / 105% $N_2$** · EGT: **725°C** Start / **950°C** TOGA (5m; 10m OEI) |
| **CFM56-5B Oil Pressure & Temp** | **13 PSI** min | 25–65 PSI / 50°C–130°C | **140°C** continuous / **155°C** transient (15 min) |
| **IAE V2500-A5 Rotor & EGT Limits** | Idle: ~1.01 EPR / ~23% $N_1$ | MCT EGT **610°C** *(5,650 / 14,950 RPM)* | **100% $N_1$ / 100% $N_2$** · EGT: **635°C** Start / **635°C** TOGA (5m; 10m OEI) |
| **IAE V2500-A5 Oil Pressure & Temp** | **60 PSI** min *(red warning!)* | 65–145 PSI / 50°C–145°C | **155°C** continuous / **165°C** transient (15 min) |
| **Hydraulic Pressure (GREEN / BLUE / YELLOW)** | Low-press < 1,450 PSI | **3,000 PSI (±200 PSI)** | **3,200 PSI** max; PTU triggers at **> 500 PSI** ΔP |
| **Electrical Power (2× IDG / 131-9A APU / RAT)** | 25.5 V DC min (`BAT 1 & 2`) | **2× 90 kVA** IDGs (115V / 400 Hz) | **90 kVA** APU Gen / **200 A** per TR / **5 kVA** RAT |
| **Cabin Pressurization Differential** | **−1.0 PSI** (Max Negative) | ~6,000–7,400 ft cabin at FL370–390 | **+8.6 PSI** Safety Relief Valve (+8.06 PSI normal max) |
| **Carbon Brake Temperature (4 Main Brakes)** | Ambient | < 300°C before takeoff | **300°C** Takeoff Limit (no park brk > **500°C** w/ chocks) |
