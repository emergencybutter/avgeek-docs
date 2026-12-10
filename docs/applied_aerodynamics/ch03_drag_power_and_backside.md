# Chapter 3: The Price of Staying Aloft

> *Nature never gives you lift for free. Every pound of upward force you squeeze out of the sky comes with a receipt—and if you fly too slowly, that receipt gets so steep that pulling back on the yoke makes you drop faster toward the trees.*

---

## 3.1 Two Totally Different Kinds of Drag (Going in Opposite Directions!)

If you stick a flat brick out the window of a moving car, the wind pushes backward on it. Drive twice as fast, and the wind pushes **four times** harder ($\propto V^2$). Most people assume airplane drag works the same way: fly slower, get less drag; fly faster, get more drag.

If that were true, flying slow would be effortless. Instead, any pilot who has ever slowed a **Boeing 737 MAX** or a **Douglas DC-3** down to 5 knots above stall speed knows something astonishing: **flying very slowly takes a huge amount of throttle just to stay level!**

Why? Because an airplane pays **two completely separate aerodynamic taxes**—and one goes *up* with speed while the other goes *up* as you slow down!

### Tax #1: Parasite Drag ($D_p \propto V^2$)
**Parasite drag** is the drag that does nothing useful to hold the airplane up—it is the tax you pay just for shoving a solid object through a viscous fluid. It has three sub-species:

1. **Skin-Friction Drag:** Shear friction inside the boundary layer rubbing along every square foot of painted aluminum, rivets, and antenna whips. (Smooth composite skins like the **Lancair Legacy** and **Cirrus SR22T** slash this dramatically compared to the flush-and-button rivets of a 1936 **DC-3**.)
2. **Form (Pressure) Drag:** Air separating behind blunt shapes—landing gear struts, struts on a Cessna 172, open cowl flaps, windshield posts—leaving a low-pressure turbulent wake sucking the airplane backward.
3. **Interference Drag:** Turbulent eddies where two surfaces meet at sharp angles (like a wing root joining a fuselage), cured by smooth **wing-root fairings** (fillets)—a discovery NACA made in the early 1930s that gave the DC-3 an instant speed boost!

Bundle all three into the **Zero-Lift Drag Coefficient ($C_{D,0}$)**, and parasite drag scales cleanly with dynamic pressure—and therefore with **$V^2$**:

$$
D_p = \frac{1}{2}\rho V^2 S C_{D,0}
$$

Double your airspeed, and parasite drag **quadruples**.

### Tax #2: Induced Drag ($D_i \propto 1/V^2$) — *The Drag Due to Lift*
Now here is the subtle, magical half of the equation. Even if you built a magically frictionless wing out of infinitely slick ice, **creating lift with a finite-span wing STILL creates drag!**

Why? Remember Chapter 2: a lifting wing has **high pressure underneath** and **low pressure on top**. Out at the **wingtips**, the high-pressure air underneath sees an open edge and curls violently up and around the tip into the low-pressure trough on top—spinning up two massive, counter-rotating horizontal tornadoes trailing behind the wingtips (**Wingtip Vortices**).

Those wingtip vortices induce a downward velocity (**induced downwash**, $w_i$) across the entire span of the wing. That extra downward velocity tilts the oncoming relative wind downward by an **induced angle of attack**, $\alpha_i$.

Now remember the strict geometric definition of lift: aerodynamic lift acts **perpendicular to the local relative wind**! Tilt the local relative wind backward/downward by $\alpha_i$, and the wing's lift vector tilts **backward** by that exact same angle $\alpha_i$! That rearward-tilted component of your own lift vector is **Induced Drag ($D_i$)**!

And Ludwig Prandtl derived the exact formula for it in 1918—one of the crown jewels of aeronautical engineering:

$$
C_{D,i} = \frac{C_L^2}{\pi e AR}
$$

where:
- $AR = \frac{b^2}{S}$ is the **Aspect Ratio** (wingspan $b$ squared divided by wing area $S$—how long and skinny the wing is!).
- $e$ is the **Oswald Span Efficiency Factor** ($e = 1.0$ for a theoretically perfect elliptical lift distribution like a Supermarine Spitfire; $e \approx 0.75\text{–}0.85$ for real modern wings).

