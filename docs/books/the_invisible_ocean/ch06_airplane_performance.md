# Chapter 6: The Great Accounting Game

Now we have a real airplane with real wings, flying through a real atmosphere, pushed forward by a real engine. It's time to ask the questions that airline CEOs, fighter pilots, and nervous passengers actually care about:

- How fast can it go?
- How slowly can it go without falling out of the sky?
- How steep can it climb? How high can it reach?
- How far can it fly on one tank of gas?
- If the engine quits, how far can it glide?
- How tight can it turn before the wings rip off?

This whole branch of aeronautical engineering is called **Airplane Performance**, and here is the delightful secret about it: **almost every single performance question reduces to one simple, magnificent graph!**

Let's draw that graph in our heads right now.

---

## The Tug-of-War: Thrust Required vs. Speed

Put your airplane in steady, straight, level, unaccelerated flight. Four forces act on it:
- **Lift = Weight** ($L = W$)
- **Thrust = Drag** ($T = D$)

Wait: how much thrust is *required* ($T_R$) to fly level at a given speed $V_\infty$? Obviously, just enough to cancel Drag ($T_R = D$)!

Now remember the two-part Drag Polar we just discovered in Chapter 5:

$$T_R = D = \underbrace{\frac{1}{2}\rho V_\infty^2 S C_{D,0}}_{\text{Parasite Drag } (\propto \, V^2)} \;+\; \underbrace{\frac{W^2}{\frac{1}{2}\rho V_\infty^2 S \pi e \, AR}}_{\text{Induced Drag } (\propto \, 1/V^2)}$$

**STOP AND STARE AT THAT EQUATION!** It is the most revealing formula in airplane performance!

Look at how the two pieces of drag fight each other as you change speed $V_\infty$:
- **At very HIGH speed:** The first term (parasite drag) explodes as $V^2$! Pushing a fuselage fast through air takes brutal force. Meanwhile, the second term (induced drag) shrinks to almost nothing because you barely need any angle of attack.
- **At very LOW speed:** The first term shrinks to almost nothing—*but the second term (induced drag) explodes as $1/V^2$!* Why? Because to stay level at slow speed, you have to tilt your nose way up to a huge $C_L$, unleashing monster wingtip vortices!

Add a curve going up like $V^2$ to a curve going up like $1/V^2$, and what shape do you get?

**A giant, smiling U-shaped bathtub curve!**

```
Thrust Required (Drag)
  ^
  | \                           /
  |  \  Induced                /  Parasite
  |   \  Drag                 /    Drag
  |    \  dominates          /   dominates
  |     \                   /
  |      \       ___       /
  |       '-----'   '-----'
  |              ^
  |      Minimum Drag Speed
  |         (Max L/D!)
  +------------------------------------> Airspeed V
       <-- "Back Side"   "Front Side" -->
```

Look at the very bottom of that U-shaped valley! Right at that single sweet-spot airspeed:
- Parasite Drag **exactly equals** Induced Drag!
- Total Drag is at its **absolute minimum**!
- Your **Lift-to-Drag ratio ($L/D$)** is at its **absolute maximum ($L/D_{\max}$)**!

Every airplane has its own magical $L/D_{\max}$:
- A sleek competition sailplane: $L/D_{\max} \approx 50$ to $60$!
- A modern Boeing 787 or Airbus A350: $L/D_{\max} \approx 20$!
- A humble Cessna 172: $L/D_{\max} \approx 9$!
- The Space Shuttle gliding home from orbit: $L/D_{\max} \approx 4.5$ ("a flying brick"!).

---

## Welcome to the Upside-Down World: The Back Side of the Power Curve

Now look to the **LEFT** of the bottom of that U-shaped curve!

On the right ("front") side, the universe makes normal car-driver sense: to go **faster**, you need **more thrust/power**. To go **slower**, you need **less thrust/power**.

Now cross over to the **LEFT** side—flying slower than minimum-drag speed! Look at the slope of the U-curve:

**To fly SLOWER, you need MORE thrust—not less!**

Wait—what?! Read that again! Suppose you are coming in for a landing on an aircraft carrier, flying slowly on the "back side of the power curve." Suddenly you notice you're sinking a bit low, so you instinctively pull back on the stick to raise the nose.
- Raising the nose slows you down.
- Because you are on the *back side* of the curve, slowing down shoots you **up the steep left wall of induced drag**!
- Your drag suddenly becomes *bigger* than your engine's thrust—so instead of climbing, **you sink even faster!**
- If you keep pulling back without adding throttle, you dig yourself deeper and deeper into a drag hole until you stall into the ocean!

