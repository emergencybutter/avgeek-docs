# Chapter 6: The Art of Letting Go

The turbine has taken its share of the energy—40,000 horsepower to run the compressor, plus another 30,000 horsepower to spin the front fan on a big turbofan.

Yet the hot gas spilling out the back of the last turbine stage is *still* hotter than an oven and sitting at higher pressure than the outside sky. If we just let it wander carelessly out an open stovepipe, we'd leave a huge chunk of thrust sitting on the table.

Now comes the final chapter of our air molecule's journey through the core: **the exhaust nozzle**. Its job sounds simple—convert whatever pressure and heat remain into pure, straight-line backward speed ($V_{\text{exit}}$).

Simple... until you bump straight into the speed of sound.

---

## The Squeeze That Stops Working (Choked Flow)

Grab your garden hose again. Pinch the end narrower, and water shoots out faster.

Subsonic air behaves the exact same way! Put a gently narrowing cone—a **convergent nozzle**—on the back of a jet engine, and the pressurized hot exhaust accelerates rapidly as the exit gets narrower, trading its leftover pressure for raw jet velocity.

So an eager young engineer might ask: *"Awesome! Why not keep pinching the nozzle narrower and narrower until the air shoots out at Mach 3?"*

Try it, and nature puts up a giant brick wall at **Mach 1.0**.

Here is the crazy reason why. Once gas flowing through a narrowing nozzle reaches the local speed of sound (Mach 1.0) right at the narrowest exit lip, the nozzle becomes **choked**.

Think about what "choked" means physically: pressure drops in the outside sky communicate upstream at the speed of sound. When the gas rushing out the nozzle is *already moving at the speed of sound*, news of the lower outside pressure literally **cannot swim upstream** against the outgoing current!

If you crank the engine pressure higher inside a simple convergent nozzle, the gas at the exit does **not** speed up past Mach 1.0! Instead, its *pressure* at the exit just stays higher than the outside atmosphere (an "under-expanded" jet), and once it bursts outside the metal pipe, it explodes sideways in wasteful shock waves instead of pushing neatly backward.

Notice a fun surprise, though: *what IS the speed of sound inside hot exhaust gas?*

The speed of sound depends on temperature! At freezing `-50°C` outside air, sound travels at about 300 m/s (670 mph). Inside `600°C` jet exhaust, molecules are zipping around way faster—so local **Mach 1.0 is nearly 600 m/s (over 1,300 mph)!** Even a plain, subsonic-looking airliner core nozzle is flinging hot gas out at well over 1,000 mph!

---

## The Hourglass Trick: Convergent-Divergent Nozzles and Mach Diamonds

Now suppose you're building a supersonic fighter—an F-15, F-16, F-18, Eurofighter, or Concorde—with an **afterburner** (called **reheat** in Britain).

Wait: what *is* an afterburner? It is gloriously crude! Remember how our jet engine left tons of unburned oxygen in the exhaust to keep the turbine from melting? Once the gas is safely *past* the turbine, there are no spinning blades left to melt! So fighter engines stick an extra long pipe behind the turbine, spray raw kerosene directly into the hot oxygen-rich exhaust, and light it up like a dragon's breath.

Thrust instantly jumps by 50% (while fuel burn triples!). Because the gas suddenly gets twice as hot and expands wildly, the nozzle *must* open wider—otherwise the extra back-pressure would immediately stall the compressor up front! That's why fighter nozzles are made of overlapping titanium "turkey feathers" driven by hydraulic actuators that visibly widen the moment you slam into afterburner.

And to accelerate that roaring supersonic exhaust *past* Mach 1.0—up to Mach 2.5 or 3.0—you need a shape that completely defies garden-hose intuition: a **Convergent-Divergent (Con-Di) nozzle** (an hourglass, just like a rocket bell!):

