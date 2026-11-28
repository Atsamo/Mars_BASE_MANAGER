"""Scenario building and plotting. PROVIDED BY THE MENTOR.

This module gathers everything the C engine needs (stocks, production,
consumption, deliveries, storm) in the order of RESOURCES, calls the
engine, and draws the result.
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from marsbase import core, crew as crew_mod, inventory as inv_mod  # noqa: E402

RESOURCES = inv_mod.RESOURCES
ENERGY_INDEX = RESOURCES.index("energy")
DEFAULT_DAYS = 500   # a Mars surface stay lasts about 500 days


def daily_balance(crew, rates, equipment):
    """Return (production, consumption) dictionaries for one day.
    The energy used by the machines is added to the crew's energy needs."""
    needs = crew_mod.crew_daily_needs(crew, rates)
    production, machine_energy = inv_mod.daily_production(equipment)
    consumption = dict(needs)
    consumption["energy"] = consumption.get("energy", 0.0) + machine_energy
    return production, consumption


def run(crew, rates, inventory, equipment, deliveries, days=DEFAULT_DAYS,
        storm=(200, 60, 0.3)):
    """Run one scenario. storm = (start day, length in days, solar factor)."""
    production, consumption = daily_balance(crew, rates, equipment)
    start = [inventory.get(r, 0.0) for r in RESOURCES]
    prod = [production.get(r, 0.0) for r in RESOURCES]
    cons = [consumption.get(r, 0.0) for r in RESOURCES]
    deliv = [(d["day"], RESOURCES.index(d["resource"]), d["amount"]) for d in deliveries]
    history, shortage, count = core.simulate(start, prod, cons, days, ENERGY_INDEX, storm, deliv)
    return {
        "days": days,
        "storm": storm,
        "crew_size": len(crew),
        "production": production,
        "consumption": consumption,
        "history": {r: [row[i] for row in history] for i, r in enumerate(RESOURCES)},
        "shortage_day": {r: shortage[i] for i, r in enumerate(RESOURCES)},
        "shortages": count,
    }


COLORS = {"oxygen": "#2E86C1", "water": "#17A589", "food": "#CA6F1E", "energy": "#7D3C98"}


def plot(result, output_path, title="Mars Base Manager"):
    """Draw the stock of every resource over time and save a PNG."""
    fig, axes = plt.subplots(2, 2, figsize=(12, 7), sharex=True)
    days = list(range(result["days"] + 1))
    for ax, resource in zip(axes.flat, RESOURCES):
        series = result["history"][resource]
        ax.plot(days, series, color=COLORS[resource], linewidth=2)
        ax.fill_between(days, series, color=COLORS[resource], alpha=0.12)
        start, length, _ = result["storm"]
        if length > 0:
            ax.axvspan(start, start + length, color="#C0392B", alpha=0.10, label="dust storm")
        out = result["shortage_day"][resource]
        if out != -1:
            ax.axvline(out, color="#C0392B", linestyle="--", linewidth=1.2)
            ax.text(out, max(series) * 0.9, "  runs out: day %d" % out, color="#C0392B", fontsize=9)
        ax.set_title(resource.capitalize() + " (" + inv_mod.UNITS[resource] + ")", fontsize=11)
        ax.grid(alpha=0.25)
        ax.spines[["top", "right"]].set_visible(False)
    for ax in axes[1]:
        ax.set_xlabel("day")
    fig.suptitle(title + "  |  crew of " + str(result["crew_size"]), fontsize=13, fontweight="bold")
    fig.tight_layout()
    fig.savefig(output_path, dpi=130)
    plt.close(fig)