Pilots call this the **Region of Reversed Command**—and it explains the golden rule of slow flight and landing approaches:
- **Pitch controls Airspeed.**
- **Throttle controls Altitude (rate of descent)!**

We are going to feel that bizarre reversed-command sensation directly in Cockpit Lab 6!

---

## Power vs. Thrust: Why Jets and Props Play Different Games

Wait: in physics, **Power** is simply **Force times Velocity**:

$$P_R = T_R \cdot V_\infty$$

Why do we care about *both* Thrust Required ($T_R$) and Power Required ($P_R$)?
- **Jet engines** produce roughly constant **Thrust Available ($T_A$)** across a wide range of speeds. So for a jet, you compare $T_A$ against the $T_R$ curve!
- **Propeller airplanes** (piston or turboprop) produce roughly constant **Power Available ($P_A$)** (because the engine makes, say, 180 horsepower regardless of airspeed, though propeller efficiency varies slightly). So for a prop plane, you compare $P_A$ against the $P_R$ curve!

Look at what happens at the right end of either curve: where the **Available** curve crosses the **Required** curve, you have zero thrust/power left over to accelerate—that intersection is your airplane's **Maximum Speed ($V_{\max}$)**!

---

## Climbing High: It's All About Excess Power!

How fast can an airplane climb straight up into the sky?

Don't guess—just use conservation of energy! To lift a weight $W$ upward at a vertical climb rate $R/C$ (meters per second), you must supply gravitational potential energy at a rate of $W \cdot (R/C)$ watts!

Where does that extra energy per second come from? From whatever **excess power** your engine produces *over and above* the power needed to overcome drag:

$$R/C = \frac{P_A - P_R}{W} = \frac{(T_A - T_R) V_\infty}{W}$$

Look how transparent that formula is!
- Want the **fastest Rate of Climb** (maximum feet per minute—what pilots call **$V_y$**, best rate of climb speed)? Fly at the airspeed where the vertical gap between $P_A$ and $P_R$ is **widest**!
- Want the **steepest Climb Angle** (clearing a tall oak tree right at the end of a short runway—what pilots call **$V_x$**, best angle of climb speed)? That depends on **excess thrust** $(T_A - D)/W$, because $\sin\theta = (T - D)/W$! So $V_x$ is always a bit slower than $V_y$.

