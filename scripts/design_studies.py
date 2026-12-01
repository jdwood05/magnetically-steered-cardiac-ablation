"""Reproduce supplemental validation, CSV data and the M5 design selection."""

from dataclasses import replace
from unittest.mock import patch
import csv

from _bootstrap import ROOT, FIGDIR
import matplotlib.pyplot as plt
import numpy as np

from emlab import conduction as cd, constants as C, magnetostatics as ms
from emlab import plotting as P, steering as st, thermal as th
from emlab.geometry import AblationSettings, Catheter, CoilPair, seating_depth
from emlab.warmup import wire_nodes, wire_field, long_wire_closed_form

RESULTS = ROOT / "results"
COIL = CoilPair()
CATHETER = Catheter()
FIELDS = (40, 80, 160)
COMMANDS = (15, 30, 45, 60, 75)
TARGET = 325.0  # mm^3, project-only threshold for the proxy
MAX_COMMAND = 75


def write_table(name, rows):
    with (RESULTS / f"{name}.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def navigation():
    z = np.linspace(-0.12, 0.12, 241)
    pts = np.column_stack((z*0, z*0, z))
    single = ms.on_axis_loop_bz(z, COIL.radius, COIL.current, COIL.turns)
    pair = ms.on_axis_pair_bz(z, COIL)
    rows = []
    for n in (24, 48, 96, 192, 384, 400, 720, 768, 1536):
        mid, vec = ms.loop_segments(COIL.radius, n_seg=n)
        bs = ms.biot_savart(pts, mid, vec, COIL.ampere_turns)[:, 2]
        bp = ms.coil_pair_field(pts, COIL, n_seg=n)[:, 2]
        rows.append(dict(segments=n, single_max_error_pct=100*np.max(abs(bs/single-1)),
                         pair_max_error_pct=100*np.max(abs(bp/pair-1))))
    write_table("m1_convergence", rows)
    fig, ax = plt.subplots(figsize=(6.5, 2.8), layout="constrained")
    for key, label in (("single_max_error_pct", "Single coil"), ("pair_max_error_pct", "Pair")):
        ax.loglog([r["segments"] for r in rows], [r[key] for r in rows], "o-", label=label)
    P.style(ax, "Segments per loop", "Max. on-axis error (%)")
    ax.legend(frameon=False)
    P.save(fig, FIGDIR / "m1_segment_error.png")
    r = np.array([.02, .05, .10, .20])
    points = np.column_stack((r, r*0, r*0))
    reference = long_wire_closed_form(r, 10.0)
    warmup = []
    for length, segments in [(2.0, 200), (2.0, 4), (.2, 200)]:
        by = wire_field(points, *wire_nodes(length, segments), 10.0)[:, 1]
        warmup.extend(dict(length_m=length, segments=segments, radius_mm=ri*1e3,
                           computed_y_uT=bi*1e6, infinite_wire_uT=ai*1e6,
                           error_pct=100*(bi/ai-1)) for ri, bi, ai in zip(r, by, reference))
    write_table("m0_warmup_variants", warmup)


def steering_and_coil():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3), layout="constrained")
    cmd = np.arange(0, 91)
    for b in FIELDS:
        errors = [np.degrees(st.angle_error(np.radians(c), b/1e3, CATHETER)) for c in cmd]
        axes[0].plot(cmd, errors, label=f"{b} mT")
    P.style(axes[0], "Command (deg)", "Steering error (deg)", "(a) Steering error")
    axes[0].legend(frameon=False)
    amps = np.arange(50, 401, 25)
    force = [th.force_between_coils(replace(COIL, current=i), n_seg=240) for i in amps]
    expected = th.force_between_coils(COIL, n_seg=720)*(amps/COIL.current)**2
    axes[1].plot(amps, expected, label="Baseline force × (I/200 A)²")
    axes[1].plot(amps, force, "o", fillstyle="none", label="Loop integration")
    P.style(axes[1], "Current per turn (A)", "Axial attraction (N)", "(b) Current-squared check")
    axes[1].legend(frameon=False, fontsize=8)
    P.save(fig, FIGDIR / "m2_m3_steering_error_force.png")
    gauge = []
    for area in (35, 50, 95, 162, 240, 400):
        coil = replace(COIL, wire_area=area*1e-6)
        gauge.append(dict(area_mm2=area, round_equivalent_radius_mm=np.sqrt(area/np.pi),
                          resistance_ohm=th.coil_resistance(coil), power_per_coil_W=th.coil_dissipation(coil),
                          current_density_A_mm2=th.current_density(coil)/1e6,
                          convective_area_m2=th.convective_area(coil),
                          free_convection_rise_K=th.temperature_rise(coil)))
    write_table("m3_wire_areas", gauge)


