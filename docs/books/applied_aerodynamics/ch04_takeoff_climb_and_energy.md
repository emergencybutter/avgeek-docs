# Chapter 4: Trading Altitude, Speed, and Fuel

> *An airplane is a flying bank account with two vaults—altitude and airspeed—and an engine that deposits energy into whichever vault your right hand points toward. Learn how to audit that bank account, and you will never run out of runway, altitude, or kerosene.*

---

## 4.1 Energy Maneuverability: One Equation That Unifies All of Flight

In the 1960s, a rebellious U.S. Air Force fighter pilot named John Boyd looked at all the messy climbing, accelerating, and turning charts scattered across engineering manuals and realized they were all just different shadows of **one single high-school physics law**: Conservation of Energy.

At any instant, an airplane of mass $m = W/g$ flying at altitude $h$ and true airspeed $V$ holds total mechanical energy equal to its gravitational potential energy plus its kinetic energy:

$$
E = m g h + \frac{1}{2} m V^2
$$

Divide both sides by the airplane's weight $W = mg$, and you get a wonderfully intuitive number measured simply in **feet** (or meters): **Specific Energy Height ($H_e$)**—the exact altitude your airplane would reach if you converted 100% of your airspeed straight into height with zero drag:

$$
H_e = h + \frac{V^2}{2g}
$$

Quick example: a **Boeing 737 MAX** cruising at $250\text{ KTAS}$ ($422\text{ ft/s}$) has a kinetic energy vault worth $\frac{422^2}{2 \times 32.174} \approx \mathbf{2,767\text{ ft}}$ of extra altitude sitting right in its airspeed indicator! A **Cessna 172** at $100\text{ KTAS}$ ($169\text{ ft/s}$) only holds about **$443\text{ ft}$** in its speed bank.

Now take the time derivative of $H_e$—asking *"How fast is my total energy bank account growing or shrinking right now?"*—and equate it to the net rate at which your engines add energy minus drag removing it:

$$
P_s \equiv \frac{dH_e}{dt} = \frac{(T - D)\, V}{W} = \frac{dh}{dt} + \frac{V}{g}\frac{dV}{dt}
$$

Pause and stare at that equation—**Specific Excess Power ($P_s$)**—because it explains virtually every climb, dive, acceleration, and go-around you will ever fly:

- The left side, $\frac{(T - D)V}{W} = \frac{P_A - P_R}{W}$, is your **net energy deposit rate** (Power Available minus Power Required, divided by Weight).
- The right side is how you choose to **spend** that deposit:
  - Hold constant speed ($\frac{dV}{dt} = 0$) $\rightarrow$ every penny goes into **climbing** ($\frac{dh}{dt} = \text{ROC}$).
  - Hold constant altitude ($\frac{dh}{dt} = 0$) $\rightarrow$ every penny goes into **accelerating** ($\frac{V}{g}\frac{dV}{dt}$).
  - If an engine quits and $T < D$, $P_s$ is **negative**—you *must* withdraw from your altitude vault, your airspeed vault, or both!

---

## 4.2 Excess Thrust vs. Excess Power: The Exact Physics of $V_X$, $V_Y$, and Ceilings

Almost every student learns the labels:
- **$V_X$** = Best **Angle** of Climb (most altitude gained per **horizontal foot**—clearing trees at the end of a short strip).
- **$V_Y$** = Best **Rate** of Climb (most altitude gained per **minute**—getting up to cruise fast).

But *why* are $V_X$ and $V_Y$ two different airspeeds, and *why* do they creep toward each other as you climb? Look straight at the force and energy equations!

### Best Angle of Climb ($V_X$) = Maximum Excess THRUST
In a steady climb at flight-path angle $\gamma$, thrust must balance both drag AND the rearward tilt of the airplane's weight ($W \sin\gamma$):

$$
T - D = W \sin\gamma \quad \Longrightarrow \quad \sin\gamma = \frac{T - D}{W}
$$

