---
name: aircraft-docs-author
description: Author a paired set of comprehensive flight simulator documents for any aircraft type and simulation mod/add-on — (1) a structured Cold & Dark to Shutdown Master Flight Tutorial and (2) a first-principles storytelling physics, engineering, quirks, and history guide — with optional MkDocs Material / GitHub Pages integration. Use when the user asks to write aircraft documentation, flight manuals, tutorials, or storytelling guides for an aircraft and flight sim mod (MSFS, X-Plane, DCS, etc.).
---
# Aircraft Docs Author (Tutorial + Storytelling Pair)

Create two complementary, technically rigorous Markdown guides for any aircraft type and flight simulator mod/add-on:

1. **Master Flight Tutorial** (`<aircraft_slug>_<mod_slug>_tutorial.md`) — A structured, phase-by-phase cockpit manual from Cold & Dark to Shutdown with checklists, flow diagrams, approach schedules, and operating-limit tables.
2. **Storytelling Physics, Engineering & History Guide** (`<aircraft_slug>_storytelling_guide.md`) — A narrative, first-principles walk through the exact same flight and technical depth, explaining *why* every lever, procedure, and limit obeys physics and engineering, interwoven with verified historical anecdotes about the real aircraft.

---

## Step 1: Gather Scope & Inspect Workspace