```
                 Narrowest "Throat" (Mach 1.0)
                            |
   Subsonic Hot Gas         v         Supersonic Exhaust (Mach 2+)
   ================>  \           /  =========================>
                       \___   ___/
                           | |
                       /~~~   ~~~\
   ================>  /           \  =========================>
                      Convergent     Divergent
                    (speeds up to   (expanding gas pushes on
                      Mach 1.0)      flared walls -> Mach 2+!)
```

Wait—why does widening the pipe *speed up* supersonic gas?!

Because above Mach 1, gas expands *so fast* as pressure drops that its density plummets faster than its speed rises! To make room for the rapidly ballooning gas without choking it back down, the walls *must* flare outward—and as the supersonic gas expands sideways against those flared walls, it pushes the nozzle forward and accelerates cleanly to Mach 2 or 3!

Ever seen those glowing purple-orange beads lined up like glowing pearls inside a fighter jet's afterburner plume at night? Those are **Mach diamonds** (shock diamonds)! They appear whenever the exhaust pressure leaving the nozzle doesn't *quite* match the outside atmospheric pressure: the supersonic plume over-expands, bounces inward off an oblique shock wave (squeezing and lighting up unburned fuel bright orange-white), reflects outward again, and repeats down the tailpipe like a standing symphony of pressure waves!

---

## Quiet Mixers and Jagged Chevrons

Commercial airliners don't have afterburners—thank goodness, or nobody would live within thirty miles of Heathrow. Instead, airliner exhaust designers obsess over two things: **squeezing out the last 1% of fuel efficiency**, and **silencing the roar**.

Where does the deafening ripping roar of a jet engine actually come from?

It comes from **shear**! When a screaming 1,000 mph stream of hot core gas slams straight into sluggish ambient air, the violent speed difference tears the boundary into churning, howling turbulent eddies. Worse yet, jet noise scales with roughly the **eighth power** of exit velocity ($V^8$)! Double the exhaust speed, and the acoustic power skyrockets by **256 times**!

Look at the back of modern airliner engines and you'll spot two brilliant acoustic tricks:

1. **Lobe Mixers** (seen on older engines like the Rolls-Royce Tay, RB211-535, or modern business jets): The core exhaust duct looks like a metal daisy flower with wavy corrugated petals! Those lobes gently weave the fast hot core stream into the slower cool bypass air *inside* the tailpipe before they ever meet the outside world, smoothing out the violent velocity cliff—cutting noise and even giving a tiny boost in thrust!
2. **Chevrons** (those cool shark-tooth saw-blade zigzags on the back rim of a Boeing 787 or 737 MAX engine): Each little sawtooth generates a pair of tiny, tidy streamwise vortices that gently stir the hot core, cool bypass, and outside air together right at the rim—shrinking the noisy violent shear layer and shaving several precious decibels off cabin and neighborhood noise!

---

## Putting It in Reverse: Thrust Reversers

Now you're touching down on a snowy, slick runway in Montreal at 140 knots. Your wheel brakes are barely biting on wet ice. You want to stop 180 tons of airplane *right now*.

Can you spin the jet engine backwards?

**Of course not!** The compressor blades would do nothing, the fire would go out, and stopping a massive titanium rotor spinning at 10,000 RPM only to spin it backwards would take forever and destroy the bearings.

Instead, the engine keeps roaring forward at high power—and you simply **shove a giant scoop or sliding wall into the airflow to bend the jet forward!**

Remember Newton's law from Chapter 1: throw air *backward* to push yourself forward; throw air **forward** to push yourself backward!

There are three classic flavors of thrust reverser:

