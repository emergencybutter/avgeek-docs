# The Rocket Behind the Back Seat: A First-Principles Flight Through the Cirrus SR22T G6
### Why a Composite Sports Coupe with a Shopping-Cart Nosewheel, a Weeping Titanium Wing, and a Single Power Lever Rewrote General Aviation *(Working Title MSFS 2020 SU14+ / MSFS 2024)*

> *"Any checklist can tell you to pull the mixture back to 16.4 gallons per hour and keep the manifold pressure above 15 inches at Flight Level 220. Understanding what the turbocharger, the flame front, and the air molecules are actually arguing about makes you the pilot — instead of a switch-flipping passenger."*

---

## Prologue: Walking Up to a Plastic Airplane That Broke Every Rule

Walk out onto the tarmac on a crisp morning and stop ten paces in front of a **Cirrus SR22T G6 GTS**.

Before you even touch a door handle, look closely at four bizarre things sitting right in front of your eyes — because every single one of them is a physical clue to how this airplane thinks:

1. **There isn't a rivet anywhere.** The entire fuselage and wing are molded from **fiberglass and carbon-fiber composites** — smooth, seamless compound curves cured in molds like a racing yacht.
2. **Look halfway out the leading edge of each wing.** There is a sudden, sharp geometric step — an abrupt discontinuity called a **cuffed leading edge**, where the outer half of the wing juts slightly forward and angles downward relative to the inner half. Why would anyone deliberately put a notch in a 200-knot laminar-flow wing?
3. **Run your fingertips along that leading edge.** Instead of rubber pneumatic boots that inflate to crack ice off, the titanium strip is laser-drilled with tens of thousands of microscopic pores. In freezing clouds, this wing literally **sweats antifreeze**.
4. **Crouch down and look at the nosewheel.** Where are the steering rods? Where is the hydraulic actuator? There aren't any. The nosewheel swivels freely on a vertical pivot, **exactly like the front wheel of a grocery-store shopping cart**.

And we haven't even opened the gull-wing doors yet — where you will find a **side-yoke** instead of a center steering column, **two levers instead of three** (no propeller lever at all!), **zero vacuum instruments**, and bolted directly behind the rear seats, a **solid-propellant rocket motor** aimed through a breakaway fiberglass roof panel, wired to a bright red T-handle suspended over your head.

Wait a second — *who builds an airplane like this?!*

> **Historical Detour — The Dairy Barn in Baraboo, Wisconsin (1984)**
>
> In 1979, two young brothers from Illinois, **Alan and Dale Klapmeier**, spotted an upside-down wreck of a Champion 7GC taildragger sitting on a northern Wisconsin airstrip. They bought it cheap, hauled it into the barn on their parents' rural farm near Baraboo, Wisconsin, and taught themselves aircraft construction by rebuilding it. Next, they wanted to build a fiberglass Glasair kit — and their parents only agreed to lend them the money after the brothers wrote a formal business plan proving why building a kitplane would launch their careers.
>
> In **January 1984**, straight out of college (Alan with a physics and economics degree from Ripon College, Dale with business administration from UW–Stevens Point), the brothers founded **Cirrus Design** in the basement of that Wisconsin dairy barn, naming it after a summer drive when they had stared up at high cirrus clouds wishing they were flying. They regularly flew their little Champ up to their uncle's boat-building shop in Mora to borrow tools and five-gallon buckets of polyester resin to lay up molds for their first creation: the wild, composite, pusher-prop **VK-30** kitplane (debuted at EAA Oshkosh in 1987; first flight February 11, 1988).
>
> Only about a dozen VK-30 kits were ever finished, and by 1993 the brothers realized kitplanes couldn't rescue a dying general aviation market still flying 1950s aluminum designs. Moving operations to **Duluth, Minnesota** in 1994, Dale set the guiding engineering standard for their clean-sheet certified airplane, the **SR20**: *"Build an airplane my wife Patricia would rather travel in than a car."* Comfortable gull-wing doors, automotive ergonomics, sleek composite aerodynamics, modern screens, and a whole-airplane parachute. The SR20 earned FAA certification in October 1998; its bigger, faster sibling, the **SR22**, followed in 2000–2001, and the twin-turbocharged **SR22T** arrived in June 2010 — forever changing what a personal airplane could be.

Today, we are going to fly the **Cirrus SR22T G6** from a silent, cold-and-dark ramp up into the thin oxygen air of the flight levels and back down to a whisper-quiet touchdown — and we're going to unpack the physics behind every single lever, gauge, and checklist line along the way.

---

## Chapter 0: Getting Your Bearings in the Working Title SR22T G6

Before we flip a switch, let's get oriented in the **Working Title Cirrus SR22T G6** included in **MSFS 2020 (Sim Update 14+)** and **MSFS 2024**. Working Title rebuilt this airplane from the ground up: a CFD flight model tuned to real POH numbers, a custom **Continental TSIO-550-K** thermodynamic/turbocharger/detonation/lean-misfire engine computer, dynamic fuel-flow target bands, working **FIKI TKS** fluid depletion, **Precise Flight** oxygen (complete with simulated hypoxia in MSFS 2024), a live **GCU 479** alphanumeric keypad, **Stabilized Approach** callouts, **LVL / TO / GA** autopilot modes, and interactive **Perspective+ electronic checklists**.

### The High-Altitude Airspeed Trap (KIAS vs. KTAS and Flutter)
Good news first: unlike vintage 1930s aircraft calibrated in statute MPH, the Cirrus Perspective+ Primary Flight Display (PFD) reads directly in **Knots Indicated Airspeed (KIAS)**.

Now for the physics trap that catches almost every pilot stepping up into a turbocharged piston single for the first time: **air density ($\rho$) shrinks with altitude, so True Airspeed (KTAS) outruns Indicated Airspeed (KIAS) dramatically above 17,500 ft.**

Your pitot tube measures dynamic pressure, $q = \frac{1}{2}\rho V_{\text{TAS}}^2$, and displays it as KIAS. At sea level, 175 KIAS is 175 KTAS. Up at **FL250 (25,000 ft MSL)**, air density is less than half of sea-level density, so **175 KIAS is actually ~260 KTAS**! Why does the wing care about KTAS when the air loads ($q$) are still reasonable? **Aeroelastic flutter.** Wing flutter is a resonant twisting-and-bending oscillation whose threshold depends on **True Airspeed** and reduced aerodynamic damping in thin air. To keep the composite wing safely away from flutter, Cirrus shrinks the airspeed envelope linearly above **17,500 ft MSL**:
- **$V_{no}$** drops linearly from **176 KIAS** (SL–17,500 ft) down to **150 KIAS** at **25,000 ft MSL**.
- **$V_{ne}$** drops linearly from **205 KIAS** (SL–17,500 ft) down to **175 KIAS** at **25,000 ft MSL**.
- **Flaps** are **prohibited above 17,500 ft MSL** (and limited to **$V_{fe}$ 50% = 150 KIAS** and **$V_{fe}$ 100% = 110 KIAS** below that).

