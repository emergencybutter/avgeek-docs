# Chapter 6: Why Airplanes Want to Fly Straight — Or Flip Over

> *A pencil balanced vertically on its sharpened point is in equilibrium—zero net force, zero net torque. Give it the tiniest breath of wind, and it falls straight onto the desk. An airplane flying hands-off through bumpy air has to do the opposite: it has to want to fly straight all by itself—like a feathered arrow—without feeling like a concrete barge when you actually ask it to turn.*

---

## 6.1 Static vs. Dynamic Stability: The Marble and the Bowl

Before we touch a single wing or tailplane, picture a glass marble sitting on three different surfaces:

1. **Inside a Salad Bowl (Positively Statically Stable):** Nudge the marble up the rim and let go. Gravity immediately pushes it **back toward the bottom**.
2. **On a Flat Table (Neutrally Statically Stable):** Nudge the marble an inch to the right and let go. It just sits happily in its new spot, indifferent to where it came from.
3. **Balanced on an Upside-Down Bowl (Negatively Statically Stable):** Nudge it a millimeter, and it accelerates **farther away** from equilibrium!

That initial *tendency* to return (or flee) is **Static Stability**.

Now watch what happens **over time** after you nudge the marble in the bowl—that is **Dynamic Stability**:
- **Positively Dynamically Stable (Damped):** The marble rolls back and forth past the bottom in smaller and smaller swings until it comes to rest.
- **Neutrally Dynamically Stable (Undamped):** In a frictionless bowl, it rolls back and forth forever at the same height.
- **Negatively Dynamically Stable (Divergent):** Imagine a bowl whose walls mysteriously kick the marble harder every time it rolls past the bottom! Even though it's *statically* stable (always trying to return to center!), every swing gets **bigger and bigger** until the marble flies right out of the bowl!

Every airplane in the sky has **five natural dynamic modes**—two longitudinal (pitch/speed) and three lateral-directional (roll/yaw). And almost every handling quirk pilots talk about—from why an **Airbus A380** pumps fuel into its tailplane to why a **Douglas DC-3** tries to swap ends on a runway—falls straight out of static and dynamic stability!

---

## 6.2 Longitudinal Stability: Why the Tail Pushes *Down* (and Why CG Is King)

Wait a minute—stop and ask a wonderfully subversive question about a conventional airplane:

**Why on Earth does the horizontal stabilizer in the back push DOWNWARD?**

Think about how crazy that sounds! You spent millions of dollars building a wing to lift the airplane UP—and then you bolt a miniature upside-down wing onto the tail whose job is to push the back of the airplane **DOWN**, forcing the main wing to carry **BOTH** the weight of the airplane **AND** the extra downward push of the tail ($L_{\text{wing}} = W + L_{\text{tail}}$)! Why not let the tail lift upward and help carry the load?

**Because of the Center of Gravity ($x_{cg}$) and the Neutral Point ($x_{np}$)!**

Look at the teeter-totter balance of a conventional airplane:
- The **Center of Gravity (CG)** sits slightly **FORWARD** of the wing's Center of Lift (aerodynamic center). Gravity pulls straight down at the CG, creating a natural **nose-down** heaviness.
- To keep the nose from dropping in level flight, the horizontal tail (mounted at a slightly negative incidence angle relative to the wing—called **longitudinal dihedral** or **decalage**) pushes **DOWNWARD**, balancing the teeter-totter!

```mermaid
flowchart LR
    subgraph Balance["Longitudinal Teeter-Totter (Statically Stable: CG Ahead of Neutral Point)"]
        direction TB
        Nose["NOSE\nWeight W pulls DOWN at CG"] --- Pivot["Wing Aerodynamic Center\n(Lift L_wing = W + L_tail pulls UP)"] --- Tail["HORIZONTAL TAIL\nTail Downforce L_tail pushes DOWN"]
    end
    Gust["Updraft Gust Raises Alpha (+Delta Alpha)"] --> TailFix["Wing lifts more behind CG AND\nTail downforce weakens or reverses"]
    TailFix --> Restore["Net NOSE-DOWN Restoring Pitch Moment!\n(dCm/dAlpha negative: Stable!)"]
```