Confirm (or infer from the user's prompt) four details before drafting:
1. **Aircraft & Engine/Variant:** Exact airframe and powerplant (e.g., Douglas DC-3 with Pratt & Whitney R-1830-92 Twin Wasps, Beechcraft Duke B60 with Lycoming TIO-541s, Grumman F-14B with GE F110s).
2. **Simulator & Mod/Add-On:** Exact simulator and add-on (e.g., MSFS 2020/2024 + Duckworks Mod, MSFS + Black Square, X-Plane 12 + Hot Start, DCS + Heatblur).
3. **Target Workspace / Repo:** Check if the workspace is an MkDocs Material repository (has `mkdocs.yml` and `docs/`, such as `avgeek-docs`). If so, place generated aircraft guides inside `docs/guides/` (and multi-chapter books inside `docs/books/<book_slug>/`) to match existing conventions.
4. **Publishing Intent:** Check whether the user also wants `mkdocs.yml`, `docs/index.md`, and `README.md` updated and/or changes committed and pushed. **Never** commit/push to GitHub unless the user explicitly asks; otherwise prepare the files locally and ask.

---

## Step 2: Technical & Historical Research (Verify Before Writing)

Use web search and available reference docs so every number, mod quirk, and historical fact is verified — never guess V-speeds, limits, or folklore.

### A. Real-World Aircraft & Powerplant Data
Collect verified figures for the exact variant:
- **Airspeed units & pitfalls:** Primary cockpit unit (Knots, statute MPH, km/h, Mach) and any unit-conversion traps. Always list airspeeds consistently (e.g., `MPH (Knots)` when the cockpit gauge is MPH).
- **V-speeds:** $V_{ne}$/$M_{mo}$, $V_{no}$, $V_{fe}$ (by flap setting), $V_{lo}$/$V_{le}$, $V_{mc}$ (for twins), $V_r$/$V_2$/$V_{y}$/$V_{x}$, $V_{s1}$, $V_{s0}$, $V_{ref}$.
- **Power & Propulsion Schedule:** Idle/warm-up, takeoff (and time limits), METO/MCT, climb, normal cruise, economy cruise, descent, pattern/approach, final/touchdown, and cool-down settings (MP/torque/EPR/N1, RPM, mixture/condition/fuel flow).
- **Systems & Limits:** Oil temp/pressure (cold vs. warm), CHT/ITT/EGT/TIT limits, fuel capacity/tank geometry/crossfeed/boost-pump rules, hydraulic pressure & failure modes, electrical/generator cut-in & bus logic, vacuum/bleed-air/pressurization/oxygen, anti-ice/carb heat/de-ice, supercharger/turbocharger/FADEC behavior, and autopilot architecture (including cockpit variants like Classic vs. Retrofit).
- **Handling Peculiarities:** Ground handling (tailwheel lock, differential thrust/braking, nosewheel steering), takeoff/rotation nuances, descent engine-protection rules (shock cooling, gearbox backloading, compressor surge), and landing technique (wheel vs. 3-point, flare height, speedbrakes/reversers).

### B. Mod-Specific Details
Verify what the specific simulation mod actually models differently from the stock aircraft:
- Custom LVars, hardware binding caveats (e.g., Honeycomb switch conflicts, throttle detent calibration), or hidden clickspots (yoke hide, gust locks, safety latches, momentary primer switches).
- Modeled failures, wear, cold-weather/preheat simulation, oil/hydraulic prerequisites (e.g., hydraulic pump selector needed for autopilot), EFB workflows, or replaced switches.
- **No camera-view bindings:** Do **not** include simulator camera view tables, `Ctrl + 1..0` / `Numpad` presets, or inline `(View X)` / `(Zone X)` references — camera bindings vary too widely across users. Refer to controls by their actual physical cockpit location instead (e.g., *Overhead*, *Center Pedestal*, *Left Sidewall*, *EFB*).

### C. Verified Historical Facts & Anecdotes (3–6 Stories)
Fact-check dates, names, tail numbers, production counts, and records via web search:
- **Origin story:** The design problem, engineering breakthrough, and maiden flight that created the aircraft.
- **Engineering / production milestones:** Iconic engine or structural innovations and production records.
- **Memorable operational stories:** 3–4 vivid true anecdotes (wartime feats, polar/record flights, improbable field repairs, longevity records) that connect naturally to specific flight phases or physical principles in the guide.

---

## Step 3: File Naming & Placement

Use clean lowercase `snake_case` filenames (never name the storytelling file after a specific real-world author/person — use `storytelling`):
- Tutorial: `<aircraft_slug>_<mod_slug>_tutorial.md` (e.g., `dc3_duckworks_tutorial.md`)
- Storytelling Guide: `<aircraft_slug>_storytelling_guide.md` (e.g., `dc3_storytelling_guide.md`)

Place both files in `docs/guides/` when inside an MkDocs repo, or in the requested workspace directory otherwise.

---

## Step 4: Author Document 1 — Master Flight Tutorial

Follow this structure for `<aircraft_slug>_<mod_slug>_tutorial.md`:

1. **Header & Introduction:** Aircraft, powerplant rating, why the aircraft/mod is mechanically distinctive, and scope (Cold & Dark to Shutdown).
2. **Section 0 — Before You Fly: Mod Orientation & Setup:**
   - Unit/gauge warning in a `> [!IMPORTANT]` callout (if applicable).
   - Mod switch, EFB, & hardware setup notes in a `> [!TIP]` callout (omit user-dependent camera view numbers/tables).
3. **Flight Profile Overview:** A Mermaid `flowchart LR` summarizing all phases from Cold & Dark to Shutdown. Quote node labels containing special characters or line breaks (e.g., `A["1. Cold & Dark\nHydraulics & Preflight"]`).
4. **Phases 1–9 (Complete Flight Arc):**
   - Phase 1: Cold & Dark — Safety, Mechanical/Fluid Prep, Cockpit & Electrical Setup
   - Phase 2: Engine Start (exact sequence, start order rationale, cold-weather caveats)
   - Phase 3: After Start, Warm-Up & Taxi (electrical transition, warm-up targets, steering physics)
   - Phase 4: Engine Run-Up & Before Takeoff (systems checks, trims, configuration)
   - Phase 5: Takeoff & Initial Climb (power-change order rule, roll/rotation, cleanup, METO/climb transition)
   - Phase 6: Climb, Cruise, Fuel/Engine Management & Autopilot (step-by-step for each modeled autopilot/avionics suite)
   - Phase 7: Descent & Approach (engine/airframe protection rules, TOD planning, **Approach & Pattern Configuration Table** with speeds/power/config, Before Landing checklist)
   - Phase 8: Landing Technique (why this aircraft is landed this way, step-by-step touchdown & rollout)
   - Phase 9: After Landing, Cool-Down & Shutdown (thermal stabilization, diagnostic shutdown checks, securing)
   - Pair every critical procedure with a top-level (column 0, never nested inside list bullets) `> [!NOTE]`, `> [!WARNING]`, or `> [!CAUTION]` block explaining *how the real aircraft works* to justify the action.
5. **Quick-Reference Sheet:**
   - Power Settings Table (Phase | Power | RPM/Prop | Mixture/Fuel | Cooling/Flaps | Pumps/Aux | Target Airspeed)
   - Airspeed Limitations Table ($V$-speeds in primary & secondary units + notes)
   - Engine & Systems Operating Limits Table (Parameter | Minimum | Normal Operating | Maximum Limit)

---

## Step 5: Author Document 2 — Storytelling Physics, Engineering & History Guide

Follow these principles for `<aircraft_slug>_storytelling_guide.md`:

### Voice & Craft
- **First-principles curiosity:** Write in a warm, conversational, intellectually playful storytelling voice — like an enthusiastic physicist/engineer walking alongside the reader from tarmac to shutdown, poking at levers and asking *"Wait a second — why on earth is this built like THAT?"*
- **Never gimmicky:** Do not impersonate or name-drop any physicist or break the fourth wall with meta-commentary; let authentic curiosity, crisp analogies, and physical clarity carry the tone.
- **Zero hand-waving:** Replace "the checklist says so" with actual mechanics — thermodynamics, fluid pressure, angular momentum, aerodynamics, metallurgy, acoustics, and center-of-gravity geometry.
- **100% Technical Parity (Plus Deeper Physics):** Include **every single** mod quirk, procedural step, speed, power setting, temperature/pressure limit, and reference table from Document 1 — never trade away accuracy for prose. Enrich procedures with genuine physical explanations (e.g., firing-order arithmetic, latent heat of vaporization, differential thermal expansion coefficients, wave-interference acoustic beating, stability/CG geometry, etc.).

### Structure
1. **Memorable Title, Subtitle & Epigraph:** Hook the reader with a playful, aircraft-specific title and a sharp epigraph contrasting memorizing checklists vs. understanding physics.
2. **Prologue:** Walk up to the parked aircraft on the tarmac, point out a visible design quirk, and tell the aircraft's origin story, economic/historical impact, and structural philosophy.
3. **Chapter 0 — Getting Your Bearings:** Unit traps, mod orientation, EFB/hardware notes (no numbered camera view tables).
4. **Chapters 1–9 (Full Flight Narrative):** Follow the complete flight arc in vivid storytelling prose while keeping concrete numbered actions easy to follow in the cockpit.
   - Interleave **3–4 `> **Historical Detour — ...**` callout boxes** placed right where history illuminates the chapter's physics (e.g., extreme cold-weather operations in the Engine Start chapter; lift/overload feats in Takeoff; asymmetric flight or structural toughness in Cruise).
5. **Pocket Reference ("All the Numbers on One Napkin"):** Complete Power & Configuration Schedule, Airspeed Limits, and Engine & Systems Redlines tables matching Document 1 verbatim.

---

## Step 6: Formatting & Quality Verification

Ensure both files render cleanly on **both** GitHub (`github.com`) and **MkDocs Material** (`mkdocs-callouts`, `mdx_truly_sane_lists`, `pymdownx.arithmatex` + KaTeX, Mermaid):
- **LaTeX / Math Hygiene:** Use `$...$` only for formulas and subscripted symbols (`$V_{mc}$`, `$E = \frac{1}{2}I\omega^2$`). Escape any literal currency dollar signs as `\$` (or write "dollars") so two unescaped `$` never turn prose into math.
- **Callout Hygiene:** Place standard GitHub alert tags (`> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]`, `> [!CAUTION]`) at column 0 with blank lines above and below — never nest them inside list bullets (`- > [...]`). Use clean blockquotes (`> **Historical Detour — ...**`) in the storytelling guide.
- **Consistency Audit:** Cross-check that every V-speed, power setting, fuel quantity, pressure, and temperature matches across both documents with zero contradictions.

---

## Step 7: Optional MkDocs Material Integration & Publishing

If the workspace is an MkDocs Material repo (like `avgeek-docs`):
1. Register both guides under a dedicated aircraft group in `mkdocs.yml` (`nav:`).
2. Add a `<div class="grid cards" markdown>` section for the new aircraft in `docs/index.md` linking to both guides.
3. Add links to the new aircraft section in root `README.md`.
4. Run `mkdocs build --strict` locally (using the local or scratch venv) to confirm zero warnings, zero broken links, and clean rendering of callouts, Mermaid diagrams, and KaTeX spans. Remove any temporary `site/` output if not gitignored.
5. **Before pushing:** If the user asked to publish/push, commit and push to `main`, watch the GitHub Actions Pages workflow to completion (`gh run watch`), and report both the GitHub repo URLs and live GitHub Pages URLs. Otherwise, leave changes ready locally and ask if they'd like you to commit and push.
