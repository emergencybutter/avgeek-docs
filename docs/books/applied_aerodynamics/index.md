# Sixteen Tons of Aluminum Hanging on Invisible Air
### Applied Aerodynamics & Aeronautical Engineering for Pilots

> [:material-book-arrow-down: Download Complete Book (EPUB)](../../epubs/books/applied_aerodynamics.epub)

> *Knowing the name of a V-speed is not the same thing as knowing what the air is doing to your wing. The sky does not read checklists, and it does not care how neatly you memorized a flashcard. It cares about momentum, pressure gradients, viscosity, angular momentum, and energy—and the moment you actually see those invisible forces, every lever in the cockpit stops feeling like magic and starts feeling like an extension of your own hands.*

---

## Preface: Why Memorization Fails (and How Your Desk Becomes a Wind Tunnel)

Here is a funny thing about how we teach people to fly airplanes.

A student pilot walks into ground school full of wonder about how a chunk of aluminum heavier than a city bus can leap off a strip of asphalt and hang six miles above the ground on nothing but clear blue sky. And within twenty minutes, somebody hands them a list of rules to memorize:

- *"Air moving over the top of a wing has to travel farther to meet the air from the bottom at the trailing edge, so it speeds up."* (Wrong—we will demolish that myth in Chapter 2.)
- *"Always pitch for airspeed and power for altitude—except when you don't."* (Wait—*why*?)
- *"Never fly slower than the red radial line on a twin."* (Except at high altitude, the airplane will stall and spin before you ever reach that red line!)
- *"Maneuvering speed protects the airplane from breaking."* (Until you unload the cabin—suddenly the speed that used to protect you can fold the wings! Or until you kick the rudder back and forth—ask anyone who studied Flight 587.)

When you only memorize rules of thumb, you are flying on borrowed recipes. Recipes work fine on a Tuesday afternoon in calm air at sea level. They fail you the exact second two unusual things happen at once—when it is 38°C at Leadville, or an engine quits at 6,000 feet with an aft center of gravity, or a microburst dumps forty knots of headwind out from under your wings half a mile from the threshold. In those five seconds, nobody has time to flip through a mental binder of flashcards. You either *feel* the physics in your bones, or you guess.

This book exists to replace fragile memorization with rock-solid physical intuition.

We are going to explore the elements of applied aerodynamics and aeronautical engineering that bear **directly on the real problems of flying operations**—in the proud tradition of Hugh H. Hurt's legendary *Aerodynamics for Naval Aviators*, updated for modern turbofans, glass cockpits, fly-by-wire control laws, and the extraordinary laboratory sitting on your desk right now.

Because here is the second secret of this book: **you do not have to take my word for a single equation.**

In 1901, Orville and Wilbur Wright grew frustrated because the published aerodynamic lift tables of their day were wrong. So they built a six-foot wooden box in the back room of their Dayton bicycle shop, bolted a fan to one end, hung tiny curved pieces of hacksaw blade on a bicycle-spoke balance inside, and measured nature directly. That wind tunnel unlocked human flight.

Today, if you have **Microsoft Flight Simulator 2020/2024** or **X-Plane 12** running on a PC, you have something the Wright brothers—and even NACA test pilots in 1955—would have wept to own. You have an interactive, zero-fatality, infinitely repeatable **flight-test wind tunnel** with live pitot-static instrumentation, real blade-element or multi-surface flight dynamics, selectable density altitudes, adjustable centers of gravity, controllable icing and microbursts, and instant fuel-flow telemetry.

In every single chapter of this book, we will first build the physics from scratch—starting from air molecules bumping into aluminum, deriving the real engineering equations, explaining what every symbol physically *means*, and telling the stories of the test pilots and engineers who discovered these boundaries the hard way. And then we will strap in and **prove the equation ourselves** with dedicated **Desktop Flight Simulator Lab Experiments**. You will plot your own drag polar, time your own phugoid oscillation against a 1908 formula, deliberately provoke Dutch Roll in a swept-wing jet with the yaw damper off, feel the invisible wall of Coffin Corner at FL470, and prove why ten extra knots over the threshold eats a third of the runway.

Once you have *watched* the math come alive on your own instruments, you will never forget it. You will never have to memorize it again.

---

## How to Run the Sim Labs: Turning Your Living Room into Edwards Air Force Base

