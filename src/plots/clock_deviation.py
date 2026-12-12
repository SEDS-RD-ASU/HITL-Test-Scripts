from io import BytesIO
from typing import BinaryIO

import pandas as pd
from matplotlib import pyplot as plt

from src.shared_types import FlightState

def clock_deviation(all_data: pd.DataFrame) -> BinaryIO:
    """
    Create a graph of the clock deviation between the ASCENT board and a perfect clock.
    """
    data = all_data.copy()
    mean_delta_t = data["timestamp"].diff().mean()
    data["clock_deviation"] = data["timestamp"] - mean_delta_t * data.index
    data = data[["timestamp", "clock_deviation"]].dropna()
    state_changes = all_data[~all_data["flight_state"].duplicated()]

    plt.figure(figsize=(11, 8.5))
    plt.plot(
        data["timestamp"],
        data["clock_deviation"],
        marker=",",
        color="black",
        linestyle="None",
        label="Clock Deviation (ms)",
    )
    plt.axhline(
        0,
        color="tab:red",
        linestyle="-",
        label="Zero Deviation",
    )
    # show all the flight state changes and the new state name
    for i, (idx, row) in enumerate(state_changes.iterrows()):
        plt.axvline(
            x=row["timestamp"],
            linestyle="--",
            alpha=0.5,
            color=cmap(i % cmap.N),
            label=f"{FlightState(row['flight_state']).name}",
        )
    plt.xlabel("Timestamp (ms)")
    plt.ylabel("Clock Deviation (ms)")
    plt.title("Clock Deviation Over Time")
    plt.legend()

    # Save the plot to a BytesIO object
    img_buffer = BytesIO()
    plt.savefig(img_buffer, format="png", bbox_inches="tight")
    img_buffer.seek(0)

    return img_buffer