Now hit a vertical gust of wind that suddenly pitches the nose **UP** (increasing Angle of Attack $\alpha$):
1. Because the **Wing Lift** acts *behind* the CG, the extra lift pushes the back of the airplane **UP** $\rightarrow$ nose pitches **DOWN**!
2. Even stronger: the gust reduces the **tail's downward angle of attack** (making it push down *less*, or even briefly lift *up*!), which lifts the tail **UP** $\rightarrow$ nose pitches **DOWN**!
3. The airplane automatically lowers its own nose, sheds the excess AoA, and returns smoothly to its trimmed airspeed! (Formally, the pitching moment slope with respect to AoA is negative: $\frac{\partial C_m}{\partial \alpha} < 0$.)

### The Neutral Point & Static Margin
Now slide the Center of Gravity slowly **backward** (loading heavy luggage in the aft baggage compartment). As $x_{cg}$ moves aft toward the wing and tail, that restoring nose-down lever arm gets shorter and shorter!

There is one exact spot along the fuselage—called the **Neutral Point ($x_{np}$)** (the aerodynamic center of the *entire* wing-plus-tail airplane)—where the restoring moment drops to **ZERO** ($\frac{\partial C_m}{\partial \alpha} = 0$). Move the CG behind the Neutral Point, and the airplane becomes **statically UNSTABLE**: a tiny upward bump makes the nose pitch *higher*, which creates *more* nose-up torque, pitching it straight into an unrecoverable stall or flat spin!

Engineers quantify longitudinal stability with the **Static Margin ($SM$)**—the distance between CG and Neutral Point expressed as a fraction of Mean Aerodynamic Chord ($\bar{c}$):

$$
SM = \frac{x_{np} - x_{cg}}{\bar{c}}
$$

- Typical stable transport / GA aircraft: **$SM \approx +5\%\text{ to }+25\%$** ($x_{cg}$ safely ahead of $x_{np}$).
- Modern fly-by-wire fighters (F-16, Eurofighter): deliberately built with **negative** static margin ($SM \approx -2\%$) for blinding agility, kept upright 100 times per second by flight-control computers!

### The Forward vs. Aft CG Trade-Off (and Why Airbus Built Tail Trim Tanks!)
Now compare flying the exact same airplane at **Forward CG** vs. **Aft CG** (still safely inside the certified envelope!):

| Aerodynamic Property | Forward CG (Large Static Margin) | Aft CG (Small Static Margin) |
| :--- | :--- | :--- |
| **Tail Downforce Required** | **Large!** (Long nose-heavy lever arm) | **Small!** (Nearly balanced!) |
| **Total Wing Lift Needed ($W + L_{\text{tail}}$)** | **Higher!** | **Lower!** |
| **Induced + Trim Drag** | **Higher** $\rightarrow$ **Slower cruise & higher fuel burn!** | **Lower** $\rightarrow$ **Faster cruise & lower fuel burn!** |
| **Stall Speed ($V_{S1}$)** | **Slightly HIGHER** (wing carries extra tail downforce!) | **Slightly LOWER!** |
| **Stick Force per $g$ / Pitch Stability** | Heavy, rock-solid, hard to flare on landing | Light, twitchy, easy to over-$g$ or stall; harder spin recovery! |

**Here is the real-world engineering masterpiece:** Because aft CG cuts trim drag by **2–4%**—worth tens of millions of dollars a year in kerosene across an airline fleet—engineers on the **Concorde**, **Airbus A300-600R**, **A330/A340**, and **Airbus A380** built a dedicated **Trim Tank** right inside the **horizontal stabilizer in the tail!**

Once climbing through FL250, the fuel computers automatically pump thousands of kilograms of Jet-A **backward into the tail fin**, deliberately sliding the CG right back near the aft limit to erase trim drag for the entire 12-hour cruise—and then automatically pump it back forward before descent so the pilots have crisp, rock-solid stability for landing!

---

## 6.3 The Two Longitudinal Dances: Short-Period vs. Phugoid

Trim an airplane strictly hands-off in level flight, give the yoke one brisk nudge, and let go completely. You won't just see one motion—you will trigger **two completely different oscillations** superimposed on each other:

### 1. The Short-Period Mode (Fast, Heavily Damped — 1 to 3 Seconds)
A crisp, fast pitching bounce where **Angle of Attack ($\alpha$) changes rapidly** while **airspeed barely changes**. On any well-designed airplane, aerodynamic damping from the horizontal tail slapping up and down through the air kills the short-period wobble in **1–2 cycles** (often dead-beat in under 2 seconds!). *(If short-period damping ever goes bad—as can happen with a badly tuned autopilot or flight-control failure—pilots trigger terrifying **Pilot-Induced Oscillations (PIO)**!)*