To make the climb angle $\gamma$ as steep as physically possible, you must maximize **Excess Thrust ($T_A - T_R$)**!
- On a **jet**, thrust available $T_A$ is nearly flat with airspeed, so maximum $(T_A - D)$ happens right where drag $D$ is smallest: **$V_X \approx V_{MD}$ (Green Dot)**!
- On a **propeller airplane**, thrust available $T_A = P_A / V$ is **highest at slow speed** and slopes *downward* as speed rises! That downward slope pulls the maximum vertical gap $(T_A - D)$ **to the left**—making a prop airplane's $V_X$ noticeably slower than $V_{MD}$ (often down near $1.2\text{–}1.3\,V_{S1}$)!

### Best Rate of Climb ($V_Y$) = Maximum Excess POWER
In a steady climb at constant speed ($\frac{dV}{dt} = 0$), our Specific Excess Power equation immediately gives **Rate of Climb (ROC)**:

$$
\text{ROC} = \frac{dh}{dt} = \frac{(T - D)\, V}{W} = \frac{P_A - P_R}{W}
$$

To climb the most feet per minute, you must maximize **Excess Power ($P_A - P_R$)**!
- On a **propeller airplane**, Power Available $P_A$ is roughly flat with speed, so maximum $(P_A - P_R)$ happens right near the bottom of the Power-Required curve ($V_{MP}$)—actually just slightly faster than $V_{MP}$, cleanly faster than $V_X$!
- On a **jet**, Power Available $P_A = T_A \cdot V$ rises *linearly* with speed! That steep upward slope pushes the maximum vertical gap $(P_A - P_R)$ **far to the right**—which is why a **Boeing 737 MAX** or **Learjet 35A** climbs fastest at $280\text{–}300\text{ KIAS}$, way faster than its best-angle speed!

### Watching $V_X$ and $V_Y$ Collide at the Absolute Ceiling
Now climb higher into thinner air! As air density $\sigma$ falls:
1. Your engine's Power Available curve **sinks downward** (less oxygen per cubic meter).
2. Your Power Required curve **shifts upward and to the right** in TAS (you need higher TAS to get the same lift, so $P_R = D \cdot V_{\text{TAS}}$ rises!).
3. As the gap between $P_A$ and $P_R$ squeezes shut, **$V_X$ (in KIAS) slowly increases** while **$V_Y$ (in KIAS) slowly decreases**.
4. At one lonely altitude, the $P_A$ curve just barely kisses the $P_R$ curve at **one single tangent point**: **$V_X = V_Y$**, and maximum Rate of Climb hits **zero**. That is the **Absolute Ceiling**—you could climb no higher even if you had infinite fuel.
5. Because approaching zero fpm takes forever, practical ceilings are defined as:
   - **Service Ceiling (Piston/Prop):** Altitude where max ROC falls to **$100\text{ fpm}$** (clean, max continuous power).
   - **Service Ceiling (Jet):** Altitude where max ROC falls to **$500\text{ fpm}$** (or $300\text{ fpm}$ for cruise climb).

---

## 4.3 The Breguet Range Equation & Why Airliners Do Step Climbs

In 1920, French aviation pioneer Louis Breguet wrote down the calculus linking aerodynamics, propulsion efficiency, and fuel weight to answer the ultimate airline question: **How far can an airplane fly on one tank of fuel?**

Let's look at both versions—for **Propellers** and for **Jets**—side by side, because every single factor tells an operational story:

**Propeller Breguet Range:**
$$
R_{\text{prop}} = \frac{\eta_p}{c_p} \left(\frac{L}{D}\right) \ln\left(\frac{W_i}{W_f}\right)
$$

**Jet Breguet Range:**
$$
R_{\text{jet}} = \frac{V_{\text{TAS}}}{c_t} \left(\frac{L}{D}\right) \ln\left(\frac{W_i}{W_f}\right)
$$

