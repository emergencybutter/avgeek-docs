# Pilatus PC-12/47 (Legacy) Master Flight Tutorial (Cold & Dark to Shutdown)
### Tailored for the SimWorks Studios (SWS) PC-12 Legacy (MSFS 2020 / 2024)

Welcome to the left seat of the **Pilatus PC-12/47 (Series 10)** — the pressurized, Swiss-engineered single-engine turboprop often called the *"Swiss Army Knife of the Skies."* Ahead of the firewall sits a single **Pratt & Whitney Canada PT6A-67B** reverse-flow, free-turbine turboprop whose thermodynamic core is capable of **~1,605 SHP**, flat-rated to **1,200 SHP** for takeoff (5-minute limit) and **1,000 SHP** maximum continuous power at a constant **1,700 RPM**, turning either a **105-inch Hartzell 4-blade aluminum** (`HC-E4A-3D`) or **5-blade carbon-composite** (`HC-E5A-3A`) constant-speed, full-feathering, reversible propeller.

Unlike its younger Honeywell Primus Apex siblings (the PC-12 NG and FADEC-equipped NGX), the **Legacy PC-12/47** is an authentic pilot's turboprop where automation assists you rather than replacing you. You manage a single-lever **Power Control Lever (PCL)** paired with a three-position **Condition Lever** (with **no** separate propeller RPM lever), read engine torque directly in **pounds per square inch (PSI)** of torquemeter oil pressure, respect a strict **GEN 1 before GEN 2** dual-generator 28V DC electrical sequence, perform a real two-computer **Stick Shaker / Stick Pusher** preflight test, dial a manual **5.75 psid Cabin Pressurization Control System (CPCS)** across a **FL300** flight envelope, and coordinate turns through a mechanical **Aileron-Rudder Interconnect (ARI)** and Bendix/King **KFC 325** 3-axis autopilot.

The **SimWorks Studios (SWS) PC-12 Legacy** for **MSFS 2020 and MSFS 2024** (including the native MSFS 2024 CFD flight-model and walkaround update) models these systems with remarkable authenticity: separate 4-blade and 5-blade aerodynamic and acoustic profiles, Executive, Commuter, and Cargo cabin flight models with visible dynamic payloads, custom PT6A-67B ITT/torque/altitude thermodynamics (including hot starts and torque limiting), a custom **Bendix/King EFIS 50** suite with **EIS**, **CADU** voice callouts, and **Revue Thommen DC20** chronometer, working circuit breakers, functional gust lock and sunshade clickspots, custom ARI and yaw-damper physics, FIKI de-icing boots, and selectable **Working Title GNS 530/430**, **PMS50 GTN 750/650**, **TDS GTNXi 750/650**, and **Sky4Sim / SWS Tablet** configurations.

This tutorial guides you from a completely **Cold & Dark** cockpit all the way through **preflight, PT6A-67B start, Beta taxi, Stick Pusher testing, short- or standard-field takeoff, FL260–FL300 cruise, KFC 325 / KAS 297C autopilot operation, descent, stabilized approach, trailing-link landing, and shutdown**. Every step tells you **exactly what to operate on each cockpit panel** and explains **the real-world engineering behind the procedure**.

---

## 0. Before You Fly: SWS PC-12 Orientation & Hardware Setup

### Primary Airspeed Units, Torque PSI & Dynamic Engine Limits

> [!IMPORTANT]
> The PC-12/47 Airspeed Indicator reads in **Knots Indicated Airspeed (KIAS)** with a barber-pole **$V_{MO}/M_{MO}$** needle fixed at **236 KIAS** down low and decreasing above ~FL200–FL220 to protect **$M_{MO} = 0.48$**.
>
> Pay close attention to **engine torque units**: unlike many turboprops that read torque in percent (`%`) or foot-pounds (`ft-lb`), the Legacy PC-12/47 **Engine Instrument System (EIS)** displays torque in **PSI** — direct hydraulic oil pressure inside the reduction gearbox torquemeter:
> - **Takeoff Limit (5 minutes max):** **44.34 PSI** (**1,200 SHP** @ 1,700 RPM) | Max ITT **800°C**
> - **Max Continuous / Max Climb / Max Cruise:** **36.95 PSI** (**1,000 SHP** @ 1,700 RPM) | Max ITT **760°C**
> - **Dynamic Altitude Transition:** At low altitudes you are **torque-limited** (the hydropneumatic torque limiter protects the gearbox up to 44.34 PSI). Climbing through the mid-teens and flight levels in warm air, thin air reduces mass flow and you transition smoothly to being **ITT-limited (760°C)** or **$N_g$-limited (104.0%)** — expect maximum available torque to taper naturally below 36.95 PSI at FL240–FL300.

> [!TIP]
> **SimWorks Studios (SWS) PC-12 Variants, Avionics, Hardware & MSFS 2020/2024 Setup:**
> - **Four Selectable Airframes:** In the Aircraft Selection menu, SWS separates Executive and Cargo/Commuter interiors because they carry distinct weight-and-balance envelopes and flight models: **4-Bladed (Cargo/Commuter)**, **4-Bladed Executive**, **5-Bladed (Cargo/Commuter)**, and **5-Bladed Executive** (plus Air Ambulance configurations in the MSFS 2024 native edition). The **5-blade composite** (`HC-E5A-3A`) delivers shorter takeoff rolls, slightly stronger low-speed climb, quieter cabin acoustics, and brisker Beta/Reverse deceleration than the classic **4-blade aluminum** (`HC-E4A-3D`).
> - **Avionics & Tablet Options:** The default stack uses the **Working Title GNS 530W + GNS 430W** (updated to GNS v2 with MSFS EFB flight-plan import in MSFS 2024). PC users can select **PMS50 GTN 750/650** or **TDS GTNXi 750/650** plus **Sky4Sim** via the SWS Installer / addon packages or the built-in **SWS Tablet** (stowed on the shelf beneath the **Pilot Sidewall Circuit Breaker Panel** — click the shelf to unstow; press the 3rd tablet button to wake/lock the screen). Marketplace/Xbox installations default to GNS 530/430.
> - **Control Curves (Mandatory):** SWS tuned the PC-12 flight model for **strictly linear (0% sensitivity curve) flight-control axes**. Adding S-curves disrupts the custom Aileron-Rudder Interconnect (ARI) and pitch flare feel.
> - **Disable FSRealistic:** SWS officially advises **disabling FSRealistic** while flying the PC-12 — external acceleration injections conflict with the custom ground contact and yaw model, causing parked aircraft jitter or erroneous crosswind weathervaning.
> - **Condition Lever & Beta/Reverse Hardware Mapping:**
>   - *Condition Lever:* Maps cleanly to either MSFS **`Condition Lever`** or **`Mixture`** axes via custom SWS code designed to prevent accidental in-flight cutoffs.
>   - *Power Control Lever (PCL) Beta & Reverse:* Uses default MSFS throttle bindings. Bind **`Toggle Throttle Reverse Thrust`** or **`Hold Throttle Reverse Thrust`** (or calibrate a physical quadrant reverse detent) to enter Beta for taxi speed control and Reverse after touchdown. Never pull into Beta in flight.
> - **MSFS 2024 Walkaround & Clickspot Workarounds:**
>   - In the MSFS 2024 native edition, **remove all exterior covers and Static Port plugs** during walkaround! Leaving static plugs installed freezes your airspeed indicator at zero on the takeoff roll.
>   - If cockpit clickspots (such as the gust lock or GPS buttons) disappear after viewing the aircraft from far away in external camera, zoom close in on the aircraft externally and then return to the cockpit to restore the high-detail LOD.
> - **Failures & System Modeling Scope:** The base SWS PC-12 simulates **hot starts** (high ITT excursion without permanent engine destruction), working **circuit breakers**, **torque limiting**, **stick pusher/shaker**, and **pressurization/temperature alerts**, while omitting random/wear failures from the base package (reserved for a planned optional wear-and-failure expansion so online VATSIM and routine flights are never unexpectedly interrupted).

