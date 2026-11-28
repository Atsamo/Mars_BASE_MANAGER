"""Alerts and reports: turn numbers into decisions."""
from marsbase import core
from marsbase.inventory import RESOURCES, UNITS

WARNING_DAYS = 30    # below 30 days of autonomy: WARNING
CRITICAL_DAYS = 7    # below 7 days of autonomy: CRITICAL


def status_for(days):
    """Return the status of a resource from its days of autonomy:
    - days == -1 (stock never decreases)  -> "OK"
    - days < CRITICAL_DAYS                -> "CRITICAL"
    - days < WARNING_DAYS                 -> "WARNING"
    - otherwise                           -> "OK"
    Examples: -1 -> "OK", 3.5 -> "CRITICAL", 12 -> "WARNING", 391 -> "OK" """
    # TODO(S6.1): the order of the tests matters.
    raise NotImplementedError("TODO S6.1")


def build_alerts(inventory, production, consumption):
    """For every resource of RESOURCES, compute its days of autonomy with
    the C function core.days_of_autonomy(stock, production, consumption)
    and its status. Return a list of tuples (resource, days, status),
    in the order of RESOURCES."""
    # TODO(S6.2)
    raise NotImplementedError("TODO S6.2")


def first_shortage(result):
    """From a simulation result (see simulation.run), return a tuple
    (resource, day) for the resource that runs out FIRST, or None if
    nothing runs out. result["shortage_day"] is {resource: day or -1}.
    If two resources run out the same day, keep the first in RESOURCES order."""
    # TODO(S6.3): keep the smallest day, ignore the -1.
    raise NotImplementedError("TODO S6.3")


def format_report(alerts):
    """Return a text table, one line per alert, exactly like:
        oxygen     391.3 days  OK
        food        12.0 days  WARNING
        energy   forever       OK
    Format of each line: resource left-aligned on 8 characters, a space,
    then either the days with 1 decimal right-aligned on 7 characters
    followed by " days", or the word "forever" followed by 5 spaces;
    then two spaces and the status. Lines are joined with "\\n"."""
    # TODO(S6.4): string formatting with % or f-strings.
    raise NotImplementedError("TODO S6.4")