Let's translate those symbols into fuel bills:
- $\eta_p$ = Propeller efficiency (typically $0.80\text{–}0.88$).
- $c_p$ = Brake Specific Fuel Consumption (lb of fuel per horsepower-hour).
- $c_t$ = **Thrust Specific Fuel Consumption (TSFC)** (lb of fuel per pound of thrust per hour).
- $L/D$ = Aerodynamic cleanliness (Lift-to-Drag ratio).
- $\ln(W_i / W_f)$ = Natural logarithm of **Initial Weight divided by Final Weight**—notice that because it's a logarithm, adding extra fuel suffers **diminishing returns**: you have to burn fuel just to carry the extra fuel! On an ultra-long-haul **Airbus A380** or **Falcon 8X** flight, the last 10,000 pounds of fuel loaded in Dubai may cost 3,500 pounds of fuel just to haul across the ocean!

Now spot the **giant $V_{\text{TAS}}$ sitting right in the numerator** of the **Jet** range equation—and missing from the Prop equation!

That single $V_{\text{TAS}}$ explains **why every jet in the world begs ATC for FL390, FL410, or FL450**:
1. At FL410, air density $\sigma$ is less than a quarter of sea level. To hold the exact same efficient cruise Angle of Attack (optimal $L/D$), the jet MUST fly **twice as fast in TAS** ($\text{TAS} = \text{EAS}/\sqrt{\sigma}$)! Higher $V_{\text{TAS}}$ directly multiplies Jet Breguet Range!
2. Simultaneously, outside air temperature drops to **$-56.5^\circ\text{C}$**, which boosts the turbine's thermodynamic Brayton-cycle efficiency (we'll see why in Chapter 5) and **lowers TSFC ($c_t$)**!
3. **Result:** A **Boeing 737 MAX** burning $5,200\text{ lb/hr}$ at FL390 would burn over **$9,500\text{ lb/hr}$** to cover the exact same ground miles at $15,000\text{ ft}$!

### Why Airliners Perform Step Climbs
Wait—if higher is better, why doesn't a heavy **Airbus A380** departing London for Singapore blast straight up to FL410 right after takeoff?

Look back at $L = \frac{1}{2}\rho V^2 S C_L$! At takeoff, the A380 weighs $1.2\text{ million pounds}$. To hold up $1.2\text{ million pounds}$ at its optimal cruise $C_L$ (without exceeding $M_{MO}$ or running out of climb thrust), it needs denser air—so its **Optimum Altitude ($h_{\text{opt}}$)** at heavy weight might only be **FL310**.

Four hours later, the jet has burned off $150,000\text{ pounds}$ of kerosene. Now $W$ is much smaller! If it stays down at FL310 at the same Mach number, $C_L$ drops below optimal—its wings are flying too flat, carrying excess parasite drag! So the crew requests a **Step Climb**—stepping up to **FL330**, then **FL350**, then **FL370**, and finally **FL390/FL410** as the air gets thinner in exact lockstep with the shrinking weight ($W / \rho = \text{constant}$)!

> [!TIP]
> **The Cruise-Climb Rule:** Ideally, a jet would drift continuously upward at ~10–15 fpm all flight long to keep $W/\rho$ (and thus $C_L$) locked right on the sweet spot (the supersonic Concorde actually flew a continuous cruise-climb from FL500 to FL600 over the Atlantic!). In subsonic RVSM airspace, ATC allocates discrete 2,000-ft flight levels, so crews approximate the ideal curve with **2,000-ft or 4,000-ft Step Climbs**, typically saving **3–6% total trip fuel** on long-haul sectors.

---

## 4.4 Ground-Effect Aerodynamics: The Invisible Cushion—and Its Trap

Every pilot remembers their first solo landing: you flared smoothly over the numbers, pulled power to idle, waited for the wheels to kiss the asphalt... and the airplane just **kept floating, and floating, and floating** halfway down the runway as if riding on an invisible hovercraft cushion!

That cushion isn't air "squished like a pillow between the wing and the pavement." (A surprisingly persistent hangar myth!) It is **vortex geometry!**

When a wing descends closer to the ground than **one full wingspan ($h < b$)**—and dramatically so when **$h < 0.25\,b$**—the solid runway literally **gets in the way of the wingtip vortices and downwash**! The swirling vortices cannot curl fully underneath the wingtips, and the vertical downwash is flattened outward along the pavement.

Flattening the downwash reduces the induced angle of attack $\alpha_i$, which **slashes Induced Drag ($D_i$)**! Engineers model this with Wieselsberger's ground-effect factor $\phi(h/b)$:

