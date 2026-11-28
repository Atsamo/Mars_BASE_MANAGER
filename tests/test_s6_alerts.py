"""Session 6: alerts and reports (conditions, tuples, string formatting)."""
import pytest

from marsbase import alerts


@pytest.mark.parametrize("days, expected", [(-1, "OK"), (3.5, "CRITICAL"), (6.99, "CRITICAL"), (7, "WARNING"),
                                            (12, "WARNING"), (30, "OK"), (391, "OK")])
def test_status_for(days, expected):
    assert alerts.status_for(days) == expected


def test_build_alerts():
    inventory = {"oxygen": 300, "water": 900, "food": 20, "energy": 400}
    production = {"oxygen": 2.4, "water": 8, "food": 1, "energy": 120}
    consumption = {"oxygen": 3.362, "water": 10.25, "food": 6.191, "energy": 88}
    result = alerts.build_alerts(inventory, production, consumption)
    assert [r[0] for r in result] == ["oxygen", "water", "food", "energy"]
    assert result[1][1] == pytest.approx(400.0)
    assert result[2][2] == "CRITICAL"
    assert result[3] == ("energy", -1.0, "OK")


def test_first_shortage():
    assert alerts.first_shortage({"shortage_day": {"oxygen": 416, "water": 489, "food": 251, "energy": 248}}) == ("energy", 248)
    assert alerts.first_shortage({"shortage_day": {"oxygen": -1, "water": -1, "food": -1, "energy": -1}}) is None
    assert alerts.first_shortage({"shortage_day": {"oxygen": 10, "water": 10, "food": -1, "energy": -1}}) == ("oxygen", 10)


def test_format_report():
    text = alerts.format_report([("oxygen", 391.3, "OK"), ("food", 12.0, "WARNING"), ("energy", -1, "OK")])
    assert text.split("\n") == [
        "oxygen     391.3 days  OK",
        "food        12.0 days  WARNING",
        "energy   forever       OK",
    ]
