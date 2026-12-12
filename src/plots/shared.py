import pandas as pd
from matplotlib import pyplot as plt

from src.shared_types import FlightState

cmap = plt.get_cmap("tab10")


def add_state_changes_to_plot(all_data: pd.DataFrame, column_name: str = "timestamp"):
    """
    Add vertical lines to the plot for each flight state change.
    """
    state_changes = all_data[~all_data["flight_state"].duplicated()]
    for i, (idx, row) in enumerate(state_changes.iterrows()):
        plt.axvline(
            x=row[column_name],
            linestyle="--",
            alpha=0.5,
            color=cmap(i % cmap.N),
            label=f"{FlightState(row['flight_state']).name}",
        )
