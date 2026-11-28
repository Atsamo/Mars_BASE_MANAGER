"""Non-interactive simulation, handy for charts and the README.

Examples:
    python run_scenario.py
    python run_scenario.py --extra-crew 1 --days 500
    python run_scenario.py --no-storm
"""
import argparse
import os

from marsbase import alerts, crew as crew_mod, inventory as inv_mod, simulation


def main():
    parser = argparse.ArgumentParser(description="Simulate the Mars base.")
    parser.add_argument("--days", type=int, default=simulation.DEFAULT_DAYS)
    parser.add_argument("--extra-crew", type=int, default=0, help="add N extra astronauts (normal activity)")
    parser.add_argument("--no-storm", action="store_true")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    crew = crew_mod.load_crew()
    for i in range(args.extra_crew):
        crew_mod.add_member(crew, "Extra astronaut %d" % (i + 1), "Specialist", "normal")
    storm = (0, 0, 1.0) if args.no_storm else (200, 60, 0.3)
    result = simulation.run(crew, crew_mod.load_rates(), inv_mod.load_inventory(),
                            inv_mod.load_equipment(), inv_mod.load_deliveries(), args.days, storm)
    first = alerts.first_shortage(result)
    print("Crew:", len(crew), "| days:", args.days, "| storm:", "no" if args.no_storm else "days 200-259 (solar x0.3)")
    for resource in inv_mod.RESOURCES:
        day = result["shortage_day"][resource]
        print("  %-8s %s" % (resource, "never runs out" if day == -1 else "runs out on day %d" % day))
    print("First shortage:", "none" if first is None else "%s on day %d" % first)
    out = args.out or os.path.join("output", "simulation_crew%d.png" % len(crew))
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    simulation.plot(result, out)
    print("Chart saved to", out)


if __name__ == "__main__":
    main()