Now substitute $C_L = \frac{2W}{\rho V^2 S}$ into $D_i = \frac{1}{2}\rho V^2 S C_{D,i}$, and watch the algebra reveal a jaw-dropping operational truth:

$$
D_i = \frac{2 W^2}{\pi e \rho V^2 b^2} = \frac{2}{\pi e \rho V^2} \left(\frac{W}{b}\right)^2
$$

Look closely at every piece of that formula:
- **Speed ($V^2$) is in the denominator!** Cut your airspeed in half, and **induced drag quadruples!** At low speed, the wing has to fly at a huge angle of attack to hold up the airplane's weight, cranking up the wingtip vortices and tilting the lift vector steeply backward.
- **Weight ($W^2$) is squared!** Make an airplane 10% heavier, and its induced drag jumps by **21%**!
- **Span ($b^2$) is squared in the denominator!** That is why a high-altitude sailplane, a U-2 spyplane, an **ATR 72-600**, and a **Boeing 787** all have dramatically long, skinny, high-aspect-ratio wings ($AR = 10\text{ to }30+$)—and why **winglets** (sharklets / split-scimitar winglets on the **737 MAX**, **Phenom 300E**, **Praetor 600**, and **A380**) weaken tip vortices and effectively increase *effective* aspect ratio without forcing the jet to miss airport gate clearances!

---

## 3.2 The Total Drag Curve, $L/D_{\max}$, and the Secret of the Gimli Glider

Add parasite drag and induced drag together, and you get the **Drag Polar** and the famous U-shaped **Total Drag Curve**:

$$
C_D = C_{D,0} + \frac{C_L^2}{\pi e AR} \qquad \Longrightarrow \qquad D_{\text{total}} = \underbrace{\frac{1}{2}\rho V^2 S C_{D,0}}_{\text{Parasite } (\propto V^2)} + \underbrace{\frac{2 W^2}{\pi e \rho V^2 b^2}}_{\text{Induced } (\propto 1/V^2)}
$$

```mermaid
xychart-beta
    title "Drag vs. Airspeed (KIAS) - Typical Piston Single (W = 2,500 lb)"
    x-axis "Indicated Airspeed (KIAS)" [55, 65, 75, 85, 95, 110, 125, 140, 160]
    y-axis "Drag Force (lbs)" 0 --> 450
    line "Parasite Drag" [36, 51, 68, 87, 108, 145, 188, 235, 307]
    line "Induced Drag" [290, 208, 156, 121, 97, 72, 56, 45, 34]
    line "Total Drag" [326, 259, 224, 208, 205, 217, 244, 280, 341]
```

Look right at the bottom of that U-shaped Total Drag valley (around $90\text{–}95\text{ KIAS}$ in the plot above). With one line of elementary calculus ($\frac{dD}{dV} = 0$), you prove an astonishingly clean symmetry:

> **Total drag reaches its absolute minimum at the exact airspeed where Parasite Drag EQUALS Induced Drag ($D_p = D_i$)!**

At this single magic airspeed—called **Minimum Drag Speed ($V_{MD}$)**, **Best Glide Speed ($V_{BG}$)**, or on Airbus airliners like the **A300-600R** and **A380**, **Green Dot Speed**—the ratio of Lift to Drag reaches its absolute maximum: **$(L/D)_{\max}$**.

Now watch why $(L/D)_{\max}$ is literally a matter of life and death when all engines go quiet. Draw the force triangle of a steady power-off glide at glide-path angle $\gamma$:

$$
\tan\gamma = \frac{D}{L} \quad \Longrightarrow \quad \frac{\text{Horizontal Distance}}{\text{Altitude Lost}} = \frac{L}{D}
$$

