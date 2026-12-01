# YouTube Demonstration Script

**Running time:** Approximately eight minutes with screen transitions. Record the simulation output and your narration together. Keep a result plot visible when introducing the project, then show the specific setting or command that produced each result. Commands below assume the terminal is open in the project folder and your environment is active. If following the Windows guide without activation, replace `python` with `.\.venv\Scripts\python.exe`. Rehearse the longer runs once so all plots are available during the recording.

## 0:00–0:45 | Introduction | Speaker 1

**On screen:** Start with `m5_system.png` full screen and point to the three colored curves. Briefly show the report title page, then switch to the VS Code project tree and point to `emlab`, `scripts`, `tests`, `figures`, and `results`. Open `emlab/constants.py` and briefly show the coil, magnet, and electrode defaults. No command is needed during the introduction.

**Say:**

> Hi, we’re [team names], and this is our magnetically steered cardiac ablation project for Electromagnetic Fields and Waves. We looked at two connected questions. First, how much does the external field turn the catheter? Second, once the electrode meets the wall, how much electrical power goes into the myocardium?
>
> The code follows the system from coil current to magnetic field, from field to tip angle, and from contact depth to power deposition. We use the volume of tissue above the handout’s power-density threshold as the final design metric. The three curves on screen show what happens as we turn the field up. I’ll show how we tested the code, then work through the results that explain those curves.

## 0:45–1:20 | Run the checks | Speaker 1

**On screen:** Open `check.py` in the editor and show the test filenames. In the terminal, run `python check.py`, then `python -m pytest -q`. Pause when **29 passed** appears. If time permits, run `python scripts/m0_warmup.py` and point to the finite-wire comparison.

**Say:**

> The checker goes through the milestones by name. Pytest runs the original acceptance suite, and here we can see all 29 tests pass. These include the field at a loop center, the force on a closed loop, and the power split across the tissue interface. The warmup compares a segmented straight wire to the infinite-wire result. Near the middle of a long wire the two agree closely, and the finite length matters more as we move farther away.

## 1:20–2:10 | M1 Navigation field | Speaker 1

**On screen:** Open `emlab/magnetostatics.py` at `biot_savart`. Run `python scripts/m1_navigation_field.py`. Open `m1_navigation_field.png`, then briefly show `m1_segment_error.png`.

**Say:**

> We split each loop into short chords and apply Biot–Savart at each observation point. The distance vector points from the chord to the observation point. We take the cross product of the chord with that vector and divide by distance cubed. The two loops superpose, and each filament carries the effective ampere-turns.
>
> The center came out to 79.64 millitesla. On the right, the pair has a much flatter axial profile than the single coil. Over plus or minus 50 millimeters, the pair varies by about 0.047 percent on axis. Across the sampled three-dimensional cube the spread is about 0.25 percent. The convergence plot shows that doubling the number of chords cuts the worst axial error by about four.

## 2:10–3:10 | M2 Steering | Speaker 2

**On screen:** Open `emlab/steering.py` at `torque_on_loop` and `equilibrium_tilt`. Run `python scripts/m2_steering.py`. Show `m2_steering.png`. Point at the torque intersections and the 60° values.

**Say:**

> The tip magnet has a calculated moment of 13 milliampere square meters. We model it as a current loop whose moment matches the magnet. In the uniform-field check, the segment forces cancel, leaving about three and a half times ten to the minus sixteen newtons, essentially round-off. The individual force moments still add to a torque. The computed y torque here is minus 0.496 milli-newton meters, which agrees with the dipole cross product.
>
> The shaft resists bending, so the angle settles where the rising elastic torque crosses the magnetic torque curve. At a 60 degree command, the 40, 80, and 160 millitesla cases reach about 19, 30, and 40 degrees. Doubling the tip moment would have the same mathematical effect as doubling the field if the stiffness stays fixed. A softer shaft also moves the crossing toward the commanded angle.

## 3:10–4:05 | M3 Coil heating and load | Speaker 2

**On screen:** Open `emlab/thermal.py` at `coil_dissipation` and `force_between_coils`. Run `python scripts/m3_coil_budget.py`. Show `m3_coil_budget.png`, then point to the force overlay in `m2_m3_steering_error_force.png`.

**Say:**

> The field depends on turns times current, while resistive heating uses the 200 amps that actually flow through each turn. One baseline coil has about 341 meters of copper, 36.3 milliohms, and 1.45 kilowatts of dissipation. With the handout’s still-air model that gives a 260 kelvin temperature rise, so the baseline needs active heat removal for a reasonable winding rise.
>
> The two coils also attract with about 690 newtons. One factor of current creates the field and the other multiplies that field in the force law. This makes the force rise with current squared. More copper reduces current density and heating, but it also increases winding size.

## 4:05–5:35 | M4 Tissue conduction and verification | Speaker 3

**On screen:** Open `emlab/conduction.py` at `face_conductances` and `solve_potential`. Run `python scripts/m4_tissue.py`. Trim the wait or show the saved terminal output while it runs. Open `m4_maps.png`, `m4_tissue.png`, then `m4_validation.png`.

**Say:**

