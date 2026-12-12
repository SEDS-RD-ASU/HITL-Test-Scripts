"""Firmware does not declare apogee (FS_UNDER_DROGUES) when vertical acceleration is greater than 2G within the last 5 ticks

The firmware MUST declare apogee (FS_UNDER_DROGUES) only when vertical acceleration drops below the configured acceleration (default = 2G)
for the configured amount of ticks (default = 5).
"""

import pandas as pd

from src.shared_types import FlightState


def test__firmware_does_not_declare_apogee(data: pd.DataFrame) -> tuple[bool, str]:
    accel_thres = 9.81 * 2
    num_ticks = 5

    # find the first index where the flight state is APOGEE
    first_apogee_index = data[data["flight_state"] == FlightState.FS_UNDER_DROGUES].index.min()
    if first_apogee_index is None:
        return (
            True, 
            "Never entered APOGEE state, test passed",
        )

    if first_apogee_index < num_ticks:
        return (
            False,
            "Not enough ticks to check acceleration threshold",
        )

    # Get num ticks before the first APOGEE state
    start_index = first_apogee_index - num_ticks
    accel_data = data.loc[start_index:first_apogee_index, "acc_x"]

    # Check if all accel_data values are above the threshold
    if (accel_data < accel_thres).all():
        return (
            True,
            "",
        )
    else:
        return (
            False,
            f"Firmware does not declare apogee when vertical acceleration is greater than 2G within the last 5 ticks. Last few ticks before Apogee state: {accel_data.tolist()}",
        )
