# Chapter 7: When Half Your Engines Quit

> *Everybody thinks adding a second engine gives you twice the safety. In reality, when one engine dies on a light twin, you don't lose fifty percent of your climb performance—you lose eighty to ninety percent of it, and the remaining good engine immediately tries to flip you upside down into the dirt.*

---

## 7.1 The 80% Climb Penalty & The Critical Engine (P-A-S-T)

Wait a minute—let's check that shocking claim with third-grade arithmetic right now!

Suppose you are flying a **Beechcraft Baron 58** with two 300-hp engines ($600\text{ hp}$ total available). Just to stay level at $V_{yse}$ ($101\text{ KIAS}$), suppose the airplane requires **$240\text{ hp}$** of Power Required ($P_R$).
- **Both engines running:** Excess Power $= 600 - 240 = \mathbf{360\text{ hp}}$ $\rightarrow$ roaring climb at **$1,500\text{ fpm}$**!
- **One engine dies:** You didn't lose half your climb—you lost **half your TOTAL power** ($600 \to 300\text{ hp}$), leaving Excess Power $= 300 - 240 = \mathbf{60\text{ hp}}$!!
- **Result:** Losing **50% of your engines** just wiped out **83% of your climb rate** (dropping from $1,500\text{ fpm}$ down to **$250\text{ fpm}$**)—and that's *before* we even count the giant drag penalty of the dead propeller and sideslip!

Now ask the next question: on a conventional twin like the **Baron 58**, **Douglas DC-3**, or **ATR 72-600** (where *both* propellers turn clockwise as seen from the cockpit), **which engine hurts MORE to lose—Left or Right?**

The answer is **the LEFT engine**—making the left engine the **Critical Engine**! And the reason is pure mechanics summarized by the classic mnemonic **P-A-S-T**:

1. **P — P-Factor (The Big One!):** At positive Angle of Attack (climb/slow flight), the **descending blade** on the right side of *each* propeller disk produces more thrust than the ascending left blade.
   - On the **LEFT** engine, the descending right blade sits **CLOSER to the fuselage** (short yaw lever arm $y_L$).
   - On the **RIGHT** engine, the descending right blade sits **FARTHER OUT from the fuselage** (long yaw lever arm $y_R > y_L$)!
   - Therefore, when the **LEFT** engine quits, the surviving **RIGHT** engine is pulling on a **longer lever arm**—generating a *bigger* yawing torque trying to spin you into the dead left engine!
2. **A — Accelerated Slipstream:** The stronger lift-boosting wash from that same descending blade sits farther outboard on the right wing—creating a bigger rolling moment (left wing down into the dead engine) when the left engine fails.
3. **S — Spiraling Slipstream:** The left engine's corkscrew slipstream normally blasts the left side of the vertical fin, helping counteract right-engine yaw. Lose the left engine and that helpful rudder-aiding air disappears; lose the right engine and the left engine's slipstream STILL blasts the left side of the fin, *helping* you keep it straight!
4. **T — Torque Reaction:** Clockwise rotation rolls the airframe **left**. Lose the left engine and right-engine torque rolls you *toward* the dead engine; lose the right engine and left-engine torque actually helps roll you *away* from the dead right engine!

*(Counter-rotating twins—like the Piper Seminole, Beechcraft Duchess, or WWII P-38 Lightning, where the right prop spins counter-clockwise—mirror both disks symmetrically around the fuselage, so **neither engine is critical**!)*

---

## 7.2 The Physics of $V_{mc}$: Why the Red Radial Line Lies to You

When the left engine quits at full takeoff power, the surviving right engine pulls forward with thrust $T$ at lateral moment arm $y_e$ from the fuselage centerline, creating a fierce **yawing torque** $N_{\text{thrust}} = T \cdot y_e$ swinging the nose left.

The ONLY thing stopping you from spinning inverted into the ground is your **vertical tail and rudder** pushing sideways at distance $l_v$ behind the Center of Gravity! That aerodynamic restoring torque scales with **dynamic pressure** ($\frac{1}{2}\rho V^2$):

