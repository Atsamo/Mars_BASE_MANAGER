"""Stocks, equipment and deliveries of the base.

- inventory: dictionary {resource: amount}, e.g. {"water": 900.0, ...}
- equipment: list of dictionaries, one per machine
- deliveries: list of dictionaries, one per cargo item
"""
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
INVENTORY_FILE = os.path.join(DATA_DIR, "inventory.csv")
EQUIPMENT_FILE = os.path.join(DATA_DIR, "equipment.csv")
DELIVERIES_FILE = os.path.join(DATA_DIR, "deliveries.csv")

RESOURCES = ["oxygen", "water", "food", "energy"]
UNITS = {"oxygen": "kg", "water": "kg", "food": "kg", "energy": "kWh"}


def load_inventory(path=INVENTORY_FILE):
    """Read inventory.csv (columns: resource,amount) and return a dictionary
    {resource: amount as float}."""
    # TODO(S3.1)
    inventory ={}
    with open(path, encoding="utf-8") as file:
        file.readline()
        for line in file:
            field  = line.strip().split(",")
            if len(field) == 2:
                inventory[field[0]] = float(field[1])
    return inventory
    raise NotImplementedError("TODO S3.1")


def save_inventory(inventory, path):
    """Write the inventory back to a CSV file with the same format
    (header "resource,amount", then one line per resource)."""
    # TODO(S3.2): open with "w", write the header, then one line per item.
    with open(path, "w", encoding="utf-8") as file:
        file.write("resource,amount\n")
        for resource, amount in inventory.items():
            file.write(f"{resource},{amount}\n")
    #raise NotImplementedError("TODO S3.2")


def add_stock(inventory, resource, amount):
    """Add amount to a resource (a delivery). Return the new amount.
    Raise KeyError if the resource is unknown, ValueError if amount <= 0."""
    # TODO(S3.3)
    if resource not in inventory:
        raise KeyError(f"Unknown resource: {resource}")
    if amount <= 0:
        raise ValueError("Amount must be a positive number")
    inventory[resource] += amount
    return inventory[resource]


def withdraw_stock(inventory, resource, amount):
    """Take amount out of a resource. Return the new amount.
    Raise KeyError if the resource is unknown, ValueError if amount <= 0
    or if there is not enough in stock (the stock must stay unchanged)."""
    # TODO(S3.4)
    if resource not in inventory:
        raise KeyError(f"Unknown resource: {resource}")
    if amount <= 0:
        raise ValueError("Amount must be a positive number")
    if inventory[resource] < amount:
        raise ValueError("Stock can not be negative")
    inventory[resource] -= amount
    return inventory[resource]



def load_equipment(path=EQUIPMENT_FILE):
    """Read equipment.csv. Columns:
        name,produces,amount_per_day,energy_kwh_per_day,solar,working
    Return a list of dictionaries where amount_per_day and
    energy_kwh_per_day are floats, and solar and working are booleans
    (True when the text is "yes")."""
    # TODO(S3.5): like load_inventory, with 6 columns and 2 booleans.
    with open(path, encoding="utf-8") as file:
        file.readline()
        equipment = []
        for line in file:
            field = line.strip().split(",")
            if len(field) == 6:
                equipment.append({
                    "name": field[0],
                    "produces": field[1],
                    "amount_per_day": float(field[2]),
                    "energy_kwh_per_day": float(field[3]),
                    "solar": field[4].lower() == "yes",
                    "working": field[5].lower() == "yes"
                })
    return equipment
    raise NotImplementedError("TODO S3.5")


def daily_production(equipment):
    """Return two dictionaries computed from the WORKING machines only:
    - production: {resource: total amount produced per day}
    - machine_energy: total kWh per day used by the machines
    Every resource of RESOURCES must appear in production (0.0 if nothing).
    Return them as a tuple (production, machine_energy)."""
    # TODO(S3.6)
    production = {"oxygen": 0.0, "water": 0.0, "food": 0.0, "energy": 0.0}
    machine_energy = 0.0

    for item in equipment:
        if not item["working"]:
            continue
        resource = item["produces"]
        production[resource] += item["amount_per_day"]
        machine_energy += item["energy_kwh_per_day"]

    return production, machine_energy
    raise NotImplementedError("TODO S3.6")


def load_deliveries(path=DELIVERIES_FILE):
    """PROVIDED. Return a list of {"day", "resource", "amount", "ship"}."""
    deliveries = []
    with open(path, encoding="utf-8") as file:
        file.readline()
        for line in file:
            f = line.strip().split(",")
            if len(f) == 4:
                deliveries.append({"day": int(f[0]), "resource": f[1],
                                   "amount": float(f[2]), "ship": f[3]})
    return deliveries
