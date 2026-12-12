"""State machine transitions from Boost to Coast when acceleration less than threshold for more than 5 ticks

The state machine MUST transition from BOOST to COAST when axial acceleration drops below when the
configured burnout acceleration threshold (default 0) is met for the configured amount of ticks (duration, default = 5).
"""

import pandas as pd

from src.shared_types import FlightState


def test__transition_from_boost_to_coast(data: pd.DataFrame) -> tuple[bool, str]:
    accel_thres = 0
    num_ticks = 5

    # find the first index where the flight state is APOGEE
    first_coast_booster_index = data[data["flight_state"] == FlightState.FS_COAST_BOOSTER].index.min()
    if first_coast_booster_index is None:
        return (
            True, 
            "Never entered COAST_BOOSTER state, test passed",
        )

    if first_coast_booster_index < num_ticks:
        return (
            False,
            "Not enough ticks to check acceleration threshold",
        )

    # Get num ticks before the first COAST_BOOSTER state
    start_index = first_coast_booster_index - num_ticks
    accel_data = data.loc[start_index:first_coast_booster_index, "acc_x"]

    # Check if all accel_data values are above the threshold
    if (accel_data < accel_thres).all():
        return (
            True,
            "",
        )
    else:
        return (
            False,
            f"State machine does NOT transition from Boost to Coast when acceleration less than threshold for more than 5 ticks. Last few ticks before Coast state: {accel_data.tolist()}",
        )
