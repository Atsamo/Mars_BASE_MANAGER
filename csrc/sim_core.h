/*
 * sim_core.h - Public interface of the Mars Base Manager simulation engine.
 *
 * Python loads this engine as a shared library (sim_core.dll on Windows,
 * libsim_core.so on Linux) with ctypes. See marsbase/core.py.
 */
#ifndef SIM_CORE_H
#define SIM_CORE_H

#ifdef _WIN32
#define SIM_API __declspec(dllexport)
#else
#define SIM_API
#endif

/* ---------- Session 4: one resource, one day ---------- */
SIM_API double clamp_stock(double value);
SIM_API double simulate_day(double stock, double production, double consumption);
SIM_API double days_of_autonomy(double stock, double production, double consumption);
SIM_API double storm_factor(int day, int storm_start, int storm_length, double factor);

/* ---------- Session 5: many resources, many days ---------- */
SIM_API void apply_deliveries(double *stock, int day,
                              const int *deliv_day, const int *deliv_res,
                              const double *deliv_amount, int n_deliv);

SIM_API int simulate(const double *start_stock,
                     const double *production, const double *consumption,
                     int n_res, int n_days,
                     int energy_index,
                     int storm_start, int storm_length, double storm_cut,
                     const int *deliv_day, const int *deliv_res,
                     const double *deliv_amount, int n_deliv,
                     double *history, int *shortage_day);

SIM_API int first_day_below(const double *series, int n, double threshold);

SIM_API const char *sim_core_version(void);

#endif /* SIM_CORE_H */