$$
N_{\text{rudder}} = \frac{1}{2}\rho V^2 S_v l_v C_{n_{\delta_r}} \delta_{r,\max}
$$

Set the maximum rudder torque equal to the engine's yawing torque ($N_{\text{rudder}} = T \cdot y_e$) and solve for airspeed—and you just derived **$V_{mc}$ (Minimum Control Speed in the Air)** from first principles!

$$
V_{mc} = \sqrt{\frac{2\, T\, y_e}{\rho\, S_v\, l_v\, C_{n_{\delta_r}}\, \delta_{r,\max}}}
$$

**STOP AND STARE AT EVERY SINGLE SYMBOL IN THAT EQUATION!**

On the airspeed indicator of a Baron 58, there is a fixed **red radial line** painted at **$84\text{ KIAS}$**. That painted red line is ONLY valid under the exact sea-level certification conditions of **14 CFR § 23.149**: max sea-level takeoff power, critical engine failed and **windmilling**, aft-most CG, most unfavorable weight, takeoff flaps, gear UP, **and—CRITICAL!—up to $5^\circ$ of bank into the operating engine!**

Change ANY variable in that equation, and your **actual** $V_{mc}$ slides wildly up or down the dial—while the painted red line sits frozen at $84\text{ KIAS}$!

| Variable Changed | Effect on Formula | What Happens to ACTUAL $V_{mc}$? | Operational Reality |
| :--- | :--- | :---: | :--- |
| **Density Altitude INCREASES** (Naturally Aspirated) | Thrust $T$ drops with $\sigma$, while $\rho V_{\text{EAS}}^2$ stays fixed $\rightarrow$ numerator shrinks! | **$V_{mc}$ DECREASES!** | **DEADLY TRAP!** Above ~$5,000\text{–}8,000\text{ ft}$, $V_{mc}$ drops *below* stall speed $V_S$! If you practice $V_{mc}$ demos up high, you will **STALL AND SPIN** before you run out of rudder! *(Turbocharged/flat-rated twins keep full $T$ up to critical altitude, so $V_{mc}$ stays HIGH!)* |
| **Aft CG** | Rudder moment arm **$l_v$ SHRINKS!** | **$V_{mc}$ INCREASES!** | Shorter tail lever arm = weaker rudder = higher speed needed to hold straight! |
| **Bank Angle Drops from $5^\circ$ to $0^\circ$ (Wings Level!)** | You lose the horizontal lift component helping balance side force! | **$V_{mc}$ JUMPS +15 to +30 KNOTS!** | Trying to hold wings strictly level can raise a Baron's $V_{mc}$ from $84\text{ kt}$ up past **$105\text{ kt}$**—higher than Blue Line ($V_{yse}$)! |
| **Lighter Weight** | Horizontal component of lift ($L\sin 5^\circ = W\sin 5^\circ$) shrinks! | **$V_{mc}$ INCREASES!** | A light twin has *less* sideways lift from a $5^\circ$ bank to fight rudder side force! |
| **Propeller Feathered** | Eliminates huge windmilling drag torque on the dead side! | **$V_{mc}$ DECREASES!** | Feathering shrinks effective yaw torque immediately! |
| **Turbo / Cold Day** | Higher sea-level thrust $T$! | **$V_{mc}$ INCREASES!** | Cold winter sea-level mornings produce the highest true $V_{mc}$ of the year! |

> [!CAUTION]
> **The Single Most Important $V_{mc}$ Survival Rule:** If you ever reach full rudder deflection on one engine and the nose STILL starts slicing toward the dead engine, you are below actual $V_{mc}$! You cannot "pull up" or "add power" out of a $V_{mc}$ loss of control—adding power to the good engine *increases* $T \cdot y_e$ and flips you faster! **Immediate recovery: (1) REDUCE THROTTLE on the operating engine immediately** (erasing $T \cdot y_e$ to zero in 0.2 seconds!) AND **(2) PITCH DOWN** to regain airspeed!

