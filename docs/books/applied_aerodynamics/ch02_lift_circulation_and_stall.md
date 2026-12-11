# Chapter 2: How Wings Really Hold Up an Airplane

> *Almost everyone who has ever taken a science class was taught a famous, neat, utterly false explanation of how an airplane wing creates lift. And the strangest part? The truth is actually much simpler—and far more useful when you are banking thirty degrees onto final approach.*

---

## 2.1 Let's Murder the Equal-Transit-Time Myth Once and For All

You have almost certainly heard the bedtime story. Maybe it was printed in your ground-school textbook with a cheerful blue arrow:

*"The top of a wing is curved and the bottom is flat. When an air molecule splits at the leading edge, the top half has a longer path to travel than the bottom half. Because the two halves MUST meet back up at the trailing edge at the exact same time, the air on top has to speed up—and by Bernoulli's principle, faster air means lower pressure, which sucks the wing upward!"*

Stop and ask one mischievous five-year-old question: **Why on Earth would two air molecules care about meeting back up at the trailing edge?** Did they get married before hitting the leading edge? Did they make a dinner reservation at the aileron hinge?

Of course not! There is **no law of physics** called the "Equal Transit Time Theorem." In actual wind-tunnel smoke videos, the air flowing over the top of a lifting wing doesn't just move fast enough to tie the bottom air—it moves **vastly faster**, arriving at the trailing edge **long before** the parcel that went underneath! The two parcels never see each other again.

Even better, you can demolish that myth with three five-second observations from any airshow:

1. **Aerobatic airplanes fly upside down!** If the curved "hump" on top were what made lift, rolling inverted would slam the pilot straight into the dirt. Yet a Pitts Special or Extra 300 with a completely **symmetrical** airfoil—identical top and bottom—flies inverted all afternoon!
2. **Paper airplanes and balsa gliders have completely flat wings**—literally zero difference in path length between top and bottom! Yet they glide across a room just fine.
3. **Stick your bare hand out the window of a car doing 60 mph.** Hold it flat: zero lift. Now tilt the front edge up by ten degrees: *wham!* Your hand shoots violently toward the roof. Your hand is not a magical tear-drop hump—you simply gave it an **Angle of Attack**.

So if equal transit time is garbage, **how does a wing *really* hold up sixteen tons of aluminum?**

---

## 2.2 Three Lenses on One Physical Reality: Newton, Euler, and Circulation

Whenever you see pilots and physicists arguing online about *"Is lift caused by Bernoulli or by Newton?"*, smile quietly. That's like arguing whether a car moves forward because the engine burns gasoline or because the tires push backward on the road. **Both are true—they are two descriptions of the exact same conservation of momentum!**

Let's look at a wing slicing through the air at a positive **Angle of Attack ($\alpha$)**—the angle between the wing's **chord line** (a straight line from leading edge to trailing edge) and the **relative wind** (the direction the oncoming air hits the wing).

### Lens 1: Newton's Third Law — The Wing Is an Air-Shovel (Downwash)
Air is a sticky, continuous fluid. As the wing moves forward tilted upward at angle $\alpha$, air strikes the bottom surface and gets deflected downward. Even more dramatically, air flowing over the smoothly curved upper surface *hugs* the downward-sloping back half of the wing and leaves the sharp trailing edge flowing **downward** (this smooth departure from a sharp trailing edge is enforced by viscosity and is called the **Kutta Condition**).

The entire ribbon of air behind the wing—the **downwash**—has been bent downward! If a wing deflects mass flow rate $\dot{m}$ (kilograms of air per second) downward with an average vertical velocity $w$, then by Newton's Second and Third Laws ($F = \dot{m}\,w$), the air must push the wing **upward** with an equal and opposite force: **Lift**.

Wait—how much air are we talking about? A cruising Boeing 737 MAX weighing $150,000\text{ lb}$ pushes roughly **seven tons of air downward every single second**! You can even see this in photographs of jets flying just above a flat stratus cloud deck: they literally carve a deep canyon straight down through the top of the clouds behind them.