- A Cessna 172 has $(L/D)_{\max} \approx 9$: from $6,000\text{ ft}$ ($1\text{ NM}$ up), it glides **$9\text{ NM}$** in still air.
- A **Boeing 767** or **Airbus A330 / A380** has $(L/D)_{\max} \approx 17\text{–}20$! On July 23, 1983, when Air Canada Flight 143—the legendary **Gimli Glider**—ran completely out of fuel at $41,000\text{ ft}$ due to a metric-to-imperial fueling mix-up, Captain Bob Pearson (who happened to be an experienced glider pilot!) pitched straight for **$V_{BG}$** ($220\text{ KIAS}$) and glided an unpowered 150-ton airliner over **100 nautical miles** to a safe touchdown on a former air force runway in Gimli, Manitoba. In 2001, Air Transat Flight 236 glided an Airbus A330 **65 nautical miles** over the Atlantic to the Azores after a fuel leak!

### The Weight Paradox That Surprises Even Airline Captains
Quick quiz: **Does a heavy airplane glide a shorter distance than a light airplane in still air?**

Almost everybody shouts *"Of course! Heavy sinks faster!"*

**WRONG!** Look at our equation $\frac{\text{Distance}}{\text{Height}} = \frac{L}{D}$, and notice that $C_{D,0}$ and $\frac{1}{\pi e AR}$ depend **only on the airplane's shape and Angle of Attack**, NOT on weight! So a heavy airplane has the **EXACT SAME $(L/D)_{\max}$** and glides the **EXACT SAME horizontal distance** from $10,000\text{ ft}$ in still air as a light airplane!

*Wait—what DOES change with weight?* **The airspeed you must fly to hold that optimal Angle of Attack!** Because $V_{BG} = \sqrt{\frac{2W}{\rho S C_{L,md}}}$, best glide speed scales as **$\sqrt{W}$**:

$$
V_{BG}(W) = V_{BG,\text{max}} \sqrt{\frac{W}{W_{\max}}}
$$

A heavy airplane flies **faster** along the exact same glide angle—meaning it gets to the exact same distant runway **sooner** (higher sink rate in fpm, identical glide ratio in NM per 1,000 ft!). In fact, **into a headwind**, the heavier airplane actually glides *farther* over the ground because it spends less time fighting the wind!

> [!TIP]
> **Flying Glide in Wind:** In still air, fly exact $V_{BG}$. Into a **headwind**, pitch slightly *faster* than $V_{BG}$ (roughly adding $1/3$ to $1/2$ of the headwind component) so you spend less time getting blown backward. With a **tailwind**, slow slightly toward minimum-sink speed ($V_{MP}$) to hang in the air longer and surf the free ride!

---

## 3.3 Thrust Required vs. Power Required: Why Jets and Props Disagree on Speed

Here is one of the deepest, cleanest distinctions in all of applied aerodynamics—the exact point where propeller pilots transitioning into jets get tripped up.

- **Thrust Required ($T_R$)** in steady level flight is simply equal to **Total Drag**: $T_R = D$.
- **Power Required ($P_R$)** is the *rate of doing mechanical work*—force times velocity: $P_R = D \cdot V$.

Notice that extra factor of **$V$**! Multiply our U-shaped Drag curve by $V$, and the minimum of the curve shifts **leftward** to a noticeably slower airspeed!

$$
P_R = \underbrace{\frac{1}{2}\rho V^3 S C_{D,0}}_{\text{Parasite Power } (\propto V^3!)} + \underbrace{\frac{2 W^2}{\pi e \rho V b^2}}_{\text{Induced Power } (\propto 1/V)}
$$

