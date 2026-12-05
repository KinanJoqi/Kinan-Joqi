from collections import defaultdict
from datetime import datetime, timedelta, timezone
from fractions import Fraction


def power_curve(timings, watts, idle, start):
    """Add piecewise-linear per-job loads; return only changes of slope."""
    if type(idle) is not int or idle < 0:
        raise ValueError("idle wattage must be a nonnegative integer")
    if not isinstance(watts, dict) or set(watts) != {row["id"] for row in timings}:
        raise ValueError("assign watts to every scheduled job")
    if any(type(w) is not int or w < 0 for w in watts.values()):
        raise ValueError("job wattage must be nonnegative and integral")
    base = datetime.fromisoformat(start.replace("Z", "+00:00"))
    if base.tzinfo is None or base.microsecond:
        raise ValueError("start needs a timezone and whole seconds")
    base = base.astimezone(timezone.utc)
    changes = defaultdict(int)
    energy_ws = 0
    end = max(row["finish"] for row in timings)
    for row in timings:
        begin, finish = row["start"], row["finish"]
        if finish - begin < 2:
            raise ValueError("the ramp model requires job durations of at least two seconds")
        load = watts[row["id"]]
        for sec, delta in [(begin, load), (begin + 1, -load), (finish - 1, -load), (finish, load)]:
            changes[sec] += delta
        energy_ws += load * (finish - begin - 1)
    changes[0] += 0
    changes[end] += 0
    points = []
    power, slope, previous = idle, 0, 0
    for sec in sorted(changes):
        power += slope * (sec - previous)
        stamp = (base + timedelta(seconds=sec)).isoformat()
        points.append((stamp, power))
        slope += changes[sec]
        previous = sec
    return points, Fraction(idle * end + energy_ws, 3600)
