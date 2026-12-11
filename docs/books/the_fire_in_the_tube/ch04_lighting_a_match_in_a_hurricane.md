# Chapter 4: Lighting a Match in a Hurricane

Alright. The compressor has done its brutal uphill climb. The air bursting out of the last compressor stage is compressed to 40 atmospheres, baked to 600°C, and—here is the catch—screaming rearward at roughly **150 meters per second** (over 330 miles per hour).

Now I hand you a match and a garden hose spraying jet fuel, and I say: *"Keep a steady, clean, smokeless fire burning inside that 330-mile-per-hour wind tunnel. Don't let it blow out. Don't melt the metal walls two inches away. And make sure the fire finishes burning completely in less than one foot of travel, because the turbine blades are waiting right around the corner."*

Pause and think about trying to light a birthday candle on the roof of a speeding bullet train.

Kerosene vapor only burns through still air at a leisurely **few meters per second**—roughly jogging speed. If you blow air past a flame at 150 meters per second, the flame doesn't politely sit there; it gets ripped clean out the tailpipe in three milliseconds.

And there is a *second* problem that makes it even weirder!

To keep from instantly melting the turbine behind the combustor, a jet engine runs with a **huge excess of air**. Overall, the engine mixes about **45 to 60 kilograms of air for every 1 kilogram of fuel**.

Now try burning a 60:1 air-to-kerosene mixture in a laboratory jar. Go ahead—strike a thousand sparks in it. *Nothing happens.* It is way too lean! Kerosene will only reliably catch fire and burn when the air-to-fuel ratio is somewhere near **15:1** (called the **stoichiometric** ratio—just the right number of oxygen molecules to pair up with every carbon and hydrogen atom in the fuel).

So we have two impossible contradictions at the exact same time:
1. The air is moving **fifty times too fast** for a flame to stay anchored.
2. There is **four times too much air** for the fuel to even burn!

The **combustion chamber** (or combustor) solves both contradictions with one of the neatest pieces of fluid choreography ever invented.

---

## Splitting the River

The moment that 150 m/s torrent leaves the compressor, it hits a short widening duct—a **pre-diffuser**—that knocks its speed down to around 30–50 m/s. Still a Category 1 hurricane, mind you, far too fast for a candle flame.

So the combustor does something brilliantly sneaky: it puts a perforated double-walled metal basket—called the **flame tube** (or liner)—right inside the outer pressure casing, and **splits the air into three separate jobs**.

```
                      Outer Pressure Casing
   ===========================================================
      --> Cooling air hugs outside of liner -->   |   |
                 ____________________________     v   v  (Dilution holes)
    Compressor  /   Swirlers                 |   [ ] [ ]
    Air In ==> [ -> (  O  )   PRIMARY ZONE   |           ====> To Turbine
                \   (vortex)  ~15:1, ~2000°C |   [ ] [ ]       (~1500°C)
                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~     ^   ^
      --> Cooling air enters tiny film slots -->  |   |
   ===========================================================
```

Watch where every kilogram of air goes:

### 1. The Primary Zone (~20% of the air): The Eye of the Storm
Only about one-fifth of the total air actually enters the front snout of the flame tube around the fuel nozzle!

Why one-fifth? Do the math: if the *total* air-to-fuel ratio is 60:1, then taking 20–25% of the air gives you a local ratio of **12:1 to 15:1** right around the fuel spray—*dead-center stoichiometric!*

And how do we stop the hurricane from blowing out the fire? Right around the fuel nozzle sits a ring of angled metal vanes called a **swirler**, which spins the incoming air like water going down a drain. Just like a real tornado has a low-pressure eye in the middle, that spinning airflow creates a low-pressure core right downstream of the nozzle that **sucks hot burning gas backward toward the nozzle** in a doughnut-shaped eddy (a **toroidal recirculation vortex**).

