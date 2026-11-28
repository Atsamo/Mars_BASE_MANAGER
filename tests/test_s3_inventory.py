"""Session 3: stocks, equipment (files, conversions, booleans, exceptions)."""
import pytest

from marsbase import inventory as inv


def test_load_inventory():
    stock = inv.load_inventory()
    assert stock == {"oxygen": 300.0, "water": 900.0, "food": 800.0, "energy": 400.0}
    assert isinstance(stock["water"], float)


def test_save_then_load(tmp_path):
    path = tmp_path / "saved.csv"
    inv.save_inventory({"oxygen": 12.5, "water": 3.0}, str(path))
    assert path.read_text(encoding="utf-8").splitlines()[0] == "resource,amount"
    assert inv.load_inventory(str(path)) == {"oxygen": 12.5, "water": 3.0}


def test_add_stock():
    stock = inv.load_inventory()
    assert inv.add_stock(stock, "food", 500) == 1300.0
    with pytest.raises(KeyError):
        inv.add_stock(stock, "gold", 10)
    with pytest.raises(ValueError):
        inv.add_stock(stock, "food", 0)


def test_withdraw_stock():
    stock = inv.load_inventory()
    assert inv.withdraw_stock(stock, "water", 100) == 800.0
    with pytest.raises(ValueError):
        inv.withdraw_stock(stock, "water", 5000)
    assert stock["water"] == 800.0
    with pytest.raises(ValueError):
        inv.withdraw_stock(stock, "water", -1)
    with pytest.raises(KeyError):
        inv.withdraw_stock(stock, "gold", 1)


def test_load_equipment():
    machines = inv.load_equipment()
    assert len(machines) == 5
    solar = machines[0]
    assert solar["name"] == "Solar array A" and solar["produces"] == "energy"
    assert solar["amount_per_day"] == 50.0 and solar["solar"] is True and solar["working"] is True
    assert machines[2]["solar"] is False and machines[2]["energy_kwh_per_day"] == 12.0


def test_daily_production():
    production, machine_energy = inv.daily_production(inv.load_equipment())
    assert production == {"oxygen": 2.4, "water": 8.0, "food": 1.0, "energy": 100.0}
    assert machine_energy == 47.0


def test_broken_machine_produces_nothing():
    machines = inv.load_equipment()
    machines[2]["working"] = False  # water recycler broken
    production, machine_energy = inv.daily_production(machines)
    assert production["water"] == 0.0 and machine_energy == 35.0
