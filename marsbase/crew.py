"""The crew of the base: who lives here, and how much they consume.

Each astronaut is a dictionary:
    {"name": "Amina Diallo", "role": "Commander", "activity": "normal"}

The activity level changes consumption: an astronaut doing heavy work
outside breathes and drinks more than one resting inside.
"""
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
CREW_FILE = os.path.join(DATA_DIR, "crew.csv")
RATES_FILE = os.path.join(DATA_DIR, "consumption_rates.csv")

# Multiplier applied to the per-person rates (project assumption, see README)
ACTIVITY_LEVELS = {"rest": 0.85, "normal": 1.0, "intense": 1.25}


def load_rates(path=RATES_FILE):
    """PROVIDED. Return {"oxygen": 0.82, "water": 2.5, "food": 1.51, "energy": 10.0}."""
    rates = {}
    with open(path, encoding="utf-8") as file:
        file.readline()
        for line in file:
            fields = line.strip().split(",")
            if len(fields) >= 3:
                rates[fields[0]] = float(fields[2])
    return rates


def load_crew(path=CREW_FILE):
    """Read crew.csv (columns: name,role,activity) and return a list of
    astronaut dictionaries. Skip the header line and empty lines."""
    # TODO(S2.1): open, skip header, split each line into 3 fields.
    crew = []# This is the list of dictionaries which show the astronust's name, role and activity.
    with open(path, encoding="utf-8") as file:#Automatically open and close it after usage.
        file.readline()#Ignores the first line.
        for line in file:#Loops through each line of the cvs file.
            fields = line.strip().split(",")#Converst each line to a list. Strip() remove leading or ending spaces. Split(",") cuts the string to a list at the point where there is a coma
            if len(fields) == 3:#Takes only rows in the correct forms(3 fields).
                crew.append({"name": fields[0], "role": fields[1], "activity": fields[2]})#appends the dictionary to the end of crew list.
    return crew # returns the new list.
    raise NotImplementedError("TODO S2.1")


def find_member(crew, name):
    """Return the astronaut whose name matches (ignore upper/lower case and
    spaces around), or None."""
    # TODO(S2.2)
    target_name = name.strip().lower() #Removes leading and trailing spaces and converts the name to lower case.
    for astronaut in crew: #Loops through each astronaut in the crew list.
        if astronaut["name"].strip().lower() == target_name: #Used to compare all astronouts in the crew with the target_name and ignors spaces with .strip() and converts to lower case with .lower().
            return  astronaut#Returns the astronaut if the name matches.
    return None #Returns None if no astronaut matches the target_name.
    raise NotImplementedError("TODO S2.2")


def add_member(crew, name, role, activity="normal"):
    """Add a new astronaut at the end of the list and return it.
    Raise ValueError if:
    - the name is empty (after strip)
    - an astronaut with the same name already exists (use find_member)
    - the activity is not one of ACTIVITY_LEVELS"""
    # TODO(S2.3): three checks, then append.
    target_name = name.strip().lower() #Removes leading and trailing spaces and converts to lower case.
    expeted_activities = ACTIVITY_LEVELS.keys()#Gets the expected activities from the ACTIVITY_LEVELS dictionary.
    if not target_name:
        raise ValueError("Name cannot be empty")
    if find_member(crew, name):
        raise ValueError("An astronaut with the same name already exists")
    if activity not in expeted_activities:
        raise ValueError("Activity is not in the expected activities")
    crew.append({"name": name.strip(), "role": role.strip(), "activity": activity.strip()})#Appends a dictionarr with the information about the new astronaut.
    return crew[-1]#Returns the last astronaut in the crew list, which is the newly added astronaut.
    raise NotImplementedError("TODO S2.3")


def remove_member(crew, name):
    """Remove the astronaut from the list and return his/her dictionary.
    Raise KeyError if nobody has that name."""
    # TODO(S2.4)
    if not find_member(crew, name):
        raise KeyError("No astronaut has that name")
    for i in range(len(crew)):
        if name.strip().lower() == crew[i]["name"].strip().lower():
            deleted_astronaut = crew[i]
            del crew[i]
            return deleted_astronaut
    raise NotImplementedError("TODO S2.4")


def crew_daily_needs(crew, rates):
    """Total consumption of the whole crew for ONE day, per resource:
        need[resource] = sum over astronauts of rates[resource] * multiplier
    where multiplier = ACTIVITY_LEVELS[astronaut activity].
    Return a dictionary with the same keys as rates.
    Example: 2 astronauts, one "normal" and one "rest", oxygen rate 0.82:
             oxygen need = 0.82 * 1.0 + 0.82 * 0.85 = 1.517"""
    # TODO(S2.5): start every resource at 0.0, then two nested loops.
    #rates is a dictionary which give the consumption per day per parson for a resource. crew is a list of dictionary about the various astronauts. From crew we can get the activity for each astronaut ; normal, intense or rest. Now from the very first dictionary each activity has their consumption level. for example normal will consume a particular resource for 1 person, rest will consume 0.85 of what one person consumes for a resource and intense will consume 1.25 of what one person consumes for a resource. So we can get the total consumption for a resource by multiplying the consumption rate for a resource. Hence, the rate of consumption perday for a person is rate[resource]*activity level for that astronaut. Now we can get the total consumption for a resource by summing up the consumption for each astronaut in the crew.
    needs = {}
    for resource in rates:
        needs[resource] = 0.0
    for astronaut in crew:
        activity_multiplier = ACTIVITY_LEVELS[astronaut["activity"]] # Gets the multiplier for the activity level from the ACTIVITY_LEVELS dictionary.
        for resource in rates:
            needs[resource] += (activity_multiplier)*(rates[resource]) # Calculates the total consumption for each resource by multiplying the rate by the activity multiplier and adding it to the needs dictionary.
    return needs # Returns the total consumption for each resource for the whole crew.
    raise NotImplementedError("TODO S2.5")
