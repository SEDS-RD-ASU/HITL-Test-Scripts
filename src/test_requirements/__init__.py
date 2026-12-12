# import pandas as pd

from .test__state_machine_goes_to_boost_state import (
    test__state_machine_goes_to_boost_state,
)
from .test__state_machine_stays_in_pad_state import (
    test__state_machine_stays_in_pad_state,
)
from .test__firmware_does_not_declare_apogee import (
    test__firmware_does_not_declare_apogee,
)
from .test__transition_from_boost_to_coast import (
    test__transition_from_boost_to_coast,
)
from .test__time_between_ticks_is_never_more_than import (
    test__time_between_ticks_is_never_more_than,
)


def run_test_scripts(data):
    # all tests should return a tuple[bool, str] for easy data parsing
    # if the test SUCCEEDS, entry should have (true, "")
    # if the test FAILS, entry should have (false, "Fail Reason")
    tests: dict[str, tuple[bool, str]] = {
        "State Machine stays in PAD State until 3g for 5ticks": test__state_machine_stays_in_pad_state(
            data
        ),
        "State Machine goes to BOOST State at 3g for 5ticks": test__state_machine_goes_to_boost_state(
            data
        ),
        "Firmware does not declare apogee when vertical acceleration is greater than 2G within the last 5 ticks": test__firmware_does_not_declare_apogee(
            data
        ),
        "State machine transitions from Boost to Coast when acceleration less than threshold for more than 5 ticks": test__transition_from_boost_to_coast(
            data
        ),
        "Time between ticks is never more than 1/250 sec": test__time_between_ticks_is_never_more_than(
            data
        ),
    }

    return tests