### Lens 2: Streamline Curvature & Pressure Gradients (Euler + Bernoulli)
Now ask: *how* does a wing tell a molecule of air three feet above the aluminum skin to bend downward? It doesn't reach out with tiny invisible hands. The only way a fluid transmits a force across empty space is through **pressure differences**.

Think of driving a car fast around a banked turn. To curve your path inward toward the center of the circle, something must push inward with centripetal force $m V^2 / R$, where $R$ is the radius of curvature. For a parcel of air curving along a streamline over a wing, **Euler's normal momentum equation** says the exact same thing:

$$
\frac{\partial p}{\partial n} = \frac{\rho V^2}{R}
$$

Here $n$ points outward from the center of curvature of the streamline. Wherever air streamlines **curve downward** over the convex upper surface of a wing, the pressure *near* the wing surface MUST be **lower** than the ambient atmospheric pressure farther up—otherwise the air would fly off in a straight line instead of curving down!

And now watch Bernoulli return—completely legitimately, with zero equal-transit nonsense: as air approaches that low-pressure trough sitting on top of the wing, the pressure gradient literally *sucks* the air forward, **accelerating** it along the streamline ($p + \frac{1}{2}\rho V^2 = p_t$). Meanwhile, under the wing, the flow slows down and curves the opposite way, creating a zone of **higher** pressure (typically contributing about 25–35% of total lift, while the suction peak on top contributes roughly 65–75%).

Sum those surface pressures over every square inch of the upper and lower skin, and the net upward pressure force equals the exact downward momentum flux $\dot{m}\,w$ of the downwash! Newton and Bernoulli aren't rivals—they are **bookkeepers balancing the same ledger** (one counts the force on the wing skin, the other counts the momentum left behind in the wake).

### Lens 3: Kutta–Joukowski Circulation ($\Gamma$)
In the early 1900s, Martin Kutta and Nikolai Joukowski discovered an astonishing mathematical shortcut. If you subtract the uniform freestream velocity from the velocity field around a lifting wing, what is left looks like a net **swirl**—a clockwise **circulation** ($\Gamma$, measured in $\text{m}^2/\text{s}$) wrapped around the airfoil (adding speed on top, subtracting speed on the bottom).

Their theorem proves that for any two-dimensional airfoil section of any shape, the lift per unit wingspan $L'$ is simply:

$$
L' = \rho V \Gamma
$$

That single line of elegance—**the Kutta–Joukowski Theorem**—is the foundation of modern wing design, propeller blade-element theory, and why wingtip vortices *must* exist (by Helmholtz's vortex theorem, that bound circulation $\Gamma$ cannot just end in mid-air at the wingtip—it peels off downstream as two giant trailing tornadoes, which we'll dissect in Chapter 3!).

---

## 2.3 The Lift Equation: Every Pilot's Master Lever

Combine dynamic pressure $q = \frac{1}{2}\rho V^2$, the total wing planform area $S$, and a dimensionless number $C_L$ (**Coefficient of Lift**) that captures the airfoil shape and **Angle of Attack ($\alpha$)**, and you arrive at the master equation of flight:

$$
L = \frac{1}{2}\rho V^2 S C_L
$$

Let's read every symbol like a mechanic inspecting an engine:

- $\rho$ — Air density. You can't turn a dial to change it (other than climbing or descending).
- $S$ — Wing area. Fixed in aluminum (unless you slide out Fowler flaps!).
- $V$ — True Airspeed (and notice $\frac{1}{2}\rho V^2 = \frac{1}{2}\rho_0 V_{\text{EAS}}^2$, which is directly what your Airspeed Indicator reports!). Notice it is **squared**: double your speed, and you quadruple the available lift!
- $C_L$ — The **Coefficient of Lift**. For a fixed flap configuration below stall, $C_L$ increases **almost linearly with Angle of Attack $\alpha$** (at roughly $0.10$–$0.11$ per degree, near the classic thin-airfoil slope of $2\pi$ per radian!).

