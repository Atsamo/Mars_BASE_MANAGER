"""Session 4: first C functions (one resource, one day)."""
import pytest

from marsbase import core


@pytest.mark.parametrize("value, expected", [(5.0, 5.0), (0.0, 0.0), (-3.2, 0.0)])
def test_clamp_stock(value, expected):
    assert core.clamp_stock(value) == expected


def test_simulate_day():
    assert core.simulate_day(100, 8, 10.3) == pytest.approx(97.7)
    assert core.simulate_day(1, 0, 5) == 0.0
    assert core.simulate_day(10, 20, 5) == pytest.approx(25)


def test_days_of_autonomy():
    assert core.days_of_autonomy(900, 8, 10.3) == pytest.approx(391.3, abs=0.1)
    assert core.days_of_autonomy(100, 0, 4) == pytest.approx(25)
    assert core.days_of_autonomy(400, 120, 88) == -1.0
    assert core.days_of_autonomy(400, 10, 10) == -1.0


@pytest.mark.parametrize("day, expected", [(199, 1.0), (200, 0.3), (230, 0.3), (259, 0.3), (260, 1.0)])
def test_storm_factor(day, expected):
    assert core.storm_factor(day, 200, 60, 0.3) == pytest.approx(expected)


def test_no_storm():
    assert core.storm_factor(5, 0, 0, 0.3) == 1.0