Now keep climbing higher and higher! As air density $\rho$ gets thinner, your engine loses power (so $P_A$ drops downward) while $P_R$ shifts upward and rightward. The gap between $P_A$ and $P_R$ shrinks, shrinks, shrinks... until at one altitude they barely kiss at a single point!
- Where $R/C_{\max} = 0$: **Absolute Ceiling** (you literally can't climb one more inch!).
- Where $R/C_{\max} = 100\text{ ft/min}$ (for props) or $500\text{ ft/min}$ (for jets): **Service Ceiling** (the practical top of your airplane's world!).

---

## The Quietest Flight: Gliding Without an Engine

Suppose your engine coughs, sputters, and goes completely dead silent at 10,000 feet. Take a deep breath! Your airplane did **not** suddenly turn into a piano. It just turned into a **glider**!

With Thrust $= 0$, what keeps the airplane moving forward against Drag? **Gravity!** By pitching the nose slightly downward by glide angle $\theta$, a tiny forward component of Weight ($W \sin\theta$) pulls you forward like coasting downhill on a bicycle!

Balance forces along and perpendicular to the glide path:
- $D = W \sin\theta$
- $L = W \cos\theta$

Divide the first equation by the second, and Weight $W$ cancels right out!

$$\tan \theta = \frac{1}{L/D}$$

**WHAT A THING OF BEAUTY!**

Read what that tiny equation just revealed:
1. To glide the **farthest horizontal distance** over the ground, you want the shallowest possible glide angle $\theta$—which means you must fly at the exact airspeed that gives **$(L/D)_{\max}$** (the bottom of the U-shaped drag curve—pilots call it **Best Glide Speed, $V_{bg}$**)!
2. If your Cessna 172 has $L/D_{\max} = 9$, then from 1 mile high (5,280 feet) you can glide **9 miles** horizontally in dead silence! If you are in a competition sailplane with $L/D_{\max} = 50$, from 1 mile high you can glide **50 miles**!
3. **Shocking surprise:** Look at $\tan\theta = 1/(L/D)$—where is the airplane's **Weight ($W$)**? *It canceled out!* Whether your glider is empty or stuffed with water ballast, its maximum glide **distance** is identical! Wait—then why on earth do racing sailplanes load hundreds of pounds of water into their wings? Because heavier weight increases the *airspeed* at which $(L/D)_{\max}$ happens—so a heavier glider covers the *exact same distance* **much faster**, winning the race!

*(And what if you don't want to glide farthest, you want to stay in the air the **longest time**—minimum sink rate? That happens at **minimum Power Required**, slightly slower than best glide speed!)*

---

## How Far Can a Tank of Gas Take You? (The Breguet Equations)

Now let's ask the airline question: how do you squeeze the maximum **Range** (miles flown) and **Endurance** (hours aloft) out of your fuel tank?

In the early 1900s, French aviation pioneer Louis Breguet derived two famous equations that tell the whole story. Even without grinding through the calculus, look at the shapes of the answers—because **propeller airplanes and jet airplanes behave completely differently!**

### For a Propeller Airplane:
- **Maximum Range** happens at **$(L/D)_{\max}$**:
  $$R_{\text{prop}} = \frac{\eta}{c} \left(\frac{L}{D}\right) \ln\left(\frac{W_0}{W_1}\right)$$
  *(where $\eta$ is propeller efficiency, $c$ is engine fuel burn per horsepower-hour, and $W_0/W_1$ is takeoff weight divided by empty-tank landing weight).*
- **Maximum Endurance** happens at **$(C_L^{3/2}/C_D)_{\max}$** (minimum Power Required—slower than max range!).

### For a Jet Airplane:
Because a jet burns fuel proportional to **Thrust** (not Power!), multiplying by airspeed $V$ gives you free extra miles per gallon when you fly **faster** and **higher**!
- **Maximum Endurance** (circling in a holding pattern waiting for fog to clear) happens at **$(L/D)_{\max}$** (minimum Thrust Required!).
- **Maximum Range** happens at **$(C_L^{1/2}/C_D)_{\max}$**—faster than $(L/D)_{\max}$—**AND high up in thin air!**
  $$R_{\text{jet}} = 2 \sqrt{\frac{2}{\rho S}} \frac{1}{c_t} \left(\frac{C_L^{1/2}}{C_D}\right) \left(\sqrt{W_0} - \sqrt{W_1}\right)$$

**LOOK AT THAT $\rho$ IN THE DENOMINATOR!**
Why do airliners immediately climb to **35,000–41,000 feet** even on short flights? Because as air density $\rho$ drops in the denominator, Range **goes up**! Up in that thin freezing stratosphere, a jet can cruise at 500 knots true airspeed while its wings experience only a gentle, low-drag 240 knots indicated airspeed—slashing fuel burn by more than half compared to flying down at sea level!

---

## Turning Hard and the Limits of Metal (The $V$-$n$ Diagram)

Last piece of the performance puzzle: **turning!**

Remember Chapter 1? An airplane doesn't turn like a boat by pushing sideways with a rudder. It turns by **banking its wings** by angle $\phi$, tilting the Lift vector sideways so the horizontal slice of Lift ($L \sin\phi$) pulls the airplane around the curve!

Wait a second! If part of your Lift is tilted sideways to pull you around the corner, then only the vertical slice ($L \cos\phi$) is left to hold you up against gravity ($W$)!

So to hold altitude in a level banked turn, you **must pull back on the stick** to increase total Lift until $L \cos\phi = W$:

$$n \equiv \frac{L}{W} = \frac{1}{\cos \phi}$$

We call $n = L/W$ the **Load Factor**—literally the number of **G's** pressing you down into your seat cushion!
- **Level flight ($\phi = 0^\circ$):** $n = 1.0\text{ G}$ (you weigh your normal weight).
- **45° bank:** $n = 1 / 0.707 = 1.41\text{ G}$.
- **60° bank:** $n = 1 / 0.5 = 2.0\text{ G}$! You suddenly weigh **twice** as much, your wings are carrying **twice** the airplane's weight, AND your stall speed jumps upward by $\sqrt{n} = \sqrt{2} = 1.41\times$!
- **75° bank:** $n = 3.86\text{ G}$!
- **90° bank (knife-edge):** $\cos 90^\circ = 0 \implies n = \infty$! (You literally *cannot* hold a level turn with wings only at 90° bank—aerobatic planes use their fuselage and huge engine thrust to stay up!)

Every airplane's structural limits are mapped on a famous chart called the **$V$-$n$ Diagram** (airspeed on the horizontal axis, load factor $n$ on the vertical axis):
- On the **left**, you're bounded by the **Stall Curve** (at low speeds, the wing stalls before you can pull enough G's to hurt the aluminum!).
- On the **top**, you're bounded by the **Structural Limit** (for a normal Cessna 172, $+3.8\text{ G}$; for an F-16 fighter jet, $+9.0\text{ G}$—limited by the pilot's blood draining out of their brain before the titanium breaks!).
- On the **right**, you're bounded by **Never-Exceed Speed ($V_{NE}$)** (go faster and aerodynamic flutter or pressure loads will tear the wings off!).
- And right where the Stall Curve meets the top Structural Limit sits a magical speed called **Maneuvering Speed ($V_A$)** (or **Corner Velocity** for fighter pilots):
  - Below $V_A$, if you hit violent thunderstorm turbulence or yank the stick abruptly, the wing will harmlessly **stall** before the metal bends!
  - Above $V_A$, an abrupt full pull can literally **snap the wing spars**!
  - And for a dogfighting jet pilot, corner velocity is the single magical speed where you get the **tightest, fastest turn rate** your airplane is physically capable of!

---

## Cockpit Lab 6: Ride the Back Side of the Power Curve & Test $n = 1/\cos\phi$

Two unforgettable 5-minute flight tests!

> **Simulator Setup**
> - **Simulator:** X-Plane, MSFS, or FlightGear
> - **Aircraft:** **Cessna 172 Skyhawk**
> - **Location:** Airborne at 4,000 feet, calm winds.

### Test A: Prove the Back Side of the Power Curve Is Real!
Let's actually **measure the U-shaped Power Required curve** of your simulator's Cessna 172!
1. Level off at **4,000 feet** (flaps UP). Find the exact throttle/RPM setting needed to hold **perfectly level flight** (Vertical Speed Indicator = 0 ft/min) at four speeds—give the plane 15–20 seconds to stabilize at each speed:
   - **100 knots** → Record your RPM (probably ~2,300 RPM)
   - **80 knots** → Record your RPM (lower—around ~1,950 RPM)
   - **65 knots** → Record your RPM (right near the bottom of the valley—around ~1,800 RPM!)
   - **50 knots** → Pull gently back to slow to 50 knots while refusing to lose a single foot of altitude! **What happens to your throttle?**
2. **What you will notice:** To hold level at **50 knots**, you actually have to push the throttle **FORWARD**—needing *more* RPM (~2,000–2,100 RPM!) to crawl along at 50 knots than you needed to cruise smoothly at 65 or 70 knots!
3. Now try the **Reversed Command demo** at 50 knots: leave the throttle fixed, and pull back just a little more on the yoke to try to climb. Watch the VSI! Instead of climbing, you slow to 47 knots, drag spikes, and **you start sinking!** Push the nose slightly *down* (or add throttle) and you stop sinking! You just felt the Region of Reversed Command!

### Test B: The 60-Degree Steep Turn (2 G's!)
1. Accelerate back to a comfortable **95 knots** at 4,000 feet.
2. Smoothly roll into a steep **60-degree left bank** (use the bank marks on the top of your artificial horizon!).
3. Try to hold your altitude locked at **4,000 feet** all the way around a 360-degree circle!
4. **What you will notice:**
   - You have to pull back *surprisingly hard* on the yoke—and add a healthy burst of throttle—just to keep the nose from plunging downward! (If your sim shows a G-meter or HUD data output, turn it on: it will read **2.0 G**—exact agreement with $1/\cos 60^\circ = 2.0$!)
   - Now, while holding that 60° bank, pull throttle to idle and keep trying to hold 4,000 feet as you slow down. Watch when the **stall horn blares!** Instead of stalling at 48 knots like in Chapter 5, you will stall around **68 knots**—literally $48 \times \sqrt{2} = 67.9$ knots! Physics works down to the decimal point!

---

[← Chapter 5](ch05_airfoils_and_wings.md) | [Table of Contents](index.md) | [Chapter 7 →](ch07_stability_and_control.md)