---

## Flight Profile Overview

```mermaid
flowchart LR
    A["1. Cold & Dark\nCovers, Gust Lock,\nDual-Bat, Fuel Reset"] --> B["2. PT6A-67B Start\nStarter -> 13% Ng\nGI, GEN 1 -> GEN 2"]
    B --> C["3. After Start & Taxi\nINERT SEP ON, Pusher\nTest, Beta Taxi"]
    C --> D["4. Before Takeoff\nFlaps 15, Trims Green\nCPCS & Ice Probes"]
    D --> E["5. Takeoff & Climb\n44.34 PSI -> Vr 75-80\nGear Up, YD ON"]
    E --> F["6. Climb & Cruise\n36.95 PSI / 760C ITT\nKFC 325 -> FL260-300"]
    F --> G["7. Descent & Approach\nCPCS LFE+500, 15 PSI\nGear & Flaps 15/30/40"]
    G --> H["8. Landing & Rollout\n80-90 KIAS Final\nEarly Flare, Reverse"]
    H --> I["9. Shutdown & Secure\nGI Cool-Down 1-2 Min\nGEN 2 -> GEN 1, Cutoff"]
```

---

## Phase 1: Cold & Dark — Preflight, Safety & Electrical Setup

Before energizing a dual-generator turbine aircraft, verify exterior hardware, cabin loading, and every physical lever on the pedestal.

### Step 1.1: Exterior Preflight, Exits & Weight and Balance
1. **Covers, Plugs & Chocks:** Inspect the exterior (via MSFS 2024 walkaround or exterior clickspots / **SWS Tablet**) and verify **Engine Intake Covers**, **Exhaust Covers**, **Pitot Covers**, **AoA Vane Covers**, **Static Port Plugs**, and **Wheel Chocks** are **REMOVED** (you may retain chocks until ready to taxi, but **always remove intake covers and static port plugs before engine start**).
2. **Weight, Fuel & Center of Gravity:** Open the **SWS Tablet** (left cockpit shelf) or MSFS Weight & Balance menu:
   - Keep takeoff weight within **MTOW: 10,450 lb (4,740 kg)** (Max Ramp **10,495 lb**, Max Landing **9,920 lb**, Max Zero Fuel **9,039 lb**).
   - Verify Center of Gravity lies within **12.8% to 52.9% MAC**. Note whether your CG is **> 39% MAC** — you will need that number to set pitch trim accurately before takeoff.
   - Load Jet-A fuel evenly across Left and Right wing tanks (**402 US gal / 1,521 L / ~2,704 lb usable total**, **201 US gal / ~1,352 lb per wing**). Adding passenger or cargo weight automatically renders passengers and cargo crates inside the cabin.
3. **Exits (Two-Step SWS Operation):**
   - **Forward Passenger Airstair Door:** Click the **red locking handle** to latch, then click the **center of the door** to close and lock.
   - **Aft Pallet Cargo Door (53 × 52 in):** Click the **area under the cargo door window** to close, then click the **center handle** to lock. Confirm both doors lock flush so the cabin will pressurize.

### Step 1.2: Cockpit Mechanical & Safety Lever Check
1. **Sun Shade & Gust Lock (Forward Windshield & Pilot Yoke):**
   - Click the **forward windshield** to remove the reflective sunshade, then click the **outboard glareshield pivot** on each sun visor to retract them cleanly.
   - Click **above the Pilot Yoke** to remove the **Gust Lock** (it is now held "in your hand"). **Immediately click the Gust Lock stow bracket on the Left Cockpit Wall** beside the pilot seat!
2. **Parking Brake (Lower Left Subpanel):** **SET** (pulled and locked).
3. **Landing Gear Lever (Pilot Knee Panel):** **DOWN**.
4. **Center Pedestal Levers:**
   - **Power Control Lever (PCL):** **IDLE** (against the Idle gate, *not* in Beta/Reverse).
   - **Condition Lever:** **CUT-OFF / FEATHER** (full aft).
   - **Manual Override (`MOR`) Lever:** **FULL AFT (OFF / NORMAL)** and guarded.
   - **Flap Lever:** **0° (UP)** (confirm position matches the **Flap Position Indicator** on the Pilot Panel).
   - **Trim & Flap Interrupt Switches (`TRIM INTR` / `FLAP INTR`):** **NORM** (guards closed).
5. **Aft Pedestal Emergency Levers:**
   - **`FUEL EMERG SHUT OFF` (Firewall Shutoff Paddle):** **DOWN / OPEN** (stowed, not pulled).
   - **`ECS EMERG SHUT OFF` Paddle:** **DOWN / NORMAL** (stowed).
6. **Oxygen Lever (Pilot Knee Panel, Lower Right):** **ON** (verify adequate oxygen quantity for crew and passengers).
7. **Circuit Breakers (Pilot & First Officer Sidewall Panels):** Scan both left and right sidewall panels — confirm all breakers are **IN**.

> [!WARNING]
> **Always Stow the SWS Gust Lock & Verify the MOR Lever:**
> - In the SWS PC-12, failing to click the left-wall stow bracket leaves the gust lock "in hand," meaning an accidental click near the yoke in flight can re-insert the lock and jam all flight controls.
> - On the real PT6A-67B, the **Manual Override (`MOR`) Lever** physically bypasses the pneumatic fuel-metering governor ($P_y$ bellows) inside the Fuel Control Unit (FCU) and **disables the torque limiter**. It must remain **FULL AFT** for all normal starts and flights; leaving it cracked forward dumps unscheduled raw fuel into a slow-turning core and causes an instant, catastrophic hot start.

### Step 1.3: Electrical Power-Up & Overhead Initialization
1. **Overhead Panel Pre-Check:** Confirm **Starter OFF**, **Ignition AUTO**, **GEN 1 OFF**, **GEN 2 OFF**, **AVIONICS 1 & 2 OFF**, **NON-ESSENTIAL BUS AUTO**, **Cabin/Cockpit ECS OFF**, **All De-Ice OFF**, **External Lights OFF**, and **LH & RH Fuel Boost Pumps AUTO**.
2. **Master Power Switch (Overhead Panel, Red Guard):** **ON** (guard closed).
3. **Battery Switches (`BAT 1` and `BAT 2`, Overhead Panel):** **ON**.
   - Check the overhead battery ammeter/voltmeter indicators: verify **≥ 24.0 V** on both 24V / 42 Ah lead-acid batteries (negative amps indicate discharge; positive amps indicate charging once generators come online). Never attempt a battery start below **23.5–24.0 V**.
4. **Emergency Power Supply (`EPS`, Pilot Knee Panel):**
   - Move switch briefly to **TEST**: verify the green **`BAT TEST`** lamp illuminates after a few seconds (confirming the dedicated 5 Ah standby-attitude battery is healthy).
   - Set switch to **ARMED** (amber `EPS ON` lamp remains extinguished while main buses are powered).
