"""Steering math with no ROS in it, so it can be tested in milliseconds."""
import math


def wrap(angle):
    """Return the same angle in the range -pi to pi."""
    return math.atan2(math.sin(angle), math.cos(angle))


def drive_command(x, y, theta, goal_x, goal_y, max_speed=2.0):
    """Return (linear, angular, distance) that steers a robot to the goal."""
    dx, dy = goal_x - x, goal_y - y
    distance = math.hypot(dx, dy)
    error = wrap(math.atan2(dy, dx) - theta)
    linear = min(1.5 * distance, max_speed) if abs(error) < 0.5 else 0.0
    return linear, 4.0 * error, distance