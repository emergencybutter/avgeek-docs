# Chapter 8: Throwing Stuff Backward as Hard as Possible

Imagine you are sitting on a rolling office chair on a slick wooden floor, holding a big basket of bowling balls in your lap.

You want to move forward across the room, and you're not allowed to touch the floor with your feet. What do you do?

You grab a bowling ball and heave it **backward** as hard as you can! As the bowling ball flies backward, your chair zips **forward**! Throw a steady stream of bowling balls backward—one every second—and you accelerate smoothly across the office (while probably getting fired by facilities management).

Congratulations: you have just invented **every aircraft and rocket propulsion system in human history!**

Whether it's a wooden Wright Flyer propeller, a screaming F-22 turbofan, a hypersonic scramjet, or a Saturn V moon rocket—**every single engine obeys the exact same Newton's Third Law principle**: grab mass, throw it backward faster than it was going, and feel the forward reaction push called **Thrust!**

Write down the rate of momentum you throw backward per second, and you get the universal **Thrust Equation**:

$$T = \dot{m} (V_e - V_\infty) + (p_e - p_\infty) A_e$$

*(Ignore the second pressure term for air-breathing engines where exhaust pressure matches outside air $p_e \approx p_\infty$—it matters mostly for rockets in a vacuum!)* Look at the main term:

$$T = \dot{m} (V_e - V_\infty)$$