5. **CAWS & Lamp Test (Overhead Panel):**
   - Press and hold **`LAMP TEST`** (top-left of Overhead Panel): confirm all 45 active windows on the **Central Advisory Display Unit (CADU)**, Master `WARNING` / `CAUTION` pushbuttons, overhead bus lamps, flap indicator lamp, and three green landing gear lights illuminate.
   - Press **`FIRE TEST`** (Overhead Panel): verify red **`ENG FIRE`** annunciation on CADU and *"Fire, Fire, Fire"* warning circuit check. *(Note: On the ground with engine off, most CAWS voice callouts are suppressed to prevent nuisance audio; full voice callouts automatically activate 60 seconds after the engine passes 50% $N_g$.)*
6. **EIS Fuel & Boost Pump Pre-Start Check:**
   - Observe the **Engine Instrument System (EIS)** on the Center Panel: confirm `FUEL QTY` analog bar graphs match your planned load.
   - Press **`FUEL RESET`** at the bottom of the EIS after any refueling so the digital fuel totalizer (`FUEL` lbs/kg and `FUEL USED`) synchronizes with the physical tanks.
   - Briefly toggle **LH & RH Fuel Boost Pumps** (Overhead Panel) from `AUTO` to **`ON`**: confirm `L FUEL PUMP` and `R FUEL PUMP` green advisories illuminate and `FUEL PRESS` amber caution extinguishes (pressure > **3.5 psi**). Return both pumps to **`AUTO`**.
7. **Inertial Separator (`INERT SEP`, Overhead Panel — De-Ice Section):** **OPEN / ON** (verify green advisory or switch state — **mandatory** on the ground to shield the axial compressor from tarmac FOD, gravel, dust, and moisture).
8. **External Lights (Overhead Panel):** **NAV** ON and **BEACON** ON to alert ramp personnel prior to engine start.

> [!NOTE]
> **Why It Matters — The Dual-Generator 28V DC Architecture & Non-Essential Bus:**
> Unlike older singles with a single alternator, Pilatus engineered the PC-12/47 for commercial single-engine IFR (SEIFR) with jet-like electrical redundancy:
> - **GEN 1 (300 A Starter-Generator)** is the primary powerhouse, feeding the `GEN 1 BUS`, `BATTERY BUS` (via the `BUS TIE` relay, which trips above 220 A), `AVIONICS 2 BUS`, `NON-ESSENTIAL BUS`, and charging `BAT 1`.
> - **GEN 2 (115 A)** is a dedicated secondary generator powering the `GEN 2 BUS` and charging `BAT 2`. If GEN 1 fails in flight, the `NON-ESSENTIAL BUS` **automatically sheds** and the `GEN 2 TIE` relay closes (trips above 145 A) so GEN 2 powers all essential flight instruments.
> - **Total Battery Endurance:** If both generators fail, shedding loads below **60 A** yields **40 minutes** of essential power, and below **50 A** yields **60 minutes**, backed up independently by the 5 Ah `EPS` battery driving the standby attitude gyro.

---

## Phase 2: Engine Start (PT6A-67B)

The PT6A-67B is a reverse-flow, free-turbine engine: intake air enters a cowling duct, flows aft to the rear of the engine near the firewall, is compressed forward through four axial stages and one centrifugal impeller, reverses into the annular combustor, turns the **gas generator turbine ($N_g$)** (100% = **37,468 RPM**), and then expands across an independent two-stage **power turbine ($N_p$)** (100% = **29,894 RPM**, geared down to **1,700 RPM** at the prop) before exhausting through twin forward stacks right behind the spinner.

### Step 2.1: Start Sequence (Dry Motoring to Ground Idle)
1. **Propeller Area:** Visually confirm **CLEAR PROP**.
2. **Power Control Lever (PCL):** Confirm **IDLE**.
3. **Condition Lever:** Confirm **CUT-OFF / FEATHER**.
4. **ECS / Air Conditioning (Overhead Panel):** Confirm **OFF** (prevents bleed-air extraction from starving the turbine of cooling air during start).
5. **Ignition Switch (Overhead Panel):** Confirm **`AUTO`** (igniters fire automatically when starter engages and de-energize when starter cuts out).
6. **Starter Switch (Overhead Panel):** Press **`STARTER`** momentarily (the start cycle latches automatically; you do not need to hold the switch).
   - Monitor **$N_g$** on the **EIS**: verify smooth acceleration, battery voltage dip remains healthy, and oil pressure begins to rise.
   - Wait until **$N_g$ reaches at least 13%** (ideally **13–15% $N_g$**, stabilized or briskly rising).
7. **Introduce Fuel:** Smoothly move the **Condition Lever** from `CUT-OFF / FEATHER` to **`GROUND IDLE`**.
   - **Watch ITT like a hawk!** Light-off should occur within **10 seconds** (typically 2–5 seconds).
   - **Starting ITT Limit:** **1,000°C maximum for 5 seconds** (normal cool start peaks around **650–780°C** and falls back to **~500–620°C**).
   - Watch **$N_p$ (Propeller RPM)** begin turning smoothly as the blades unfeather from oil pressure build-up.
8. **Starter Cutout & Stabilization:**
   - At **~50% $N_g$**, the starter-generator automatically disengages from starter mode and ignition cuts out.
   - Allow the engine to stabilize at **Ground Idle**:
     - **$N_g$:** **~62–65%** (POH minimum idle range 50.7–61.4%+)
     - **ITT:** **≤ 750°C** (typically 520–620°C)
     - **Oil Pressure:** Rising into **90–135 PSI** (up to 200 PSI transient permissible for 20 sec on cold starts; must be ≥ 60 PSI minimum)
     - **Oil Temperature:** Rising toward **≥ 10°C** before high power (minimum **-40°C** for start).

> [!CAUTION]
> **Hot Start & Hung Start Abort Criteria (SWS Models Hot Starts!):**
> Immediately pull the **Condition Lever to `CUT-OFF / FEATHER`** (and hold starter motoring for 15–20 seconds to flush unburned Jet-A and cool the hot section) if ANY of the following occur:
> - **ITT accelerates rapidly toward 1,000°C** (or exceeds **1,000°C** for more than **5 seconds**).
> - **No light-off (no ITT rise)** within **10 seconds** of moving the Condition Lever to `GROUND IDLE`.
> - **$N_g$ stagnates** below **50%** with climbing ITT (hung start).
> - **No oil pressure indication** within 10–15 seconds of stabilization.
>
> *Starter Duty Cycle Protection:* Respect starter cooling pauses (**30 seconds ON, 60 seconds OFF**; after 3 consecutive start cycles, allow **30 minutes** cool-down) so you don't cook the 300 A starter-generator windings.

---

## Phase 3: After Start, Systems Checks & Taxi

### Step 3.1: Bringing Generators, Avionics & ECS Online (Strict Sequence!)
1. **GEN 1 Switch (Overhead Panel):** **ON FIRST!**
   - Verify on the **EIS** that **GEN 1** voltage rises to **~28.0–28.5 V**, `GEN 1 OFF` amber CAWS extinguishes, and `BAT 1` ammeter swings **positive** (charging).
2. **GEN 2 Switch (Overhead Panel):** **ON SECOND!**
   - Verify **GEN 2** voltage rises to **~28.0–28.5 V**, `GEN 2 OFF` amber CAWS extinguishes, and `BAT 2` ammeter swings **positive**.