Before you run a single flight-test lab, treat your simulator the way a flight-test engineer at Edwards or Istres treats an instrumented testbed. If hidden software assists are quietly moving your rudder or preventing stalls behind your back, you aren't measuring aerodynamics—you are measuring a nanny script.

### 1. Clean-Room Simulator Configuration

| Setting | MSFS 2020 / 2024 | X-Plane 12 | Why It Matters |
| :--- | :--- | :--- | :--- |
| **Flight Model** | **Modern** (never *Legacy*) | Default Blade-Element Flight Model (Experimental FM N/A in XP12) | Ensures multi-surface spanwise lift, stall progression, and propwash physics are active. |
| **Piloting Assists** | **ALL OFF** (Auto-Rudder, Auto-Trim, Stall Assist, Takeoff Assist = OFF) | Auto-Coordination = OFF; Stability Augmentation sliders = **0%** | Auto-rudder hides adverse yaw, P-factor, $V_{mc}$ asymmetry, and Dutch Roll! |
| **Damage / Stress** | Enable **Airframe Stress & Overspeed Warnings** (disable *instant crash reset* during $V$-$n$ or deep-stall labs if you want to inspect data) | Enable **Remove flying surfaces in over-G / over-$V_{ne}$** when testing limits, or toggle off to observe buffet beyond limit | Lets you inspect real structural and aerodynamic margins safely. |
| **Weather** | **Custom / Preset: Clear Skies**, Wind **0 kt** (unless a lab specifies crosswind, icing, or shear), **QNH 29.92 inHg / 1013 hPa**, **ISA (15°C at SL)** | **Manual Weather**, Clear, Wind **0 kt**, **29.92 inHg / 1013 hPa**, **15°C at SL** | Eliminates thermal drafts and wind-gradient noise from your data tables. |
| **Controls** | Linear sensitivity (0% deadzone / 0% reactivity dampening preferred for stability labs) | Linear response curves, hardware trim & rudder pedals calibrated | Lets you measure genuine control force/deflection trends and hands-off stability. |

> [!TIP]
> **X-Plane 12 Built-In Flight-Test Telemetry:** Open *Settings → Data Output* and check **Show in Cockpit** for: `3` (Speeds: KIAS, KEAS, KTAS, GS), `4` (Mach, VVI, G-load), `13` (Trim/Flap/Slat), `18` (Pitch/Roll/Headings), `19` (AoA, Sideslip $\beta$, Flight-Path Angle $\gamma$), and `64` (Total Lift & Drag in lbs!). X-Plane literally hands you a live wind-tunnel force balance on screen.

> [!TIP]
> **MSFS 2020 / 2024 Built-In Telemetry:** Enable **Developer Mode** (*General Options → Developers → Developer Mode ON*), then open *Debug → Aircraft → Forces* or *Debug → Aircraft → Flight Model / Speeds / Weight & Balance* to visualize real-time lift vectors, stall zones across the wing, exact AoA, exact CG `%MAC`, and parasite vs. induced drag breakdown. (You can also run every lab purely from cockpit gauges—just like a real test pilot!)

### 2. Aircraft Fleet & Substitutions

Throughout the labs, you will see recommendations from the high-fidelity aircraft covered elsewhere in this documentation library—ranging from classic radial taildraggers to modern fly-by-wire widebodies:

- **Piston Singles & Taildraggers:** Douglas DC-3 (Duckworks), Cirrus SR22T G6, Beechcraft Bonanza A36 / A36TC (Black Square), Lancair Legacy RG / Turbo (Flysimware)
- **Piston Multiengine:** Beechcraft Baron 58 / 58P (Black Square)
- **Turboprops:** Piper M500 / FSR500, Daher TBM 850 (Black Square), Pilatus PC-12/47 (SWS), ATR 72-600 (DeltaWing — X-Plane 12)
- **Business Jets:** Embraer Phenom 300E (FSReborn), Gates Learjet 35A (Flysimware), Embraer Praetor 600 (Working Title), Dassault Falcon 8X (Aerobask — X-Plane 12)
- **Airliners:** Boeing 737 MAX 8 (iFly), Airbus A300-600R (iniBuilds), Airbus A380-842 (FlyByWire A380X)

Don't own a specific payware add-on? **No problem.** Every single lab also lists a **stock equivalent** (default Cessna 172, Beechcraft Baron G58, TBM 930, Citation CJ4, Airbus A320neo, Boeing 737-800, etc.) that comes bundled with MSFS or X-Plane 12. The laws of physics don't check your receipts.

