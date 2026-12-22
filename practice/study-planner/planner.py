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


def average_hours(hours):
    """Return the average length of a study session."""
    return total_hours(hours) / len(hours)
