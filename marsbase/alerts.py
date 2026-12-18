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
    # TODO(S6.1): the order of the tests matters
    if days == -1:
        return "OK"
    elif days < CRITICAL_DAYS:
        return "CRITICAL"
    elif days < WARNING_DAYS:
        return "WARNING"    
    else:
        return "OK"
    raise NotImplementedError("TODO S6.1")


def build_alerts(inventory, production, consumption):
    """For every resource of RESOURCES, compute its days of autonomy with
    the C function core.days_of_autonomy(stock, production, consumption)
    and its status. Return a list of tuples (resource, days, status),
    in the order of RESOURCES."""
    # TODO(S6.2)
    stock = []
    for resource in RESOURCES:
        days = core.days_of_autonomy(inventory[resource], production[resource], consumption[resource])
        status = status_for(days)
        stock.append((resource, days, status))
    return stock
    raise NotImplementedError("TODO S6.2")


def first_shortage(result):
    """From a simulation result (see simulation.run), return a tuple
    (resource, day) for the resource that runs out FIRST, or None if
    nothing runs out. result["shortage_day"] is {resource: day or -1}.
    If two resources run out the same day, keep the first in RESOURCES order."""
    # TODO(S6.3): keep the smallest day, ignore the -1.
    shortages = result["shortage_day"]
    earliest_day = None
    earliest_resource = None
    for resource in RESOURCES:
        day = shortages[resource]
        if day != -1 and (earliest_day is None or day < earliest_day):
            earliest_day = day
            earliest_resource = resource
    if earliest_resource is not None:
        return (earliest_resource, earliest_day)
    return None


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
    lines = []
    for resource, days, status in alerts:
        if days == -1:
            days_col = f"{'forever':<12}"
        else:
            days_col = f"{days:7.1f} days"
        lines.append(f"{resource:<8} {days_col}  {status}")
    return "\n".join(lines)
    raise NotImplementedError("TODO S6.4")