def tissue_metrics(out, settings):
    tissue = out["fraction_myocardium"]*out["power"]
    return dict(depth_mm=settings.depth*1e3, cells_per_radius=settings.cells_per_tip_radius,
                step_mm=settings.cell_size*1e3, impedance_ohm=out["impedance"],
                current_A=out["current"], total_rf_W=out["power"], myocardium_W=tissue,
                blood_W=out["power"]-tissue, myocardium_pct=out["fraction_myocardium"]*100,
                proxy_mm3=out["lesion_volume"]*1e9)


def plot_contact_curves(rows):
    fig, axes = plt.subplots(1, 3, figsize=(9, 2.65), layout="constrained")
    for ax, (key, label, color) in zip(axes, [
        ("impedance_ohm", "Impedance (Ω)", P.BLUE),
        ("myocardium_pct", "Myocardial power (%)", P.ORANGE),
        ("proxy_mm3", "Proxy volume (mm³)", P.GREEN),
    ]):
        ax.plot([float(r["depth_mm"]) for r in rows],
                [float(r[key]) for r in rows], "o-", ms=3, color=color)
        P.style(ax, "Contact depth (mm)", label)
    P.save(fig, FIGDIR / "m4_contact_curves.png")


def tissue_studies():
    settings = AblationSettings()
    analytic = cd.analytic_resistance(settings)
    rows = []
    for n in (6, 12, 18, 24):
        s = replace(settings, cells_per_tip_radius=n)
        out = cd.solve(s)
        row = tissue_metrics(out, s)
        rows.append(dict(row, analytic_ohm=analytic,
                         signed_error_pct=100*(row["impedance_ohm"]/analytic-1)))
    write_table("m4_refinement", rows)

    compare = []
    for depth in np.linspace(0.0, 0.004, 17):
        s = replace(settings, depth=float(depth))
        out = cd.solve(s)
        compare.append(dict(averaging="harmonic", **tissue_metrics(out, s)))
        # The context isolates the test of arithmetic means from the production solve.
        with patch.object(cd, "harmonic_mean", lambda a, b: (a+b)/2.0):
            compare.append(dict(averaging="arithmetic", **tissue_metrics(cd.solve(s), s)))
    write_table("m4_contact_averaging", compare)
    plot_contact_curves(compare[::2])

    o = cd.solve(settings)
    g, v, sig = o["grid"], o["v"], o["sigma"]
    er, ez = np.gradient(-v, g["h"], edge_order=2)
    # Use a point in the interior tissue for reported cell-centred E and J.
    i = np.argmin(abs(g["r"]-0.003))
    j = np.argmin(abs(g["z"]+0.003))
    write_table("m4_field_sample", [dict(r_mm=g["r"][i]*1e3, z_mm=g["z"][j]*1e3,
                                       E_r_V_m=er[i,j], E_z_V_m=ez[i,j],
                                       J_r_A_m2=sig[i,j]*er[i,j], J_z_A_m2=sig[i,j]*ez[i,j])])
    keep_r = g["r"] < .008
    keep_z = abs(g["z"]) < .008
    r, z = g["r"][keep_r]*1e3, g["z"][keep_z]*1e3
    mirrored_r = np.r_[-r[::-1], r]
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.4), layout="constrained")
    for ax, data, heading, unit, cmap in [
        (axes[0], v, "(a) Potential", "V", "viridis"),
        (axes[1], np.log10(np.maximum(cd.power_density(v, sig, g, settings), 100)),
         "(b) Log of power density", "log₁₀(p / [W/m³])", "magma"),
    ]:
        part = data[np.ix_(keep_r, keep_z)]
        im = ax.pcolormesh(mirrored_r, z, np.r_[part[::-1], part].T, cmap=cmap, shading="auto")
        ax.add_patch(plt.Circle((0,0), settings.electrode_radius*1e3, fill=False, ec="white", lw=1.2))
        ax.axhline(0, ls="--", lw=0.8, color="white", alpha=.7)
        ax.set_aspect("equal")
        P.style(ax, "Signed radial coordinate (mm)", "z (mm)", heading)
        fig.colorbar(im, ax=ax, label=unit)
    P.save(fig, FIGDIR / "m4_maps.png")

    fig, axes = plt.subplots(1, 2, figsize=(9, 3), layout="constrained")
    h = np.array([r["step_mm"] for r in rows])
    e = np.array([abs(r["signed_error_pct"]) for r in rows])
    axes[0].loglog(h, e, "o-", label="Resistance error")
    axes[0].loglog(h, h*e[0]/h[0], "--", label="First order")
    P.style(axes[0], "Grid spacing (mm)", "|Resistance error| (%)", "(a) Hemisphere refinement")
    axes[0].legend(frameon=False)
    data_h, data_a = compare[::2], compare[1::2]
    axes[1].plot([r["depth_mm"] for r in data_h],
                 [1000*(b["impedance_ohm"]-a["impedance_ohm"])
                  for a, b in zip(data_h, data_a)], "o-")
    P.style(axes[1], "Contact depth (mm)", "Z arithmetic − Z harmonic (mΩ)",
            "(b) Interface averaging")
    P.save(fig, FIGDIR / "m4_validation.png")
    print("M4 refinement and averaging complete.", flush=True)