3. **Avionics Buses (`AVIONICS 1` & `AVIONICS 2`, Overhead Panel):** **ON**.
   - Allow **EFIS 50** (EADI & EHSI), **AHRS 1/2**, **GNS 530/430** (or **GTN 750/650**), **KMC 321** autopilot controller, and **KAS 297C** altitude preselector to initialize.
   - Verify **AHRS** alignment completes and flags clear on EADI/EHSI.
4. **EIS `FUEL RESET`:** Press once more if not already reset after refueling — verify `FUEL USED` reads `0` and `FUEL REM` matches total usable fuel.
5. **Environmental Control System (`ECS`, Overhead Panel):**
   - Set **Cabin/Cockpit Bleed / ECS Mode** to **`AUTO`** and select desired cockpit/cabin temperature (SWS models realistic cabin volume heating/cooling and open-door thermal loss).
   - Set **Passenger Signs** (`NO SMOKING` / `FASTEN SEAT BELTS`) **ON** as required.
6. **Altimeters & Avionics Setup:**
   - Set local QNH/altimeter on the **AM-250** primary altimeter (Pilot Panel) and **Standby Altimeter** (Pilot Knee Panel).
   - Load your flight plan into the **GNS 530W / GTN 750**, set initial departure heading bug on the **EHSI**, and dial initial cleared altitude on the **KAS 297C** Altitude Preselector.
   - Verify **Transponder** set to **ALT / STBY** with assigned squawk.

> [!WARNING]
> **NEVER Turn GEN 2 ON Before GEN 1 (or Turn GEN 1 OFF Before GEN 2)!**
> Generator 2 is rated at only **115 A**, whereas Generator 1 is rated at **300 A**. If you bring **GEN 2** online first while all aircraft systems and depleted starter batteries are demanding power, the load immediately exceeds **115 A** — GEN 2 voltage progressively sags and the batteries discharge instead of charging. Remember the rule: **GEN 1 ON FIRST, GEN 1 OFF LAST**.

### Step 3.2: Mandatory Preflight Stick Shaker / Stick Pusher Test
You will notice the amber **`PUSHER`** caution remains illuminated on the **CADU** until you complete the ground self-test. **Do not skip this** — both in the real PC-12/47 and in the SWS PC-12, the stall-protection computers require a verified preflight test before every flight.

1. **Parking Brake:** Verify firmly **SET** and area ahead clear.
2. **Flaps (Center Pedestal):** Select **15°** (confirm 15° on the Pilot Panel Flap Indicator).
3. **Power Control Lever (PCL):** Smoothly advance power until EIS torque reads **≥ 5 PSI** (this closes a throttle-quadrant microswitch enabling the pusher test circuit).
4. **Initiate Test (`PUSHER TEST`, Overhead Panel):** Press and **HOLD** the **`PUSHER TEST`** pushbutton.
5. **Verify Two Shakes & One Push:**
   - Feel/observe **Stick Shake #1** (Stall Warning Computer 1), followed by **Stick Shake #2** (Stall Warning Computer 2).
   - Immediately afterward, verify the **Stick Pusher** firmly drives the control yoke **full forward**.
6. **Test Pusher Interrupt (`PUSHER INTR` / `AP DISC` on Pilot Yoke):**
   - Press and **HOLD** the **`PUSHER INTR`** button on the yoke while pulling aft — verify the shaker and pusher disengage immediately and you have free elevator control.
7. **Verify Fault-Detection Logic:**
   - Release the overhead **`PUSHER TEST`** switch while **continuing to hold `PUSHER INTR`** on the yoke: confirm the amber **`PUSHER`** CAWS caution illuminates (proving the computer can detect a stuck interrupt switch).
   - Release **`PUSHER INTR`**: confirm the amber **`PUSHER`** CAWS caution **extinguishes**!
8. **Return PCL to IDLE** (and leave **Flaps at 15°** for normal takeoff, or retract to 0° if taxiing on loose gravel/mud to protect flap tracks).

> [!NOTE]
> **Why It Matters — T-Tail Deep Stall Physics & Published "Stall" Speeds:**
> The PC-12's towering 14-foot **T-tail** keeps the horizontal stabilizer safely clear of gravel, stones, and mud on rough strips — but if the high-lift wing ever entered a full aerodynamic stall, its turbulent wake could blanket the high elevator and lock the airplane into an unrecoverable deep stall. Pilatus solved this with **dual outboard wingtip AoA vanes** and a powerful **Stick Pusher** that physically pushes the nose down *before* the wing reaches critical angle of attack. Consequently, **every published PC-12 stall speed is actually a Stick Pusher activation speed**, not a true wing stall!

