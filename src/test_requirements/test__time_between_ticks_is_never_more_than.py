"""Time between ticks is never more than 1/250 sec

The firmware MUST have a tick rate of at least 250Hz.
"""

import pandas as pd

from src.shared_types import FlightState


def test__time_between_ticks_is_never_more_than(data: pd.DataFrame) -> tuple[bool, str]:

    threshold = 4000 # 1/250 * 10e6

    data["delta_t"] = data["timestamp"].diff()
    greater_than_250Hz = data[data["delta_t"] > threshold]["timestamp"]

    # Check if all ticks are within the threshold
    if (len(greater_than_250Hz) == 0):
        return (
            True,
            "",
        )
    else:
        return (
            False,
            f"There are a total of {len(greater_than_250Hz)} ticks with a delta_t of > 4ms (below 250Hz) ({(100 * len(greater_than_250Hz) / len(data)):.2f}%)",
        )
