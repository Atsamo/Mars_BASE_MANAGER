"""Session 5: the full simulation in C (arrays, pointers, nested loops)."""
import pytest

from marsbase import core, crew as crew_mod, inventory as inv, simulation


def test_apply_deliveries():
    stock = core.apply_deliveries([10.0, 20.0], 3, [(3, 1, 5.0), (4, 0, 100.0), (3, 0, 1.5)])
    assert stock == pytest.approx([11.5, 25.0])
    assert core.apply_deliveries([10.0], 1, []) == [10.0]


def test_simulate_tiny_by_hand():
    # one resource: start 10, +1 per day, -3 per day -> 8, 6, 4, 2, 0, 0
    history, shortage, count = core.simulate([10.0], [1.0], [3.0], 6)
    assert [row[0] for row in history] == pytest.approx([10, 8, 6, 4, 2, 0, 0])
    assert shortage == [5] and count == 1


def test_simulate_two_resources_with_delivery_and_storm():
    # resource 0 = water, resource 1 = energy (solar)
    history, shortage, count = core.simulate(
        [5.0, 10.0], [0.0, 4.0], [2.0, 4.0], 4, energy_index=1,
        storm=(2, 2, 0.5), deliveries=[(3, 0, 10.0)])
    assert len(history) == 5
    assert history[0] == pytest.approx([5, 10])
    assert history[1] == pytest.approx([3, 10])
    assert history[2] == pytest.approx([1, 8])      # storm: energy produced 2 instead of 4
    assert history[3] == pytest.approx([9, 6])      # delivery of 10 water on day 3
    assert history[4] == pytest.approx([7, 6])
    assert shortage == [-1, -1] and count == 0


def test_full_scenario_matches_reference():
    result = simulation.run(crew_mod.load_crew(), crew_mod.load_rates(), inv.load_inventory(),
                            inv.load_equipment(), inv.load_deliveries())
    assert result["shortage_day"] == {"oxygen": 416, "water": 489, "food": 251, "energy": 248}
    assert len(result["history"]["water"]) == 501


def test_first_day_below():
    assert core.first_day_below([900, 500, 120, 90, 50], 100) == 3
    assert core.first_day_below([900, 500], 100) == -1
    assert core.first_day_below([], 100) == -1