### 3. Flight-Test Discipline

Real test pilots follow three simple rules that separate clean data from noisy impressions:

1. **Trim before you test.** Never start a phugoid, Dutch Roll, or glide-polar run while fighting out-of-trim stick pressure. Stabilize for at least 20–30 seconds hands-off first.
2. **Change one variable at a time.** If you test Aft CG *and* drop 2,000 lbs of fuel *and* climb 5,000 feet simultaneously, you won't know which variable moved the needle.
3. **Write the numbers down.** Use the blank data tables provided in every lab. Seeing your measured numbers fall within 3–5% of a century-old equation is one of the deepest thrills in aviation.

---

## Standard Constants & Symbols Quick Reference

Keep this pocket reference handy as you read through the chapters:

| Symbol | Quantity | Standard Sea-Level (ISA) Value / Units |
| :--- | :--- | :--- |
| $\rho_0$ | Air density (ISA sea level) | $1.225\text{ kg/m}^3$ ($0.002377\text{ slugs/ft}^3$) |
| $p_0$ | Atmospheric pressure (ISA sea level) | $1013.25\text{ hPa}$ ($29.92\text{ inHg}$, $2116.2\text{ lb/ft}^2$) |
| $T_0$ | Temperature (ISA sea level) | $15^\circ\text{C} = 288.15\text{ K}$ ($59^\circ\text{F} = 518.67^\circ\text{R}$) |
| $a_0$ | Speed of sound (ISA sea level) | $340.29\text{ m/s} = 661.47\text{ kt}$ |
| $g$ | Gravitational acceleration | $9.80665\text{ m/s}^2 = 32.174\text{ ft/s}^2$ |
| $\gamma$ | Ratio of specific heats for dry air | $1.40$ |
| $R$ | Specific gas constant for dry air | $287.05\text{ J/(kg}\cdot\text{K)}$ |
| $\sigma$ | Density ratio ($\rho / \rho_0$) | $1.000$ at ISA sea level |
| $q$ | Dynamic pressure ($\frac{1}{2}\rho V^2$) | $\text{Pa}$ or $\text{lb/ft}^2$ |
| $\alpha$ | Angle of Attack (AoA) | Degrees or radians |
| $\beta$ | Sideslip angle | Degrees or radians |
| $\phi$ | Bank angle | Degrees or radians |
| $n$ | Load factor ($L / W$) | Dimensionless ($g$'s) |
| $AR$ | Wing Aspect Ratio ($b^2 / S$) | Dimensionless |
| $1\text{ kt}$ | Nautical mile per hour | $1.6878\text{ ft/s} = 0.5144\text{ m/s} = 1.1508\text{ mph}$ |

---

## Table of Contents

| Chapter | Title & Core Physics | Sim Labs Included |
| :--- | :--- | :--- |
| **[Chapter 1](ch01_atmosphere_and_airspeed.md)** | **The Ocean of Air**<br>ISA, hydrostatic pressure, density altitude, Bernoulli's equation, the IAS–CAS–EAS–TAS–Mach ladder, compressibility error, and crossover altitude. | High-Density-Altitude Takeoff (Leadville/Aspen); IAS-vs-TAS-vs-Mach Climb to FL410; Pitot & Static Blockage Forensics |
| **[Chapter 2](ch02_lift_circulation_and_stall.md)** | **How Wings Really Hold Up an Airplane**<br>Demolishing the equal-transit-time myth, downwash + pressure gradients + circulation, boundary layers & Reynolds number, critical AoA, accelerated stalls ($V_s\sqrt{n}$), planforms, cuffs, and T-tail deep stall. | Stalling at High Speed ($V_s\sqrt{n}$); Rectangular vs. Tapered vs. Cuffed Wing Stalls; T-Tail Deep Stall & Stick Pusher |
| **[Chapter 3](ch03_drag_power_and_backside.md)** | **The Price of Staying Aloft**<br>Parasite vs. induced drag, wingtip vortices & aspect ratio, $L/D_{\max}$ & Green Dot, Thrust-Required vs. Power-Required curves, prop vs. jet best-range speed, Carson's speed, and the Region of Reversed Command. | Plotting Your Own Glide Polar; Flying Behind the Power Curve; Prop vs. Jet Best-Range & Carson's Speed Audit |
| **[Chapter 4](ch04_takeoff_climb_and_energy.md)** | **Trading Altitude, Speed, and Fuel**<br>Specific excess power, $V_X$ vs. $V_Y$, service & absolute ceilings, Breguet range & endurance, step climbs, ground-effect aerodynamics, balanced field length ($V_1/V_R/V_2$), and hot-and-high ops. | Ground-Effect Cushion & Early-Liftoff Trap; Balanced Field Length & $V_1$-Cut; Step-Climb Specific Range Audit |
| **[Chapter 5](ch05_propellers_turboprops_and_jets.md)** | **Spinning Air and Burning Kerosene**<br>Blade element theory, helical tip Mach limits, constant-speed governors, blade twist, left-turning tendencies (P-factor, torque, slipstream, precession), Beta/Reverse, Brayton cycle, bypass ratio & propulsive efficiency, and turboprop flat-rating. | PT6A Torque-to-ITT Crossover Climb; Left-Turning Tendencies & Gyroscopic Precession; Beta Disk Drag vs. High-Bypass Spool Lag |
| **[Chapter 6](ch06_stability_control_and_cg.md)** | **Why Airplanes Want to Fly Straight — Or Flip Over**<br>Static vs. dynamic stability, downward tail force, Neutral Point & Static Margin, aft-CG trim-drag savings & Trim Tanks, phugoid ($T \approx \sqrt{2}\pi V/g$) vs. short-period modes, dihedral, Dutch Roll & yaw dampers, spiral divergence, adverse yaw, and taildragger ground loops. | Measuring the Phugoid Period; Swept-Wing Dutch Roll with Yaw Damper OFF; Forward vs. Aft CG Handling & Fuel Burn |
| **[Chapter 7](ch07_multiengine_asymmetry.md)** | **When Half Your Engines Quit**<br>Critical engine P-A-S-T physics, why $V_{mc}$ moves with density altitude, weight, CG, and the 5° bank rule, windmilling vs. feathered drag, Zero Sideslip ("Raise the Dead"), the $V_{mc}$ vs. $V_{yse}$ trap, and tri-/quad-jet asymmetry. | Zero Sideslip vs. Wings-Level Climb Audit; Mapping the Moving $V_{mc}$; Windmilling vs. Feathered Drag & Quad-Jet $V_{MCG}$ |
| **[Chapter 8](ch08_high_speed_transonic.md)** | **The Sound Barrier Next Door**<br>Speed of sound $a = \sqrt{\gamma RT}$, Critical Mach $M_{cr}$, shock-induced separation, Mach Tuck & Mach Trim, wing sweep ($\cos\Lambda$) & spanwise drift, supercritical airfoils, Coffin Corner at FL450–FL510, and $V_{MO}/M_{MO}$ crossover. | Triggering Mach Tuck & Testing Mach Trim; Coffin Corner Bank-Angle Buffet at FL450+; High-Speed Drag Divergence Fuel Audit |
| **[Chapter 9](ch09_maneuvering_vg_and_loads.md)** | **Bending Aluminum Without Breaking It**<br>Load factor $n = 1/\cos\phi$, building the $V$-$n$ diagram, limit vs. 1.5× ultimate loads, why $V_A \propto \sqrt{W/W_{\max}}$, gust load factor & $V_B$, rudder-reversal vertical-fin failure, and Fly-By-Wire load-factor envelope protections. | Light vs. Heavy $V_A$ & Corner Speed Lab; Conventional vs. Fly-By-Wire Envelope Protections |
| **[Chapter 10](ch10_approach_landing_and_weather.md)** | **Meeting the Pavement — And the Sky's Traps**<br>Flaps & slats, kinetic energy stopping ($E = \frac{1}{2}mV^2$) & the +10 kt penalty, carbon vs. steel brakes, dynamic hydroplaning ($V_p = 9\sqrt{p_{\text{tire}}}$), crosswind & taildragger landings, wake vortices, SLD icing & tailplane stall, and microburst windshear energy. | +10-Knot Penalty, Spoilers & Hydroplaning Audit; Crosswind Crab/Sideslip & Taildragger Wheel vs. 3-Point; Microburst Windshear & SLD Icing Lab |

---

Ready to step outside and weigh the invisible ocean sitting on top of your head?

**[Begin Reading — Chapter 1: The Ocean of Air →](ch01_atmosphere_and_airspeed.md)**
