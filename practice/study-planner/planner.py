"""Functions for planning study time. All values are hours."""

WEEKLY_GOAL = 10


def remaining_hours(hours, goal=WEEKLY_GOAL):
    """Return how many hours are still missing to reach the goal."""
    return max(goal - total_hours(hours), 0)


def total_hours(hours):
    """Return the total of a list of study hours."""
    if any(h < 0 for h in hours):
        raise ValueError("hours must not be negative")
    return sum(hours)


def longest_session(hours):
    """Return the longest session, or 0 if there is none."""
    return max(hours, default=0)
