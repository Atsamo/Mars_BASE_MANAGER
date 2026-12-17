/*
 * sim_core.c - Mars Base Manager simulation engine.
 *
 * The engine answers one question: day after day, how do the stocks of
 * the base evolve, and when does a resource run out?
 *
 * Every function is called from Python through ctypes (marsbase/core.py).
 * Read each contract comment, write the code, then run:
 *     build.bat              (Windows)   or   ./build.sh   (Linux/macOS)
 *     python -m pytest tests/test_s4_engine_basics.py -v
 */
#include "sim_core.h"

#define MAX_RESOURCES 16

/* ===================================================================
 * SESSION 4 - One resource, one day
 * =================================================================== */

/* A stock can never be negative: you cannot have -3 kg of water.
 * Return value if it is positive or zero, otherwise 0.0. */
double clamp_stock(double value)
{
    /* TODO(S4.1): one if statement. */
    if (value < 0.0) {
        return 0.0;
    }
    return value;
}

/* The heart of the simulation, for ONE resource and ONE day:
 *     new stock = stock + production - consumption
 * and the result can never go below zero (use clamp_stock).
 * Example: stock 100, production 8, consumption 10.3  ->  97.7 */
double simulate_day(double stock, double production, double consumption)
{
    /* TODO(S4.2): one line, reuse clamp_stock(). */
    stock = clamp_stock(stock + production - consumption);
    return stock;
}

/* How many days can the base last with this resource if nothing changes?
 *     net = production - consumption   (per day)
 * - if net >= 0 the stock never decreases: return -1.0 (meaning "forever")
 * - otherwise return stock / (consumption - production)
 * Example: stock 900, production 8, consumption 10.3  ->  391.3 days */
double days_of_autonomy(double stock, double production, double consumption)
{
    /* TODO(S4.3): compute net, handle the "forever" case first. */
    double net = production - consumption;
    if (net >= 0.0){
        return -1.0; // forever so if more is produced than consumed the stock will not run out.
    }
    else{
        return stock / (consumption - production); // stock / (-net) = stock / (consumption - production)
    }
}

/* Dust storms on Mars hide the Sun and cut solar power.
 * A storm starts on day storm_start and lasts storm_length days:
 * it covers days storm_start, storm_start + 1, ..., storm_start + storm_length - 1.
 * Return factor during the storm, and 1.0 on every other day.
 * Example: start 200, length 30, factor 0.5:
 *          day 199 -> 1.0, day 200 -> 0.5, day 229 -> 0.5, day 230 -> 1.0 */
double storm_factor(int day, int storm_start, int storm_length, double factor)
{
    /* TODO(S4.4): one condition with && (careful with the last day). */
    if (day >= storm_start && day < storm_start + storm_length){
        return factor;
    }
    else{
        return 1.0;
    }
}

/* ===================================================================
 * SESSION 5 - Many resources, many days (arrays and pointers)
 * =================================================================== */

/* Cargo ships bring supplies. Delivery number k arrives on day deliv_day[k]
 * and adds deliv_amount[k] to resource number deliv_res[k].
 * For every delivery whose day equals `day`, add its amount to stock[...].
 * stock is an ARRAY passed by pointer: your changes are seen by the caller. */
void apply_deliveries(double *stock, int day,
                      const int *deliv_day, const int *deliv_res,
                      const double *deliv_amount, int n_deliv)
{
    /* TODO(S5.1): one loop over the deliveries, one if. */
}

/* Run the whole simulation.
 *
 * Inputs
 *   start_stock[r], production[r], consumption[r] : one value per resource r
 *   n_res        : number of resources (at most 16)
 *   n_days       : number of days to simulate
 *   energy_index : index of the energy resource (its production is solar)
 *   storm_start, storm_length, storm_cut : the dust storm (see storm_factor)
 *   deliv_*      : the deliveries (see apply_deliveries)
 * Outputs
 *   history      : table of (n_days + 1) rows and n_res columns, stored row
 *                  after row in a 1-D array:  history[d * n_res + r]
 *                  is the stock of resource r at the END of day d.
 *                  Row 0 holds the starting stocks.
 *   shortage_day[r] : first day on which resource r reached 0, or -1.
 * Return the number of resources that ran out at least once.
 *
 * Algorithm
 *   copy start_stock into a local array stock[], write row 0, set every
 *   shortage_day to -1
 *   for d = 1 .. n_days:
 *       apply_deliveries(stock, d, ...)
 *       for each resource r:
 *           prod = production[r]
 *           if r is the energy resource: prod = prod * storm_factor(d, ...)
 *           stock[r] = simulate_day(stock[r], prod, consumption[r])
 *           if stock[r] <= 0 and shortage_day[r] is still -1: shortage_day[r] = d
 *           history[d * n_res + r] = stock[r]
 */
int simulate(const double *start_stock,
             const double *production, const double *consumption,
             int n_res, int n_days,
             int energy_index,
             int storm_start, int storm_length, double storm_cut,
             const int *deliv_day, const int *deliv_res,
             const double *deliv_amount, int n_deliv,
             double *history, int *shortage_day)
{
    /* TODO(S5.2): follow the algorithm above step by step.
     * Start with the copy and row 0, run the tests, then add the loops. */
    return 0;
}

/* Return the first index i where series[i] < threshold, or -1 if none.
 * Used to find "the day the water stock goes under 100 kg". */
int first_day_below(const double *series, int n, double threshold)
{
    /* TODO(S5.3): a loop that returns as soon as it finds the answer. */
    return -1;
}

/* ===================================================================
 * Utility (provided)
 * =================================================================== */
const char *sim_core_version(void)
{
    return "sim_core 1.0";
}
