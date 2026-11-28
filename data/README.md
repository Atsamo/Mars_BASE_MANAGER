# Data and sources

| File | Content |
|---|---|
| `crew.csv` | The astronauts: name, role, activity level (rest, normal, intense). Fictional people. |
| `consumption_rates.csv` | Consumption per person per day, with the source of each number. |
| `inventory.csv` | Starting stocks: oxygen, water, food (kg), energy (kWh). |
| `equipment.csv` | Machines: what they produce per day, the energy they use, solar or not, working or not. |
| `deliveries.csv` | Cargo ships: arrival day, resource, amount. |

## Sources and assumptions

- Oxygen 0.82 kg, drinking water 2.50 kg and edible food 1.51 kg per crew member per
  day: NASA, *Life Support Baseline Values and Assumptions Document* (BVAD),
  NASA/TP-2015-218570 (rounded values).
- A surface stay on Mars of about 500 days corresponds to the usual "long stay"
  mission profile, where the crew waits for Earth and Mars to line up again.
- Project assumptions (simplified on purpose, not NASA values): 10 kWh of electricity
  per person per day; activity multipliers rest 0.85, normal 1.0, intense 1.25;
  the production and energy use of the machines; a dust storm that cuts solar power
  to 30 % for 60 days.

All data files are original to this project (MIT License).
