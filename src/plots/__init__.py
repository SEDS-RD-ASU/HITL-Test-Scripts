import pandas as pd

from .clock_deviation import clock_deviation
from .delta_t import delta_t


def generate_plots(data: pd.DataFrame):
    return [
        delta_t(data),
        clock_deviation(data),
    ]
