import math

import pytest

from my_turtle.steering import drive_command, wrap


def test_drives_straight_at_a_goal_ahead():
    linear, angular, distance = drive_command(0, 0, 0, 5, 0)
    assert linear == 2.0
    assert angular == pytest.approx(0.0)
    assert distance == pytest.approx(5.0)


def test_turns_on_the_spot_when_facing_away():
    linear, _, _ = drive_command(0, 0, math.pi, 5, 0)
    assert linear == 0.0


@pytest.mark.parametrize('angle, expected', [
    (0.0, 0.0),
    (1.5 * math.pi, -0.5 * math.pi),
    (-1.5 * math.pi, 0.5 * math.pi),
])
def test_wrap_takes_the_short_way_round(angle, expected):
    assert wrap(angle) == pytest.approx(expected)