**Simulator & Hardware Orientation:**
- **No Propeller Lever:** Bind only **Throttle (Power Lever)** and **Mixture** on your quadrant. Leave any unused propeller axis unbound or parked at 100% so it doesn't fight the cable-less 2,500-RPM governor.
- **Interactive Checklists:** Press the **CHKLIST** softkey on the MFD to run Working Title's full Normal, Abnormal, and Emergency SR22T G6 checklists right inside the cockpit.
- **Free-Castering Nosewheel:** Bind independent left/right toe brakes (or enable auto-rudder assist if flying without pedals). We will explain the exact shopping-cart mechanics in Chapter 3.
- **MSFS 2024 Walkaround, EFB, Hypoxia & CAPS:** In MSFS 2024, start outside to remove chocks and pitot covers, use the EFB to load fuel (up to **92.0 US gal** usable) and payload (up to **3,600 lb MTOW**), remember to switch **Oxygen ON** above **12,000 ft** (or watch your vision dim and black out above 18,000 ft!), and note that while MSFS 2024 allows pulling the CAPS handle, its simplified sim tether physics do not fully replicate the real aircraft's two-stage leveling harness transition.

---

## Chapter 1: Cold & Dark — Pull the Pin, Wake the Electrons

Step up onto the wing walk, duck under the gull-wing door, and slide into the leather left seat. Notice immediately what *isn't* pressing into your knees: there is **no steering column** protruding from the instrument panel. Instead, a compact **side-yoke** emerges from the left sidewall.