| Height / Wingspan ($h / b$) | Induced Drag Reduction | Example: Low-Wing Piston ($b = 36\text{ ft}$) | Example: Boeing 737 MAX ($b = 118\text{ ft}$) |
| :---: | :---: | :---: | :---: |
| **$h / b = 1.00$** | **~1.4%** (barely noticeable) | $36\text{ ft}$ AGL | $118\text{ ft}$ AGL |
| **$h / b = 0.50$** | **~8%** | $18\text{ ft}$ AGL | $59\text{ ft}$ AGL |
| **$h / b = 0.25$** | **~24%** | $9\text{ ft}$ AGL | $30\text{ ft}$ AGL |
| **$h / b = 0.10$** | **~48%!** (Nearly HALF!) | **$3.6\text{ ft}$ AGL** (flare!) | **$12\text{ ft}$ AGL** (flare!) |

Notice why **low-wing aircraft** (Bonanza, Lancair Legacy, DC-3, 737 MAX, A380) feel ground effect far more vividly during flare than **high-wing aircraft** (Cessna 172, ATR 72): when a low-wing aircraft's main tires are 2 feet off the pavement, the wing itself is only ~4–5 feet off the pavement ($h/b \approx 0.10$), slashing induced drag practically in half!

### Three Operational Consequences of Ground Effect
1. **Floating on Landing:** Arrive even 5–10 knots fast into ground effect, and with half your induced drag suddenly gone, the airplane refuses to slow down and floats 1,000+ feet past your touchdown zone.
2. **Pitch-Down Moment Shift:** Because downwash hitting the horizontal tail decreases in ground effect, the tail's downward force weakens slightly—creating a gentle **nose-down pitching moment** right near the ground that requires slightly more aft yoke/stick pressure to hold the flare attitude.
3. **The Deadly Ground-Effect Takeoff Trap:** On a soft-field or hot-and-high takeoff, an impatient pilot can yank the airplane off the pavement **below safe climb airspeed**, because ground effect temporarily gives extra lift and half the induced drag! The airplane hops 10 feet into the air... and the moment the pilot tries to climb **out** of ground effect ($h > 0.5\,b$), induced drag **suddenly doubles!** Without enough airspeed to climb on the front side of the power curve, the airplane either settles brutally back onto the runway—or stalls straight into the fence at the departure end. **Rule:** If you lift off early (soft-field takeoff), stay strictly *in* ground effect a few feet above the turf until you accelerate cleanly to $V_X$ or $V_Y$ before climbing out!

---

## 4.5 Balanced Field Length: The Sacred Geometry of $V_1$, $V_R$, and $V_2$

Now scale up from a Cessna 172 to a **$175,000\text{-lb}$ Boeing 737 MAX** or a **$1.2\text{-million-lb}$ Airbus A380** thundering down Runway 24L.

If an engine explodes at $80\text{ knots}$, you slam the thrust levers to idle, deploy spoilers and max reverse, stand on the brakes, and stop easily with 7,000 feet to spare. If an engine explodes at $145\text{ knots}$ just as the nose lifts off, there isn't enough concrete left in the county to stop—you MUST continue the takeoff on the remaining engine(s) and climb safely over the obstacles ahead!

Somewhere between $80\text{ knots}$ and $145\text{ knots}$, there is a single razor-sharp speed where **stopping** and **continuing** require the exact same total runway length. That speed is **$V_1$ (Takeoff Decision Speed)**, and the matching runway length is the **Balanced Field Length (BFL)**!

```mermaid
xychart-beta
    title "Balanced Field Length - Engine Failure Speed vs. Distance Required (ft)"
    x-axis "Engine Failure Speed (KIAS)" [100, 110, 120, 130, 135, 140, 145, 150]
    y-axis "Runway Distance Required (ft)" 3000 --> 11000
    line "Accelerate-Stop Distance" [4200, 5000, 5950, 7050, 7650, 8350, 9150, 10100]
    line "Accelerate-Go Distance" [10600, 9550, 8650, 7950, 7650, 7400, 7200, 7050]
```

