"""Session 2: the crew (lists, dictionaries, functions, exceptions)."""
import pytest

from marsbase import crew as crew_mod


def test_load_crew():
    crew = crew_mod.load_crew()
    assert len(crew) == 4
    assert crew[0] == {"name": "Amina Diallo", "role": "Commander", "activity": "normal"}
    assert crew[3]["activity"] == "rest"


def test_find_member():
    crew = crew_mod.load_crew()
    assert crew_mod.find_member(crew, "  mei tanaka ")["role"] == "Biologist"
    assert crew_mod.find_member(crew, "Elon") is None


def test_add_member_ok():
    crew = crew_mod.load_crew()
    member = crew_mod.add_member(crew, "  Sara Okafor ", "Geologist", "intense")
    assert member == {"name": "Sara Okafor", "role": "Geologist", "activity": "intense"}
    assert len(crew) == 5 and crew[-1] is member


@pytest.mark.parametrize("name, activity", [("   ", "normal"), ("amina diallo", "normal"), ("Sara", "sleeping")])
def test_add_member_errors(name, activity):
    crew = crew_mod.load_crew()
    with pytest.raises(ValueError):
        crew_mod.add_member(crew, name, "Geologist", activity)
    assert len(crew) == 4


def test_remove_member():
    crew = crew_mod.load_crew()
    removed = crew_mod.remove_member(crew, "LUCAS FERREIRA")
    assert removed["role"] == "Engineer" and len(crew) == 3
    with pytest.raises(KeyError):
        crew_mod.remove_member(crew, "Lucas Ferreira")


def test_crew_daily_needs_small_example():
    crew = [{"name": "A", "role": "x", "activity": "normal"},
            {"name": "B", "role": "x", "activity": "rest"}]
    needs = crew_mod.crew_daily_needs(crew, {"oxygen": 0.82, "water": 2.5})
    assert needs["oxygen"] == pytest.approx(0.82 + 0.82 * 0.85)
    assert needs["water"] == pytest.approx(2.5 + 2.5 * 0.85)


def test_crew_daily_needs_full_crew():
    needs = crew_mod.crew_daily_needs(crew_mod.load_crew(), crew_mod.load_rates())
    assert needs["oxygen"] == pytest.approx(3.362)
    assert needs["food"] == pytest.approx(6.191)
    assert set(needs) == {"oxygen", "water", "food", "energy"}


def test_empty_crew_needs_nothing():
    needs = crew_mod.crew_daily_needs([], {"oxygen": 0.82})
    assert needs == {"oxygen": 0.0}