---

## 7.3 Zero Sideslip ("Raise the Dead"): Why the Inclinometer Ball Lies on One Engine!

Every private pilot is trained from Hour 1 to *"step on the ball and keep the ball dead centered."*

Now watch what happens if you obey that rule on one engine with **wings strictly level**:
1. The right engine pulls forward on the right wing, trying to yaw the nose left.
2. You push hard on **right rudder**. The rudder pushes the tail to the **LEFT**—which means the rudder exerts a sideways aerodynamic force pushing the *entire airplane* to the **LEFT**!
3. If your wings are level ($0^\circ$ bank), the only force that can balance that leftward rudder push is the **fuselage flying crabbed sideways through the air (a massive sideslip toward the RIGHT!)** so the side of the fuselage pushes back against the wind!
4. Your slip-skid ball looks neatly centered—**meanwhile, the entire side of your fuselage is plowing sideways through the sky like a barn door**, adding colossal parasitic drag that routinely steals **150 to 300 feet per minute** of climb! On a light twin that only had $200\text{ fpm}$ of excess climb to begin with, flying wings-level ball-centered literally turns a climb into a **descent into the trees!**

Now watch the aerodynamic magic of **Zero Sideslip ("Raise the Dead")**:

```mermaid
flowchart LR
    subgraph Bad["Wings Level + Ball Centered (HIGH DRAG)"]
        direction TB
        B1["Rudder pushes airplane LEFT\n(to fight right-engine yaw)"] --> B2["Wings level = ZERO sideways lift"]
        B2 --> B3["Fuselage MUST crab sideways\n(Huge Sideslip Drag!)"]
        B3 --> B4["Climb rate collapses by 150-300 fpm!"]
    end
    subgraph Good["Bank 2-3 deg Into Good Engine + Ball Split Half-Width (ZERO SIDESLIP)"]
        direction TB
        G1["Bank 2-3 deg toward GOOD engine\n('Raise the Dead')"] --> G2["Tilted Lift creates horizontal\nforce L*sin(phi) pushing RIGHT"]
        G2 --> G3["L*sin(phi) EXACTLY balances\nleftward Rudder Side Force!"]
        G3 --> G4["Fuselage slices straight nose-first\n(Zero Sideslip = MAX CLIMB!)"]
    end
```

By banking just **$2^\circ\text{–}3^\circ$ toward the operating engine** ("Raise the dead engine slightly higher than the live one!"), the tilted wing lift supplies a gentle horizontal component $L\sin\phi$ pushing right—**perfectly canceling the rudder's leftward side force!** Now the fuselage slices **dead-straight nose-first through the air (Zero Sideslip, $\beta = 0^\circ$!)** with minimum drag!

And because gravity pulls the glass ball slightly downhill toward the lowered good wing, **true Zero Sideslip shows the inclinometer ball split roughly ONE-HALF BALL WIDTH toward the good engine!** *(Notice the distinction: **$5^\circ$ bank** gives minimum $V_{mc}$ for control; **$2^\circ\text{–}3^\circ$ bank + half-ball split** gives Zero Sideslip for maximum single-engine climb!)*

### Windmilling vs. Feathered Drag
Never underestimate a dead, unfeathered propeller: a spinning **windmilling propeller** driven backward by the oncoming air is extracting energy from your airspeed just like a wind turbine—generating **more drag than a solid flat metal disk the same diameter as the propeller!** On a Baron 58 or DC-3, a windmilling prop can easily cost **300–400 fpm** of climb—the entire difference between climbing safely over the ridge and crashing into it! Feathering turns the blades edge-on ($\beta \approx 85^\circ$), cutting dead-prop drag by **80–90%**.