Look closely at the two crossing curves in that chart (crossing at **$V_1 = 135\text{ KIAS}$** and **$7,650\text{ ft}$**):

- **Accelerate-Stop Distance (ASDA):** Distance to accelerate on all engines to failure speed, recognize the failure, pull idle/spoilers/max brakes, and come to a **dead stop**. The *faster* you are going when it fails, the *longer* it takes to stop (kinetic energy $\propto V^2$!).
- **Accelerate-Go Distance (ASGA):** Distance to accelerate on all engines to failure speed, lose the critical engine, keep accelerating on the remaining engine(s) to **$V_R$ (Rotation Speed)**, lift off, and climb to **$35\text{ ft}$ screen height** at **$V_2$ (Takeoff Safety Speed)** ($15\text{ ft}$ on a wet runway). The *earlier* the engine fails, the *longer* you crawl along half-powered—so Accelerate-Go shoots skyward at low failure speeds!

### Why $V_1$ Shifts on Wet Runways and Clearways
1. **Wet / Contaminated Runway:** Braking friction $\mu$ drops dramatically, shifting the **Accelerate-Stop curve sharply UPWARD**! Where do the two curves intersect now? At a **LOWER $V_1$** (you must commit to flying *earlier* because stopping takes way more concrete!)—AND a longer total required runway!
2. **Stopway vs. Clearway:** A paved **Stopway** (overrun pad not rated for normal takeoff) lengthens ASDA without helping ASGA, allowing a slightly *higher* $V_1$. An obstacle-free **Clearway** beyond the runway end lets you reach $35\text{ ft}$ beyond the concrete, helping ASGA and allowing a slightly *lower* $V_1$ (**Unbalanced Field**).
3. **The Four Hidden Hot-and-High Takeoff Limits:** At hot, high airports like **Denver (KDEN)**, **Mexico City (MMMX)**, or **Bogotá (SKBO)**, transport jets aren't just limited by runway length! They can be capped by:
   - **2nd-Segment Climb Limit:** Ability to maintain at least a **2.4% climb gradient** (twin), **2.7%** (tri-jet like Falcon 8X), or **3.0%** (quad like A380) after liftoff with gear up, takeoff flaps, and one engine dead!
   - **Tire Speed Limit:** Remember Chapter 1! High density altitude pushes liftoff **ground speed (TAS)** sky-high—airliner tires are typically rated to **$195\text{ kt}$ ($225\text{ mph}$)** max ground speed before centrifugal force rips the tread off!
   - **Brake Energy Limit ($V_{MBE}$):** Maximum speed from which a rejected takeoff won't melt the wheel fuse plugs and set the landing gear on fire!

> [!WARNING]
> **$V_1$ Is an ACTION Speed, Not a Thinking Speed:** By the time the Pilot Monitoring calls *"V1"*, the Captain's hand comes **OFF the thrust levers**! Any abort initiated *even 1–2 seconds after $V_1$* statistically ends off the departure end of the runway in the overrun. Below $V_1$: STOP for serious failures. At or above $V_1$: **FLY THE AIRPLANE!**

---

## Desktop Flight Simulator Lab Experiments

---

### Sim Lab 4.1: The Ground-Effect Cushion & The Early-Liftoff Trap

* **Goal:** Physically experience how ground effect slashes induced drag below $h/b < 0.25$—both as an extended landing float and as the dramatic drag wall when climbing out of ground effect below safe climb speed.
* **Recommended Aircraft & Sim:**
  * **Primary:** Douglas DC-3 (Duckworks — MSFS) or Lancair Legacy RG (Flysimware — MSFS 2024) — low-wing aircraft make ground effect unmistakable!
  * **Stock Equivalent:** Default Cessna 172 or Beechcraft Baron G58 / Bonanza G36 (MSFS or X-Plane 12).
* **Exact Sim Setup:**
  * Airport: Long flat runway ($\ge 10,000\text{ ft}$, e.g., **KEDW** Edwards AFB Runway 22L or **KDEN** Runway 16R).
  * Weather: Clear, **Wind 0 kt**, ISA ($+15^\circ\text{C}$ SL at KEDW).