def system_case(field_mT, commanded_deg, cells):
    field_per_amp = float(ms.on_axis_pair_bz(0.0, COIL)) / COIL.current
    coil = replace(COIL, current=field_mT / (1000*field_per_amp))
    applied = float(ms.on_axis_pair_bz(0.0, coil))
    commanded = np.radians(commanded_deg)
    achieved = st.equilibrium_tilt(commanded, applied, CATHETER)
    error = commanded - achieved
    s = AblationSettings(depth=float(seating_depth(error)), cells_per_tip_radius=cells)
    return dict(field_mT=applied*1e3, command_deg=commanded_deg, achieved_deg=np.degrees(achieved),
                angle_error_deg=np.degrees(error), torque_mNm=1e3*CATHETER.shaft_stiffness*achieved,
                per_turn_current_A=coil.current, coil_power_W=th.coil_dissipation(coil),
                pair_power_W=2*th.coil_dissipation(coil), axial_force_N=th.force_between_coils(coil),
                free_convection_rise_K=th.temperature_rise(coil), **tissue_metrics(cd.solve(s), s))


def system_study():
    rows = [system_case(b, c, 12) for b in FIELDS for c in COMMANDS]
    write_table("m5_system", rows)
    reference = system_case(80, 0, 24)
    candidates = []
    for b in range(40, 161, 10):
        coarse = system_case(b, MAX_COMMAND, 12)
        fine = system_case(b, MAX_COMMAND, 24)
        allowance = abs(fine["proxy_mm3"] - coarse["proxy_mm3"])
        candidates.append(dict(fine, coarse_proxy_mm3=coarse["proxy_mm3"],
                               grid_allowance_mm3=allowance, lower_proxy_mm3=fine["proxy_mm3"]-allowance,
                               target_mm3=TARGET, passes=fine["proxy_mm3"]-allowance >= TARGET))
        print(f"M5 {b} mT at {MAX_COMMAND} deg: {fine['proxy_mm3']:.1f} +/- {allowance:.1f} mm^3",
              flush=True)
    write_table("m5_field_selection", candidates)
    write_table("m5_square_contact_reference", [reference])
    first = next(row for row in candidates if row["passes"])
    chosen = round(first["field_mT"])
    verify = [system_case(chosen, c, n) for c in (0, *COMMANDS) for n in (12, 24)]
    verify.append(system_case(chosen, MAX_COMMAND, 18))
    write_table("m5_selected_validation", verify)
    for coarse, fine in zip(verify[:12:2], verify[1:12:2]):
        assert fine["proxy_mm3"] - abs(fine["proxy_mm3"]-coarse["proxy_mm3"]) >= TARGET
    print(f"Selected tested field: {chosen} mT. Square-contact reference: {reference['proxy_mm3']:.1f} mm^3.")
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.1), layout="constrained")
    b = [r["field_mT"] for r in candidates]
    axes[0].errorbar(b, [r["proxy_mm3"] for r in candidates],
                     yerr=[r["grid_allowance_mm3"] for r in candidates],
                     marker="o", capsize=3, label="Fine-grid proxy ± grid allowance")
    axes[0].axhline(TARGET, ls="--", color=P.ORANGE, label=f"{TARGET:.0f} mm³ target")
    axes[0].legend(frameon=False, fontsize=8)
    P.style(axes[0], "Center field (mT)", "Proxy at 75° (mm³)", "(a) Volume margin")
    axes[1].plot(b, [r["pair_power_W"]/1e3 for r in candidates], label="Electrical power (kW)")
    axes[1].plot(b, [r["axial_force_N"]/1e3 for r in candidates], label="Mounting load (kN)")
    axes[1].legend(frameon=False, fontsize=8)
    P.style(axes[1], "Center field (mT)", "Power (kW) or load (kN)", "(b) Cost of increased field")
    for ax in axes:
        ax.axvline(chosen, lw=1, ls=":", color=P.MUTED)
    P.save(fig, FIGDIR / "m5_design_tradeoff.png")


if __name__ == "__main__":
    RESULTS.mkdir(exist_ok=True)
    navigation()
    steering_and_coil()
    tissue_studies()
    system_study()
