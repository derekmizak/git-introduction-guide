import unittest

from report import progress_message


class ReportTest(unittest.TestCase):
    def test_goal_reached(self):
        self.assertEqual(progress_message([5, 5], 10), "Goal reached.")

    def test_hours_missing(self):
        self.assertEqual(progress_message([4], 10), "6 hours to go.")


if __name__ == "__main__":
    unittest.main()