* **Step-by-Step Flight Test Procedure:**
  1. **Part A — Measuring the Landing Float:** Fly a stabilized approach down to $50\text{ ft}$ AGL with Flaps UP (clean, to highlight induced drag!) at **$1.3\,V_{S1}$** (e.g., $75\text{ KIAS}$ C172 / $95\text{ KIAS}$ Bonanza / $105\text{ KIAS}$ Legacy). Crossing the runway threshold at $20\text{ ft}$, pull power smoothly to **IDLE**, hold the wheels **3–4 feet above the pavement**, and count the seconds and distance before the tires settle!
  2. Now repeat the exact same approach **+15 knots fast** ($90\text{ KIAS}$ C172 / $110\text{ KIAS}$ Bonanza). Watch how ground effect stretches your float by **thousands of feet**!
  3. **Part B — The Early-Liftoff Ground-Effect Trap (Do this ONLY on a 12,000+ ft runway!):** Line up on KEDW Runway 22L. Set takeoff flaps, advance to **reduced power (~65–70% throttle)** to simulate a hot/high low-excess-power day. At **5 knots BELOW normal $V_R$** (just above $V_{S0}$), pull firmly back to lift the airplane **5 feet off the runway** into ground effect.
  4. Notice you *are* airborne! Now—while still slow—**pull the nose up to climb out of ground effect past $30\text{–}50\text{ ft}$ AGL.** Feel what happens: as soon as you leave the $h < 0.25\,b$ cushion, induced drag surges back, the stall horn screams, and the airplane **mushes helplessly back toward the pavement**!
  5. Repeat, but this time **level off 5 feet above the pavement inside ground effect**, let airspeed accelerate cleanly past $V_X/V_Y$, and *then* climb away effortlessly!
* **What You Just Proved:** Ground effect is not magic extra engine power—it is a temporary 40–50% discount on induced drag that expires the exact second you climb half a wingspan above the concrete.

---

### Sim Lab 4.2: Balanced Field Length & The $V_1$-Cut Decision Lab

* **Goal:** Experience a high-speed engine failure right before vs. right after $V_1$, measuring actual stopping distance vs. single-engine climbout to $35\text{ ft}$ at $V_2$.
* **Recommended Aircraft & Sim:**
  * **Primary:** Boeing 737 MAX 8 (iFly — MSFS), Airbus A300-600R (iniBuilds — MSFS), or Embraer Praetor 600 (Working Title — MSFS 2024).
  * **Stock Equivalent:** Default Airbus A320neo or Boeing 737-800 (MSFS or X-Plane 12).
* **Exact Sim Setup:**
  * Airport: A balanced-length runway (~$7,000\text{–}8,000\text{ ft}$), e.g., **KSNA** (John Wayne, 5,700 ft for Praetor/light 737) or **KLGA** (LaGuardia, 7,000 ft) or **KDCA** (6,869 ft).
  * Weather: Clear, **Wind 0 kt**, ISA (Run A & B: **Dry runway**; Run C: **Heavy Rain / Standing Water**!).
  * Weight: High takeoff weight (~85–90% MTOW so $V_1/V_R/V_2$ are crisp and runway margins are tight). Calculate/load FMC takeoff V-speeds ($V_1$, $V_R$, $V_2$). Arm **Autobrake RTO** and **Speedbrake** as per aircraft SOP.