Why did Cirrus engineer a side-yoke instead of a traditional center yoke or a floor-mounted fighter stick? Two reasons — one ergonomic, one pure crash-biomechanics. First, clearing the center of the panel opens an unobstructed panoramic view of the 12-inch PFD and creates room for your lap and legs (remember Patricia Klapmeier's car-comfort test). Second, in a hard deceleration or off-field impact, a conventional steel control column aimed straight at the pilot's sternum is a notorious injury hazard. Moving the yoke to the side — and backing it up with **26-G** energy-absorbing seats and **AmSafe airbag seatbelts** — eliminates the chest-impaling column altogether. Note that Cirrus calls it a *side-yoke*, not a side-stick: internally it is still a fully mechanical push-pull rod and cable system (zero fly-by-wire) with spring-cartridge trim bungees that move the neutral point when you thumb the trim hat.

### Pull the Pin Before You Move an Inch
Look straight up above your right shoulder. There sits the unmistakable crimson **CAPS T-Handle**, locked in place by a steel **Safety Pin** with a red flag.

Why is that rocket there at all?

> **Historical Detour — The 1985 Mid-Air Collision That Birthed CAPS**
>
> In **1985**, while working on his instrument rating, **Alan Klapmeier** was flying under the hood in a Cessna 182 around 1,600 feet when another pilot, blinded by the sun, slammed into them mid-air. Alan and his instructor somehow wrestled their mangled airplane back to an airport and walked away. The other pilot spun into the ground and died.
>
> Sitting in the aftermath, Alan did not conclude that flying was too dangerous. He concluded something far sharper: *"People are involved. People make mistakes. There has to be another option."* He vowed that every certified Cirrus airplane would carry a whole-airframe parachute as standard equipment — not an optional add-on, but baked into the fuselage structure from day one.
>
> Turning that vow into FAA-certified hardware took four grueling years. In the summer of 1997, Cirrus engineers spent weeks in the Southern California desert shoving sand-filled barrels out the back of a Fairchild C-123 at nearly 200 mph, shredding parachute after parachute until the reefing and deployment sequence worked reliably. In 1998, chief test pilot **Scott D. Anderson** — an F-16 pilot and Stanford graduate — flew all **eight live in-flight CAPS test deployments** in an actual SR20. Simultaneously, engineers ran two years of crash-sled drop tests on instrumented dummies to certify **26-G** vertical energy-absorbing seats, passing the final test just days before FAA type certification in October 1998.

### Cold & Dark Cockpit Setup
1. **Walkaround & Doors:** Remove chocks and pitot cover (MSFS 2024); verify gull-wing doors are solidly latched.
2. **Parking Brake:** **SET** (pulled and locked).
3. **Circuit Breakers:** All **IN**.
4. **Ignition Key:** **OFF**.
5. **CAPS Safety Pin:** **REMOVE** and stow in the console holder! *(Leaving it pinned disables the parachute in flight.)*
6. **Fuel Selector:** Select the **fuller wing tank** (`LEFT` or `RIGHT` — notice there is **no "BOTH"** detent! We'll discuss why in Chapter 6).
7. **Controls:** **Power Lever IDLE**, **Mixture IDLE CUT-OFF**, **Flaps UP (0%)**, **Alternate Induction Air NORMAL**.

### The Cleverest 0.75 Volts in Aviation
Now flip **BAT 2 ON**, then **BAT 1 ON**. Immediately, both 12-inch Perspective+ screens wake up in crisp synthetic color — zero gyro whine, because the SR22T has **no vacuum pump anywhere on the engine**.

Wait a second: why are there *two* batteries (**BAT 1: 24V, 10 Ah**; **BAT 2: 24V, 7 Ah**) and *two* alternators (**ALT 1: 100 A**; **ALT 2: 70 A**), and why did we flip BAT 2 first?

Because of an exquisitely simple piece of solid-state physics: **diode voltage-priority steering.**
- **ALT 1** feeds Main Bus 1 and is regulated to **28.0 V**.
- **ALT 2** feeds the **Essential Bus** (PFD, ADAHRS 1, COM/NAV/GPS 1, engine monitoring) and is regulated to **28.75 V**.

Think about how electricity flows across a one-way diode between two buses. Current *always* flows from higher voltage to lower voltage. Because **ALT 2 sits 0.75 V higher than ALT 1**, ALT 2 automatically takes 100% of the Essential Bus load in normal flight, while blocking diodes prevent a dead short on Main Bus 1 from dragging down the Essential Bus! If ALT 1 dies mid-flight, ALT 2 seamlessly keeps your flight instruments alive without a single relay clunking. And if *both* alternators quit, **BAT 2** stays isolated exclusively for the Essential Bus to get you safely through the clouds.

8. **Verify Voltages & Systems on MFD:**
   - Confirm Essential and Main buses read **$\ge 24.0\text{ V}$** (normal alternator-online green arc: **24.5–32.0 V**).
   - Check **FUEL** page: up to **92.0 US gal usable** (94.5 gal total; 46.0 gal usable per wing; imbalance limit **10.0 US gal**).
   - Check **TKS Fluid** (up to **8.0 US gal**) and **Oxygen Pressure** (**1,800 psig** full for **77 cu ft**).
   - Check **AUX → WEIGHT & BALANCE**: Takeoff Weight $\le \mathbf{3{,}600\text{ lb}}$ and CG inside the green envelope.
9. **Navigation & Strobe Lights:** **NAV ON**, **STROBE ON** (Cirrus uses wingtip strobes instead of a rotating red beacon to announce imminent engine start).

---

## Chapter 2: Waking the Twin-Turbo Beast (Engine Start)

Sitting under that sculpted fiberglass cowling is the **Continental TSIO-550-K**: six air-cooled cylinders displacing 550 cubic inches, breathing through **two exhaust-driven turbochargers** and **two air-to-air intercoolers**, rated at **315 BHP at 2,500 RPM**.

Look at the **Fuel Pump** switch on the left bolster. It has three positions: **OFF**, **BOOST**, and **PRIME**. Understanding the difference between `BOOST` and `PRIME` can literally save your engine — and your life.
- **`BOOST`** delivers gentle, low-pressure assist to prevent vapor bubbles from forming in the mechanical engine-driven fuel pump during takeoff, climb, landing, and tank switching.
- **`PRIME`** cranks up high pressure (**~16 PSI, up to 42 GPH**) to shove liquid fuel through the continuous-flow injector nozzles when the engine isn't turning fast enough to prime itself.

If you leave the pump in **`PRIME`** on takeoff, you force way more liquid fuel into the cylinders than the intake air can burn — **rich-cutting** the engine right after rotation!

### Cold Start Sequence
1. Visually clear the prop arc; verify **Strobes ON**.
2. **Mixture Lever:** **FULL RICH**.
3. **Power Lever:** Open **¼ inch** (~10–15%).
4. **Fuel Pump:** Select **PRIME** for **2–5 seconds** until MFD fuel flow peaks around **4–6 GPH**, then **immediately switch to BOOST**.
5. **Ignition Key:** Turn to **START** (**10 seconds maximum** cranking; if it doesn't catch, wait **20 seconds** for starter cooling).
6. **Engine Catch:** Release key to **BOTH**, immediately pull **Power Lever** smoothly back to **1,000 RPM**, and verify **Oil Pressure** climbs into the green (**30–60 PSI**, minimum **10 PSI** warm idle, up to **100 PSI** brief cold spike) within **30 seconds**.
7. **Fuel Pump:** Switch **OFF** once running smoothly on the ramp (or keep `BOOST` briefly on very hot days).

### The Physics of a Hot Start (Vapor Lock)
Wait — what happens if you shut down for a quick lunch in Phoenix and try to restart 30 minutes later when oil temperature is still above **150°F**? The twin turbochargers sit like twin glowing charcoal grills inside the tight cowling, soaking heat into the stainless fuel lines on top of the engine until the 100LL avgas **boils into vapor**. Fuel injectors meter liquid, not gas bubbles — so a normal cold-start prime just pushes foam into the cylinders and refuses to fire.

The fix is pure plumbing genius: put **Mixture at IDLE CUT-OFF**, **Power Lever FULL FORWARD**, and run **Fuel Pump PRIME for 15–20 seconds**. With the mixture valve shut, *zero fuel enters the cylinders* — instead, cool liquid avgas blasts straight through the metering unit and pushes the hot vapor bubbles all the way back to the wing tank via the fuel return line! Then switch **Fuel Pump OFF**, set **Power Lever ¼ inch**, **Mixture FULL RICH**, and crank — it lights on the second blade.

---

## Chapter 3: The Shopping-Cart Nosewheel & Why Cirrus Brakes Can Catch Fire

Bring **ALT 1** and **ALT 2 ON** — watch the MFD electrical readout confirm Main and Essential buses jumping to **27.6–28.8 V** (with ALT 2 happily taking the Essential Bus thanks to its 28.75 V regulator!). Switch **Avionics Master ON** if it was off, set your local **BARO** altimeter, type your route straight into the **GCU 479** alphanumeric keypad (it feels just like a mini airliner FMS!), sync your **HDG** bug to runway heading, and dial your initial **ALT** bug.

Now pull the **Mixture Lever** back aggressively (roughly halfway aft) until idle RPM rises slightly and runs crisp at **1,000 RPM**. Why lean on the ground? At idle, cylinder temperatures are low and 100LL contains **tetraethyl lead**; running full rich coats the bottom spark plugs in conductive lead-bromide deposits that will flunk your mag check five minutes later.

Release the **Parking Brake**, keep RPM **$\le 1{,}000\text{ RPM}$** (POH continuous ground limit), and roll out onto the taxiway.

Immediately you notice something weird: pushing the rudder pedals at walking speed barely turns the nose! Why? Because the SR22T has a **free-castering nosewheel** — zero mechanical tie-rods connecting the pedals to the nose fork.

Think about a grocery cart. Its front wheels trail behind their vertical swivel pin (a geometry called **positive caster trail**). Whenever the cart moves forward, friction drags the wheel directly behind the pivot, keeping it aligned with the direction of motion. To turn the cart, you don't twist the front wheel — you apply a **yawing torque** around the main wheels! On the SR22T, you generate that torque in two ways:
- **At low speed (< 10 kt):** Brief, gentle taps on the **left or right toe brake** pivot the entire airplane around the braked main tire, and the nosewheel obediently swivels to follow.
- **At faster taxi speeds (> 10–15 kt):** Propwash and relative wind give the vertical **rudder** enough aerodynamic force to steer smoothly without touching the brakes at all.

Now here is the thermodynamic trap: **kinetic energy converts directly into brake heat** ($E_k = \frac{1}{2}mv^2$), and the SR22T's sleek, low-drag composite **wheel pants are unvented**! Pilots who taxi at 1,300 RPM while resting their toes on the brakes pour kilowatts of friction heat into sealed fiberglass housings with almost nowhere for the heat to escape. Real Cirrus main calipers actually have **heat-sensitive temperature indicator stickers** (and electronic overheat sensors on late-model airframes) because riding the brakes on a long taxi has literally ignited brake fires!

**The Golden Taxi Rule:** Taxi at **$\le 1{,}000\text{ RPM}$**, steer with brief brake taps, and **keep your heels firmly on the floor** the moment the turn starts. Verify **Oil Temp $\ge 75^\circ\text{F}$** (ideally $\ge 100^\circ\text{F}$) before entering the run-up bay.

---

## Chapter 4: Run-Up — And the Mystery of the Missing Propeller Lever

Pull into the run-up area facing the wind and set the **Parking Brake**. Let's do the run-up:
1. **Fuel Selector:** Confirm **fullest tank**.
2. **Mixture:** **FULL RICH**.
3. **Power Lever:** Advance smoothly to **1,700 RPM**.
4. **Magnetos:** Check `BOTH` → `R` → `BOTH` → `L` → `BOTH`. Maximum allowable drop is **150 RPM**, and maximum Left-to-Right spread is **50 RPM**. Watch EGT rise slightly on a single magneto — with only one spark plug igniting each cylinder instead of two opposite flame fronts meeting in the middle, combustion finishes slightly later, dumping more heat into the exhaust riser as the exhaust valve opens.
5. **Engine & Electrical Check:** **Oil Temp $\ge 75^\circ\text{F}$**, **Oil Pressure 30–60 PSI**, **CHT** well below **420°F**, **Bus Volts 24.5–32.0 V**, both alternators showing positive amps.
6. **Power Lever:** Back to **1,000 RPM** idle (confirm $\ge 10\text{ PSI}$ oil pressure).

Wait a second — **where was the propeller cycling check?!** In a Bonanza or a Piper Arrow, you pull the blue prop lever back three times at 1,700 RPM to flush cold oil into the hub. Why didn't we do that here?

Because the SR22T has **no propeller lever** — and the mechanical secret behind how Cirrus pulled that off is subtly different between the normally aspirated SR22 and our turbocharged SR22T:
- On the **normally aspirated SR22** (IO-550-N), a clever **mechanical cam** inside the center console couples one cockpit lever to *two* cables: one to the throttle butterfly and one to the propeller governor, automatically scheduling ~2,500 RPM in cruise and 2,700 RPM at full-forward takeoff power.
- On the **twin-turbocharged SR22T** (TSIO-550-K), Cirrus made it even cleaner! The SR22T uses a **cable-less Hartzell propeller governor** with **zero mechanical linkage to the power lever**. Its internal flyweights and speeder spring are permanently set to a **2,500 RPM** high-speed stop! Below ~1,400 RPM the blades rest on the fine-pitch stops like a fixed-pitch prop; above ~1,400 RPM the governor begins regulating oil pressure to the hub; and by roughly **55% power**, the engine hits **2,500 RPM** and stays locked right there all the way to full takeoff power! Meanwhile, the single power lever drives a specially profiled **non-linear throttle cam** that "slows" throttle cable movement in the cruise range so small hand movements give surgical manifold-pressure precision.

Lower RPM (2,500 vs. 2,700) lowers propeller tip Mach number — making the SR22T noticeably quieter in the cabin while the twin turbos easily supply the extra torque to make **315 BHP**!

### Before Takeoff Configuration
1. **Flight Controls:** Free and correct.
2. **Flaps:** **50%** (normal & short-field takeoff; green light on).
3. **Trims:** **Elevator Trim TAKEOFF** (green band); **Aileron Trim NEUTRAL**.
4. **Fuel Pump:** **BOOST** *(double-check NOT `PRIME`!)*.
5. **Pitot Heat:** **ON** if OAT $\le 41^\circ\text{F}$ ($5^\circ\text{C}$) or IMC; OFF on hot ramps to prevent `AOA OVERHEAT`.
6. **CAPS Safety Pin:** **VERIFY REMOVED**.
7. **TO/GA & Lights:** Press **TO/GA** on the left side of the power lever grip for IFR flight-director pitch guidance; **Landing Light ON**, **Strobes ON**, **XPDR ALT**.
8. **Brief the CAPS Decision Altitude:** *"Engine failure below **600 ft AGL** — land straight ahead within $\pm 30^\circ$. At **600 ft AGL** — call **CAPS Available**; above 600 ft AGL with no assured runway, pull the chute immediately."*

---

## Chapter 5: Takeoff & NASA's Cuffed Wing

Line up dead straight on the centerline so the shopping-cart nosewheel trails cleanly behind its pivot. Release the brakes and smoothly push the single power lever **FULL FORWARD** over 2–3 seconds.

Hold **firm right rudder!** Even though the engine runs at a refined 2,500 RPM, **315 horsepower** twisting a 78-inch three-blade composite propeller generates formidable torque reaction and spiraling slipstream hitting the left side of the vertical fin.

Glance at the MFD EIS:
- **Manifold Pressure:** **36.0–36.5 inHg** *(green max **36.5 inHg**; yellow **36.5–37.5 inHg**; redline **37.5 inHg** — remember, if cold oil makes the oil-actuated wastegates sluggish and MAP creeps past **37.0 inHg**, ease the lever slightly aft to prevent overboosting!)*.
- **RPM:** **2,500 RPM** locked by the cable-less governor *(redline **2,550 RPM**)*.
- **Fuel Flow:** **~33–36 GPH** sitting squarely inside the **dynamic green target box**.

At **$V_r$ = 80–83 KIAS** *(POH 3,600 lb, Flaps 50%; ~73–78 KIAS light)*, ease gentle back-pressure on the side-yoke. Don't haul it back like a heavy Cessna — the SR22T pitches lightly to 8°–10° nose-up and leaps off the runway (1,517 ft ground roll at 3,600 lb sea-level ISA). Climb initially at **88 KIAS ($V_x$)** for obstacles or **90–95 KIAS**.

At **600 ft AGL**, say it aloud: **"CAPS Available."** Confirm airspeed $\ge \mathbf{85\text{ KIAS}}$, retract **Flaps to UP (0%)**, and lower the nose smoothly to **120 KIAS** (or **103 KIAS** $V_y$ if you need maximum climb rate). Leave **Power FULL FORWARD**, **Mixture FULL RICH**, and **Fuel Pump BOOST ON**!

Wait a second — why did we talk about that weird geometric notch on the wing leading edge back in the Prologue? Because this exact moment — low, slow, nose high, full power — is where stall-spin accidents kill pilots in conventional airplanes.

> **Historical Detour — NASA's Cuffed Wing & Defeating the Stall-Spin Killer**
>
> Traditional high-speed tapered wings have an ugly habit: when angle of attack climbs past the critical limit, airflow often separates near the wingtips first — killing the ailerons right when the pilot tries to pick up a dropping wing, snapping the airplane straight into an unrecoverable low-altitude spin.
>
> In the late 1970s and 1980s, NASA Langley aerodynamicists tested a brilliant geometric trick on light-aircraft wings: a **discontinuous cuffed leading edge** — a drooped, slightly extended airfoil "cuff" bolted onto the outboard half of the wing. Cirrus adopted NASA's cuffed wing onto the Roncz airfoil of the SR20 and SR22. The physics works in two simultaneous ways:
> 1. **Lower Effective Angle of Incidence:** The outboard cuffed section sits at a smaller local angle of attack than the inboard wing, so the **inner wing stalls first** while the outer wing — and the **ailerons** — are still flying cleanly!
> 2. **A Built-In Vortex Fence:** At high angle of attack, the sharp step between the inner and outer leading edge sheds a tight **streamwise vortex** over the top of the wing that acts like an invisible wall, blocking separated turbulent air from spreading outward toward the wingtips.
>
> Combined with CAPS, this spin-resistant aerodynamics package allowed the FAA to certify the Cirrus under an Equivalent Level of Safety for spin recovery — turning a 200-knot thoroughbred into one of the most controllable slow-flight platforms in its class.

And why climb at **120 KIAS** instead of $V_y$ (**103 KIAS**)? Because the SR22T has **no movable cowl flaps**. Its fixed aerodynamic cowling inlets and twin NACA turbocharger ducts are tuned for ram-air cooling at **120 KIAS**, where you still rocket upward at **~1,174 fpm** at sea level while keeping every cylinder head comfortably cool below **380–400°F** (green arc max **420°F**, redline **460°F**). Above **400 ft AGL**, you can click on the **GFC 700** autopilot in **`FLC` mode dialed to 120 KT** (note that the automatic **Yaw Damper** has already quietly woken up at **200 ft AGL**!).

---

## Chapter 6: Climbing into the Flight Levels — Turbochargers, Oxygen, Ice, and "The Big Mixture Pull"

A normally aspirated piston engine runs out of breath as you climb: by 10,000 feet, air density has dropped by ~26%, and your 300-HP engine is wheezing out barely 210 HP.

Not the **Continental TSIO-550-K**. As outside atmospheric pressure drops, automatic oil-controlled **wastegates** progressively close, routing more hot exhaust gas through the **twin turbocharger turbines** (spinning past **100,000 RPM**!). The compressors squeeze that thin, freezing mountain air right back up to **36.5 inHg**, then pass it through **twin air-to-air intercoolers** to dump the heat of compression (ideal gas law: $PV = nRT$ — cooler intake air means higher density $\rho$ and far greater detonation margin!). Combined with low **7.5:1 compression-ratio pistons** (engineered so the TSIO-550-K can even run on future 94UL unleaded fuel!), the SR22T climbs effortlessly straight to **FL250 (25,000 ft MSL)**.

### Dalton's Law & Your Brain Above 12,000 Feet
Wait: the engine has twin turbochargers to keep breathing at FL250, **but the cabin is unpressurized.** Up at 18,000 feet, atmospheric pressure is half of sea level; at 25,000 feet, it is barely **37% of sea level**. Oxygen is still 21% of the air, so by **Dalton's Law of Partial Pressures**, the partial pressure driving oxygen across your lung membranes ($P_{O_2}$) plummets to less than two-fifths of normal. Without supplemental oxygen, your **Time of Useful Consciousness at FL250 is only 3–5 minutes** — and hypoxia sneaks up with euphoria, not gasping!

1. **Passing 10,000 ft MSL:** Switch the console **Oxygen Switch ON** — don't wait for the **`O2 REQ'D`** CAS alert at **12,000 ft** (or MSFS 2024's visual dimming/hypoxia blackout!).
2. **Cannulas vs. Masks:** The aft-mounted **Precise Flight** composite cylinder stores **77 cu ft at 1,800 psig**. Nasal cannulas work up to **18,000 ft MSL**; above **18,000 ft up to 25,000 ft**, sealed nose-and-mouth **oxygen masks** are required because ambient air dilutes an open cannula too heavily.
3. **At FL180:** Press **STD BARO** (`29.92 inHg`) on the PFD.

### The Physics of "The Big Mixture Pull" (Lean of Peak Cruise)
Level off at FL200–FL250, let the sleek composite airframe accelerate for 30–60 seconds, and watch the true airspeed tape stretch past **200 KTAS**! Now it's time to set cruise power — and avoid the infamous **"Red Box"**:

1. **Power Lever:** Pull smoothly back to **30.5 inHg or less** (**29.5–30.5 inHg** for 75%–85% power; **27.0–28.5 inHg** for 65% economy). RPM stays rock-steady at **2,500 RPM**.
2. **Fuel Pump:** **OFF**.
3. **Press `ENGINE → LEAN` on the MFD:** Look at the fuel-flow strip. As soon as you pass below 30.5 inHg, Working Title's Perspective+ expands the **dynamic green fuel-flow band** and places a **cyan target triangle** right on the gauge!
4. **Execute "The Big Mixture Pull":** Do **not** inch the mixture lever back slowly through Peak EGT! Pull it smoothly in **one brisk, continuous sweep** past peak directly onto the **cyan fuel-flow target** (**16.4 GPH** for **75% power** → ~190–203 KTAS; **18.3 GPH** for **85% power** → ~205–213 KTAS; **~14.0–14.5 GPH** for **65% economy** → ~175–185 KTAS), then tap **`ASSIST`** to confirm **50–75°F Lean of Peak (LOP)**.

*Why the sudden pull instead of creeping?* Inside every cylinder, a flame front races across the combustion chamber. Near **~25°F LOP to ~100°F Rich of Peak** (the **Red Box**), the air-fuel ratio is chemically stoichiometric — the flame burns explosively fast right as the piston nears Top Dead Center, spiking **Internal Cylinder Pressure (ICP)** and slamming heat into the aluminum cylinder heads (**CHT spikes past 420°F** and risks destructive **detonation** — which Working Title explicitly simulates!). Pull briskly *past* the Red Box onto the **Lean of Peak** side: excess oxygen molecules act as an inert thermal sponge, slowing the flame front slightly so peak pressure happens gently *after* Top Dead Center. Your CHTs drop 30–50°F (ideally **320–380°F**, well clear of the **460°F** redline), your **TIT** settles comfortably **$\le 1{,}650^\circ\text{F}$** for long turbocharger life *(POH hard redline is **1,750°F**)*, your spark plugs stay spotless, and you save 2–4 GPH!

### Fuel Balancing & The Weeping Titanium Wing
Every **30 minutes** (~7–8 gallons burned), flip **Fuel Pump BOOST**, rotate the **Fuel Selector** to the fuller wing tank, confirm steady fuel flow, and turn **Fuel Pump OFF**. Why is there no "BOTH" position on a low-wing Cirrus? Because gravity can't equalize two low-wing tanks evenly without cross-flow venting traps — a dedicated `LEFT / RIGHT` valve guarantees positive suction and prevents vapor-siphoning, as long as you keep imbalance within the **10.0 US gal** POH limit.

And if you fly into freezing clouds (OAT $\le +5^\circ\text{C}$ / $41^\circ\text{F}$ in visible moisture), wake up the **FIKI TKS weeping wing**:
- Turn **Pitot Heat ON** (heats pitot tube + stall-warning lift transducer) and **Ice Light ON** at night.
- Prime **TKS** to **NORM** (or **HIGH** for 2 minutes) *before* entering ice so a microscopic film of **ethylene-glycol / water / isopropyl-alcohol fluid** spreads backward from the laser-drilled porous titanium leading edges over wings, tail, elevator horns, and propeller slinger ring. Instead of breaking ice off after it ruins your airfoil, TKS depresses the freezing point of supercooled water droplets so ice **never bonds**!
- Track your **8.0 US gal** TKS endurance carefully:
  - **NORM:** **3.2 GPH** → **150 minutes (2.5 hours)**.
  - **HIGH (200%):** **6.4 GPH** → **75 minutes**.
  - **MAX (400%, both pumps):** **12.8 GPH** → **37.5 minutes** (plus momentary **WSHLD** spray for the windshield and **BKP** backup pump switch).

### The Glass-Cockpit Autopilot Safety Net
Cruising at 205 KTAS with **GFC 700** tracking `NAV` and `ALT`, pause for a second to admire the cockpit in front of you — and its three hidden electronic guardians:
- **Blue `LVL` Button:** If you ever get disoriented in IMC, one thumb press rolls the wings level and arrests any climb or dive.
- **Electronic Stability & Protection (ESP):** Watching silently while you hand-fly; if bank wanders past 45° or pitch exceeds $+20^\circ / -15^\circ$, servo motors gently nudge the side-yoke back toward safe sky (and auto-engage `LVL` if needed).
- **Underspeed Protection (USP):** If you forget the power lever while on autopilot, GFC 700 refuses to stall the airplane — pitching the nose down (`MINSPD`) to protect flying speed.

> **Historical Detour — N266CD and the Glass-Cockpit Coup (2003–Present)**
>
> For half a century, light aircraft panels looked like 1940s watchmaker shops — six round vacuum-and-pitot steam gauges bolted into sheet metal. In **2003**, Cirrus stunned the industry when **N266CD** — Alan Klapmeier's own personal SR22 — became the **first FAA-certified single-engine piston airplane with a full glass cockpit** (Avidyne Entegra, later succeeded by Garmin Perspective and Perspective+). Suddenly, a four-seat piston single had moving maps, synthetic vision, engine analyzers, and flight directors previously reserved for multi-million-dollar jets.
>
> The market erupted. Beginning in **2003**, the Cirrus SR22 became the **world's best-selling general aviation airplane every single year without interruption** — surpassing **8,200+ SR22/SR22T deliveries** (and over **10,000 SR-series aircraft** total), capturing nearly **50% of the entire certified piston market** and earning **N266CD** a permanent place in the **Smithsonian National Air and Space Museum**.

---

## Chapter 7: Descending Out of the Thin Air (Without Cracking a Cylinder or Overheating a Seal)

You are cruising at FL220 doing 205 KTAS in a composite airplane with **no speedbrakes**. If you wait until 20 miles from the airport and yank the throttle to idle, three bad things happen at once:
1. **Shock Cooling:** Dropping cylinder heat input from 250 HP to zero while diving into sub-zero high-speed air contracts the aluminum cylinder heads faster than the steel barrels and exhaust valve guides, warping seats and cracking heads. **Keep CHT $\ge 240^\circ\text{F}$!**
2. **Turbocharger Oil-Seal Leakage:** Above **18,000 ft MSL**, pulling manifold pressure below **15.0 inHg** drops compressor discharge pressure below crankcase pressure, sucking engine oil past the turbocharger labyrinth seals into the induction plenum (where it smokes or cokes!). **Never pull below 15.0 inHg above 18,000 ft!**
3. **High-Altitude Flutter Margin:** Remember that **$V_{no}$ shrinks linearly from 176 KIAS at 17,500 ft down to 150 KIAS at 25,000 ft**!

### The Smooth Descent & VNAV Dance
1. **Start Early:** Plan **3.5–4.0 NM per 1,000 ft** to lose (or program crossing altitudes in the MFD `FPL` page, dial `ALT` down, and press **`VNV`** within 5 minutes of TOD so the GFC 700 flies a textbook `VPTH` descent!).
2. **Step Power Down Gradually:** Ease the **Power Lever** back 2–3 inHg every minute or two to **18–20 inHg** ($\ge 15.0\text{ inHg}$ above 18,000 ft), descending at **500–800 fpm** and **150–170 KIAS** (always respecting the altitude-reduced $V_{no}$).
3. **Keep Mixture Leaned Initially:** Leave the mixture leaned during the high-altitude descent (enriching gently as you descend into denser air), then go **FULL RICH** below **5,000 ft MSL**.
4. **Crossing FL180:** Set local **BARO** altimeter.
5. **Passing Below 10,000 ft MSL:** Switch **Oxygen OFF**.

### Pattern & Approach Energy Gates
Because the SR22T refuses to slow down and descend simultaneously, hit every energy gate on schedule:
- **Downwind / Terminal Entry:** **16–18 inHg**, **FULL RICH**, **Fuel Pump BOOST**, **Flaps UP**, **100–110 KIAS**.
- **Abeam Touchdown / FAF:** **14–16 inHg**, **Flaps 50%** (below $V_{fe}$ 50% = **150 KIAS**), **90–95 KIAS**.
- **Base / Intermediate:** **13–15 inHg**, **Flaps 50%**, **85–90 KIAS**.
- **Final Approach:** **12–14 inHg**, **Flaps 100%** (below $V_{fe}$ 100% = **110 KIAS**), **80–85 KIAS** (**79 KIAS** short field). Watch Working Title's **Stabilized Approach** PFD annunciations, verify **Landing Light ON**, **Fuel Selector fullest tank**, and disconnect the autopilot by **200 ft AGL** (where the automatic Yaw Damper also steps aside for your crosswind rudder!).

---

## Chapter 8: The 80-Knot Discipline — Landing the SR22T (and When the Rocket Flies Instead)

Why do Cirrus transition instructors spend half the entire course hammering one single number into your brain: **80 knots on final**?

Physics! Kinetic energy scales with the **square** of velocity ($E_k = \frac{1}{2}mv^2$). Arriving over the runway threshold at **95 KIAS** instead of **80 KIAS** doesn't feel "just 19% faster" — it packs **41% more excess kinetic energy** into a slippery, low-wing composite airframe sinking straight into **ground effect** (where induced drag plunges by nearly half within half a wingspan of the pavement)!

Try to force a 95-knot Cirrus onto the runway and you slam the nosewheel down first. The stiff composite main legs and spring-steel nose strut catapult the airplane back into the air; you push forward to "catch" it, hit harder on the second bounce, and start an escalating **porpoise** that destroys nose gear and propellers.

### The Effortless SR22T Touchdown
1. **Trim Hands-Off for 80 KIAS** on final with **Flaps 100%** (79 KIAS for short fields). Pitch holds speed; power lever holds glideslope.
2. **Over the Threshold (~50 ft AGL):** Smoothly retard **Power Lever to IDLE** as you reach ~15–20 ft AGL.
3. **Eyes to the Far End of the Runway:** Gently arrest the sink rate and hold the SR22T two feet above the asphalt. As airspeed bleeds toward **65–68 KIAS** (just above $V_{s0}$ = **64 KIAS**), smoothly apply steady back-pressure on the side-yoke until the nose sits just above the horizon and the **main wheels kiss the pavement first**.
4. **Hold Off the Nosewheel:** Keep holding back-pressure as speed decays below ~45 knots so the free-castering nosewheel settles softly without side-loads. Let aerodynamic drag do the early braking; apply light, symmetrical toe brakes only as needed (heels down when not braking!).
5. **Bounced? Never Fight It — Go Around!** Smoothly advance **Power Lever FULL FORWARD** (expect crisp left-yaw → **firm right rudder!**), pitch for **80–85 KIAS**, retract **Flaps to 50%** immediately, climb away cleanly, and raise flaps to **0%** above **85 KIAS**.

And what about the rocket behind the back seat — how does **CAPS** actually work if a flight ever ends in a true emergency?

When you pull the ceiling red T-handle with **45–90 lb** of force (below **$V_{pd}$ = 140 KIAS** and above **600 ft AGL** in level flight or **~1,000 ft AGL** in a spin), a mechanical igniter fires the solid-propellant rocket through the dorsal fiberglass skin, yanking out a **55-foot** canopy attached to three Kevlar straps embedded in the composite fuselage. For the first few seconds, the rear strap stays long so the canopy arrests forward velocity nose-down without over-G'ing the wings; then a pyrotechnic **line cutter** releases the rear tether, swinging the SR22T into a stable, slightly nose-low descent at **~1,700 fpm** (~17 knots vertical — the same energy as jumping off a 10-foot roof). At touchdown, the composite gear legs flex and absorb the first jolt, the crushable honeycomb belly absorbs the second, and the **26-G** aluminum-honeycomb seats absorb the rest.

> **Historical Detour — October 3, 2002: Lionel Morrison Pulls the First Chute**
>
> For four years after Cirrus certified CAPS, skeptics dismissed it as an expensive marketing gimmick. Then came **October 3, 2002**. Dallas architect **Lionel Morrison** — a 400-hour instrument-rated pilot with 120 hours in his SR22 — departed Dallas Executive Airport (RBD) bound for Addison (ADS) following maintenance work. Climbing out, a bolt on the **left aileron hinge** failed, leaving the aileron hanging loose and jamming the roll controls into an uncommanded bank.
>
> Wrestling the crippled SR22 over suburban Texas, Morrison slowed the airplane, reached overhead, and yanked the red handle. The rocket fired, the 55-foot canopy blossomed, and the violent roll vanished instantly. *"It felt serene,"* Morrison later told reporters — right up until the SR22 settled into a short mesquite tree near Lewisville, Texas, shearing off the nose gear and burying one propeller blade up to the spinner. Morrison unbuckled his four-point harness and stepped out with nothing worse than a sore neck: the **first real-world save by a certified whole-airframe parachute in aviation history**. Since that autumn morning in Texas, CAPS has returned **more than 250 people** safely to their families.

---

## Chapter 9: Cool the Glowing Turbines & Reinstall the Pin

Clear the runway, pause past the hold-short line, and clean up:
1. **Flaps:** **UP (0%)**.
2. **Fuel Pump, Pitot Heat & TKS:** **OFF**.
3. **Lights:** **Strobes OFF**, **Landing Light OFF**.
4. **Mixture:** **Lean aggressively** for taxi (~1,000 RPM) to keep those plugs clean.

Roll into your parking spot and set the **Parking Brake** — **and now wait!** Do *not* yank the mixture to cut-off the second you park!

### Why Turbochargers Demand 3–5 Minutes of Cool-Down
Inside the cowling, your twin turbocharger turbine wheels have been spinning in **1,500–1,650°F** exhaust gas at **100,000+ RPM**, floating on a microscopic film of pressurized engine oil. If you shut the engine off right after a high-power approach or short taxi, the mechanical oil pump stops instantaneously — trapping stagnant motor oil inside a red-hot center bearing housing. That stagnant oil boils and bakes into flint-hard black carbon grit (**oil coking**), which scores the high-speed bearings on the very next startup!

5. **Turbo Cool-Down:** Idle at **1,000 RPM** for **3–5 minutes** (normal low-power taxi time counts!) until **TIT settles below ~1,100–1,200°F** and CHTs stabilize.
6. **Avionics, Oxygen, A/C & TKS:** Verify **OFF**.
7. **Mixture:** Pull smoothly to **IDLE CUT-OFF**. Wait for the composite propeller to stop completely.
8. **Ignition Key:** **OFF**.
9. **Master Switches:** **ALT 1 OFF**, **ALT 2 OFF**, **BAT 1 OFF**, **BAT 2 OFF**; all exterior lights **OFF**.
10. **CAPS Safety Pin:** **REINSTALL** the safety pin into the overhead red T-handle before popping the gull-wing door!
11. **Walkaround Securing *(MSFS 2024)*:** Chock the wheels, install pitot cover, and if you braked heavily on landing, release the parking brake once chocked so clamped pads don't warp hot rotors.

Step off the smooth fiberglass wing, look back at the cuffed leading edge and the shopping-cart nosewheel, and smile. Nothing on this airplane is an accident — every quirk is a piece of physics earned the hard way between a Wisconsin dairy barn and 25,000 feet.

---

## Pocket Reference: All the Numbers on One Napkin (SR22T G6 — Working Title MSFS)

### Power & Configuration Schedule

| Flight Phase | Power (MAP) | RPM | Mixture | Flaps | Fuel Pump | Target Airspeed (KIAS) |
|:--- |:--- |:--- |:--- |:--- |:--- |:--- |
| **Engine Start** | Open ¼ in | Catch → 1,000 | FULL RICH | UP (0%) | PRIME (2–5 s) → BOOST | 0 |
| **Taxi / Ground Ops** | Idle | $\le 1{,}000$ max | Leaned for ground | UP (0%) | OFF | Walk / brisk jog |
| **Run-Up** | ~15–17 inHg | **1,700** | FULL RICH | UP (0%) | OFF | 0 (brakes set) |
| **Takeoff** | **FULL FWD (36.0–36.5 inHg)** | **2,500** | FULL RICH | **50%** | **BOOST** | Rotate **80–83** |
| **Full-Power Climb** | **FULL FWD (36.0–36.5 inHg)** | **2,500** | FULL RICH (green box) | UP (> 600 ft / 85 kt) | **BOOST** | **120** ($V_y$ = **103**, $V_x$ = **88**) |
| **Cruise Climb (LOP)** | **30.5 inHg** | **2,500** | Leaned to cyan target | UP (0%) | **BOOST** | **$\ge 120$** |
| **High-Speed Cruise (85% LOP)** | **30.5 inHg** | **2,500** | LOP (~**18.3 GPH**) | UP (0%) | OFF | ~205–213 KTAS (FL200–250) |
| **Normal Cruise (75% LOP)** | **29.5–30.5 inHg** | **2,500** | LOP (~**16.4 GPH**) | UP (0%) | OFF | ~190–203 KTAS (15k–25k ft) |
| **Economy Cruise (65% LOP)** | **27.0–28.5 inHg** | **2,500** | LOP (~**14.0–14.5 GPH**) | UP (0%) | OFF | ~175–185 KTAS |
| **Descent** | **18–20 inHg** ($\ge 15$ above 18k) | **2,500** | Leaned → RICH < 5k ft | UP (0%) | OFF | 150–170 (respect alt $V_{no}$) |
| **Downwind / Approach** | 14–16 inHg | ~2,100–2,300 | FULL RICH | **50%** (< 150 KIAS) | **BOOST** | **85–95** |
| **Final Approach** | 12–14 inHg | ~1,900–2,100 | FULL RICH | **100%** (< 110 KIAS) | **BOOST** | **80–85** (**79** short field) |
| **Go-Around** | **FULL FWD (36.5 inHg)** | **2,500** | FULL RICH | **50%** → UP (> 85 kt) | **BOOST** | **80–85** → **103 ($V_y$)** |
| **Cool-Down / Shutdown** | Idle | **1,000** (3–5 min) | Leaned → **IDLE CUT-OFF** | UP (0%) | OFF | 0 |

### Airspeed Limitations (SR22T G6 POH — 3,600 lb MTOW)

| Speed | KIAS | Notes & Operational Context |
|:--- |:--- |:--- |
| **$V_{ne}$** (Never Exceed) | **205** (SL–17,500 ft) | **Reduces linearly to 175 KIAS at 25,000 ft MSL** (flutter margin) |
| **$V_{no}$** (Max Structural Cruise) | **176** (SL–17,500 ft) | **Reduces linearly to 150 KIAS at 25,000 ft MSL**; smooth air only above |
| **$V_o$ / $V_a$** (Maneuvering) | **140** (3,600 lb) | Reduces to **123 KIAS** at 2,900 lb; max turbulent-air penetration |
| **$V_{pd}$** (Max CAPS Deployment) | **140** | Maximum demonstrated ballistic parachute deployment speed (G5/G6) |
| **$V_{fe}$** (Flaps 50%) | **150** | Normal/short-field takeoff, approach, go-around; **prohibited > 17,500 ft** |
| **$V_{fe}$** (Flaps 100%) | **110** | Normal/short-field landing only (never takeoff); **prohibited > 17,500 ft** |
| **Normal Climb** | **120** | Full-power full-rich climb; minimum airspeed for LOP cruise climb |
| **$V_y$** (Best Rate of Climb) | **103** | Sea level (102 KIAS at 10,000 ft), Flaps UP |
| **$V_g$ / $V_{bg}$** (Best Glide) | **92** | All weights (~8.6:1 glide ratio; ~14.2 NM from 10,000 ft AGL) |
| **$V_x$** (Best Angle of Climb) | **88** | Obstacle clearance, SL to 10,000 ft |
| **$V_r$** (Rotation, Flaps 50%) | **80–83** | POH at 3,600 lb (~73–78 KIAS at lighter weights) |
| **$V_{ref}$** (Short-Field Final) | **79** | Flaps 100% (normal final approach **80–85 KIAS**) |
| **$V_{s1}$** (Stall, Clean) | **74** | Flaps 0%, idle, 3,600 lb, forward CG (bottom of green arc) |
| **$V_{s0}$** (Stall, Landing) | **64** | Flaps 100%, idle, 3,600 lb, forward CG (bottom of white arc; ~60 KIAS light) |
| **Max Demonstrated Crosswind** | **21 kt** | Not limiting; avoid side-loading free-castering nosewheel |

### Engine & Systems Operating Limits (Continental TSIO-550-K)

| Parameter | Minimum | Normal Operating | Maximum Limit |
|:--- |:--- |:--- |:--- |
| **Engine Speed (RPM)** | 500 (green arc low) | 1,000 idle / **2,500** flight | **2,550 RPM** (redline) |
| **Manifold Pressure (MAP)** | **15.0 inHg** (above 18,000 ft) | 15.0–36.5 inHg (cruise $\le 30.5$) | **37.5 inHg** (yellow 36.5–37.5) |
| **Cylinder Head Temp (CHT)** | **240°F** (descent floor) | 240–420°F (target $\le 380^\circ\text{F}$) | **460°F** (yellow 420–460°F) |
| **Turbine Inlet Temp (TIT)** | 1,000°F (scale) | $\le 1{,}650^\circ\text{F}$ recommended LOP | **1,750°F** (POH hard redline) |
| **Oil Temperature** | **75°F** (min takeoff) | 100–240°F (160–220°F typical) | **240°F** (redline) |
| **Oil Pressure** | **10 PSI** (warm idle) | **30–60 PSI** | **100 PSI** (cold start max) |
| **Oil Quantity** | **6 US qt** (min dispatch) | 6–8 US qt | **8 US qt** |
| **Fuel Capacity & Imbalance** | — | **92.0 US gal usable** (94.5 total) | **10.0 US gal** max L/R imbalance |
| **Electrical Bus Voltage** | **24.5 V** (green low) | 27.6–28.8 V (ALT 1: 28.0 V / ALT 2: 28.75 V) | **32.0 V** (ALT 1: 100 A / ALT 2: 70 A) |
| **Starter Duty Cycle** | 20 s cool between cranks | $\le 10\text{ s}$ crank | **10 s max** per attempt |
| **TKS FIKI Fluid (8.0 gal)** | — | NORM: 3.2 GPH (**150 min**) / HIGH: 6.4 GPH (**75 min**) | MAX: 12.8 GPH (**37.5 min**) |
| **Oxygen (Precise Flight)** | `O2 REQ'D` > 12,000 ft | **77 cu ft @ 1,800 psig** (masks > 18,000 ft) | **25,000 ft MSL** max ceiling |
| **CAPS Envelope (G5/G6)** | **600 ft AGL** level (~1,000 ft spin) | Pull **45–90 lb**; ~1,700 fpm descent | **$V_{pd}$ = 140 KIAS** max speed |
| **Weights & Load Factor** | — | **3,600 lb MTOW** / 3,400 lb MZFW / 130 lb bag | **+3.8 / -1.9 g** (0% flaps); **+1.9 / 0 g** (50%/100%) |