Look at that cube ($V^3$) on parasite power! **To fly twice as fast at high speed requires EIGHT TIMES the horsepower!** (That is why going from a $150\text{ kt}$ Bonanza to a $300\text{ kt}$ TBM 850 doesn't take twice the engine—it jumps from $300\text{ hp}$ to $850\text{ shp}$ AND has to climb into thin air at FL280 where $\rho$ is cut by 60%!)

And differentiate $P_R$ with respect to $V$ ($\frac{dP_R}{dV} = 0$), and you find that **Minimum Power Required ($V_{MP}$, Best Endurance / Minimum Sink Speed)** occurs where Induced Drag is **three times** Parasite Drag ($D_i = 3 D_p$), which works out mathematically to:

$$
V_{MP} = \left(\frac{1}{3}\right)^{1/4} V_{MD} \approx \mathbf{0.760\, V_{MD}}
$$

Now connect that to **how engines burn fuel**:
- A **piston or turboprop engine** burns fuel roughly in proportion to **Power** ($\dot{m}_f \propto P$).
- A **turbojet or turbofan engine** burns fuel roughly in proportion to **Thrust** ($\dot{m}_f \propto T$).

Plug those two simple facts into Endurance (fuel per hour) and Range (fuel per nautical mile), and every mystery of cruise speeds unlocks instantly:

| Performance Goal | Propeller Airplane ($\dot{m}_f \propto P = D \cdot V$) | Jet Airplane ($\dot{m}_f \propto T = D$) |
| :--- | :--- | :--- |
| **Maximum Endurance** (Longest time aloft / holding) | Minimize $P_R$ $\rightarrow$ **$V_{MP} \approx 0.76\,V_{MD}$** (Max $C_L^{3/2}/C_D$) | Minimize $T_R = D$ $\rightarrow$ **$V_{MD}$ (Green Dot!)** (Max $C_L/C_D$) |
| **Maximum Range** (Most NM per gallon in still air) | Minimize $P_R / V = D$ $\rightarrow$ **$V_{MD}$ ($V_{BG}$!)** (Max $C_L/C_D$) | Minimize $T_R / V = D/V$ $\rightarrow$ **$V_{MR} = 3^{1/4} V_{MD} \approx 1.316\,V_{MD}$** (Max $C_L^{1/2}/C_D$) |

**Whoa—stop and admire that table!**
1. A jet holds in a racetrack pattern at **$V_{MD}$ (Green Dot)** because that minimizes Thrust (= fuel/hour). A propeller airplane holds much slower, at **$0.76\,V_{MD}$**, because that minimizes Power (= fuel/hour).
2. A propeller airplane gets its **maximum miles per gallon** at **$V_{MD}$ ($V_{BG}$)**—which feels painfully slow! In 1980, aerospace professor Bernard Carson proved a brilliant compromise for propeller pilots called **Carson's Speed ($V_C$)**: if you want the **least wasted fuel per knot of extra speed**—maximizing speed-per-unit-fuel-per-mile—you fly at **$1.316 \times V_{BG}$** (the exact same $3^{1/4}$ factor as a jet's maximum-range speed!). At Carson's Speed, you go **31.6% faster** than $V_{BG}$ for only a **15.5% increase in fuel burn per mile**—the mathematical sweet spot of cross-country flying!
3. A jet's maximum-range speed ($V_{MR}$) is naturally **$1.316\,V_{MD}$** (where $D_p = 3 D_i$), which is why a jet cruises fast and high—and airlines typically fly **Long Range Cruise (LRC)**, about 3–4% faster than $V_{MR}$ for only a 1% fuel penalty, saving crew hours and engine cycles!

---

## 3.4 The Region of Reversed Command ("The Backside of the Power Curve")

Now look at the **left side** of the Total Drag / Power Required U-curve—every airspeed **slower than $V_{MD}$ (for jets) or $V_{MP}$ (for props)**. Engineers call this treacherous slope the **Region of Reversed Command**. Pilots call it **flying behind the power curve**.

Look at what happens to drag and power required on the *front side* vs. the *back side* of the curve:

- **Front Side (Normal Cruise, $V > V_{MD}$):** Want to fly slower? Pull throttle back. Want to fly faster? Push throttle forward. The airplane is **speed-stable**: if a gust slows you down by 5 knots, drag *decreases*, so your existing thrust is now greater than drag and smoothly accelerates you right back to your trimmed speed!
- **Back Side (Slow Approach / Short Final, $V < V_{MP}$ or $V_{MD}$):** Want to fly **slower**? You need **MORE** power/thrust, not less! Because slowing down spikes induced drag faster than parasite drag falls! Worse, the airplane is now **speed-unstable**: if a gust slows you down by 5 knots, **drag INCREASES**, which slows you down *even more*, which increases drag *even more*—a runaway slide straight toward the ground!