For a **cambered** (curved) airfoil, $C_L$ is still positive at $\alpha = 0^\circ$—you actually have to tilt the nose slightly *down* (typically $-2^\circ$ to $-4^\circ$, called the **zero-lift AoA**, $\alpha_{L=0}$) to get zero lift. For a **symmetrical** airfoil, $\alpha_{L=0} = 0^\circ$.

And here is the operational punchline of $L = \frac{1}{2}\rho V^2 S C_L$: in steady level flight, lift MUST equal weight ($L = W$). Therefore, as you slow down ($V$ drops), you MUST increase $C_L$ by raising your Angle of Attack $\alpha$ so the product $V^2 C_L$ stays constant. You can keep trading speed for AoA... right up until the air refuses to stay glued to the wing.

To see *why* air suddenly lets go of the wing, we have to zoom in with a microscope to the last millimeter of air touching the aluminum.

---

## 2.4 The Boundary Layer, Reynolds Number, and Why Wings Stall

Up until 1904, classical fluid equations had a comical embarrassment called **d'Alembert's Paradox**: if you pretend air has zero friction (inviscid), the math predicts that a wing generates **zero drag** and **never stalls**, even at a $60^\circ$ angle of attack! Every engineer knew that was nonsense, yet nobody could solve the full Navier–Stokes equations with viscosity included.

Then a 29-year-old German physicist named **Ludwig Prandtl** delivered an eight-minute paper at Heidelberg that invented modern aerodynamics. Prandtl realized that air viscosity is tiny—so almost everywhere in the sky, the air behaves as if it were frictionless. **Except** inside a razor-thin blanket right against the aluminum skin—often only a millimeter to a few centimeters thick—called the **Boundary Layer**.

Right at the metal surface, air molecules literally stick to the paint ($V = 0$, the **no-slip condition**). Just a few millimeters out, the air is screaming along at full freestream speed. Across that thin shear layer, friction fights inertia. The ratio of those two forces is a famous dimensionless number named after Osborne Reynolds:

$$
Re = \frac{\rho V c}{\mu}
$$

where $c$ is the wing chord length and $\mu$ is the air's dynamic viscosity.
- A toy balsa glider flies at $Re \approx 50,000$ (sticky, syrup-like relative to its size).
- A Cessna 172 wing flies at $Re \approx 3\text{–}6\text{ million}$.
- An Airbus A380 wing flies at $Re \approx 50\text{–}80\text{ million}$.

Inside the boundary layer, the flow takes one of two personalities:

1. **Laminar Boundary Layer:** Smooth, glassy sheets of air sliding past each other like stacked playing cards. **Very low skin-friction drag**—which is why sleek sailplanes and the **Lancair Legacy** work obsessively to keep laminar flow across the first 40–60% of the wing chord (and why bugs or rain droplets on a Lancair's leading edge cost noticeable knots!). **Weakness:** Low momentum near the surface—it peels off the wing easily when pushed uphill against rising pressure.
2. **Turbulent Boundary Layer:** Chaotic, swirling micro-eddies churning vigorously from the outer flow down to the metal skin. **Higher skin-friction drag**, BUT because those eddies constantly pump fresh, high-energy momentum down to the surface, **a turbulent boundary layer hangs onto the wing far more tenaciously!**

Now watch what happens over the upper surface of a wing as you pull back on the yoke and increase Angle of Attack $\alpha$:

- Near the leading edge, the air whips sharply around the nose into a ferocious **low-pressure suction peak** (minimum pressure).
- From that suction peak back to the trailing edge, the air has to climb **uphill** from very low pressure back up to ambient atmospheric pressure! Engineers call this an **Adverse Pressure Gradient** ($\partial p/\partial x > 0$). It is literally like coasting a bicycle uphill without pedaling.
- At low AoA ($4^\circ$), the boundary layer coasts cleanly up the hill all the way to the trailing edge.
- At moderate AoA ($10^\circ$–$14^\circ$), the suction peak gets deeper and the uphill climb gets steeper. The slow air right next to the skin near the trailing edge runs out of momentum, slows to a dead stop, and **reverses direction**! The airflow peels away from the skin—**Flow Separation**—forming a churning, dead wake.
- At the **Critical Angle of Attack ($\alpha_{\text{crit}}$)**—typically **$15^\circ$–$18^\circ$** for most conventional wings—that separation zone surges rapidly forward across the upper wing. Smooth downward deflection collapses, $C_L$ plunges off a cliff, drag explodes, and the wing **stalls**.

```mermaid
xychart-beta
    title "Lift Coefficient (CL) vs. Angle of Attack (Alpha) - Cambered Airfoil"
    x-axis "Angle of Attack (degrees)" [-4, 0, 4, 8, 12, 15, 16, 18, 22]
    y-axis "Lift Coefficient (CL)" -0.2 --> 1.8
    line [-0.15, 0.25, 0.65, 1.05, 1.40, 1.58, 1.60, 1.15, 0.85]
```

> [!TIP]
> **Why Tiny Fins Sit on Wings (Vortex Generators):** Walk up to a **Phenom 300E**, **Learjet 35A**, **Boeing 737 MAX**, or a modified **Baron / Bonanza**, and you will see rows of thumb-sized metal blades sticking straight up along the top of the wing! Why on Earth would engineers bolt little drag-making tabs onto a smooth wing? Those are **Vortex Generators (VGs)**. Each tiny fin spins up a miniature tornado that deliberately scoops energetic outer air down into the tired boundary layer, delaying flow separation to a higher $\alpha_{\text{crit}}$ (and keeping ailerons or elevators effective at low speed or high Mach!). They trade a tiny sliver of cruise drag for huge low-speed or transonic grip.

---

## 2.5 The Two Most Dangerous Myths About Stalls

Because flow separation depends on the **geometry of the adverse pressure gradient**, a wing stalls at its **Critical Angle of Attack ($\alpha_{\text{crit}}$)**—and **NEVER** strictly at a magic number on the airspeed indicator!

Pause and burn that into your mind: **An airplane can stall at ANY airspeed, ANY pitch attitude, and ANY power setting.**

Let's prove it straight from the Lift Equation. In level $1g$ flight ($L = W$), the stall speed $V_{S1}$ occurs when $C_L = C_{L,\max}$:

$$
W = \frac{1}{2}\rho V_{S1}^2 S C_{L,\max} \quad \Longrightarrow \quad V_{S1} = \sqrt{\frac{2W}{\rho S C_{L,\max}}}
$$

Now suppose you haul back on the stick during a steep banked turn, or yank out of a dive, creating a **load factor** $n = L/W$ (meaning the wings are now generating $n$ times the airplane's weight in lift). Solve for the new stall speed—the **Accelerated Stall Speed**:

$$
n W = \frac{1}{2}\rho V_{s,\text{acc}}^2 S C_{L,\max} \quad \Longrightarrow \quad V_{s,\text{acc}} = V_{S1}\sqrt{n}
$$

Look at what that innocent-looking $\sqrt{n}$ does in a level coordinated bank (where $n = 1/\cos\phi$, as we'll prove in Chapter 9):

| Bank Angle ($\phi$) | Load Factor ($n = 1/\cos\phi$) | Stall Speed Multiplier ($\sqrt{n}$) | Example: Airplane with $V_{S1} = 60\text{ KIAS}$ |
| :---: | :---: | :---: | :---: |
| **$0^\circ$ (Wings Level)** | $1.00\,g$ | $1.00\times$ | $60\text{ KIAS}$ |
| **$30^\circ$** | $1.15\,g$ | $1.07\times$ | $64\text{ KIAS}$ |
| **$45^\circ$** | $1.41\,g$ | $1.19\times$ | $71\text{ KIAS}$ |
| **$60^\circ$** | $2.00\,g$ | $1.41\times$ | **$85\text{ KIAS}$ (+41%!)** |
| **$75^\circ$** | $3.86\,g$ | $1.96\times$ | **$118\text{ KIAS}$ (Nearly Double!)** |

### The Base-to-Final Skidding-Turn Trap
This single equation explains the deadliest recurring accident in general aviation.

Picture a pilot turning from base to final at $70\text{ KIAS}$ in an airplane that stalls at $55\text{ KIAS}$ wings-level. A crosswind pushes them wide—they are about to **overshoot the runway centerline**. Instinct screams: *"Don't bank steeper, steep banks feel scary low to the ground!"* So instead of banking properly (or going around!), the pilot **steps hard on the inside rudder pedal** to yank the nose around toward the runway, while holding **opposite aileron** to stop the airplane from rolling steeper, and pulling back on the yoke to keep the nose from dropping.

Look at the aerodynamic catastrophe they just constructed:
1. Back-pressure raises $\alpha$ and load factor $n$, driving $V_{s,\text{acc}}$ right up toward $70\text{ KIAS}$.
2. The skidding inside rudder slows the **inside wing** relative to the outside wing, AND the **opposite aileron** droops the inside wing's aileron *downward*—locally **increasing the inside wing's camber and angle of attack!**
3. The inside wing hits $\alpha_{\text{crit}}$ **first** while the outside wing is still flying!
4. The airplane snaps violently **over-the-top inverted into a spin** at $400\text{ ft}$ AGL—far too low to recover.

> [!CAUTION]
> **The Golden Rule of Stall Recovery:** Stall recovery is ALWAYS—first, foremost, and non-negotiably—**REDUCE ANGLE OF ATTACK** (unload the wing by pushing forward on the stick/yoke). Power helps minimize altitude loss, and rudder prevents yaw/spin, but **no amount of engine power can un-stall a wing that is held above $\alpha_{\text{crit}}$!**

---

## 2.6 Planforms, Washout, Cuffs, and the Terrifying T-Tail Deep Stall

Not all wings stall the same way. If the **wingtips** stall before the **wing roots**, two nasty things happen at once: first, your **ailerons** (mounted out near the tips) instantly turn into useless chunks of dead metal; second, one tip always stalls a millisecond before the other, snapping you violently into an uncommanded wing-drop and spin!

Aerodynamicists spend sleepless nights forcing the **inboard root** of the wing to stall *first* while the **outboard tips** keep flying happily:

- **Rectangular ("Hershey Bar") Wing (Cessna 172, Piper Cherokee):** Naturally stalls at the **root first**! Why? Because induced downwash from the wingtips reduces the effective AoA out near the tips. Benign, docile, and forgiving—at the cost of slightly higher induced drag.
- **Tapered Wing (Lancair Legacy, DC-3, Bonanza, Baron, Learjet):** Lighter structurally and lower induced drag—**but** because the chord is narrower at the tip (lower local Reynolds number and higher local lift coefficient), a pure tapered wing naturally wants to **tip-stall first**! That is why an uncoordinated stall in a **Lancair Legacy** or **DC-3** will snap a wing down crisply if you aren't centered on the rudder ball.
- **Geometric Washout (Twist):** To tame tapered wings, designers physically **twist** the wingtips nose-down by $2^\circ$–$4^\circ$ relative to the root. When the root reaches $16^\circ$ and stalls, the tips are still cruising happily at $12^\circ$–$14^\circ$, keeping the ailerons alive!
- **Discontinuous Leading-Edge Cuff (Cirrus SR22 / SR22T):** Walk out to a Cirrus wing and run your fingers along the leading edge two-thirds of the way out—you will feel a sharp stair-step notch where the outer wing's leading edge juts forward and droops downward! That NASA-developed **cuffed outboard wing** generates a vigorous streamwise vortex at the notch (acting like an aerodynamic fence) AND gives the outer wing a much higher local $\alpha_{\text{crit}}$. Even when the inboard wing stalls completely, the cuffed outer wing keeps generating lift and roll control, making the SR22 famously spin-resistant!

### The T-Tail Deep Stall ("Superstall")
Now look at the back of a **Learjet 35A**, **Embraer Phenom 300E**, **CRJ**, or the classic **BAC One-Eleven** and **Hawker Siddeley Trident**: the horizontal tail is perched high atop the vertical fin, cleanly out of the jetwash during cruise.

In October 1963, test pilot Mike Lithgow took the prototype **BAC One-Eleven** up to test aft-CG stalls. He slowed the jet smoothly past $\alpha_{\text{crit}}$. The swept wing stalled—and because swept wings stall at the tips first (behind the CG!), the nose pitched **upward** instead of downward. As the pitch angle climbed past $25^\circ$–$35^\circ$, the enormous, turbulent, dead-air wake streaming off the stalled wing and rear-mounted engine nacelles **rose straight upward and swallowed the high T-tail whole!**

```mermaid
flowchart LR
    A["Swept Wing Stalls\n(Tips stall first: aft lift lost)"] --> B["Nose Pitches UP\n(Alpha surges past 25-35 deg)"]
    B --> C["Turbulent Wing & Nacelle Wake\nBlankets High T-Tail"]
    C --> D["Elevator Loses Pitch Authority\n(Locked in Stable Deep Stall)"]
    D --> E["Vertical Sink 5,000+ fpm\nZero Recovery Without Chute"]
```

Lithgow pushed the control column all the way forward against the instrument panel. Nothing happened. The elevator was waving helplessly inside dead, zero-velocity wake air. The airplane locked into a rock-steady, nose-high **Deep Stall**—pancaking flat at thousands of feet per minute all the way to the ground, killing all seven flight-test crew aboard.

That tragedy reshaped every T-tail jet built since 1964. Because a pilot *cannot* be allowed to reach deep-stall AoA, T-tail jets like the **Learjet 35A**, **Phenom 300E**, and **Praetor 600** are equipped with dual AoA vanes driving a **Stick Shaker** (rattling the yoke violently well before stall) followed by a hydraulic or electric **Stick Pusher** that literally shoves the control column forward with 50–80 pounds of force to break $\alpha$ *before* the wing wake can ever touch the tail!

---

## Desktop Flight Simulator Lab Experiments

---

### Sim Lab 2.1: Stalling at High Speed — Proving $V_{s,\text{acc}} = V_{S1}\sqrt{n}$

* **Goal:** Shatter the "stall = low airspeed" instinct forever by stalling an airplane cleanly at **40–50% above its normal $1g$ stall speed**, and quantitatively verify $V_{s,\text{acc}} = V_{S1}\sqrt{n}$.
* **Recommended Aircraft & Sim:**
  * **Primary:** Beechcraft Bonanza A36 (Black Square) or Lancair Legacy RG (Flysimware — MSFS 2024).
  * **Stock Equivalent:** Default Cessna 172 Skyhawk (MSFS 2020/2024 or X-Plane 12).
* **Exact Sim Setup:**
  * Altitude: **$6,000\text{ ft}$ MSL**, Clear skies, Wind **0 kt**, ISA ($+15^\circ\text{C}$ SL).
  * Configuration: **Clean** (Gear UP, Flaps UP). Mid-weight (~70% fuel).
  * *(Enable X-Plane Data Output `4` G-load + `19` AoA, or use a cockpit G-meter / MSFS DevMode Debug Forces window.)*
* **Step-by-Step Flight Test Procedure:**
  1. **Baseline $1g$ Stall ($0^\circ$ bank):** Reduce throttle to idle, maintain $6,000\text{ ft}$ smoothly as airspeed bleeds off at ~1 kt/sec. Note the **exact KIAS** and **AoA** at stall horn and at full aerodynamic break ($V_{S1}$). Recover smoothly (unload, level wings, add power).
  2. **45° Banked Accelerated Stall ($n \approx 1.41\,g$):** Climb back to $6,000\text{ ft}$ at cruise speed ($110\text{ KIAS}$ C172 / $140\text{ KIAS}$ A36). Roll into a coordinated **$45^\circ$ steep turn**, reduce power slightly so speed bleeds gently while you **hold $6,000\text{ ft}$ strictly level** (watch VSI = 0 and G-meter $\approx 1.41\,g$). Record the exact KIAS and AoA at stall warning and break! Recover immediately by **unloading back-pressure FIRST**, then rolling wings level.
  3. **60° Banked Accelerated Stall ($n \approx 2.00\,g$):** Repeat in a level coordinated **$60^\circ$ bank** (holding $6,000\text{ ft}$ strictly level so load factor holds $2.0\,g$). Watch the stall horn scream and the wing break while your airspeed indicator reads dramatically above $V_{S1}$!
  4. **Bonus — High-Speed Pull-Up Stall:** Dive gently to $120\text{ KIAS}$ (C172) or $150\text{ KIAS}$ (Bonanza)—staying below $V_A$!—and pull smoothly and firmly back to ~2.5–3.0 $g$. Watch the stall horn bark at cruise speed, and notice that the **AoA at break is IDENTICAL** to your $50\text{ KIAS}$ $1g$ stall!
* **Data Table & Expected Observations:**

| Test Condition | Measured Load Factor ($n$) | Predicted $V_{S1}\sqrt{n}$ | Measured Stall KIAS | Measured $\alpha_{\text{crit}}$ |
| :--- | :---: | :---: | :---: | :---: |
| **Wings-Level $1g$ Clean** | $1.00\,g$ | $V_{S1}$ (e.g., ~50 C172 / ~64 A36) | __________ | ~15°–17° |
| **45° Level Bank** | $1.41\,g$ | $1.19 \times V_{S1}$ (~60 / ~76 kt) | __________ | **Same $\alpha_{\text{crit}}$!** |
| **60° Level Bank** | $2.00\,g$ | $1.41 \times V_{S1}$ (~71 / ~90 kt) | __________ | **Same $\alpha_{\text{crit}}$!** |

* **What You Just Proved:** Your airspeed indicator had a completely different number every single time, yet the **Critical Angle of Attack** never moved by a single degree—and every stall speed lined up cleanly with $V_{S1}\sqrt{n}$.

---

### Sim Lab 2.2: Rectangular vs. Tapered vs. Cuffed Wing Stall Personalities

* **Goal:** Compare firsthand how wing planform design transforms stall behavior—from a docile rectangular root-stall, to a crisp tapered wing-drop, to NASA's spin-resistant cuffed wing.
* **Recommended Aircraft & Sim:**
  * **Aircraft A (Rectangular Wing):** Default Cessna 172 (MSFS or X-Plane 12).
  * **Aircraft B (High-Taper Wing):** Lancair Legacy RG (Flysimware — MSFS 2024) or Douglas DC-3 (Duckworks — MSFS).
  * **Aircraft C (Cuffed Leading-Edge Wing):** Cirrus SR22T G6 (Working Title — MSFS).
* **Exact Sim Setup:**
  * Altitude: **$6,500\text{ ft}$ MSL**, Clear, Wind **0 kt**, ISA. Clean configuration. **All piloting assists OFF.**
* **Step-by-Step Flight Test Procedure:**
  1. In **each** of the three aircraft, trim level at $1.4\,V_{S1}$, pull power to idle, and slow steadily while holding altitude.
  2. **Test 1 (Coordinated Stall):** Keep the turn coordinator / slip-skid ball strictly centered with rudder all the way through the stall break. Notice the roll stability and aileron authority right at the break.
  3. **Test 2 (Uncoordinated Skid — Simulated Base-to-Final Trap):** Climb back to $6,500\text{ ft}$. As you approach 5 knots above stall speed, add **a quarter-ball of left rudder skid** while holding wings level with slight right aileron, and keep pulling smoothly back. Observe the difference in wing-drop violence!
  4. **In the Cirrus SR22T specifically:** Hold full aft stick smoothly in a wings-level coordinated stall and gently rock the ailerons left and right *during* the mushing stall—feel how the **cuffed outboard wing panels** stay unstalled and preserve roll control even as the inboard wing is fully stalled! *(Wait—don't try rolling with ailerons during a stall in the Lancair Legacy or DC-3 unless you want to inspect the ground spinning rapidly through the windshield!)*
* **Expected Observations:**
  * **C172 (Rectangular):** Gentle nose-bobbing mush; mild wing drop only if heavily uncoordinated.
  * **Lancair Legacy / DC-3 (Tapered):** Much crisper, sharper break; even slight rudder uncoordination triggers a brisk wing drop toward the low/skidding wing as the tapered outer panel stalls.
  * **Cirrus SR22T (Cuffed):** High descent rate mush with remarkably stubborn lateral roll control remaining on the cuffed outer panels.
* **What You Just Proved:** Wing geometry is not merely cosmetic—planform taper, washout, and leading-edge cuffs literally dictate whether an uncoordinated pilot gets a gentle warning or an instant inverted departure.

---

### Sim Lab 2.3: T-Tail Deep Stall & Stick-Pusher Boundary Exploration

* **Goal:** Observe the AoA progression, Stick Shaker, and Stick Pusher protection logic on a swept-wing T-tail business jet—and compare what happens if you inhibit/override it into high-AoA territory.
* **Recommended Aircraft & Sim:**
  * **Primary:** Gates Learjet 35A (Flysimware — MSFS) or Embraer Phenom 300E (FSReborn — MSFS 2024).
  * **Stock Equivalent:** Citation CJ4 (MSFS 2020/2024) or Citation X (X-Plane 12).
* **Exact Sim Setup:**
  * Altitude: **$15,000\text{ ft}$ MSL** (plenty of recovery room!). Clear, Wind **0 kt**, ISA.
  * Weight/CG: Load toward the **aft end of the CG envelope** (where T-tail pitch-up tendencies are strongest). Clean configuration (Flaps UP, Gear UP).
* **Step-by-Step Flight Test Procedure:**
  1. Stabilize level at $15,000\text{ ft}$ at $200\text{ KIAS}$, Autopilot & Autothrottle **OFF**, Yaw Damper **ON**.
  2. Retard throttles to **IDLE** and hold $15,000\text{ ft}$ smoothly as airspeed decays toward the low-speed cue (red/amber band on PFD or AoA indexer).
  3. Watch the **AoA gauge / PFD AoA indicator** (not just knots!). Record the exact KIAS and AoA where:
     - Airframe buffet / low-speed cue begins
     - **Stick Shaker** fires (audible clatter + yoke shake)
     - **Stick Pusher** fires (sharp forward pitch impulse shoving the nose down to unload $\alpha$!)
  4. Recover smoothly to $15,000\text{ ft}$.
  5. *(Optional — Learjet 35A / Advanced Test):* On the Learjet 35A pedestal/panel, test what happens if you pull rapidly into high AoA vs. letting the Stall Warning/Pusher system work normally. Note how dramatically faster the pitch-up wants to run away at aft CG compared to a straight-wing piston single!
* **What You Just Proved:** On a swept T-tail jet, the aircraft's Stall Protection System isn't a luxury gimmick—it is an aerodynamic fence preventing the wing's stalled wake from ever swallowing the high horizontal stabilizer.

---

[← Chapter 1: The Ocean of Air](ch01_atmosphere_and_airspeed.md) | [Table of Contents](index.md) | **[Next: Chapter 3 — The Price of Staying Aloft →](ch03_drag_power_and_backside.md)**
