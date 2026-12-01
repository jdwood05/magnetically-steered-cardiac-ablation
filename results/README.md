# Simulation Evidence

- `verification.txt` records installation, the checker, pytest, and all six original milestone driver executions. Absolute workspace prefixes are shortened in the captured driver output.
- `verification_python315.txt` records the Python 3.15.2 verification and the Windows x64 dependency download check.
- `design_studies.txt` records the additional analyses from `scripts/design_studies.py`.
- `m0_warmup_variants.csv` compares segmented finite wires with the infinite-wire formula.
- `m1_convergence.csv` gives maximum absolute on-axis errors over a common ±120 mm validation region.
- `m3_wire_areas.csv` compares conductor cross-sections at 200 A per turn.
- `m4_refinement.csv` uses hemisphere contact and the analytical spherical resistance. `m4_contact_averaging.csv` compares two interface averaging rules. `m4_field_sample.csv` gives the local electric field and current density within myocardium.
- `m5_system.csv` gives the standard sweep. `m5_square_contact_reference.csv` gives the zero-error fine-grid reference. `m5_field_selection.csv` gives the steep-command comparison and the coarse-to-fine allowance. `m5_selected_validation.csv` checks the selected field across the command sweep and at an intermediate grid spacing.

All results are computed. The package contains no experimental measurements.
