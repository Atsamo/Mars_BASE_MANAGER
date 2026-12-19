"""Interactive menu of Mars Base Manager."""
import os

from marsbase import alerts, crew as crew_mod, inventory as inv_mod, simulation

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(ROOT, "output")

MENU = """
============ MARS BASE MANAGER ============
 1. Show the crew
 2. Add an astronaut
 3. Remove an astronaut
 4. Show stocks and alerts
 5. Record a delivery
 6. Run the simulation (500 days)
 7. Save stocks
 8. Quit
==========================================="""


def ask_choice(prompt, valid_choices):
    """Ask until the answer (spaces removed around it) is one of
    valid_choices. Print "Invalid choice, try again." after each wrong
    answer. Return the valid answer."""
    # TODO(S7.1): a while loop left only with return.
    while True:
        answer = input(prompt).strip()
        if answer in valid_choices:
            return answer
        print("Invalid choice, try again.")
    raise NotImplementedError("TODO S7.1")


def ask_positive_number(prompt):
    """Ask until the user types a number strictly greater than 0.
    Print "Please type a positive number." after each wrong answer
    (text that is not a number, zero, or negative). Return a float."""
    # TODO(S7.2): while + try/except ValueError around float().
    while True:
        answer = input(prompt).strip()
        try:
            number = float(answer)
            if number > 0:
                return number
            else:
                print("Please type a positive number.")
        except ValueError:
            print("Please type a positive number.")
    raise NotImplementedError("TODO S7.2")


# ---------------------------------------------------- menu actions (PROVIDED)
class Base:
    """Everything the menu works on, loaded once."""

    def __init__(self):
        self.crew = crew_mod.load_crew()
        self.rates = crew_mod.load_rates()
        self.inventory = inv_mod.load_inventory()
        self.equipment = inv_mod.load_equipment()
        self.deliveries = inv_mod.load_deliveries()


def action_show_crew(base):
    for member in base.crew:
        print("  %-18s %-12s %s" % (member["name"], member["role"], member["activity"]))
    print("  " + str(len(base.crew)) + " astronauts")


def action_add(base):
    name = input("Name: ")
    role = input("Role: ")
    activity = ask_choice("Activity (rest/normal/intense): ", list(crew_mod.ACTIVITY_LEVELS))
    crew_mod.add_member(base.crew, name, role, activity)
    print("Welcome to Mars,", name.strip() + "!")


def action_remove(base):
    member = crew_mod.remove_member(base.crew, input("Name of the astronaut to remove: "))
    print(member["name"], "is going back to Earth.")


def action_alerts(base):
    production, consumption = simulation.daily_balance(base.crew, base.rates, base.equipment)
    print("Stocks:")
    for resource in inv_mod.RESOURCES:
        print("  %-8s %9.1f %s   (+%.1f / -%.1f per day)" % (
            resource, base.inventory[resource], inv_mod.UNITS[resource],
            production[resource], consumption[resource]))
    print("Autonomy:")
    print(alerts.format_report(alerts.build_alerts(base.inventory, production, consumption)))


def action_delivery(base):
    resource = ask_choice("Resource (" + "/".join(inv_mod.RESOURCES) + "): ", inv_mod.RESOURCES)
    amount = ask_positive_number("Amount: ")
    new = inv_mod.add_stock(base.inventory, resource, amount)
    print("New stock of", resource + ":", round(new, 1), inv_mod.UNITS[resource])


def action_simulate(base):
    result = simulation.run(base.crew, base.rates, base.inventory, base.equipment, base.deliveries)
    first = alerts.first_shortage(result)
    if first is None:
        print("The base holds for", result["days"], "days. Mission possible!")
    else:
        print("WARNING:", first[0], "runs out on day", first[1], "of", result["days"])
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "simulation_crew%d.png" % len(base.crew))
    simulation.plot(result, path)
    print("Chart saved to", path)


def action_save(base):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "inventory_saved.csv")
    inv_mod.save_inventory(base.inventory, path)
    print("Stocks saved to", path)


def main():
    """Main loop: load the base, then show MENU, ask a choice between "1"
    and "8" with ask_choice, run the matching action function, and start
    again, until "8" (print a goodbye message and stop).
    If an action raises an error (ValueError, KeyError...), print it and
    come back to the menu instead of crashing."""
    base = Base()
    print("Base loaded:", len(base.crew), "astronauts.")
    # TODO(S7.3): a dictionary {"1": action_show_crew, ...} makes it short.
    action = {
            "1": action_show_crew,
            "2": action_add,
            "3": action_remove,
            "4": action_alerts,
            "5": action_delivery,
            "6": action_simulate,
            "7": action_save }
    while True:
        print(MENU)
        choice = ask_choice("Your choice: ", [str(i) for i in range(1, 9)])
        if choice == "8":
            print("Goodbye!")
            break
        try:
            action[choice](base)
        except Exception as e:
            print("Error:", e)
    #raise NotImplementedError("TODO S7.3")