Picture a pilot on a short final approach in a **Douglas DC-3**, **Baron 58**, or **Boeing 737 MAX** who gets a tiny bit low on the glideslope and already slightly slow (behind the power curve). Their ground-bound car instinct says: *"Pull the nose up to climb back up to the glideslope!"*

Watch what happens when they pull back without adding power:
1. Nose pitches up $\rightarrow$ airspeed drops deeper onto the steep left wall of the drag curve.
2. Induced drag explodes $\rightarrow$ total drag now massively exceeds thrust!
3. The airplane momentarily balloons for two seconds (trading kinetic energy for a few feet of altitude), and then **sinks FAR FASTER than before**, nose pointed awkwardly at the sky, mushed into the approach lights!

That exact physics—and *only* that physics—is the reason flight instructors drill into pilots: **on approach (especially behind the power curve), use PITCH to control AIRSPEED and POWER/THRUST to control ALTITUDE (glidepath)!** Low on glideslope? **Add power!** Too slow? **Lower the nose!**

> [!IMPORTANT]
> **Why Jets Have Autothrottles (and Why Boeing vs. Airbus Approach Logic Exists):** Because swept-wing turbofans with high-lift flaps extended sit right on or near the bottom/backside of the Thrust-Required curve at $V_{\text{REF}}$, letting speed decay even 10 knots below $V_{\text{REF}}$ causes a huge spike in induced drag—while a high-bypass turbofan takes 5–8 seconds to spool up from idle! That was a core contributor to the tragic **Asiana Flight 214** crash at San Francisco in 2013: with autothrottle inadvertently in `HOLD` (idle) behind the power curve, pulling the nose up simply bled speed into the steep induced-drag wall until the tail struck the seawall.

---

## Desktop Flight Simulator Lab Experiments

---

### Sim Lab 3.1: Plotting Your Own Glide Polar & Proving Weight-Invariant $L/D_{\max}$

* **Goal:** Turn your simulator into an actual wind tunnel to measure your airplane's real sink rate vs. airspeed, locate $V_{BG}$ ($V_{MD}$) and $V_{MP}$, calculate $(L/D)_{\max}$, and prove that increasing weight shifts $V_{BG}$ upward by $\sqrt{W}$ while leaving $(L/D)_{\max}$ unchanged!
* **Recommended Aircraft & Sim:**
  * **Primary:** Beechcraft Bonanza A36 (Black Square — MSFS) or Cirrus SR22T G6 (MSFS).
  * **Stock Equivalent:** Default Cessna 172 Skyhawk (MSFS 2020/2024 or X-Plane 12).
* **Exact Sim Setup:**
  * Altitude: Spawn or climb to **$10,000\text{ ft}$ MSL**, Clear skies, **Wind 0 kt**, ISA ($+15^\circ\text{C}$ SL), QNH `29.92`.
  * **Configuration:** Clean (Gear UP, Flaps UP), Engine at **IDLE** (or feathered/shutdown in a constant-speed prop for cleanest data—just keep the exact same prop state for every data point!).
  * **Run A (Light Weight):** Pilot only, 25% fuel (note total weight $W_A$).
  * **Run B (Heavy Weight):** Load near MTOW (note total weight $W_B$, aim for $W_B / W_A \approx 1.30\text{–}1.40$).
