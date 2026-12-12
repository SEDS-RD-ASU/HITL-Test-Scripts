from io import BytesIO
from typing import BinaryIO

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

from .shared import add_state_changes_to_plot


def clock_deviation(all_data: pd.DataFrame) -> BinaryIO:
    """
    Plot timestamp residuals from a linear fit against the sample index.
    """
    data = all_data.copy()
    sample_index = pd.to_numeric(data["n"], errors="coerce")
    timestamps = pd.to_numeric(data["timestamp"], errors="coerce")
    valid = sample_index.notna() & timestamps.notna()
    sample_index = sample_index[valid].to_numpy(dtype=float)
    timestamps = timestamps[valid].to_numpy(dtype=float)

    if len(sample_index) < 2:
        raise ValueError("At least two valid timestamp samples are required")

    centered_index = sample_index - sample_index.mean()
    centered_timestamps = timestamps - timestamps.mean()
    slope = np.dot(centered_index, centered_timestamps) / np.dot(
        centered_index, centered_index
    )
    residuals = centered_timestamps - slope * centered_index

    plt.figure(figsize=(11, 8.5))
    plt.plot(sample_index, residuals, marker=",", color="black", linestyle="None")
    add_state_changes_to_plot(all_data, column_name="n")
    plt.axhline(0, color="tab:red", linestyle="--", label="{slope} µs / tick")
    plt.xlabel("Sample Index")
    plt.ylabel("Timestamp Residual (µs)")
    plt.title("Clock Deviation from Linear Timestamp Fit")
    plt.legend(loc="upper left", bbox_to_anchor=(1.02, 1))
    plt.grid(True)

    img_buffer = BytesIO()
    plt.savefig(img_buffer, format="png", bbox_inches="tight")
    plt.close()
    img_buffer.seek(0)

    return img_buffer
