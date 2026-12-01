# Mars Base Manager

**Resource management and survival simulation of a crewed base on Mars, written in Python with a C simulation engine.**

A crew of four lives in a base on Mars for about 500 days, the length of a typical
surface stay. Mars Base Manager keeps track of the crew, the stocks (oxygen, water,
food, energy), the machines that produce resources and the cargo ships that bring
supplies. Then it answers the question every mission planner asks:

> **How long can the crew survive, and which resource will run out first?**

<!-- STUDENT: replace this image with YOUR OWN output (python run_scenario.py) -->
![simulation](docs/images/simulation_crew4.png)

---

## Why I built this

<!-- STUDENT: 4 to 6 sentences, in your own words. Why space? Why a Mars base?
What did you want to learn by mixing Python and C? Be honest and personal. -->
- I choosed to build a system about space becuase since i was a kid i had always been passioned with all what concerns space researh and astronomy.
- I decided to build a program about a Mars base becuase, thats what my mentor adviced me to do, and secondly Space agencies are planning to explore Mars and its important to plan such a trip before trying to visit the red planet(MARS).
- Also when we go for a space misssion calculations are done to see how long a crew can survive and i will be very fatal if there was a single error in the calculations. So a simulation engine which could do the calculations all by itself will be efficient to limit errors and lead to the crew's death.
- By mixing Python and C I wanted to be able to push beyond the limits, think out of the box and explore a new world and engage on a new adventore. To me we should not fear the unknown we should instead embrace it and make it part of our daily life.

---

## How it works

```
 data/*.csv ──► crew.py, inventory.py (Python) ──► daily production and consumption
                                                          │
                                                          ▼
                                       sim_core.c (C, called with ctypes)
                                       day after day, for every resource:
                                       stock = stock + production - consumption
                                       + cargo deliveries, + dust storm on solar power
                                                          │
                                                          ▼
                 alerts.py (Python) ──► days of autonomy, OK / WARNING / CRITICAL
                 simulation.py      ──► chart of the stocks, first shortage day
```

**Why two languages?** Python is great for files, menus, rules and charts. C is close
to the machine: it runs tight loops very fast and makes you manage arrays and memory
yourself. The engine simulates 500 days × 4 resources in one call, and can be run
again for every "what if" scenario instantly.

### The numbers

Consumption rates come from NASA's *Life Support Baseline Values and Assumptions
Document* (BVAD): per crew member and per day, about 0.82 kg of oxygen, 2.5 kg of
drinking water and 1.51 kg of food. Energy use per person (10 kWh/day), the activity
multipliers and the machine figures are simplified project assumptions, listed in
`data/`.

### What the simulation shows

With the default data (4 astronauts, 500 days, a 60-day dust storm from day 200 that
cuts solar power to 30 %), the base fails: energy runs out on day 248 and food on day
251. Adding a fifth astronaut makes food run out on day 195. The challenge: find a
configuration that keeps the crew alive for 500 days.

## Installation (Windows)

1. Install **Python 3.12+** from python.org (tick *Add python.exe to PATH*).
2. Install the C compiler, in PowerShell:
   `winget install --id BrechtSanders.WinLibs.POSIX.UCRT -e`,
   then open a new terminal and check `gcc --version`.
3. In the project folder:

```bat
py -m pip install -r requirements.txt
build.bat
python -m pytest
```

On Linux or macOS use `./build.sh` instead of `build.bat`.

## Usage

```bat
python main.py                          :: interactive menu
python run_scenario.py                  :: default scenario + chart
python run_scenario.py --extra-crew 1   :: what if a fifth astronaut joins?
python run_scenario.py --no-storm       :: what if there is no dust storm?
```

## Project structure

```
csrc/sim_core.c, .h      C engine: daily balance, deliveries, storm, full simulation
marsbase/core.py         ctypes bridge between Python and C
marsbase/crew.py         crew management and daily needs
marsbase/inventory.py    stocks, machines, deliveries
marsbase/alerts.py       days of autonomy, alert levels, text report
marsbase/simulation.py   scenario building and charts
marsbase/cli.py          interactive menu
tests/                   47 automated tests (pytest)
data/                    crew, stocks, machines, deliveries, consumption rates
```

## Code I am most proud of

<!-- STUDENT: 1 to 3 places (file + line numbers) and 2-3 sentences each:
why it matters, a bug you fixed, a design decision. -->
- I am mostly proud of my remove_member function (marsbase\crew.py line 82 to 89). In this part of the code, i took the descision to use the lenght of the crew directly for a range and not to pass through a process of storing many variables which will make the pyhton code slower.
- 
_To be written by the author._

## What I would do next

<!-- STUDENT: 3 honest ideas, e.g. battery capacity, machines that stop when energy
is at zero, random breakdowns, a greenhouse that grows over time. -->

_To be written by the author._

## Credits

See [CONTRIBUTIONS.md](CONTRIBUTIONS.md) for who wrote what, and
[data/README.md](data/README.md) for the sources of the numbers.
Development diary: [DEVLOG.md](DEVLOG.md). License: MIT.
