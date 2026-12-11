# Chapter 1: The Balloon That Never Deflates

Let's start with the simplest jet engine ever invented. It costs about three cents, weighs two grams, and every six-year-old has test-flown one in a living room.

Blow up a rubber balloon. Pinch the neck shut. Now hold it in front of your face and ask yourself a very simple question: *Why isn't it moving?*

Inside the balloon, air molecules are slamming against the rubber walls in every direction. Millions of them push left; millions push right. Millions push up; millions push down. The forces cancel out completely. Nothing happens.

Now let go of the neck.

Suddenly there is a hole on one side. The air molecules rushing toward the back wall still smack into rubber and bounce back, pushing the balloon forward. The air molecules rushing toward the *front* of the neck find no rubber there—they just fly right out into the room. The balance is broken. The unopposed push on the closed front wall shoves the balloon forward, while a jet of air shoots backward.

That's it. That is the whole secret of jet propulsion.

Notice something important, because people get this wrong all the time: the escaping jet of air does **not** "push against the outside air" like an oar pushing against water. If you let go of that balloon in the vacuum of outer space, it would actually accelerate *better* because the outside atmosphere wouldn't be in the way. The balloon moves forward for the exact same reason a shotgun kicks your shoulder backward when it fires, or why you roll across the floor on an office chair if you throw a heavy bowling ball away from you.

Momentum is a stubborn bookkeeper. If you throw mass backward at high speed, nature insists that you get pushed forward with equal and opposite momentum. In one tiny equation, the thrust ($F$) of a jet engine is just:

$$F = \dot{m}(V_{\text{exit}} - V_{\text{inlet}})$$

Don't let the symbols scare you. All that equation says is:

- $\dot{m}$ ("m-dot") is **how many kilograms of air you grab every second**.
- $V_{\text{inlet}}$ is how fast that air was coming into the front of the engine (basically the airplane's speed).
- $V_{\text{exit}}$ is how fast you fling it out the back.

Grab a lot of air, speed it up, throw it behind you. Do that continuously, and you can cross the Atlantic before dinner.

---

## The Problem With the Balloon

A party balloon has one obvious flaw as an airliner powerplant: it runs out of air in two seconds.

So suppose you're an engineer in the 1930s—like Frank Whittle in England or Hans von Ohain in Germany—and you want to build a *continuous* balloon. You want a metal pipe that stays permanently inflated at high pressure, constantly blowing hot air out the tailpipe, forever, as long as you feed it fuel.

"Easy!" you might say. "Let's just take an open stove pipe, spray kerosene into the middle of it, and light a match! Hot air expands, right? So it'll shoot out the back!"

Hold on. Try to picture what actually happens if you build that.

You spray kerosene into an open pipe at atmospheric pressure and light it. The gas gets hot and expands—in *both* directions. Half the fire shoots out the back, and half the fire shoots right out the front. You haven't built a jet engine; you've built a mildly impressive flamethrower with zero thrust.

*Aha*, you realize. *To make the hot gas want to rush furiously out the back—and nowhere else—I need high pressure in the middle, and a one-way bouncer at the front keeping the air coming IN.*

Better yet, there is an even deeper thermodynamic reason why you **must** squeeze the air before you heat it. And this reason is so sneaky and fundamental that once you see it, you understand not just jet engines, but car engines, power plants, and steam turbines too.

---

## Why Squeeze First? (The Magic of the Brayton Cycle)

Imagine you have a bicycle pump full of cold air, and you squeeze it down to one-tenth of its volume. That takes work—your arms get tired pushing the handle down.

Now imagine you heat that compressed air up with a blowtorch until its absolute temperature triples. Then you let it push the handle *back out* until it returns to atmospheric pressure.

Wait a second. Does pushing the handle back out give you the same energy you put in?

**No! It gives you *three times* as much!**

Why? Because pressure is what pushes the piston, and temperature is how violently the molecules bounce. When you squeezed the air *cold*, the molecules were sluggish, so the volume shrank easily and didn't fight you as hard. Once you heated the squeezed air up, those same molecules went berserk—their volume tripled at the exact same pressure. When they expand back to atmospheric pressure, they push with the same pressure over *three times the distance*.

Work equals force times distance. Less distance on the squeeze, way more distance on the expansion.

Let's pause and savor that. Every heat engine in the universe makes its living on this exact scam: **compress cold (cheap), heat at high pressure, expand hot (expensive).**

Now watch how a jet engine turns that trick into a continuous spinning machine without a single piston:

```
   Cold Air In                                               Hot Jet Out
  ------------>  [ COMPRESSOR ] ---> [ COMBUSTOR ] ---> [ TURBINE ] --->  ======>
                  (Squeezes air      (Adds heat at       (Extracts JUST
                   while cold)        high pressure)      enough work to
                       ^                                  spin the
                       |========== DRIVE SHAFT ===========compressor)
```

Read that diagram like a story:

1. **Suck (Intake):** Air enters the front of the tube.
2. **Squeeze (Compressor):** A spinning stack of fans squeezes the cold air to 20, 30, or even 50 times atmospheric pressure. Because the air is cold and dense, squeezing it takes a lot of power—say, 40,000 horsepower in a big airliner engine—but less than what we're about to get back.
3. **Bang (Combustor):** We spray fuel into this dense, pressurized air and burn it continuously. Notice it isn't really a "bang" like a piston cylinder exploding; it's a steady, roaring blowtorch. The pressure stays roughly constant, while the temperature skyrockets and the gas desperately wants to expand.
4. **Blow (Turbine & Nozzle):** That furious, expanding hot gas rushes backward through a pinwheel called the **turbine**. Because the gas is scorching hot, it gives up that 40,000 horsepower needed to drive the compressor with *plenty of pressure and energy left over*. That leftover pressure blasts out the back nozzle as a high-speed jet, pushing the airplane forward.

Engineers call this continuous sequence the **Brayton cycle** (or Joule cycle in Britain).

Compare it to the engine in your car. A four-stroke car engine does *suck, squeeze, bang, blow* inside the same metal cylinder, one step at a time, stopping and reversing heavy steel pistons thousands of times a minute. Three-quarters of the time, a given cylinder isn't even making power—it's just cleaning house.

A jet engine takes those four steps and spreads them out in *space* instead of *time*. Every piece of the engine does one job, smoothly, continuously, all day long. The front is always squeezing. The middle is always burning. The back is always blowing.

Wait—if the fire is burning continuously at high pressure in the middle, why *doesn't* it blow forward through the compressor?

Because the compressor is like a wall of spinning bouncers constantly shoving fresh air backward at slightly higher pressure than the combustor. As long as the compressor keeps winning that shoving match, the air only has one easy way out: backward, through the turbine and out the tailpipe.

(And if the compressor ever *loses* that shoving match for even a fraction of a second? Fire actually *does* burp out the front with a sound like a cannon shot. That's called a **compressor surge**, and we will have a whole chapter of fun with it in Chapter 3.)

---

## Wait—What Happened to the Propeller?

If you walked up to a modern Airbus A350 or Boeing 777 and looked at its engines, you might frown and say: *"Hold on. That thing doesn't look like a slim stove pipe. It looks like a giant enclosed propeller with a tiny jet engine hiding behind it."*

You have sharp eyes. That is *exactly* what it is.

All turbine engines share the same beating heart—the **gas generator** (compressor + combustor + turbine). What changes is how you choose to spend the leftover energy coming out of that gas generator:

| Engine Type | How It Spends the Leftover Energy | Best At |
| :--- | :--- | :--- |
| **Pure Turbojet** | Blasts all the hot exhaust straight out a narrow nozzle at screaming speed. | Supersonic fighters, Concorde, missiles. Loud and thirsty at slow speeds. |
| **Turbofan** | Adds extra turbine stages to spin a huge front **fan** that pushes a massive river of cool air *around* the hot core. | Almost every modern airliner and business jet (Mach 0.75–0.90). Quiet and efficient. |
| **Turboprop** | Uses almost all the leftover gas energy to spin a gearbox and an external propeller; the exhaust barely pushes at all. | Regional hoppers, bush planes, cargo haulers (250–350 knots). |
| **Turboshaft** | Extracts 100% of the useful energy into a spinning output shaft—no jet thrust at all. | Helicopters, naval ships, power stations, Abrams tanks. |

The pure turbojet was the pioneer, the romantic speed demon of the 1950s. The high-bypass turbofan is the quiet giant that shrank the planet. Why pushing a *lot* of air slowly beats pushing a *little* air fast is one of the loveliest physics proofs in aviation—we'll unpack it completely in Chapter 7.

For now, remember the core miracle: **squeeze cold air, heat it up, let it pay its own compression bill through a turbine, and spend the change on thrust.**

---

## At the Desk: Feel the Continuous Cycle

Fire up your desktop simulator (MSFS, X-Plane, DCS, or FlightGear) and pick any jet airliner—an Airbus A320, Boeing 737, or regional jet—sitting on a long sea-level runway with the engines running and parking brake set.

1. **Look at the engine instruments at idle.** Find `N1` (fan / low-pressure shaft speed, in percent), `N2` (high-pressure core shaft speed), `EGT` or `ITT` (exhaust gas temperature), and `FF` (fuel flow).
   - Notice that at "idle," the core (`N2`) isn't crawling at 5%—it's spinning around **55% to 65%**! Why? Because below a certain RPM, the compressor can't squeeze enough air to keep the Brayton cycle self-sustaining. A jet engine is never truly "resting"; even at idle it's working hard just to stay alive.
2. **Release the brakes at idle (don't touch the throttle).** On a lightweight twinjet, watch the groundspeed. Often the airplane will slowly start rolling forward on *idle thrust alone*. Even at minimum fuel flow, the hot balloon is leaking momentum out the back.
3. **Now smoothly advance the thrust levers from idle to full takeoff power while watching `FF`, `EGT`, and `N1`.**
   - Notice the *order* things happen. Fuel flow jumps immediately. Temperature (`EGT`) starts climbing right behind it. Only *after* the hotter gas pushes harder on the turbine do `N2` and `N1` accelerate—and the last 20% of acceleration happens much faster than the first 20%!
   - Why does a jet feel sluggish coming off idle, then surge alive above 50% `N1`? Because at idle the airflow ($\dot{m}$) is small, and you can only dump in so much extra fuel before melting the turbine or stalling the compressor. You are watching the continuous Brayton cycle bootstrap itself up by its own shoelaces.
4. **Bonus comparison:** If your sim has both a vintage low-bypass jet (like a Boeing 727, F-4, or Learjet/Citation) and a modern high-bypass airliner (A320neo, B737 MAX, B787), sit on the runway in external view behind the tailpipe at takeoff power and *listen*. The old jet rips the air apart with a brutal crackle (tiny mass, supersonic exit velocity); the modern turbofan has a deep, throaty roar (enormous mass, gentler exit velocity). Same equation: $F = \dot{m}(V_{\text{exit}} - V_{\text{inlet}})$. Two completely different personalities.

---

[← Preface & Contents](index.md) | [Table of Contents](index.md) | [Chapter 2 →](ch02_catching_the_wind.md)