* **Step-by-Step Flight Test Procedure:**
  1. **Run A — Rejected Takeoff at $V_1 - 5\text{ kt}$ (Dry):** Advance to TOGA / Takeoff thrust. At **$V_1 - 5\text{ kt}$**, simulate Engine #1 failure (pull #1 to idle or trigger failure), immediately slam **both throttles to IDLE**, verify **Spoilers UP**, apply **Max Reverse**, and monitor RTO braking to a full stop. Note how much runway remains ahead of your nose!
  2. **Run B — Continued Takeoff at $V_1 + 2\text{ kt}$ (Dry):** Reset to the threshold. Advance to takeoff thrust. Passing **$V_1 + 2\text{ kt}$**, pull **Engine #1 to IDLE** (leave #2 at TOGA!). Keep your feet firmly on **right rudder** to hold centerline, accelerate to $V_R$, rotate smoothly (~$2.5^\circ/\text{sec}$ to ~$12^\circ\text{–}13^\circ$ pitch—lower than normal all-engine $15^\circ\text{–}18^\circ$!), hold **$V_2$**, call **Gear UP** on positive rate, and clear the departure end cleanly!
  3. **Run C — The Wet-Runway Late-Abort Disaster:** Change weather to **Heavy Rain / Wet Runway**, keep the *same dry* $V_1$, and deliberately abort **3 seconds AFTER $V_1$** ($V_1 + 8\text{ kt}$). Watch braking deceleration collapse and see where your nose ends up relative to the departure blast fence!
* **What You Just Proved:** $V_1$ isn't an arbitrary bureaucratic number—it is the physical knife-edge where kinetic energy ($\frac{1}{2}mV^2$) and tire friction collide with single-engine excess thrust.

---

### Sim Lab 4.3: The Step-Climb Specific Range Audit (FL310 vs. FL390)

* **Goal:** Prove the Jet Breguet Range Equation directly on the flight deck—quantifying the massive Specific Range (NM per $1,000\text{ lb}$ of fuel) gain from stepping up from FL310 to FL390 as fuel burns off.
* **Recommended Aircraft & Sim:**
  * **Primary:** Boeing 737 MAX 8 (iFly), Airbus A380X (FlyByWire), or Dassault Falcon 8X (Aerobask — X-Plane 12).
  * **Stock Equivalent:** Default Airbus A320neo, Boeing 737-800, or Citation CJ4.
* **Exact Sim Setup:**
  * Weather: Clear, **Wind 0 kt at all levels**, ISA ($-56.5^\circ\text{C}$ above FL361).
  * Weight: **Light-to-Mid Cruise Weight** (e.g., ~45% fuel, typical of mid-to-late cruise when a step climb becomes available).
* **Step-by-Step Flight Test Procedure:**
  1. Establish level cruise at **FL310**, Autopilot ON, holding constant cruise Mach (e.g., **M 0.78** for 737 MAX / A320; **M 0.85** for A380X / Falcon 8X).
  2. Wait 60 seconds for speed and N1/EPR to settle completely. Record **KIAS**, **KTAS**, **Total Fuel Flow (lb/hr or kg/hr)**, and **Pitch / AoA**.
  3. Climb smoothly to **FL350**, stabilize at the **exact same Mach**, and record all four numbers.
  4. Climb smoothly to **FL390** (or **FL410** if light enough!), stabilize at the **exact same Mach**, and record all four numbers.
  5. Compute **Specific Range**: $\text{SR} = \frac{\text{KTAS} \times 1000}{\text{Total Fuel Flow (lb/hr)}}$ (in NM per $1,000\text{ lb}$ of fuel).
* **Data Table & Expected Observations:**

| Flight Level | Mach | KIAS | KTAS | Total Fuel Flow (lb/hr) | Specific Range (NM / 1,000 lb) | % Fuel Saved vs. FL310 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **FL310** | 0.78 | ~285 | ~458 | Baseline (highest!) | Baseline | 0% |
| **FL350** | 0.78 | ~261 | ~450 | **~10–14% lower** | Higher | ~8–12% |
| **FL390** | 0.78 | ~236 | ~447 | **~18–24% lower!** | **Peak!** | **~16–22% saved!** |

* **What You Just Proved:** Simply climbing 8,000 feet higher at the *exact same Mach number* placed your wings back near their optimal $(L/D)_{\max}$ Angle of Attack and fed colder, higher-efficiency air into the turbine cores—slashing fuel burn by roughly **15–22%**! On a 10-hour ocean crossing, that's tens of thousands of pounds of kerosene saved purely from Breguet's equation.

---

[← Chapter 3: The Price of Staying Aloft](ch03_drag_power_and_backside.md) | [Table of Contents](index.md) | **[Next: Chapter 5 — Spinning Air and Burning Kerosene →](ch05_propellers_turboprops_and_jets.md)**