Think about what that recirculation doughnut does:
- Right in the heart of that vortex, the forward air speed drops to **zero**—a calm, sheltered harbor inside a raging gale.
- Hot burning gas loops continuously back into the fresh incoming fuel mist, acting like a permanent self-relighting pilot light! Once you light the engine on the ground with two big electric spark plugs (called **igniters**), you can literally turn the igniters *off*—and that spinning doughnut of fire will keep lighting fresh kerosene non-stop for sixteen hours straight from London to Perth!

### 2. The Cooling Blanket (~30–40% of the air): Never Touch the Walls
Inside that primary vortex, the flame temperature hits **`2,000°C` to `2,200°C`**—nearly twice the melting point of steel!

Why doesn't the flame tube melt into glowing soup? Because the *rest* of the compressor air flows through the gap *outside* the flame tube, and engineers drill thousands of tiny angled holes and louvered slots all along the liner wall. Cooler compressor air (~600°C—hey, everything is relative!) sneaks through those slots and clings smoothly along the inside surface of the metal, creating a protective invisible curtain called **film cooling** (or effusion cooling). The 2,000°C fireball actually levitates inside an envelope of cooler air, never directly licking the metal wall!

### 3. The Dilution Zone (~40% of the air): Taming the Beast
At the back half of the flame tube, big round **dilution holes** punch fierce jets of remaining cooler air straight into the white-hot core. Those jets violently stir the fiery gas with the cooler air, dropping the average temperature from 2,100°C down to a smooth, uniform **`1,400°C` to `1,700°C`**—just cool enough for the high-pressure turbine waiting immediately downstream to survive.

And notice the word *uniform*! If one streak of 2,000°C gas sneaks through unmixed—a "hot streak"—it will torch the stationary turbine guide vanes right behind it. Combustor designers obsess over what they call **pattern factor**: making sure the temperature coming out of the back of the combustor is as evenly blended as a well-stirred soup.

---

## Cans, Cannulars, and Donuts

Over the decades, engineers tried three physical shapes for this magic fire basket:

1. **Can-type (Early jets like the Rolls-Royce Dart or early Pratt & Whitney JT3):** Separate little soup-can flame tubes arranged in a circle around the shaft, each in its own outer casing, linked by small "interconnector" pipes so fire from the two cans with igniters could jump around the circle during startup. Easy to pull out and inspect, but bulky and heavy.
2. **Can-annular / Tubo-annular (Classic JT8D on the 727/DC-9, Rolls-Royce Conway):** Individual soup-can flame tubes sitting inside one shared outer pressure ring. Stiffer and tidier.
3. **Annular (Almost every modern jet engine):** One continuous, unbroken doughnut-shaped ring wrapping completely around the shaft, studded with 18 to 30 fuel nozzles around the circle. Shortest, lightest, least pressure loss, most even temperature profile, and once one nozzle lights, the fire instantly races around the ring to light all the others.

Modern engineers have also invented clever **double-annular** and **lean-burn** combustors (like GE's TAPS and Rolls-Royce's ALECSys) to solve an environmental paradox: burn too hot (stoichiometric), and nitrogen in the air combines with oxygen to form smog-making **NOx**; burn too cool, and you get unburned **carbon monoxide (CO)** and soot. By staging a tiny rich "pilot" flame inside a big ultra-lean main flame, modern airliners fly clean enough that you rarely see the thick black smoke trails that old 1960s 707s left smeared across airport skies.

---

## When the Candle Goes Out: Flameout

With such a clever self-sustaining vortex, can a jet engine's fire ever actually blow out in midair?

Yes—in three classic ways:

1. **Starvation (Lean Blowout):** You run out of fuel (oops), a fuel valve sticks, or you snap the throttle violently to idle at 45,000 feet where the air is thin and the fuel flow drops to a trickle.
2. **Drowning (Rich Blowout or Water/Hail Ingestion):** You fly straight into the monster core of a tropical thunderstorm. Millions of gallons of liquid rain and hailstones get scooped up by the fan and flung into the core. Evaporating all that ice and water steals so much heat from the primary vortex that the flame literally gets snuffed out like pouring a bucket of water on a campfire. (This actually happened to TACA Flight 110 in 1988—both engines flamed out in a severe hailstorm, and the captain miraculously dead-stick landed his Boeing 737 on a grassy levee outside New Orleans without a single scratch!)
3. **Suffocation (Volcanic Ash):** Worse than water! In 1982, British Airways Flight 9 flew through an invisible cloud of volcanic ash at night over Indonesia. All four Rolls-Royce RB211 engines flamed out one by one. Why? Because volcanic ash is tiny ground-up rock—silica! Inside the 2,000°C combustor, the ash *melted into liquid glass*, flew back onto the cooler turbine vanes, and froze into a solid glass crust that choked off the airflow! As the silent 747 glided down through cold clean air, thermal shock cracked the brittle glass off the blades, and the crew heroically restarted all four engines and landed safely in Jakarta.

Because of rain, hail, and turbulence, pilots have a trick up their sleeve: whenever flying through heavy rain, severe turbulence, or icing—or during every takeoff and landing—they switch the engine igniters to **Continuous Ignition** (or modern computers do it automatically). Even if a slug of hail momentarily snuffs out the flame for half a second, the high-energy igniters snap *CRACK-CRACK-CRACK* twice a second, relighting the vortex before the crew even sees `N2` drop.

---

## At the Desk: Watching the Fire React First

Hop into your simulator in any airliner or jet (try an A320, B737, or Citation Longitude):

1. **The Instant Fire Response:**
   - Stabilize in level cruise at 15,000 feet, 250 knots. Zoom your camera onto the primary engine display showing `FF` (Fuel Flow), `EGT` (Exhaust Gas Temperature), `N2`, and `N1`.
   - Smoothly push the throttles forward by about 20% and watch *which gauge moves first*.
   - `FF` jumps immediately. Within a heartbeat, `EGT` starts climbing—**even before `N1` has visibly moved!** Why? Because spraying extra fuel into the combustor raises the fire's temperature instantaneously (speed of combustion = milliseconds), whereas accelerating hundreds of pounds of spinning titanium fan blades (`N1`) takes inertia and seconds.
2. **Continuous Ignition & Heavy Rain:**
   - Set your simulator weather to a heavy thunderstorm with intense precipitation right at your altitude.
   - Look at your overhead panel for the Engine Start / Ignition selector (`CONT` on a Boeing 737, or `IGN/START` on an Airbus A320). Flip it on! In study-level aircraft (like PMDG 737, Fenix A320, HotStart Challenger, or Zibo 737), you'll see an `IGN` memo appear on the engine display—you have just energized the high-voltage spark plugs inside the flame tube so a gulp of storm water can't snuff out your vortex.
3. **High-Altitude Flameout & Relight Envelope (Optional Challenge):**
   - Climb to FL380 (38,000 ft) in a well-modeled jet (like the Zibo 737, Fenix/FBW A320, or HotStart Challenger 650). Cut the fuel lever on **one** engine (`ENG 1` only—keep `ENG 2` running!).
   - Watch `EGT` plummet immediately while `N1` and `N2` don't stop—they drop to a steady "windmilling" speed driven purely by the 450-knot wind blowing through the front of the engine!
   - Now try to relight it immediately at FL380, versus descending down to FL250 at 300 knots. Notice how much easier—and cooler—an inflight relight is in denser air at higher airspeed, where the compressor and combustor get enough oxygen mass to sustain the vortex again. (We'll dig deep into starting and relighting in Chapter 9!)

---

[← Chapter 3](ch03_pushing_air_uphill.md) | [Table of Contents](index.md) | [Chapter 5 →](ch05_metal_that_refuses_to_melt.md)