### The $V_{mc}$ vs. $V_{yse}$ (Blue Line) Trap
Look at the **blue radial line** painted on every light twin's airspeed indicator: **$V_{yse}$** (Best Single-Engine Rate of Climb speed—essentially the single-engine $V_Y$!).
- Fly faster than $V_{yse}$ $\rightarrow$ excess parasite drag eats your precious 200 fpm climb.
- Fly slower than $V_{yse}$ $\rightarrow$ you slide down the steep backside of the power curve (induced drag explodes!) AND drift perilously close to $V_{mc}$!
- Remember: **Blue Line does NOT guarantee you CAN climb**—if you are heavy on a hot day above the twin's single-engine service ceiling (often only $5,000\text{–}7,000\text{ ft}$ on a naturally aspirated Baron!), Blue Line simply gives you the **minimum rate of sink**!

---

## 7.4 Tri-Jets, Quad-Jets, and $V_{MCG}$ on the Runway

Scale these exact same torque equations up to multi-engine jets in our fleet:

- **Tri-Jets (Dassault Falcon 8X):** The Falcon 8X has two wing-root/aft-fuselage engines (#1 Left, #3 Right) and one **centerline engine (#2)** sitting straight on the fuselage axis ($y_2 = 0$!). Lose Engine #2, and **yawing moment $T \cdot y_e = 0$**—you barely need a millimeter of rudder! Lose Engine #1 or #3, and because the engines are mounted tight against the aft fuselage (tiny moment arm $y_e$), asymmetric yaw is vastly milder than on an underwing twin!
- **Quad-Jets (Airbus A380-842):** Look under the gargantuan 262-foot wings of the A380! Engines #2 and #3 sit inboard; **Engines #1 and #4 sit way out outboard** with nearly **double the yaw moment arm ($y_{\text{outboard}} \approx 2\,y_{\text{inboard}}$)**!
  - Losing an **inboard engine (#2 or #3)** produces a manageable yawing torque.
  - Losing an **outboard engine (#1 or #4)** at takeoff thrust produces a **colossal yawing torque**—which is why the A380's vertical tail is as tall as an eight-story building and its flight computers automatically schedule rudder deflection and thrust asymmetry compensation!
- **$V_{MCG}$ (Minimum Control Speed on the Ground):** On the takeoff roll *before* you lift off, you cannot bank $5^\circ$ into the good engine (your wingtip would scrape the asphalt!), and nosewheel steering is deliberately ignored in certification (it's useless on wet/icy runways!). **$V_{MCG}$** is the minimum speed on the runway where **aerodynamic rudder alone** can hold the airplane within $30\text{ ft}$ of centerline when the critical (outboard) engine fails at full takeoff thrust! That is why takeoff decision speed **$V_1$ can NEVER be lower than $V_{MCG}$**!

---

## Desktop Flight Simulator Lab Experiments

---

### Sim Lab 7.1: Zero Sideslip ("Raise the Dead") vs. Wings-Level Climb Audit

* **Goal:** Prove quantitatively in flight that banking $2^\circ\text{–}3^\circ$ toward the operating engine with the ball split half-a-ball width ("Zero Sideslip") dramatically boosts single-engine climb rate over flying wings-level with the ball centered!
* **Recommended Aircraft & Sim:**
  * **Primary:** Beechcraft Baron 58 (Black Square — MSFS) or Douglas DC-3 (Duckworks — MSFS).
  * **Stock Equivalent:** Default Beechcraft Baron G58 (MSFS 2020/2024 or X-Plane 12).
* **Exact Sim Setup:**
  * Altitude: **$4,000\text{ ft}$ MSL**, Clear skies, **Wind 0 kt**, ISA ($+15^\circ\text{C}$ SL).
  * Weight: **90% MTOW** (makes single-engine excess climb tight and unmistakable!).
  * **All Auto-Rudder assists OFF!**
  * *(X-Plane 12 bonus: turn on Data Output `19` to read live **Sideslip Angle $\beta$** in degrees—watch $\beta$ drop literally to $0.0^\circ$ when you bank $2.5^\circ$ and split the ball!)*
* **Step-by-Step Flight Test Procedure:**
  1. Level at $4,000\text{ ft}$, clean (Gear UP, Flaps UP). Shut down and **FEATHER the LEFT (critical) engine** (Mixture Cut-Off + Prop Lever to FEATHER; verify blades stop!).
  2. Set **RIGHT engine** to Max Continuous Power (Full Throttle, Max RPM, proper mixture). Pitch cleanly for **Blue Line ($V_{yse}$)** ($101\text{ KIAS}$ Baron 58; $95\text{ mph} / 83\text{ kt}$ DC-3).
  3. **Run A (Wings-Level, Ball-Centered — The Wrong Way):** Hold the wings **strictly $0^\circ$ bank** on the attitude indicator and push whatever right rudder is needed to keep the **ball dead-centered** while holding exact $V_{yse}$. Wait 20 seconds to stabilize and record **Steady VSI (fpm)** (and $\beta$ if in X-Plane!).
  4. **Run B (Zero Sideslip — "Raise the Dead"):** Now bank **$2^\circ\text{–}3^\circ$ RIGHT** (into the live right engine!), relax just enough right rudder so the **ball sits half-a-ball width to the RIGHT**, and hold exact $V_{yse}$ on a steady heading! Wait 20 seconds to stabilize and record **Steady VSI (fpm)**!
  5. **Run C (Banked Into the DEAD Engine — The Worst Way):** Bank just $5^\circ$ LEFT (toward the dead engine) holding heading and $V_{yse}$—watch the climb rate collapse instantly into a sink!
* **Data Table & Expected Observations:**

| Technique (Holding Exact $V_{yse}$) | Bank Angle | Ball Position | Sideslip ($\beta$) | Measured Climb Rate (fpm) |
| :--- | :---: | :---: | :---: | :---: |
| **A. Wings-Level, Ball-Centered** | $0^\circ$ | Centered | ~$3^\circ\text{–}5^\circ$ crab! | Baseline (e.g., +100 to +150 fpm) |
| **B. Zero Sideslip ("Raise the Dead")** | **$2.5^\circ$ Right** | **½ Ball Right** | **~$0.0^\circ$!** | **+250 to +350 fpm (+150–200 fpm GAIN!)** |
| **C. Banked Into Dead Engine** | $5^\circ$ Left | Full Left | Huge! | **Negative / Sinking!** |

* **What You Just Proved:** Two-and-a-half degrees of bank toward the operating engine literally doubled your single-engine climb margin purely by straightening the fuselage into the wind!

---

### Sim Lab 7.2: Mapping the Moving $V_{mc}$ — Bank Angle, Aft CG & High Altitude

* **Goal:** Prove firsthand that $V_{mc}$ is a **moving aerodynamic boundary**, not a fixed painted red line—seeing how removing the $5^\circ$ bank spikes $V_{mc}$ upward while climbing to high altitude pulls $V_{mc}$ down into the stall!
* **Recommended Aircraft & Sim:**
  * **Primary:** Beechcraft Baron 58 (Black Square — MSFS) or ATR 72-600 (DeltaWing — X-Plane 12).
  * **Stock Equivalent:** Default Beechcraft Baron G58 (MSFS or X-Plane 12).
* **Exact Sim Setup:**
  * Clear skies, **Wind 0 kt**, ISA, **Auto-Rudder OFF**. Clean configuration (Gear UP, Flaps UP).
  * **Start at $5,000\text{ ft}$ AGL** (plenty of recovery altitude!).
* **Step-by-Step Flight Test Procedure:**
  1. **Test 1 (Baseline $5^\circ$ Bank into Good Engine, Low Altitude — ~$3,000\text{ ft}$):** Pull **LEFT** engine to idle (simulating failure, prop windmilling at high RPM—or feathered if you prefer consistent testing, just keep it identical across tests!). Set **RIGHT** engine to **FULL POWER**. Establish **$5^\circ$ RIGHT bank**.
  2. Smoothly pitch up to bleed airspeed at ~1 kt/sec while feeding in **right rudder** to hold heading. Record the **exact KIAS where you hit the FULL RIGHT RUDDER STOP** and the nose begins yawing left despite full rudder—that is your real **$V_{mc}$**! **Recover immediately: pull RIGHT throttle back + pitch down!**
  3. **Test 2 (Wings-Level $0^\circ$ Bank — Losing the $5^\circ$ Rule!):** Repeat at the same $3,000\text{ ft}$ altitude, but hold **wings strictly LEVEL ($0^\circ$ bank)**! Watch yourself run out of full right rudder **15 to 25 knots FASTER** than in Test 1!
  4. **Test 3 (High Altitude — $10,000\text{ ft}$ MSL, Naturally Aspirated Baron 58):** Climb to $10,000\text{ ft}$ (where the NA engine makes ~30% less thrust!). Repeat Test 1 with $5^\circ$ right bank—and watch the **STALL HORN blare and the wing stall BEFORE you ever hit the full rudder stop!** ($V_{mc}$ has dropped *below* $V_S$!)
* **What You Just Proved:** The painted red line is only one snapshot at sea level with $5^\circ$ of bank. Fly wings-level at sea level and you'll flip over well above redline; fly slow at $10,000\text{ ft}$ and you'll stall-spin before you ever run out of rudder!

---

### Sim Lab 7.3: Windmilling vs. Feathered Drag & Quad-Jet Outboard vs. Inboard $V_{MCG}$

* **Goal:** Measure the jaw-dropping drag penalty of an unfeathered windmilling prop, and compare inboard vs. outboard engine failures on a four-engine widebody!
* **Recommended Aircraft & Sim:**
  * **Part A (Windmilling vs. Feathered):** Beechcraft Baron 58 (Black Square), Douglas DC-3 (Duckworks), or ATR 72-600 (DeltaWing — X-Plane 12) / stock Baron G58.
  * **Part B (Quad-Jet Asymmetry):** Airbus A380-842 (FlyByWire A380X — MSFS) or Dassault Falcon 8X (Aerobask — X-Plane 12, comparing Center #2 vs. Outboard #1).
* **Exact Sim Setup:**
  * **Part A:** $4,000\text{ ft}$, ISA, Wind 0 kt, Clean.
  * **Part B:** Sea-level $12,000\text{-ft}$ runway (e.g., **KLAX** or **KJFK**), ISA, Wind 0 kt, Takeoff weight ~80% MTOW.
* **Step-by-Step Flight Test Procedure:**
  1. **Part A:** In the twin at $4,000\text{ ft}$, fail the LEFT engine (Mixture cut-off), **LEAVE the left prop lever FULL FORWARD (Windmilling!)**, set RIGHT engine full power, fly Zero Sideslip at $V_{yse}$, and record **VSI (fpm)** (likely sinking or barely +0 fpm!). Now pull the LEFT prop lever straight into **FEATHER**, watch the blades turn edge-on and stop, and record the **new VSI (fpm)**—watch your climb rate jump by **+250 to +400 fpm instantly!**
  2. **Part B (A380X or Falcon 8X):** Advance to takeoff thrust on the runway. Passing $115\text{ KIAS}$:
     - **Run 1:** Fail an **INBOARD** engine (A380 Engine #2; or Falcon 8X **Center Engine #2**). Notice how mild the rudder pedal deflection needed to track centerline is!
     - **Run 2:** Reset and fail an **OUTBOARD** engine (A380 Engine #1; or Falcon 8X **Left Engine #1**) at the exact same speed! Feel the **dramatically larger yaw moment** demanding deep opposite rudder right down the centerline!
* **What You Just Proved:** Drag on a dead windmilling propeller can literally consume 100% of a light twin's remaining climb margin, and on multi-engine jets, **lateral lever arm $y_e$** makes outboard engine failures a completely different animal from inboard or centerline failures.

---

[← Chapter 6: Why Airplanes Want to Fly Straight — Or Flip Over](ch06_stability_control_and_cg.md) | [Table of Contents](index.md) | **[Next: Chapter 8 — The Sound Barrier Next Door →](ch08_high_speed_transonic.md)**
