# Magnetically Steered Cardiac Ablation

**UNC Charlotte · Electromagnetic Fields and Waves · Fall 2026**

This course simulation connects a Helmholtz coil field to catheter torque, steering error, geometric contact depth, and an axisymmetric conduction model. It calculates coil heating and attraction, RF power deposited in blood and myocardium, and the volume of modeled myocardium above a prescribed power-density threshold. The proxy is a classroom design metric.

## Quick start

Use Python 3.15 with NumPy, SciPy, Matplotlib, and pytest. The project was verified with Python 3.15.2 on Linux, as well as the original Python 3.12 setup. Extract the ZIP and open a terminal in the directory containing `check.py`.

```text
python -m pip install -r requirements.txt
python check.py
python -m pytest -q
python scripts/m0_warmup.py
python scripts/m1_navigation_field.py
python scripts/m2_steering.py
python scripts/m3_coil_budget.py
python scripts/m4_tissue.py
python scripts/m5_system.py
python scripts/design_studies.py
```

The milestone scripts run independently and save figures automatically. The supplemental studies script also writes the calculation tables. Its repeated fine-grid solves can take several minutes. There is no need to run the commands from inside the `scripts` directory. See [Running on Windows](guides/Windows_Run_Instructions.md) for a virtual-environment setup.

| Driver | Output |
|---|---|
| `m0_warmup.py` | Finite-wire comparison |
| `m1_navigation_field.py` | Field map, on-axis profile, center field, and uniformity |
| `m2_steering.py` | Equivalent-loop force and torque validation, angle sweep, and torque balance |
| `m3_coil_budget.py` | Winding resistance, heat, current density, and attraction |
| `m4_tissue.py` | Potential solve, power-density plot, depth sweep, and mesh refinement |
| `m5_system.py` | Steering-to-seating and proxy-volume curves at 40, 80, and 160 mT |
| `design_studies.py` | Supplementary plots, gauge study, averaging comparison, full system CSV, and uncertainty-aware field selection |

Figures are in [figures/](figures/), numerical tables and the Python 3.12 and 3.15 execution transcripts are in [results/](results/), and the editable and PDF reports are in [report/](report/). The [GitHub guide](guides/GitHub_Upload_Instructions.md), [video script](guides/YouTube_Demonstration_Script.md), and [submission checklist](guides/Submission_Checklist.md) are in [guides/](guides/). The four implementation modules use SI internally. CSV column names give display units. The original milestone drivers, tests, provided constants, and conduction matrix assembler are preserved.

The M4 region powers use the complete network losses, allocating half of each link to each geometric half-cell. The lesion proxy follows the starter recipe and masks the electrode out of the contour. M5’s original driver rounds the conversion from field to per-turn current. The supplemental system table computes it from the analytical pair field.

## Model assumptions

The coils are current filaments and the shaft is a torsional spring. Steering assumes a commanded field direction at the working-volume center. The single coaxial pair models field magnitude and cannot generate arbitrary directions by current control alone. The tissue solve uses nominal, isotropic conductivities with a static voltage and a spherical return boundary. The proxy volume depends on mesh spacing and a prescribed seating geometry. Biological interpretation requires thermal transport, perfusion, exposure time, and a thermal-dose model.

The starter kit and handout are course materials by Soumitra R. Joy, Ph.D. Add the remaining team names to the four implementation module headers and update the report title page before submission.
