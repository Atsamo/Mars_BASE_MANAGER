"""Bridge between Python and the C simulation engine (csrc/sim_core.c).

PROVIDED BY THE MENTOR. You do not need to modify this file, but read it:
it shows how ctypes turns Python lists into C arrays and back.
"""
import ctypes
import os
import sys

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_BUILD = os.path.join(_ROOT, "build")


def _library_path():
    if sys.platform.startswith("win"):
        name = "sim_core.dll"
    elif sys.platform == "darwin":
        name = "libsim_core.dylib"
    else:
        name = "libsim_core.so"
    return os.path.join(_BUILD, name)


def _load():
    path = _library_path()
    if not os.path.exists(path):
        raise RuntimeError(
            "C engine not found at " + path + ". "
            "Compile it first: run build.bat (Windows) or ./build.sh (Linux/macOS)."
        )
    lib = ctypes.CDLL(path)
    d, i = ctypes.c_double, ctypes.c_int
    pd, pi = ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int)

    lib.clamp_stock.argtypes = [d]
    lib.clamp_stock.restype = d
    lib.simulate_day.argtypes = [d, d, d]
    lib.simulate_day.restype = d
    lib.days_of_autonomy.argtypes = [d, d, d]
    lib.days_of_autonomy.restype = d
    lib.storm_factor.argtypes = [i, i, i, d]
    lib.storm_factor.restype = d
    lib.apply_deliveries.argtypes = [pd, i, pi, pi, pd, i]
    lib.apply_deliveries.restype = None
    lib.simulate.argtypes = [pd, pd, pd, i, i, i, i, i, d, pi, pi, pd, i, pd, pi]
    lib.simulate.restype = i
    lib.first_day_below.argtypes = [pd, i, d]
    lib.first_day_below.restype = i
    lib.sim_core_version.argtypes = []
    lib.sim_core_version.restype = ctypes.c_char_p
    return lib


_lib = None


def lib():
    """Return the loaded C library (loaded once, on first use)."""
    global _lib
    if _lib is None:
        _lib = _load()
    return _lib


def _doubles(values):
    return (ctypes.c_double * max(1, len(values)))(*values)


def _ints(values):
    return (ctypes.c_int * max(1, len(values)))(*values)


# ----------------------------------------------------------- session 4
def clamp_stock(value):
    return lib().clamp_stock(value)


def simulate_day(stock, production, consumption):
    return lib().simulate_day(stock, production, consumption)


def days_of_autonomy(stock, production, consumption):
    return lib().days_of_autonomy(stock, production, consumption)


def storm_factor(day, storm_start, storm_length, factor):
    return lib().storm_factor(day, storm_start, storm_length, factor)


# ----------------------------------------------------------- session 5
def apply_deliveries(stock, day, deliveries):
    """stock: list of floats (modified copy returned).
    deliveries: list of (day, resource_index, amount)."""
    arr = _doubles(stock)
    lib().apply_deliveries(arr, day,
                           _ints([x[0] for x in deliveries]),
                           _ints([x[1] for x in deliveries]),
                           _doubles([x[2] for x in deliveries]),
                           len(deliveries))
    return list(arr[:len(stock)])


def simulate(start_stock, production, consumption, n_days, energy_index=-1,
             storm=(0, 0, 1.0), deliveries=()):
    """Run the C simulation.

    Returns (history, shortage_day, count) where history[d][r] is the stock
    of resource r at the end of day d (day 0 = start).
    """
    n_res = len(start_stock)
    hist = (ctypes.c_double * ((n_days + 1) * n_res))()
    short = (ctypes.c_int * n_res)()
    deliveries = list(deliveries)
    count = lib().simulate(
        _doubles(start_stock), _doubles(production), _doubles(consumption),
        n_res, n_days, energy_index,
        storm[0], storm[1], storm[2],
        _ints([x[0] for x in deliveries]), _ints([x[1] for x in deliveries]),
        _doubles([x[2] for x in deliveries]), len(deliveries),
        hist, short)
    history = [[hist[d * n_res + r] for r in range(n_res)] for d in range(n_days + 1)]
    return history, list(short), count


def first_day_below(series, threshold):
    return lib().first_day_below(_doubles(series), len(series), threshold)


def version():
    return lib().sim_core_version().decode("ascii")
