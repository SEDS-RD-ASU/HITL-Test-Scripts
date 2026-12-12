from io import BytesIO
from typing import BinaryIO

import pandas as pd
from matplotlib import pyplot as plt

from src.shared_types import FlightState
from .shared import add_state_changes_to_plot


def clock_deviation(all_data: pd.DataFrame) -> BinaryIO:
    """
    Create a graph of the clock deviation between the ASCENT board and a perfect clock.
    """
    data = all_data.copy()
    mean_delta_t = data["timestamp"].diff().mean()
    data["clock_deviation"] = data["timestamp"] - mean_delta_t * data.index
    data = data[["timestamp", "clock_deviation"]].dropna()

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
    add_state_changes_to_plot(all_data)

    plt.xlabel("Timestamp (ms)")
    plt.ylabel("Clock Deviation (ms)")
    plt.title("Clock Deviation Over Time")
    plt.legend(loc="upper left", bbox_to_anchor=(1.02, 1))
    plt.ylim(auto=True)  # Reset the y-axis limits to auto after saving

    # Save the plot to a BytesIO object
    img_buffer = BytesIO()
    plt.savefig(img_buffer, format="png", bbox_inches="tight")
    plt.clf()  # Clear the current figure
    img_buffer.seek(0)

    print(data["clock_deviation"].describe())

    return img_buffer