> The next solver divides the tissue into annular cells. We hold the electrode at 25 volts and use a grounded outer shell. We find the free-cell voltages by balancing current at each node. Across the tissue interface, two half-cell resistances are in series, giving a harmonic mean for the face conductivity.
>
> The first plot shows how potential falls away from the electrode. The power-density map uses the voltage differences across the faces. As contact deepens, impedance goes from about 59 to 68 ohms because myocardium conducts less well than blood. At the same time the share of power reaching myocardium rises from about 20 to 75 percent, so more myocardial tissue crosses the power-density threshold.
>
> We checked the solver with the sphere centered on the interface. The analytical resistance is 60.97 ohms, and the expected power split is 43.55 percent into myocardium. The resistance error drops from 7.46 percent at six cells per radius to 3.91 at twelve and 1.84 at twenty-four. The arithmetic-mean trial changed the impedance by at most 0.016 ohms in this particular geometry, so the interface averaging effect was much smaller than the grid effect.

## 5:35–7:10 | M5 System and recommendation | Speaker 3

**On screen:** Open `scripts/m5_system.py` at `chain`, then `scripts/design_studies.py` at `system_case`. Run `python scripts/m5_system.py`. Show `m5_system.png` beside the terminal. Point to the 75° end of the 80 mT and 160 mT curves. Then open `m5_design_tradeoff.png`. Open `results/m5_field_selection.csv` or show the design recommendation page. The supplemental figures can be reproduced with `python scripts/design_studies.py`. Run that command before recording so its longer sweep is ready to show.

**Say:**

> Now we connect the stages. Given a coil current, we calculate the field. That determines how far the tip bends. Its angular error reduces the seating depth, and the tissue model gives us the power split and proxy volume at that depth.
>
> Here’s what changing one input does. At the same 75 degree command, going from 80 to 160 millitesla changes the tip angle from 36.8 to 50.1 degrees. That takes the seating depth from 0.88 to 1.32 millimeters. The volume graph gives about 257 cubic millimeters at 40 millitesla, 311 at 80, and 343 at 160. We chose a classroom proxy target of 325 cubic millimeters through 75 degrees. That’s about 85 percent of the fine-grid proxy for square contact.
>
> We checked fields in 10 millitesla steps and reran the critical depths on a grid with 24 cells per radius. The difference from the 12-cell grid gives the allowance shown by these error bars. At 100 millitesla the lower estimate is 323.5. At 110 it is 327.4, so 110 is the lowest tested field that clears our target.
>
> At that setting the 75 degree command reaches 43.2 degrees and gives 1.11 millimeters of seating. The computed fine-grid volume is 334.9 plus or minus 7.5 cubic millimeters. The system needs about 276 amps per turn and dissipates 2.77 kilowatts per coil, or 5.54 kilowatts for the pair. The support has to react about 1.32 kilonewtons of inward load at each coil. Higher field can still help at the steep angle, but the heating and force both rise with the square of current.

## 7:10–8:00 | Limitations and conclusion | Speaker 1

**On screen:** Return to the limitations page. Point at the conductivity comparison and the course model assumptions. End on the summary or repository tree. No more commands are needed.

**Say:**

> This is a simplified simulation. At 500 kilohertz, the starter conductivities are about six times the displacement-current terms estimated from published permittivity data. That motivates the static approximation. For biological lesion prediction, a model would also need heat transfer, perfusion, the time the power is applied, and a thermal-dose calculation. We use one conductivity per material, and real myocardium has directional variation.
>
> Our contact equation assumes a fixed stroke, and the winding is collapsed into a filament. Those choices can affect the seating and coil predictions. Within the boundaries of the course model, 110 millitesla clears our selected proxy target and tells us what heat and axial force a design would have to account for. Thanks for watching.

## Optional live field comparison

During M5, run this command beside the plot to reproduce the two achieved angles while holding the command at 75°. The arguments `0.08` and `0.16` are the two field values in tesla. The terminal should show approximately `[36.83 50.13]` degrees.

```powershell
python -c "import numpy as np; from emlab.steering import equilibrium_tilt; print(np.degrees([equilibrium_tilt(np.deg2rad(75), b) for b in (0.08, 0.16)]))"
```

## Speaker arrangement

- **Three people:** Speaker 1 handles the introduction, tests, M1, and close. Speaker 2 covers M2 and M3. Speaker 3 covers M4 and M5.
- **Two people:** Speaker A covers the introduction, checks, M1, and M2. Speaker B covers M3 through M5. Speaker A returns briefly for limitations and the close. Both speakers should run the complete project once.

## Record, upload, and verify

1. Set the editor and terminal to a readable zoom, open the report and figures, and turn off desktop notifications. Run M4, M5, and the supplemental study in advance. Keep the saved results tab ready so you can cut out long waits.
2. On Windows 11, open **Snipping Tool**, choose **Record → New**, and select the screen region. Enable microphone capture if offered. Make a 10-second practice clip and play it to check that the terminal is readable and the microphone is clear. If the recorder has no microphone control, add narration using Clipchamp or use a recorder that captures your microphone. Export the final video and watch it once.
3. Open [YouTube Studio](https://studio.youtube.com/), choose **Create → Upload videos**, and select the video. Enter the project title and fill out the applicable audience and details fields. Add a brief description of what the video demonstrates and paste your group’s GitHub repository URL in the description. On **Visibility**, choose **Unlisted** and save.
4. Open the watch link in a signed-out browser window. Confirm the start, end, audio, and terminal text all work. Copy that watch URL into the Word report, export the final PDF, and verify the link opens from the PDF.

[Windows recording help](https://support.microsoft.com/en-us/windows/apps/use-snipping-tool-to-capture-screenshots) · [YouTube upload help](https://support.google.com/youtube/answer/57407?co=GEN&hl=en) · [YouTube visibility help](https://support.google.com/youtube/answer/157177)
