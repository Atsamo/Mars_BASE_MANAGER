# Contributions

This project was built during a mentored program (November to December 2026).
This file separates the work of the author from the starting material provided by
the mentor.

## Author: Pleroma Raziel Atsamo Nsibam

**C engine (`csrc/sim_core.c`)**
- `clamp_stock`, `simulate_day`, `days_of_autonomy`, `storm_factor`
- `apply_deliveries`, `simulate` (the full day-by-day simulation with arrays and
  pointers), `first_day_below`

**Python (`marsbase/`)**
- `crew.py`: loading, finding, adding and removing astronauts, daily needs
- `inventory.py`: loading and saving stocks, deliveries and withdrawals, machines,
  daily production
- `alerts.py`: alert levels, alerts list, first shortage, text report
- `cli.py`: input validation and the main menu loop

**Documentation**: the "Why I built this", "Code I am most proud of" and "What I
would do next" sections of the README, and the whole DEVLOG.

<!-- STUDENT: update this list at the end so that it is EXACTLY true.
If your mentor helped you debug a function, say so below. -->

## Provided by the mentor

Mentor: Castel YOUDOM NOUBI (EDIFY SARL), Cisco instructor.

- Project idea, structure and the function **contracts** (names, parameters and the
  comments describing what each function must do)
- `marsbase/core.py` (ctypes bridge), `marsbase/simulation.py` (scenario building and
  charts), the menu actions in `marsbase/cli.py`, `run_scenario.py`, `main.py`
- The data files, build scripts and the automated tests in `tests/`

## Use of AI tools

The starting material listed above was prepared by my mentor with the help of an AI
assistant (Claude, by Anthropic).
- No AI was used to create any function  listed in the author section. AI assistant(Gemni AI) was only used as a support too to help comprehend the function of certain line of code in python.
- I used AI to get a list of all string methods to use for my function.
- I used my AI assistant not to generate function but to review the concept of strings in python which can be trickish. 
- I used my AI assistant to understand the material provided by my mentor.
<!-- STUDENT: describe YOUR OWN use of AI honestly, for example:
"I did not use AI to write the functions listed in the Author section." -->

_To be completed by the author._