* **Step-by-Step Flight Test Procedure:**
  1. At $10,000\text{ ft}$ in **Run A (Light)**, pull throttle to IDLE, pitch to hold each target KIAS in the table below (wait 10–15 seconds at each speed until VSI stabilizes cleanly!).
  2. At each stabilized airspeed, record **KTAS** (or estimate $\text{KTAS} \approx \text{KIAS} \times 1.15$ around $8,000\text{ ft}$) and steady **Sink Rate (fpm)**.
  3. Compute the exact glide ratio **$L/D$** for every row using the conversion $1\text{ kt} = 101.27\text{ fpm}$: $L/D = (\text{KTAS} \times 101.27) / (\text{Sink Rate in fpm})$.
  4. Identify which speed gave the **lowest sink rate ($V_{MP}$)** and which speed gave the **highest $L/D$ ($V_{BG}$ / $V_{MD}$)**. Check whether $V_{MP} \approx 0.76\,V_{BG}$!
  5. Reload at $10,000\text{ ft}$ at **Run B (Heavy Weight)** and measure $L/D$ around your predicted new $V_{BG,\text{heavy}} = V_{BG,\text{light}}\sqrt{W_B / W_A}$.
* **Data Table (Example Speeds for C172 — shift +25 kt for Bonanza/SR22T):**

| Target KIAS | Stabilized KTAS (at ~8,000 ft) | Measured Sink Rate (fpm) | Calculated $L/D$ | Aerodynamic Regime |
| :---: | :---: | :---: | :---: | :--- |
| **55 KIAS** | | | | Backside (high induced drag) |
| **60 KIAS** | | | | Near **$V_{MP}$ (Min Sink!)** |
| **68 KIAS** | | | | Approaching $V_{BG}$ |
| **75 KIAS** | | | | Near **$V_{BG}$ / $(L/D)_{\max}$!** |
| **85 KIAS** | | | | Front side |
| **100 KIAS** | | | | High parasite drag |

* **What You Just Proved:** You just extracted a real aircraft's **Drag Polar** from scratch! Notice two jaw-droppers in your numbers: (1) Minimum sink rate ($V_{MP}$) genuinely occurs well *slower* than maximum glide distance ($V_{BG}$), and (2) adding 35% weight shifts $V_{BG}$ up by $\sqrt{1.35} \approx 16\%$ while giving you virtually the **exact same peak $L/D$ ratio**!

---

### Sim Lab 3.2: Flying Behind the Power Curve (The Region of Reversed Command)

* **Goal:** Physically feel the speed-instability of the backside of the power curve—watching throttle required *increase* as you fly *slower*, and watching pulling back on the yoke *increase* your sink rate!
* **Recommended Aircraft & Sim:**
  * **Primary:** Douglas DC-3 (Duckworks — MSFS), Beechcraft Baron 58 (Black Square), or Boeing 737 MAX 8 (iFly — MSFS, Autothrottle OFF).
  * **Stock Equivalent:** Default Cessna 172 or Boeing 737-800 / A320neo (with Autothrottle OFF).
* **Exact Sim Setup:**
  * Altitude: **$5,000\text{ ft}$ MSL**, Clear skies, Wind **0 kt**, ISA.
  * Configuration: **Landing configuration** (Gear DOWN, Full Flaps—this makes the backside curve super dramatic and immediately relevant to short final!).
* **Step-by-Step Flight Test Procedure:**
  1. **Part A — Mapping the Reversed Throttle Trend:** Hold **$5,000\text{ ft}$ strictly level** (VSI = 0) at three successively slower airspeeds—for example in a C172 (Full Flaps): **$75\text{ KIAS}$**, **$60\text{ KIAS}$**, and **$48\text{ KIAS}$** (or in a 737 MAX Flaps 30: **$160\text{ KIAS}$**, **$140\text{ KIAS}$**, and **$125\text{ KIAS}$**).
  2. At each speed, wait 15 seconds until stabilized level at $5,000\text{ ft}$, and record **RPM / Manifold Pressure / N1%** and **Fuel Flow** required just to hold altitude! Notice that slowing from the middle speed to the slowest speed requires **SIGNIFICANTLY MORE POWER**!
  3. **Part B — The Pitch-Up Sink Trap:** Stabilize level at your slowest speed ($48\text{ KIAS}$ C172 / $125\text{ KIAS}$ 737 MAX) with the throttle **frozen**—do not touch the throttle! Now gently **pitch UP $+3^\circ$** as if trying to climb back onto a glideslope.
  4. Watch the VSI over the next 10 seconds: first a tiny 2-second blip up... and then as airspeed bleeds 4–5 knots further behind the power curve, **the VSI plunges strongly NEGATIVE** (you are sinking rapidly with the nose pointed at the clouds!).
  5. Recover properly: **Lower the nose first** to regain airspeed AND **add full power**—watch the climb instantly come back to life.
