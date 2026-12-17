"""2) Measure the execution time of selected operations."""
import time

import aspectlib

timings = {}  # name -> [calls, total seconds, slowest call]


def timed(name):
    @aspectlib.Aspect
    def aspect(*args, **kwargs):
        start = time.perf_counter()
        result = yield aspectlib.Proceed
        elapsed = time.perf_counter() - start
        entry = timings.setdefault(name, [0, 0.0, 0.0])
        entry[0] += 1
        entry[1] += elapsed
        entry[2] = max(entry[2], elapsed)
        yield aspectlib.Return(result)
    return aspect


def report():
    lines = ["Performance report (milliseconds)"]
    for name, (calls, total, slowest) in timings.items():
        lines.append(f"  {name:<14} calls={calls:<6} average={total / calls * 1000:.3f} "
                     f"max={slowest * 1000:.3f}")
    return "\n".join(lines)