### 2. The Phugoid Mode (Slow, Dreamy Rollercoaster — 20 to 120+ Seconds)
Once the 2-second short-period bounce vanishes, keep your hands in your lap and watch the horizon for the next two minutes! The airplane enters a slow, lazy, sweeping **rollercoaster**—climbing 300 feet while slowing 15 knots, then gently pitching nose-down, diving 300 feet while accelerating 15 knots, then swinging smoothly back up again!

Notice what is happening physically during a **Phugoid**: **Angle of Attack ($\alpha$) stays practically CONSTANT!** The airplane is simply trading **potential energy ($mgh$)** back and forth into **kinetic energy ($\frac{1}{2}mV^2$)** like a giant frictionless pendulum swinging in the sky—damped only very weakly by aerodynamic drag!

In 1908, British polymath **Frederick Lanchester** (who actually *coined* the word "phugoid" from Greek roots meaning "flight-like") derived an astonishingly simple formula for the exact **period ($T$, in seconds)** of a phugoid oscillation—and look what *cancels out* of his equation: **weight, wingspan, wing area, and air density ALL CANCEL OUT!** It depends **ONLY on True Airspeed $V$ and Gravity $g$!**

$$
T_{\text{phugoid}} \approx \frac{\sqrt{2}\,\pi\, V}{g} \approx 0.138\, V_{\text{ft/s}} \approx \mathbf{0.233\, V_{\text{KTAS}}} \text{ seconds}
$$

Wait—check that magic number!
- A Cessna 172 cruising at **$100\text{ KTAS}$** has a phugoid period of $0.233 \times 100 \approx \mathbf{23\text{ seconds}}$!
- A Bonanza cruising at **$160\text{ KTAS}$** has a phugoid period of $0.233 \times 160 \approx \mathbf{37\text{ seconds}}$!
- A Boeing 737 MAX cruising at **$450\text{ KTAS}$** has a phugoid period of $0.233 \times 450 \approx \mathbf{105\text{ seconds}}$ (nearly two full minutes per rollercoaster wave)!