Here:
- **$\dot{m}$** is the **mass flow rate**—how many kilograms of stuff you grab every second.
- **$V_\infty$** is the speed the air enters the front of your engine (your airplane's flight speed).
- **$V_e$** is the exhaust speed you throw it out the back!

Now pause and notice something **mind-blowingly clever** hiding inside that little equation!

---

## The Fat-Barrel Secret: Why Throwing *More* Air *Slower* Saves a Fortune in Fuel!

Suppose you need **10,000 Newtons of thrust**. Look at $T = \dot{m}(V_e - V_\infty)$. You have two totally different ways to get 10,000 Newtons:
- **Strategy A (Skinny Firehose):** Grab a **small** amount of air ($\dot{m} = 10\text{ kg/s}$) and blast it backward **super fast** ($\Delta V = 1,000\text{ m/s}$). Thrust $= 10 \times 1,000 = 10,000\text{ N}$!
- **Strategy B (Giant Leaf Blower):** Grab a **huge** amount of air ($\dot{m} = 100\text{ kg/s}$) and nudge it backward **gently** ($\Delta V = 100\text{ m/s}$). Thrust $= 100 \times 100 = 10,000\text{ N}$!

Both give the **exact same thrust**! So which one burns less fuel?

Let's check the **kinetic energy** you had to dump into the exhaust stream every second! Remember kinetic energy is $\frac{1}{2} m V^2$—it grows with the **SQUARE** of velocity!
- **Strategy A wasted energy:** $\frac{1}{2} (10) (1,000)^2 = \mathbf{5,000,000\text{ watts}}$!
- **Strategy B wasted energy:** $\frac{1}{2} (100) (100)^2 = \mathbf{500,000\text{ watts}}$—**TEN TIMES LESS ENERGY** for the exact same thrust!!

In aerospace engineering, we capture this magic in **Propulsive Efficiency ($\eta_p$)**—the fraction of kinetic power that actually pushes the airplane instead of being wasted churning up hurricane-speed exhaust behind you:

$$\eta_p = \frac{2}{1 + V_e / V_\infty}$$

Look at that formula! As $V_e$ gets closer and closer to $V_\infty$, $\eta_p$ approaches **100%**! To fly efficiently, you ALWAYS want to accelerate the **largest possible mass of air** by the **smallest possible speed jump**!

**THAT SINGLE INSIGHT EXPLAINS THE ENTIRE VISUAL EVOLUTION OF AIRCRAFT ENGINES OVER THE LAST 70 YEARS!**
- Why did 1950s Boeing 707s have skinny little cigar-shaped turbojets that screamed loud enough to rattle windows five miles away? Because they were pure turbojets—Strategy A (tiny $\dot{m}$, ferocious $V_e$, terrible fuel economy, deafening noise!).
- Why does a modern Boeing 777X have gigantic, ridiculously fat **11-foot-wide turbofans**—engines literally wider than the *entire fuselage* of a Boeing 737?! Because it's Strategy B! Inside that giant cowling, a huge front fan grabs **ten to twelve times more air** than goes through the hot burning core (a **bypass ratio of 10:1 to 12:1**!), nudging a massive river of cool air backward smoothly—cutting fuel burn in half AND making modern jets whisper-quiet compared to the 1960s!

Now let's tour the whole family of flying engines from slowest to fastest!

---

## 1. The Propeller: A Spinning Wing

Stand in front of an airplane propeller and look closely at one blade. It isn't a flat paddle like a canoe oar—it is a sleek, carefully sculpted **airfoil wing** mounted sideways on a spinning shaft!

As the engine spins the shaft, each blade slices through the air and generates **lift**—except because the blade is mounted vertically, its "lift" points **forward**, pulling the airplane through the sky!

Wait: look even closer at a propeller blade from root (near the hub) to tip. Notice how the blade is **twisted** like a corkscrew—steeply angled near the hub, and nearly flat out at the tip! Why?

Because every point along the blade moves forward at the same airplane speed $V_\infty$, *but* the outer tip sweeps around a much bigger circle than the inner root—so the tip moves **way faster** tangentially ($\omega r$)! Twisting the blade keeps every single inch from root to tip slicing the oncoming helical wind at its own sweet-spot optimal angle of attack!

Even better, high-performance propeller airplanes have a **Constant-Speed Propeller** (a variable-pitch prop—the aviation equivalent of a bicycle's gear shifter!):
- On takeoff (slow forward speed), the blades flatten to **low pitch (fine pitch)** so the engine can spin rapidly at full RPM and deliver maximum climb power (1st gear!).
- In fast cruise, a governor automatically twists the blades to **high pitch (coarse pitch)** so they take big, juicy bites of air without overspeeding the engine (top gear!).

Why don't airliners fly at 550 mph with propellers? Because when the airplane is going 500 mph forward AND the propeller tips are spinning around at 500 mph sideways, the vector sum pushes the blade tips **supersonic**—creating shock waves on the blade tips that destroy efficiency and make a noise like a chainsaw inside a tin trash can! Above about 400 mph, propellers hand the baton to jets.

---

## 2. The Piston Engine (and Why Turbochargers Love Mountains)

Most small airplanes (like our trusty Cessna 172) spin their propellers with a rugged, air-cooled **four-stroke reciprocating piston engine**—basically a super-reliable cousin of the engine in an old Volkswagen Beetle:
1. **Intake:** Suck in a gulp of air and fuel.
2. **Compression:** Squeeze it tight.
3. **Power:** Spark plug fires—boom!—pushing the piston down.
4. **Exhaust:** Shove the burned gas out the tailpipe.

Remember the Leadville, Colorado trap in Chapter 3? Because a normal piston engine sucks air straight from outside, as you climb to 10,000 feet and outside density drops by 30%, your engine loses 30% of its power—and at 18,000 feet it's practically gasping for breath!

How do you cure altitude asthma? Bolt on a **Turbocharger** (a tiny exhaust-driven turbine spinning a mini compressor)! The turbocharger takes thin, low-pressure mountain air and **squishes it back up to sea-level pressure** before stuffing it into the cylinders—so your engine thinks it is still sitting at sea level even when you are cruising at 25,000 feet!

---

## 3. The Gas Turbine: Suck, Squeeze, Bang, Blow!

Jet engines look terrifyingly complicated on a blueprint, with thousands of gleaming titanium blades. Yet every jet engine—turbojet, turbofan, turboprop—works on the exact same continuous four-step cycle (the **Brayton Cycle**), which mechanics gleefully summarize in four unforgettable words:

> **Suck — Squeeze — Bang — Blow!**

1. **Inlet (Suck):** Smoothly captures oncoming air and slows it down so the compressor likes it.
2. **Compressor (Squeeze):** Row after row of spinning fan blades cram the air into a smaller and smaller space, jacking its pressure up **30 to 50 times** atmospheric pressure (and heating it to over $600^\circ\text{C}$ just from compression!).
3. **Combustor (Bang):** Fuel sprays continuously into that dense, blazing-hot compressed air and burns steadily like a giant blowtorch (at constant pressure!). Gas temperatures hit **$1,600^\circ\text{C}$ ($3,000^\circ\text{F}$)**—literally *hotter than the melting point of the nickel-alloy turbine blades downstream*! (Modern jet blades survive only because they are grown as single flawless crystals with microscopic laser-drilled pores bleeding a cool blanket of air over their skin!)
4. **Turbine & Nozzle (Blow):** The roaring hot gas blasts through a **turbine**—a windmill that extracts just enough energy to spin the front compressor (and big bypass fan!) via a central shaft. Whatever enormous pressure and energy remains blasts out the rear **nozzle** at blistering speed, creating thrust!

Look how cleanly the whole jet family branches off that single core:
- **Pure Turbojet:** All the air goes through the hot core and shoots out a narrow nozzle at Mach 1.5+. Great for supersonic speed, awful fuel economy subsonically.
- **High-Bypass Turbofan:** Put a massive shrouded fan on the front shaft so 85%–90% of the air **bypasses** the hot core completely! The undisputed king of modern commercial flight (Mach 0.75–0.90).
- **Turboprop:** Connect the turbine shaft through a gearbox to an external **propeller**! Ultra-efficient for regional flights under 350 knots (like the ATR 72 or C-130 Hercules).
- **Afterburner (Military Fighter Jets):** Still hungry for extra thrust to break Mach 2? Because jet engines burn with lots of leftover oxygen still in the exhaust, spray raw fuel straight into the tailpipe *behind* the turbine and ignite it! Instant 50% thrust boost and a dazzling purple-orange flame with glowing shock diamonds—at the cost of burning through your entire fuel tank in about ten minutes!

---

## 4. No Moving Parts Needed: Ramjets and Scramjets

Wait a minute! Suppose you are already screaming through the sky at **Mach 3** (over 2,000 mph!).

When Mach 3 air slams into the front intake of an engine and slows down, it compresses itself automatically—by a factor of **30-to-1**—purely from its own ferocious forward momentum ("ram compression")!

Wait... if the oncoming air compresses *itself* by 30-to-1, **why do we even need the spinning compressor and turbine?!**

Throw them in the trash! Keep *only* a cleverly shaped hollow pipe: a sculpted inlet to slow and compress the air, fuel injectors in the middle to burn it, and a flared nozzle out the back! That brilliantly simple, zero-moving-parts flying stovepipe is a **Ramjet**!
- **The catch:** A ramjet produces **ZERO thrust sitting still on the runway!** You have to boost it up to supersonic speed first with a rocket or turbine engine! (The legendary SR-71 Blackbird used a brilliant hybrid "turboramjet" that acted like a turbojet at takeoff and transitioned smoothly toward a ramjet at Mach 3.2!)
- Push past **Mach 5–6**, and slowing the air all the way down to subsonic inside the burner makes it so insanely hot that the fuel won't even burn properly (molecules dissociate!). So you keep the air flying *supersonic right through the combustion chamber*—lighting a match inside a Mach 3 hurricane! That ultimate air-breathing beast is a **Scramjet** (*Supersonic Combustion Ramjet*).

---

## 5. Rockets: Bringing Your Own Ocean

Every engine we've met so far is an **air-breather**: it steals its oxidizer (oxygen) for free straight out of the atmosphere! That saves a ton of weight, *but* it chains you to the thin blanket of air hugging Earth.

Want to fly above 50 miles, where there is no air left? You have to pack **both** your fuel AND your own oxidizer (like liquid oxygen) right inside your tanks, burn them in a high-pressure chamber, and fling the blazing gas out of a converging-diverging **de Laval bell nozzle** into the vacuum of space!

That's a **Rocket**—and notice one delicious myth we can smash right now! People used to ask: *"Wait, how can a rocket push against the vacuum of space if there's no air to push off?"*

Go back to your office chair with the basket of bowling balls! Do you push the bowling balls against the air behind you? **No!** You push against the *bowling ball itself*, and the bowling ball pushes back against *your hands*! In fact, a rocket works **BETTER** in the vacuum of space than at sea level, because there's no outside air pressure pushing back into the nozzle exit!

Rocket engineers measure engine efficiency with one sacred number: **Specific Impulse ($I_{sp}$)**—measured in **seconds!**

$$I_{sp} = \frac{T}{\dot{m} g_0} = \frac{V_{\text{eff}}}{g_0}$$

Think of $I_{sp}$ as "miles per gallon for rockets"—literally how many seconds one pound of propellant can produce one pound of thrust (or equivalently, your effective exhaust velocity $V_{\text{eff}}$ divided by $g_0 = 9.81\text{ m/s}^2$!):
- Solid rocket boosters: $I_{sp} \approx 250$–$280\text{ s}$
- Kerosene / Liquid Oxygen (Saturn V F-1, Falcon 9 Merlin): $I_{sp} \approx 300$–$350\text{ s}$
- Liquid Hydrogen / Liquid Oxygen (Space Shuttle Main Engines): $I_{sp} \approx 450\text{ s}$
- Electric Ion Thrusters (tiny whisper of thrust, gigantic exhaust velocity!): $I_{sp} \approx 3,000$–$10,000\text{ s}$!
- High-bypass airline turbofan (cheating by stealing free air from the sky!): effective $I_{sp} \approx 6,000$–$10,000\text{ s}$!

---

## Cockpit Lab 8: Shift Gears in the Sky & Feel Jet Spool-Up Lag!

Two quick hands-on experiments comparing propellers and turbofans directly!

> **Simulator Setup**
> - **Simulator:** X-Plane, MSFS, or FlightGear
> - **Aircraft 1 (Part A):** A **constant-speed propeller** plane—like a **Beechcraft Baron 58**, **Beechcraft Bonanza G36**, or **Cessna 182**. (Look for the **blue Propeller Pitch lever** next to the black Throttle lever!)
> - **Aircraft 2 (Part B):** Any **commercial turbofan airliner** (e.g., **Boeing 737**, **Airbus A320**, or **Boeing 747**).

### Part A: Shift Gears with a Constant-Speed Propeller
1. Climb to 5,000 feet in the Bonanza or Baron and cruise level at full throttle (black lever full forward) and full fine pitch (blue prop lever full forward—RPM around 2,700). Note your **Manifold Pressure (MAP)**, **RPM**, **Fuel Flow**, and **Airspeed**.
2. Now keep your black throttle lever where it is (say ~23 inches MAP), and slowly pull the **blue Propeller Pitch lever** back until RPM drops from 2,700 down to **2,200 RPM**.
3. **What you will notice:**
   - Listen to the cabin roar drop to a smooth, relaxed hum!
   - Watch your **Fuel Flow** drop noticeably—while your **airspeed barely decreases at all!**
   - You just twisted the propeller blades to a coarser angle (shifting your bicycle into top gear!) so each slower rotation takes a bigger, cleaner, higher-efficiency bite of air!
4. Now push the blue prop lever back to full fine pitch *before* landing—just like shifting down to 1st gear in case you need instant full power for a go-around!

### Part B: Feel Jet Engine Spool-Up Lag (and Thrust vs. Altitude!)
1. Load your **Airbus A320** or **Boeing 737** on a 3-mile final approach to any runway, flaps full, gear down, flying at 140 knots—with throttles pulled all the way back to **Flight Idle** (N1 fan speed down around 20%–25%).
2. At 500 feet above the runway, pretend a deer runs onto the asphalt: slam the throttles **all the way forward** to Go-Around thrust (TOGA) and count out loud: *"One Mississippi, two Mississippi, three Mississippi..."*
3. **What you will notice:** Unlike a piston engine that barks to life almost instantly, a big high-bypass turbofan takes a nerve-wracking **4 to 6 full seconds** to spin up its massive multi-ton front fan and heavy compressor spools from idle to full roar! (Wait until you fly an approach too low and slow and realize why jet pilots NEVER let engines drop all the way to idle on short final!)
4. **Bonus Check:** Watch your **Fuel Flow (kg/hr or lbs/hr)** at 250 knots IAS at **3,000 feet** vs. **35,000 feet** in the same jet. At 35,000 feet, you'll be burning roughly **half the fuel per mile** while covering the ground **75% faster**—pure Chapter 6 + Chapter 8 harmony!

---

[← Chapter 7](ch07_stability_and_control.md) | [Table of Contents](index.md) | [Chapter 9 →](ch09_astronautics.md)
