"""A short progress report for the study planner."""

from planner import remaining_hours


def progress_message(hours, goal):
    """Return a sentence that describes the progress."""
    missing = remaining_hours(hours, goal)
    if missing == 0:
        return "Goal reached."
    return f"{missing} hours to go."