*(We are going to grab a stopwatch and test Lanchester's 1908 formula live in Sim Lab 6.1—and watch it nail your simulator within seconds!)*

---

## 6.4 Lateral-Directional Coupling: The Tug-of-War Between Spiral and Dutch Roll

In pitch, the airplane only moves in one plane. The moment you bank or yaw, however, **roll and yaw become permanently married**—you literally cannot have one without triggering the other!

Two opposing aerodynamic restoring springs fight a permanent tug-of-war:

1. **Dihedral Effect ($C_{l_\beta} < 0$, Roll Stability Due to Sideslip):** Notice how most airplane wings angle slightly **upward** from root to tip (**dihedral**—or are **swept backward**, which creates *powerful* effective dihedral!). When a gust drops your right wing, the airplane starts **sideslipping to the right**. Because the lowered right wing meets that sideways wind at a **higher local Angle of Attack** (and on a swept wing, presents a *less-swept* leading edge straight into the wind!), the lowered right wing generates **more lift** and automatically rolls the airplane **back upright**!
2. **Weathercock Stability ($C_{n_\beta} > 0$, Directional Stability):** That tall vertical tail fin at the back acts just like a barn-roof weathervane: when the airplane sideslips to the right, wind hits the right side of the vertical fin and swings the nose **right** into the relative wind!

Now watch what happens depending on **which spring wins the tug-of-war**:

| Winner of the Tug-of-War | Resulting Dynamic Mode | What the Pilot Sees & Feels |
| :--- | :--- | :--- |
| **Weathercock ($C_{n_\beta}$) >> Dihedral ($C_{l_\beta}$)**<br>*(Straight-wing GA planes: C172, Bonanza, DC-3)* | **Spiral Divergence**<br>*(Slow, sneaky—non-oscillatory!)* | A tiny wing drop causes sideslip $\rightarrow$ strong weathercock yaws the nose *into* the turn faster than weak dihedral can level the wing $\rightarrow$ outside wing speeds up, banking steeper $\rightarrow$ a slow, tightening **graveyard spiral** over 30–60 seconds! Easy to correct visually, lethal in clouds without instruments. |
| **Dihedral / Sweep ($C_{l_\beta}$) >> Weathercock ($C_{n_\beta}$)**<br>*(Swept-wing jets: 707, Learjet 35A, 737 MAX, Praetor 600, Falcon 8X, A380)* | **Dutch Roll**<br>*(Waggling figure-8 oscillation — 3 to 6 sec period!)* | Nose yaws left $\rightarrow$ right swept wing swings forward into the wind and generates huge extra lift, rolling left wing down $\rightarrow$ fin snaps nose back right $\rightarrow$ left wing rolls up! The wingtips trace sideways figure-8s like an ice skater gliding down a Dutch canal! |

### Why Swept-Wing Jets Need Yaw Dampers (The Boeing 707 Story)
When Boeing test-flew the swept-wing **Dash-80 (Boeing 707 prototype)** in 1954, engineers found that a $35^\circ$ swept wing generates **colossal effective dihedral**—especially at high altitude where thin air weakens aerodynamic damping! Without electronic help, a swept-wing jet like a **Learjet 35A** or **Boeing 737 MAX** will wallow in an infuriating, nauseating—and occasionally **divergent**!—Dutch Roll that a human pilot's reflex delay often accidentally makes *worse* if they fight it with ailerons!

The cure? The **Yaw Damper (YD)**—a tiny rate-gyro computer that senses yaw rate the millisecond it begins and kicks micro-pulses of **opposing rudder** $90^\circ$ out of phase before the human pilot even notices the nose twitch! On the **Learjet 35A**, flying above FL250 with both Yaw Dampers failed isn't just uncomfortable—it is a flight-envelope limitation!

---

## 6.5 Adverse Yaw & Taildragger Ground Loops: Two Classic Gotchas

### Adverse Yaw (Why You Need Rudder Pedals to Turn)
Roll a **Douglas DC-3** or **Cessna 172** sharply to the **LEFT** without touching the rudder pedals, and look straight over the glareshield: **the nose initially swings RIGHT—away from your turn!**

Why? To roll left, the **right aileron deflects DOWN** (increasing camber and lift on the right wing) while the **left aileron deflects UP** (decreasing lift on the left wing). Remember Chapter 3: **more lift = more induced drag!** So the rising right wing suddenly pulls backward harder than the falling left wing, yanking the nose **RIGHT** (**Adverse Yaw**)!

Engineers tame adverse yaw with three clever tricks:
- **Differential Ailerons:** The *up*-going aileron deflects much farther than the *down*-going aileron, adding parasite drag on the falling wing to match the induced drag on the rising wing.
- **Frise Ailerons:** The leading edge of the up-going aileron pokes down below the wing belly into the airflow, creating balancing parasite drag.
- **Roll Spoilers & ARI (Aileron-Rudder Interconnect):** Jets like the **737 MAX**, **A300-600R**, **Praetor 600**, and **A380** pop upward **flight spoilers** on the *down-going* wing—which simultaneously kill lift AND create **proverse** drag pulling the nose *into* the turn!

### The Taildragger Ground Loop: Physics of an Inverted Pendulum
Ever wondered why landing a **Douglas DC-3** or Piper Cub demands dancing feet on the rudder pedals until you park at the chocks, whereas a tricycle-gear **Cessna 172** or **Boeing 737** practically steers itself straight down the asphalt?

Compare where the **Center of Gravity (CG)** sits relative to the **Main Landing Gear** (the pivot point of tire friction!):

- **Tricycle Gear (CG AHEAD of Main Wheels):** If the airplane swerves slightly left, inertia pushes the forward CG straight ahead while main-tire side friction pulls from *behind*—creating a **restoring torque** that automatically straightens the airplane! **Statically STABLE** (like pulling a shopping cart by the front!).
- **Conventional / Taildragger Gear (CG BEHIND Main Wheels — e.g., DC-3):** The CG trails *behind* the main tires! If the nose swerves even $3^\circ$ left, the heavy tail's forward momentum swings outward to the right around the main wheels—creating a **DESTABILIZING torque** that swings the nose *harder* left, which creates *more* centrifugal force, which swings the tail faster until the wingtip scrapes the pavement in a full $180^\circ$ **Ground Loop**! **Statically UNSTABLE**—literally like trying to push a shopping cart backward by the rear wheels!

> [!TIP]
> **The Taildragger Rule:** Never stop flying a taildragger until it is tied down in the hangar! Stop the *very first half-degree* of yaw with crisp, immediate rudder pulses—because once the CG swings past the main-gear pivot line, centrifugal torque grows faster than rudder authority can catch it!

---

## Desktop Flight Simulator Lab Experiments

---

### Sim Lab 6.1: Timing the Phugoid Against Lanchester's 1908 Formula ($T \approx \frac{\sqrt{2}\pi V}{g}$)

* **Goal:** Measure your aircraft's real phugoid rollercoaster period with a stopwatch at two different airspeeds and compare your live flight-test data against Frederick Lanchester's 1908 analytical equation $T \approx 0.233\,V_{\text{KTAS}}$!
* **Recommended Aircraft & Sim:**
  * **Primary:** Beechcraft Bonanza A36 (Black Square) or Cirrus SR22T G6 (MSFS).
  * **Stock Equivalent:** Default Cessna 172 Skyhawk (MSFS 2020/2024 or X-Plane 12).
* **Exact Sim Setup:**
  * Altitude: **$6,000\text{ ft}$ MSL**, Clear skies, **Wind 0 kt (zero turbulence!)**, ISA. Autopilot **OFF**, Auto-Trim **OFF**.
* **Step-by-Step Flight Test Procedure:**
  1. **Test 1 (Slow Cruise — e.g., $90\text{ KTAS}$ C172 / $110\text{ KTAS}$ Bonanza):** Trim the airplane **meticulously hands-off** in level flight at $6,000\text{ ft}$. Verify altitude and speed stay rock-steady for 15 seconds without touching the yoke.
  2. Smoothly **pull the nose up** to slow the airplane by **$-15\text{ knots}$** (do NOT touch throttle or trim!), then **release the yoke completely (hands in your lap!)**. *(Keep wings gently level with tiny aileron nudges only if needed so spiral divergence doesn't turn you!)*
  3. Watch the short-period wobble die in 2 seconds, then start your **stopwatch** at the **first speed minimum (highest crest of the rollercoaster)**!
  4. Time **two or three full crest-to-crest cycles** and divide by the number of cycles to get your exact average **Phugoid Period $T$ (seconds)**! Notice whether the waves get smaller (positively dynamically damped) or hold steady!
  5. **Test 2 (Fast Cruise — e.g., $115\text{ KTAS}$ C172 / $160\text{ KTAS}$ Bonanza):** Re-trim meticulously at the faster speed, disturb by $-15\text{ knots}$, release hands-off, and time the new phugoid period!
* **Data Table & Expected Observations:**

| Test Run | Trimmed KTAS ($V$) | Predicted Lanchester Period ($0.233 \times V_{\text{KTAS}}$) | Measured Period $T$ (sec) | Error (%) | Damping Behavior |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Test 1 (Slow)** | e.g., 90 / 110 kt | **21.0 s / 25.6 s** | __________ | Usually $< 10\%$! | Slowly damps out |
| **Test 2 (Fast)** | e.g., 115 / 160 kt | **26.8 s / 37.3 s** | __________ | Usually $< 10\%$! | Longer, slower wave! |

* **What You Just Proved:** Without knowing a single spec about the airplane's wing or weight, a 1908 energy-conservation equation predicted the exact heartbeat of your simulator's flight model within a couple of seconds!

---

### Sim Lab 6.2: Provoking Swept-Wing Dutch Roll (Yaw Damper OFF vs. ON)

* **Goal:** Experience authentic high-altitude swept-wing **Dutch Roll** firsthand, witness why ailerons alone struggle to damp it, and watch the **Yaw Damper** kill it instantaneously!
* **Recommended Aircraft & Sim:**
  * **Primary:** Gates Learjet 35A (Flysimware — MSFS), Boeing 737 MAX 8 (iFly — MSFS), Embraer Praetor 600 (Working Title — MSFS 2024), or Dassault Falcon 8X (Aerobask — X-Plane 12).
  * **Stock Equivalent:** Default Citation CJ4 or Boeing 737-800 / Citation X (MSFS or X-Plane 12).
* **Exact Sim Setup:**
  * Altitude: **FL300–FL350** (thin air weakens aerodynamic yaw damping, making Dutch Roll vivid!). Clear skies, Wind **0 kt**, ISA.
  * Speed: Stabilized cruise (~250 KIAS / M 0.74).
* **Step-by-Step Flight Test Procedure:**
  1. Trim level at FL320, disengage **Autopilot**, and switch **YAW DAMPER = OFF** (on Learjet 35A, turn off both Primary & Secondary YD!).
  2. Give the **rudder pedals one crisp, moderate left-right doublet** (push left rudder ~1/3 travel for 0.5 sec, then center your feet cleanly!). **Take hands and feet off the controls.**
  3. Watch the horizon, the slip-skid bar, and the wingtips: feel the jet enter a classic **yaw-roll coupling waggle** (wingtip tracing sideways figure-8s every ~4–6 seconds!). Note whether it damps slowly, persists, or gently grows!
  4. **Try damping it manually with AILERONS only:** Notice how mistimed aileron inputs can easily feed the oscillation!
  5. Now flick **YAW DAMPER = ON**—watch the oscillation vanish **dead cold in less than one cycle!**
* **What You Just Proved:** Swept wings buy high-speed Mach performance at the direct price of overpowering dihedral-to-weathercock coupling—which is why the Yaw Damper is a mission-critical aerodynamic stabilizer, not a passenger-comfort luxury.

---

### Sim Lab 6.3: Forward vs. Aft CG — Stall Speed, Stability, and Fuel-Burn Audit

* **Goal:** Quantify the exact aerodynamic penalty of Forward CG vs. the trim-drag savings (and twitchier pitch handling) of Aft CG in the same aircraft at identical gross weight!
* **Recommended Aircraft & Sim:**
  * **Primary:** Beechcraft Baron 58 (Black Square), Pilatus PC-12/47 (SWS), or Airbus A300-600R (iniBuilds — watch its real Aft Trim Tank in action!).
  * **Stock Equivalent:** Default Cessna 172 or Boeing 737-800 (adjust payload stations so **Total Gross Weight stays IDENTICAL** while shifting **CG %MAC**!).
* **Exact Sim Setup:**
  * Altitude: **$8,000\text{ ft}$** (prop) or **FL330** (jet), Clear skies, **Wind 0 kt**, ISA.
  * **Run A (Forward CG):** Load passengers/cargo strictly in the **forward seats/nose baggage** to place CG near the **forward certified limit** (note exact Total Weight and `%MAC`).
  * **Run B (Aft CG — SAME TOTAL WEIGHT!):** Move the exact same pounds of payload to the **aft seats/aft cargo** to place CG near the **aft certified limit** (keep Total Weight within $\pm 10\text{ lb}$!).
* **Step-by-Step Flight Test Procedure:**
  1. **Run A (Forward CG):**
     - Stabilize level at fixed cruise power (e.g., 65% power or fixed N1/fuel flow). Record **stabilized KTAS**, **Elevator Trim Position** (notice heavy nose-up trim!), and **Fuel Flow**.
     - Slow cleanly to a $1g$ level stall and record **exact $V_{S1}$** and notice how much aft yoke pull is needed right down to the break!
  2. **Run B (Aft CG — Identical Weight):**
     - Stabilize level at the **exact same altitude and power setting**. Record **stabilized KTAS** (should be **2–5 kt faster**, or **lower fuel flow** for the same speed!), **Elevator Trim Position** (significantly less nose-up trim!), and **Fuel Flow**.
     - Perform a gentle pitch pulse and a $1g$ stall: notice the **lighter stick forces**, slightly **lower $V_{S1}$** (1–3 kt lower because the wing no longer lifts heavy tail downforce!), and **reduced static stability**!
  3. *(Bonus — A300-600R / A380X):* Watch the ECAM Fuel page passing FL250 as the aircraft automatically transfers fuel rearward into the **Trim Tank**—and watch pitch trim move closer to $0^\circ$ while cruise fuel flow ticks downward!
* **What You Just Proved:** Every pound of nose-heavy forward CG forces the horizontal tail to push down harder, forcing the wing to lift more weight, raising stall speed, and burning extra fuel every mile of the flight—while pushing CG too far aft shrinks your Static Margin toward zero!

---

[← Chapter 5: Spinning Air and Burning Kerosene](ch05_propellers_turboprops_and_jets.md) | [Table of Contents](index.md) | **[Next: Chapter 7 — When Half Your Engines Quit →](ch07_multiengine_asymmetry.md)**