### Step 3.3: Taxiing in Beta & Trailing-Link Steering
1. **Taxi Lights (Overhead Panel):** **TAXI** ON (keep **LANDING** and **STROBE** OFF on the ramp).
2. **Inertial Separator (`INERT SEP`):** Confirm **OPEN / ON**.
3. **Condition Lever:** Confirm **`GROUND IDLE`** (keeps idle thrust low so you don't ride the brakes).
4. **Parking Brake:** **RELEASE** (test toe brakes immediately as you begin rolling).
5. **Speed Control via Beta Range:**
   - Even at `GROUND IDLE`, a 1,200 SHP PT6A-67B generates enough residual flat-pitch thrust to accelerate a light PC-12 past 20 knots on level asphalt.
   - Instead of riding and overheating the wheel brakes, gently retard the **PCL aft of the Idle gate into the Beta range** to flatten blade pitch toward zero (or slightly negative) thrust, modulating taxi speed smoothly at **10–15 knots** (5–8 knots in tight turns).
   - On loose gravel or unpaved strips, **avoid aggressive Reverse** during taxi to keep stones from being sucked backward into the propeller tips.
6. **Nosewheel Steering (SWS Custom Model):**
   - SWS simulates the PC-12's spring-linked nosewheel steering with **free-castering when differential braking is applied**. Smooth rudder pedal input turns the nosewheel up to normal steering authority; adding a dab of inside toe brake lets you pivot tightly on narrow bush ramps.
7. **Taxi Instrument Check:** During the first left and right turns, confirm the **EHSI** heading rotates smoothly, slip/skid ball deflects cleanly, and **EADI** stays upright.

---

## Phase 4: Before Takeoff & Line-Up Checks

Stop at the runway hold-short line, set the parking brake if desired, and complete the pre-departure configuration cleanly.

### Step 4.1: Flight Controls, Trims & Pressurization (`CPCS`)
1. **Flight Controls:** Check **FREE & CORRECT** full deflection across pitch, roll, and yaw.
   - *SWS ARI Visual Check:* As you turn the yoke left and right, watch the rudder pedals move smoothly in the same direction — that is the **Aileron-Rudder Interconnect (ARI)** operating at its **1:1 low-speed ratio**!
2. **Triple Trim Indicators (Forward Center Pedestal):**
   - **Pitch (Stabilizer) Trim:** Set inside the **green takeoff band** (between the green rectangle and green diamond). **If CG > 39% MAC**, set pitch trim specifically to the **green diamond** (further nose-down to prevent premature pitch-up on rotation). Confirm red **`STAB TRIM`** CAWS is **EXTINGUISHED** *(on the ground, an out-of-band stabilizer trim triggers a red `STAB TRIM` warning + "Warning, Trim" callout after 60 seconds)*.
   - **Rudder Trim:** Set in the **green takeoff band** (slightly nose-right to pre-counter left-turning torque/P-factor). Adjust slightly **more right** for a **left crosswind**, or slightly **more left** for a **right crosswind**.
   - **Aileron Trim:** **CENTERED** (green band).
3. **Flaps (Center Pedestal):**
   - **Standard Takeoff:** **15°** (verified on Pilot Panel Flap Indicator).
   - **Short / Soft-Field Takeoff:** **30°** (note **20 kt** max demonstrated crosswind limit for Flaps 30°).
4. **Cabin Pressurization Control System (`CPCS`, First Officer Knee Panel):**
   - **`CABIN PRESS` Mode Switch:** Confirm **`AUTO`** (and `DUMP` guarded **NORMAL**).
   - **Cabin Altitude Selector Dial:** Set outer scale to **Planned Cruise Altitude + 500 to 1,000 ft** (e.g., for FL280, dial **28,500–29,000 ft**; confirm inner cabin altitude scale stays ≤ 10,000 ft).
   - **Cabin Rate Knob:** Set to the **1 o'clock / index mark** (~500 fpm cabin climb rate).
5. **Ice Protection & Probes (Overhead Panel):**
   - **`PROBES` (Pitot 1, Pitot 2, Static, AoA Heat):** **ON** (mandatory prior to every takeoff; leaving `PROBES` OFF triggers an `AOA DE ICE` caution after 3 minutes).
   - **Windshield Heat (LH & RH):** **`LIGHT`** if OAT ≤ 5°C or visible moisture (avoid `HEAVY` while stationary on the ground).
   - **Propeller De-Ice:** **ON** if icing conditions exist on departure.
   - **Inertial Separator (`INERT SEP`):** Confirm **OPEN / ON** for takeoff.
6. **Autopilot & Flight Director (`KMC 321` Glareshield & `KAS 297C` Pilot Panel):**
   - **Yaw Damper (`YD`):** Confirm **OFF** for takeoff!
   - **Autopilot (`AP`):** Confirm **OFF**; you may pre-arm **Flight Director (`FD`)** with **`HDG`** (runway heading) and **`ALT ARM`** on the **KAS 297C** if desired.
   - Verify **EIS** engine gauges are all green: **Oil Temp ≥ 10°C**, **Oil Press 90–135 PSI**, **Fuel Balanced** (within 2 LCD segments), and **CADU** clear of all red/amber warnings (`PASS DOOR`, `CAR DOOR`, `STAB TRIM`, `PUSHER`, `GEN 1/2 OFF` all extinguished).

### Step 4.2: Taking the Runway (Line-Up)
1. **Condition Lever (Center Pedestal):** Move smoothly from `GROUND IDLE` to **`FLIGHT IDLE`**.
   - *Verify:* $N_g$ rises to **~66–70%**, guaranteeing crisp engine acceleration and full bleed air for cabin pressurization immediately upon liftoff.
2. **Exterior Lights (Overhead Panel):**
   - **STROBE:** **ON**.
   - **LANDING:** **ON** (and **RECOG** steady or pulse as desired).
   - **TAXI:** **OFF** (or leave ON until gear retraction).
3. **Transponder:** **ALT / ON**.
4. **Brake Check & Alignment:** Align straight with the runway centerline, verify heading on **EHSI** matches runway magnetic heading, and keep feet clear of toe brakes once rolling.

---

## Phase 5: Takeoff & Initial Climb

### Step 5.1: Takeoff Roll, Torque Setting & Rotation
1. **Advance Power Smoothly:** Hold brakes briefly (optional for short fields) or roll smoothly and advance the **Power Control Lever (PCL)** forward steadily over 3–4 seconds to **Takeoff Power**:
   - **Target Torque:** **44.34 PSI** (**1,200 SHP**, **5-minute maximum** — *never exceed 44.34 PSI steady or 800°C ITT; on hot/high airfields you will hit **800°C ITT** before 44.34 PSI, so stop advancing the PCL at **800°C ITT***).
   - **Propeller RPM ($N_p$):** Stabilizes automatically at **1,700 RPM** (±30 RPM).
   - **$N_g$:** ≤ **104.0%**.
   - *Monitor EIS:* Confirm "Torque set, ITT green, Oil Press 90–135 PSI, Airspeed alive!" (If airspeed stays at zero in MSFS 2024, **ABORT IMMEDIATELY** — static port plugs are still installed!)
2. **Directional Control (Important SWS / PC-12 Nuance!):**
   - At the start of the roll, 1,200 SHP of torque and spiraling slipstream pull the nose strongly **LEFT** — hold firm **right rudder** to track centerline.
   - As airspeed builds above **50–60 KIAS**, the vertical fin and pre-set right rudder trim gain aerodynamic authority: **progressively relax right rudder**, and near rotation speed you may actually need a light touch of **left rudder** depending on crosswind!
3. **Rotation ($V_R$):**
   - **Flaps 15° (Standard):** Rotate smoothly at **75–80 KIAS** (75 KIAS light, 78–80 KIAS near MTOW) to **~8–10° nose-up**.
   - **Flaps 30° (Short Field):** Rotate at **70–75 KIAS** to clear obstacles cleanly.
   - Respect the long aft fuselage — smooth back pressure avoids a tail strike.

### Step 5.2: Initial Climb, Clean-Up & Transition to Climb Power
1. **Positive Rate of Climb:** Verify positive VSI and altimeter climb, then select **Landing Gear UP** (Pilot Knee Panel, well below $V_{LO} = 177\text{ KIAS}$). Verify all three green lights extinguish.
2. **Yaw Damper (`YD`):** Engage **`YD` ON** on the **KMC 321** glareshield immediately after gear retraction!
3. **Accelerate & Retract Flaps:**
   - Climbing safely past **400 ft AGL** and **≥ 100 KIAS** (or ≥ 90 KIAS from Flaps 30° → 15°, then ≥ 100 KIAS from 15° → 0°), retract **Flaps to 0° (UP)**.
   - Trim nose-down smoothly as the Fowler flaps retract and airspeed builds.
4. **Set Maximum Continuous / Climb Power (Before 5-Minute Limit Expires!):**
   - Smoothly retard the **PCL** from **44.34 PSI** to **36.95 PSI** (**1,000 SHP**) or **760°C ITT** (whichever is reached first).
   - Confirm **$N_p$ = 1,700 RPM**, **$N_g$ ≤ 104.0%**, **Oil Temp 10–105°C**, **Oil Press 90–135 PSI**.
5. **Climb Airspeed Schedule:**
   - **Best Angle ($V_X$):** **110 KIAS** (obstacle clearance).
   - **Best Rate ($V_Y$):** **120 KIAS** below 10,000 ft → **115 KIAS** at 15,000 ft → **110 KIAS** at ≥ 20,000 ft.
   - **Standard Cruise Climb:** **130–140 KIAS** (preferred line-pilot climb for forward visibility and brisk groundspeed; gradually pitch back to **120 KIAS** above FL200 as air thins).
6. **Clean-Air Checks (Passing 1,000–3,000 ft AGL / Clear of Visible Moisture):**
   - **Inertial Separator (`INERT SEP`):** Close (**OFF**) once clear of dust, precipitation, and visible moisture with OAT above icing range — watch ITT drop **~10–15°C** and available torque jump **~2–4 PSI**!
   - **Landing / Taxi Lights:** **OFF** passing 10,000 ft MSL (or after climb established).
   - **Pressurization Check:** Verify **CPCS** differential pressure is climbing smoothly toward **5.75 psid** max and cabin altitude is climbing smoothly (~500 fpm) well below 10,000 ft.

> [!NOTE]
> **Why It Matters — Turning the Yaw Damper ON Right After Gear Up:**
> Without the Yaw Damper, the PC-12's huge 105-inch propeller and high-aspect-ratio wing produce lively yaw coupling with every power change and roll input. SWS accurately models this real-world behavior: you keep `YD` **OFF** on the runway so it never fights your crosswind/torque rudder inputs, then click **`YD` ON** as soon as the gear is tucked away so the aircraft tracks rails-straight through climb and cruise.

---

## Phase 6: Climb, Cruise, Fuel/Ice Management & Autopilot (KFC 325)

### Step 6.1: Climbing Through the Transition Altitude & Managing ITT
1. **Altimeter Standard:** Passing Transition Altitude (**18,000 ft** in North America, local TA in Europe), press **`STD`** / dial **29.92 inHg (1013 hPa)** on the **AM-250** and **Standby Altimeter**.
2. **Watch the Torque-to-ITT Crossover:**
   - Below ~14,000–17,000 ft (depending on OAT), the PT6A-67B easily sustains **36.95 PSI** torque with ITT comfortably below 760°C — the magic of a 1,605-SHP core flat-rated to 1,000 SHP continuous.
   - Above ~18,000 ft, thinner air causes **ITT to creep up to 760°C** while torque gradually rolls back (typically **~26–32 PSI** in the mid-20s and **~20–24 PSI** at FL280–FL300). **Never push past 760°C ITT** in climb or cruise; nudge the PCL slightly aft as needed to hold **740–760°C ITT**.
3. **Pressurization Verification (FL240–FL300):**
   - At **5.75 psid** maximum normal differential, the PC-12/47 holds a **sea-level cabin up to ~13,200 ft** and a **~10,000 ft cabin at FL300**.
   - Check the **CPCS** gauge on the First Officer Knee Panel periodically: confirm differential pressure stays **≤ 5.75 psid** (safety relief activates around 6.0–6.35 psid; red `CAB PRESS` warning sounds above 6.35 psid or if cabin altitude exceeds **10,700 ft**).

### Step 6.2: Level-Off & Cruise Power Schedules
Once level at your cruising flight level (optimal PC-12/47 cruise is **FL240–FL280** for speed/comfort, up to **FL300** for range or weather clearance):
1. **Allow Airspeed to Accelerate:** Keep climb power set for 2–3 minutes after level-off until indicated airspeed stabilizes.
2. **Set Cruise Power (PCL):**
   - **High-Speed Cruise:** **36.95 PSI** torque or **760°C ITT** max (typically **730–750°C ITT** for extended hot-section life) — yields **~260–269 KTAS** at FL200–FL250, burning **~380–420 lb/hr (~57–63 US gph)**.
   - **Normal Economy Cruise (FL260–FL280):** **~24–28 PSI** torque / **~700–730°C ITT** — yields **~245–258 KTAS**, burning **~320–360 lb/hr (~48–54 US gph)**.
   - **Long-Range Cruise (FL280–FL300):** **~18–22 PSI** torque / **~660–700°C ITT** — yields **~220–235 KTAS**, stretching range past **1,500–1,800 NM** with NBAA reserves.
   - **Speed Limit Check:** Always keep IAS safely below the barber pole (**236 KIAS / M0.48**).

### Step 6.3: Fuel Symmetry & FIKI Icing Operations
1. **Automatic Fuel Balancing:**
   - Leave overhead **LH & RH Fuel Boost Pumps** in **`AUTO`**. Whenever wing tank quantities diverge by **> 10.5 US gal**, the pump in the fuller wing automatically energizes (`L FUEL PUMP` or `R FUEL PUMP` green advisory) to drive fuel preferentially from the heavier wing.
   - **EIS Cross-Check:** Left and right fuel bar graphs should remain within **2 LCD segments**. If you ever spot a **3-segment split**, manually switch the boost pump for the **higher-quantity tank** to **`ON`** until balanced, then return to `AUTO`.
   - Monitor for `L FUEL LOW` / `R FUEL LOW` (**≤ 20 US gal / 75 L** per wing).
2. **Flight Into Known Icing (FIKI) Procedure:**
   - **Before entering visible moisture at OAT ≤ +5°C (or SAT ≤ 0°C):**
     1. **`INERT SEP`:** **OPEN / ON** (accept the ~10–15°C ITT rise; reduce PCL slightly if near 760°C).
     2. **`PROBES` (Pitot/Static/AoA Heat):** Confirm **ON**.
     3. **`PROP DE ICE`:** **ON**.
     4. **LH & RH `WSHLD HEAT`:** **`LIGHT`** (upgrade to **`HEAVY`** in moderate/heavy icing).
   - **Wing & Horizontal Stabilizer Pneumatic De-Ice Boots:**
     - Select **`1 MIN`** (moderate/heavy icing) or **`3 MIN`** (light icing) once trace ice accumulates (~¼ inch). Verify green **`DE ICE BOOTS`** advisory pulses cleanly during each inflation cycle.
   - **Notice `PUSHER ICE MODE`!** Activating airframe ice protection puts the stall-protection computers into **`PUSHER ICE MODE`** (amber CAWS advisory), raising stick-shaker and stick-pusher activation speeds by **10–15 KIAS**. Maintain **≥ 130 KIAS** clean in icing (or **≥ 108–115 KIAS** with Flaps 15° on approach).

### Step 6.4: Operating the Bendix/King KFC 325 + KAS 297C + EFIS 50
The Legacy PC-12/47 uses the classic three-box Bendix/King digital AFCS:
- **Glareshield (`KMC 321` Mode Controller):** Selects lateral/vertical modes and engages `AP` / `YD`.
- **Pilot Panel (`KAS 297C` Altitude / VS Preselector):** Sets target altitude (`ALT`), vertical speed (`VS`), and **`ARM`** button.
- **Pilot Knee Panel (`CP467` EFIS Control Panel):** Selects active navigation source (`NAV` / `GPS` via GPS CDI button, heading bug, course needle, bearing pointers, and EHSI ARC/MAP/ROSE format).

**Step-by-Step Autopilot Workflow:**
1. **Verify Navigation Source:** On the **GNS 530W** (or **GTN 750**), confirm **CDI** is set to **`GPS`** (magenta needle on EHSI) for RNAV routes, or **`VLOC`** (green needle on EHSI) for VOR/ILS.
2. **Engage Autopilot & Yaw Damper:** Press **`AP`** on the **KMC 321** (automatically engages `YD` if not already on, and displays active modes on top of the **EADI**).
3. **Lateral Modes:**
   - **`HDG`:** Tracks the EHSI heading bug.
   - **`NAV`:** Tracks active GPS leg or tuned VOR radial. *(SWS Note: On tight intercepts, the KFC 325 may briefly overshoot and smoothly recapture the course — intercept at ≤ 30° for crispest tracking.)*
   - **`HALF BANK`:** Limits roll bank angle to ~12–15° — use above **FL200** for smoother passenger comfort and better high-altitude turn performance.
   - **`APR`:** Arms and captures Localizer + Glideslope (ILS) or LPV glidepath (with GTN/GNS WAAS).
4. **Vertical Modes (Climb & Descent):**
   - Dial your target altitude on the **KAS 297C** and press **`ARM`** (confirm `ALT ARM` annunciated).
   - **Best Climb Mode — `IAS`:** Press **`IAS`** on the **KMC 321** to hold your current indicated airspeed (e.g., **130 KIAS** down low, **120 KIAS** up high). Pitch automatically adjusts as air density changes, preventing an accidental low-speed stall in thin air!
   - **Controlled Descent Mode — `VS`:** Dial your lower altitude on the **KAS 297C**, press **`ARM`**, press **`VS`** on the **KMC 321**, and roll the **KAS 297C VS selector** (or KMC 321 pitch rocker) to **-1,200 to -1,500 fpm** while reducing the PCL so airspeed stays safely below $V_{MO}$.
   - **Disconnect:** Press the **Red `AP DISC` button** on the control yoke (or `AP` on KMC 321) — remember that pressing `AP` on the KMC 321 leaves `YD` engaged unless you explicitly turn `YD` off on final!

> [!CAUTION]
> **Emergency Awareness — Manual Override (`MOR`) Lever Rules (In-Flight FCU Failure Only):**
> If a hydropneumatic FCU pneumatic line ($P_y$ / CDP bellows) ever ruptures in flight, the engine rolls back to Flight Idle regardless of PCL position. Only then is the **MOR Lever** used:
> 1. Pull **PCL** to **IDLE** first (mandatory!).
> 2. Slowly advance the **MOR Lever** while staring continuously at **ITT (≤ 760°C)** and **Torque (≤ 36.95 PSI)** — **the torque limiter and automatic acceleration schedule are completely bypassed!**
> 3. **NEVER taxi with the MOR lever:** On landing rollout, as forward ram airflow drops, $N_g$ decays and ITT climbs rapidly — as soon as you are safely on the runway, shut the engine down with the **Condition Lever (`CUT-OFF`)**!

---

## Phase 7: Descent & Approach

### Step 7.1: Top-of-Descent (TOD) & Pressurization Planning
1. **Calculate TOD:** For a comfortable **1,500 fpm** descent at **~230–250 KTAS** (~4 NM/min), use the **3:1 rule plus 10–15 NM for deceleration**:
   $$\text{TOD Distance (NM)} \approx \frac{\text{Altitude to Lose (ft)}}{1{,}000} \times 3 + 10$$
   *(Example: Descending from FL280 to 3,000 ft = 25,000 ft to lose → $25 \times 3 + 10 = 85\text{ NM}$ prior to your fix/threshold.)*
2. **Pre-Descent Pressurization (`CPCS`, First Officer Knee Panel):**
   - Dial the **Cabin Altitude Selector** to **Landing Field Elevation (LFE) + 500 ft**! *(Setting LFE + 500 ft ensures the cabin smoothly reaches ambient pressure ~1,000 ft above the runway so the outflow valve opens gently without popping passengers' ears on touchdown.)*
   - Set **Rate Knob** to the **1 o'clock / index mark** (~300 fpm cabin descent).
3. **Initiate Descent:**
   - Dial cleared lower altitude on the **KAS 297C** and press **`ARM`**.
   - Select **`VS`** (**-1,200 to -1,500 fpm**) and smoothly reduce the **PCL** to **~18–22 PSI** torque (adjusting power to hold **210–225 KIAS**, comfortably below $V_{MO} = 236\text{ KIAS}$ and **≤ 158 KIAS** if encountering turbulence).
   - Keep **Condition Lever** firmly in **`FLIGHT IDLE`** — **never** pull to `GROUND IDLE` in flight (doing so starves ECS bleed air and depressurizes the cabin!).
4. **Passing Transition Level & 10,000 ft MSL:**
   - Set destination QNH/altimeter on the **AM-250** and **Standby Altimeter**.
   - **Exterior Lights:** **LANDING / RECOG** **ON** passing 10,000 ft.
   - **Passenger Signs:** Confirm **FASTEN SEAT BELTS** ON.
   - **Ice / Inertial Separator Check:** Turn **`INERT SEP` ON** before descending into clouds/moisture or prior to entering the terminal area (always ON for landing).

### Step 7.2: Energy Management & The Golden Approach Rules of Thumb
The PC-12/47 is famously slippery clean, yet transforms into a docile STOL machine once configured. Use Pilatus and SWS's proven **torque-to-speed rules of thumb** to stay ahead of the airplane:
- **Level & Clean (0° Flaps, Gear Up):** **15 PSI torque ≈ 150 KIAS**.
- **Level with Flaps 15°, Gear Up:** **20 PSI torque ≈ 150 KIAS**.
- **The 150-Knot Magic Trick:** Right around **150 KIAS**, the **nose-down pitching moment of extending the landing gear** almost perfectly cancels the **nose-up ballooning of extending Flaps 15°** — lowering Gear and Flaps 15° together keeps your pitch attitude virtually motionless!
- **Rudder Trim for Approach:** As torque drops from cruise down to approach power (~9–12 PSI), dial **Rudder Trim one mark LEFT of the green takeoff band** (then fine-tune for crosswind) so the slip ball sits dead center once you turn the Yaw Damper off.

### Approach & Pattern Configuration Table

| Flight Segment | Flap Setting | Landing Gear | Target Torque (PSI) | Target Airspeed (KIAS) | Max Demo Crosswind | Key Actions |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Terminal / Downwind (Clean)** | `0°` | UP | `15 PSI` | `150 KIAS` | `30 kt` | Level flight; `INERT SEP` ON; verify `CPCS` = LFE + 500 ft |
| **Base / 3 NM Before FAF** | `15°` (≤ 163 KIAS) | UP → DOWN (≤ 177 KIAS) | `15–20 PSI` (level) / `9–10 PSI` (desc) | `120–140 KIAS` | `25 kt` | Drop Gear + Flaps 15° near 150 KIAS; verify **3 Green** |
| **Final — Flaps 15° (ILS / Gusty / Ice)** | `15°` | DOWN (3 Green) | `9–10 PSI` | `110–120 KIAS` | `25 kt` | 500 fpm descent; min **108–115 KIAS** in `PUSHER ICE MODE` |
| **Final — Flaps 30° (Windy / Standard)** | `30°` (≤ 130 KIAS) | DOWN (3 Green) | `9–10 PSI` | `95–105 KIAS` | `20 kt` | 500 fpm descent; trim nose-up smoothly as speed settles |
| **Final — Flaps 40° (Normal / Short Field)** | `40°` (≤ 130 KIAS) | DOWN (3 Green) | `9–10 PSI` | `80–90 KIAS` | `15 kt` *(landing only)* | 500 fpm descent; cross threshold **80–85 KIAS** |
| **Short Final / Threshold** | `15° / 30° / 40°` | DOWN (3 Green) | `9–10 PSI` → `IDLE` | `V_REF` → `V_REF - 10` | Per flap setting | **`AP` & `YD` OFF** by 200–500 ft AGL; anticipate nose-down sight picture |

### Step 7.3: Before Landing Checklist (Complete by Final Approach Fix / Base)
1. **Condition Lever:** Confirm **`FLIGHT IDLE`**.
2. **Inertial Separator (`INERT SEP`):** Confirm **OPEN / ON**.
3. **Landing Gear:** **DOWN — 3 GREEN** (and red `GEAR` warning extinguished).
4. **Flaps:** Selected for wind/runway (`15°`, `30°`, or `40°` — verify indicator matches lever).
5. **Rudder Trim:** **One line LEFT of green band** (adjusted for crosswind).
6. **Pressurization (`CPCS`):** Confirm differential pressure approaching **0.0 psid** (pressurized landing approved up to **0.7 psid** max).
7. **Fuel Boost Pumps:** Confirm **`AUTO`**, tanks balanced.
8. **Exterior Lights:** **LANDING, TAXI, STROBE, NAV** **ON**.
9. **Autopilot (`AP`) & Yaw Damper (`YD`):** **OFF** by 200–500 ft AGL (confirm `A/P DISENG` advisory acknowledged; do **not** land with `YD` engaged!).

> [!WARNING]
> **Beware Nose-Up Trim on Go-Around & Yaw on Power Changes!**
> - As you slow to 80–90 KIAS with Flaps 40°, you will carry substantial nose-up pitch trim. If you ever execute a **Go-Around** (especially in IMC), advancing to **44.34 PSI** will make the nose pitch up aggressively — push forward firmly while immediately trimming nose-down and retracting flaps **40° → 30° → 15°** before gear up!
> - With **`YD` OFF** on final, every torque adjustment shifts the nose left (adding power) or right (reducing power). Make small, smooth 1–2 PSI adjustments rather than chopping and slamming the PCL.

---

## Phase 8: Landing Technique & Rollout

### Why the PC-12/47 Lands Like Nothing Else
Two physical traits define a PC-12 landing:
1. **Distinctly Nose-Down Approach Attitude:** With its massive Fowler flaps deployed to **30° or 40°**, the wing generates enormous lift at low angles of attack, so the PC-12 flies down the glideslope with its **nose noticeably lower** than most aircraft. If you wait until the last second to flare like a Cessna, you will plant the nosewheel first!
2. **Trailing-Link Rough-Field Main Gear:** The long, articulated trailing-link main struts absorb vertical energy like a luxury off-road suspension, turning good approaches into velvety "grease jobs" — even on corrugated outback dirt or gravel strips.

### Step-by-Step Touchdown & Rollout
1. **Stabilized Short Final (500–100 ft AGL):**
   - Hold **9–10 PSI** torque for a ~500 fpm descent at your chosen flap speed (**80–90 KIAS** for Flaps 40°, **95–105 KIAS** for Flaps 30°, **110–120 KIAS** for Flaps 15°).
   - *Crosswind Technique (ARI Reminder):* Because the mechanical **ARI** couples aileron to rudder (at ~43–55% ratio around 70–90 KIAS), establishing a wing-low sideslip requires deliberate **opposite rudder pedal input** to hold the fuselage aligned with the runway centerline while banking into the wind.
2. **Crossing the Fence / Threshold:**
   - Begin smoothly retarding the **PCL** toward **IDLE** as you cross the runway threshold.
   - Because of the nose-down approach attitude, **start your flare slightly earlier than usual** (~20–30 ft AGL), raising the nose smoothly through level to a gentle 3–5° nose-up landing attitude.
3. **Touchdown:**
   - Crossing the runway numbers, your **PCL** should be at **IDLE** and airspeed **~10 KIAS below approach speed** (roughly **70–75 KIAS** with Flaps 40°).
   - Hold the aircraft off inches above the runway as speed bleeds down: **just as the stall warning horn begins to chirp**, the trailing-link main wheels kiss down softly!
4. **Lowering the Nose & Applying Beta / Reverse:**
   - Gently lower the nosewheel onto the centerline and verify **full directional control** *before* selecting Reverse.
   - Smoothly pull the **PCL aft through the Idle gate into Beta / Reverse** (up to **34.25 PSI** max reverse, **760°C ITT**, **1,650 RPM** max if short-field braking is required; light Beta is plenty for long paved runways).
   - **Counter Left Pull:** Reverse thrust creates a strong **leftward yaw impulse** — be ready with smooth right rudder to stay dead-center!
5. **Exit Reverse by 50 KIAS:**
   - Passing **50 KIAS**, smoothly bring the **PCL back to IDLE / light Beta** (prevents hot exhaust re-ingestion and protects the propeller blades from FOD/gravel pitting), and use **toe brakes** gently to slow to taxi speed.

---

## Phase 9: After Landing, Cool-Down & Shutdown

### Step 9.1: Clearing the Runway (After Landing Flow)
1. **Condition Lever (Center Pedestal):** Move from `FLIGHT IDLE` to **`GROUND IDLE`** (reduces taxi speed and begins core cool-down).
2. **Flaps (Center Pedestal):** Retract to **0° (UP)**.
3. **Ice Protection (Overhead Panel):**
   - **De-Ice Boots, Prop De-Ice, Windshield Heat, `PROBES`:** **OFF** (leave **`INERT SEP` OPEN / ON** for taxi!).
4. **Exterior Lights (Overhead Panel):** **LANDING** and **STROBE** **OFF**; **TAXI** **ON** (leave **NAV** and **BEACON** ON).
5. **Transponder:** **STBY** (or **GND/ALT** per airport ground-radar requirements).
6. **Radar / Trim Check:** Weather radar **STBY/OFF**; taxi smoothly to parking using **Beta** for speed control.

### Step 9.2: Thermal Stabilization & Shutdown Sequence
1. **Parking Brake:** **SET** once stopped in the chocks/spot.
2. **Thermal Stabilization (Mandatory Cool-Down):**
   - Run the PT6A-67B at **`GROUND IDLE`** (PCL at **IDLE**) for **1 to 2 minutes** (minimum 1 minute after normal taxi) until **ITT stabilizes** at its lowest idle temperature (~500–580°C).
   - *Why?* Shutting down a scorching hot turbine immediately traps radiant heat inside the turbine case ("heat soak"), warping clearances and coking oil inside the rear bearing housing.
3. **ECS / Air Conditioning (Overhead Panel):** **OFF**.
4. **Avionics Buses (`AVIONICS 1` & `AVIONICS 2`, Overhead Panel):** **OFF** (protects sensitive CRT EFIS 50 and GPS power supplies from electrical transients).
5. **Generators — STRICT REVERSE SEQUENCE (Overhead Panel):**
   - **`GEN 2`:** **OFF FIRST!**
   - **`GEN 1`:** **OFF SECOND!** *(Never leave GEN 2 alone carrying residual bus load!)*
6. **Fuel Cutoff & Feather:**
   - Move **Condition Lever (Center Pedestal)** smoothly to **`CUT-OFF / FEATHER`**.
   - Watch **ITT** drop immediately, **$N_g$** spool down cleanly, and the **105-inch propeller** feather smoothly into the wind as oil pressure decays.
   - Listen/observe for clean rundown with no abnormal metallic drag.
7. **Securing the Cockpit (After Prop Stops Turning):**
   - **Emergency Power Supply (`EPS`, Pilot Knee Panel):** **OFF**.
   - **Oxygen Lever (Pilot Knee Panel):** **OFF**.
   - **External Lights:** **BEACON**, **TAXI**, **NAV** **OFF**.
   - **Batteries (`BAT 1` & `BAT 2`, Overhead Panel):** **OFF**.
   - **Master Power Switch (Overhead Panel):** **OFF** (or leave guarded ON if only switching off individual bat switches; master OFF kills all power completely).
   - **Install Gust Lock & Sunshade:** Click the **stowed Gust Lock** on the left cockpit wall, then click **above the centered Pilot Yoke** to lock the flight controls against ramp wind gusts; click the forward windshield to place the sunshade.
   - **Open Exits & Place Chocks/Covers:** Unlock and open the airstair/cargo doors as desired, and install chocks, pitot/AoA/engine covers, and static plugs via exterior walkaround or the **SWS Tablet**.

---

## Quick-Reference Sheet — Pilatus PC-12/47 (SWS Legacy)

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