* **What You Just Proved:** Behind the power curve, the airplane literally disobeys your car-driver intuition. Pulling back without power doesn't climb—it digs a deeper hole in induced drag.

---

### Sim Lab 3.3: Propeller vs. Jet Best-Range Speed & Carson's Speed Audit

* **Goal:** Prove directly from cockpit fuel-flow telemetry why a propeller airplane maximizes NM/gallon near $V_{BG}$ (with Carson's Speed at $1.316\,V_{BG}$), whereas a turbofan jet maximizes NM/lb at a dramatically higher multiple of Green Dot!
* **Recommended Aircraft & Sim:**
  * **Propeller Testbed:** Daher TBM 850 (Black Square) or Beechcraft Bonanza A36 (or stock TBM 930 / C172).
  * **Jet Testbed:** Embraer Praetor 600 (Working Title), Boeing 737 MAX 8 (iFly), or Airbus A380X (or stock CJ4 / A320neo).
* **Exact Sim Setup:**
  * **Prop Testbed:** Level at **$10,000\text{ ft}$**, ISA, **Wind 0 kt**, Clean.
  * **Jet Testbed:** Level at **$35,000\text{ ft}$ (FL350)**, ISA, **Wind 0 kt**, Clean, mid-weight.
* **Step-by-Step Flight Test Procedure:**
  1. In the **Propeller aircraft**, stabilize level at 4 speeds spanning from $V_{BG}$ up to high cruise (e.g., for Bonanza A36 at $10,000\text{ ft}$: $95$, $110$, $125$ [~Carson's Speed], and $145\text{ KIAS}$). Record **KTAS** and **Fuel Flow (GPH or PPH)** at each speed, and compute **Specific Range ($\text{NM/gal} = \text{KTAS} / \text{GPH}$)**.
  2. In the **Jet aircraft** at FL350, note **Green Dot / $V_{MD}$** (typically ~210–225 KIAS on an airliner/mid-size jet at mid-weight). Stabilize level at:
     - **Green Dot ($1.0\,V_{MD}$)** (e.g., ~M 0.64)
     - **$1.15\,V_{MD}$** (~M 0.72)
     - **$1.32\,V_{MD}$** (~M 0.78 — theoretical $V_{MR}$!)
     - **High-speed cruise** (~M 0.82–0.84)
  3. At each stabilized jet speed, record **KTAS** and **Total Fuel Flow (PPH or kg/hr)**, and compute **Specific Range ($\text{NM per 1,000 lb} = 1000 \times \text{KTAS} / \text{PPH}$)**.
* **Expected Observations:**
  * **Prop:** Peak NM/gal occurs right down near **$V_{BG}$**, while **Carson's Speed ($1.316\,V_{BG}$)** delivers a huge jump in TAS for a remarkably small fuel-per-mile penalty—above Carson's Speed, the $V^3$ parasite power wall causes mileage to drop steeply.
  * **Jet:** Fuel flow per hour (**Endurance**) is lowest right at **Green Dot ($V_{MD}$)**—*but* **Specific Range (NM per 1,000 lb)** is noticeably *worse* at Green Dot than at **M 0.76–0.79 ($\approx 1.32\,V_{MD}$)**! Slowing a jet down to Green Dot saves fuel per *hour*, NOT fuel per *mile*!
* **What You Just Proved:** You just demonstrated the single biggest operational divide between propeller and jet aerodynamics—using live fuel-flow data straight out of your own cockpit.

---

[← Chapter 2: How Wings Really Hold Up an Airplane](ch02_lift_circulation_and_stall.md) | [Table of Contents](index.md) | **[Next: Chapter 4 — Trading Altitude, Speed, and Fuel →](ch04_takeoff_climb_and_energy.md)**