1. **Clamshell / Bucket Doors (Business jets, older DC-9 / Fokker / Boeing 737-200):** Two big heavy metal buckets swing out behind the tailpipe and clap together like giant tongs, catching the entire hot exhaust stream and deflecting it diagonally forward and outward! (Watch a Citation or Learjet land—it looks like a lobster closing its claws behind the engine.)
2. **Translating Cowl & Cascade Vanes (Almost every modern high-bypass turbofan: A320, 737 NG/MAX, 777, 787):** On a high-bypass engine, 80% of the thrust comes from the *cold fan air*, not the hot core! So when you pull the reverse levers, the entire sleek outer rear sleeve of the engine **slides backward** on tracks, exposing a ring of forward-angled metal louvers (**cascade vanes**), while spring-loaded **blocker doors** swing shut inside the bypass duct! Blocked from going straight out the back, the huge river of cold fan air blasts sideways and *forward* through the cascades, slamming you gently against your seatbelt!
3. **Pivot Doors (Airbus A320 with CFM56 engines, A340):** Four big curved panels built right into the cowling hinge open like flower petals—their back ends block the bypass duct while their front ends scoop the cold fan air diagonally forward!

Wait—here is a classic cockpit rule every pilot knows: **always stow the thrust reversers down to idle reverse by about 60 to 80 knots!**

Why? Two very physical reasons!

1. **Re-ingestion:** When you're rolling at 140 knots, the oncoming wind sweeps the forward-blasted reverser jet safely behind the intake. Once you slow below 60 knots, that forward-shooting exhaust (and swirling hot air) can curl right back around the lip and get **sucked straight back into the front intake**! Swallow hot, turbulent exhaust gas, and you get an instant **compressor surge** or overheating spike!
2. **FOD storm:** Blasting hurricane-force air diagonally down and forward onto a dirty runway kicks up sand, gravel, slush, and loose asphalt straight into the path of your own giant vacuum cleaner!

(And yes—you might also wonder: *Wait, why doesn't reverse thrust feel as violent as takeoff thrust?* Because you can't bend the jet a full 180 degrees straight ahead without blowing straight into the intake; cascades typically angle the air about 45 degrees forward, and the hot core still pushes slightly forward on cascade reversers, so max reverse usually delivers roughly 40% to 50% of forward takeoff thrust—still a lifesaver on icy pavement!)

---

## At the Desk: Testing Nozzles and Reversers

Time to burn some rubber (and kerosene) in your simulator:

1. **The Thrust Reverser Rollout Test (Any Airliner — A320, B737, B787):**
   - Pick a long runway and set weather to **Wet** or **Snowy / Icy** (if your sim models reduced braking friction—X-Plane and MSFS both do!).
   - Touch down normally, leave **Autobrake OFF** (and don't touch the wheel brakes!), and immediately pull the thrust reversers to **Max Reverse** (`F2` or your reverse axis).
   - Switch briefly to an external side view during a replay (or pause) right after touchdown: watch the outer cowling slide backward to reveal the cascade vanes (or the 4 pivot doors bloom open on a CFM56 A320!).
   - Inside the cockpit, watch **`N1`**. Notice that even at *full* reverse, the engine computer caps `N1` around **70%–85%** (never 100%) to protect the structure and prevent surging. Notice also how powerfully reverse thrust slows you from 140 knots down to 80 knots—where aerodynamic drag and airflow momentum are huge—and then how sluggish it feels below 60 knots, right when you stow reverse to prevent re-ingestion and finish stopping with wheel brakes!
2. **Watching the Supersonic Con-Di Nozzle Dance (DCS F-16, F/A-18, F-15, or MSFS F/A-18E):**
   - Sit on the runway with parking brake set, jump to an external camera looking right up the tailpipe.
   - Advance the throttle smoothly from Idle → Military Power (max dry) → Full Afterburner.
   - Watch the overlapping nozzle petals! At idle they're wide open (dumping pressure so idle thrust stays low). At Military Power they **pinch tightly closed** to squeeze maximum velocity out of the dry core. The exact instant you push past the gate into **Afterburner**, watch them **snap wide open**—creating space for the massively expanding burning fuel and forming that flared divergent bell while the glowing **Mach diamonds** snap into view!

---

[← Chapter 5](ch05_metal_that_refuses_to_melt.md) | [Table of Contents](index.md) | [Chapter 7 →](ch07_why_big_and_lazy_wins.md)
