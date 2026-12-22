import unittest

import planner


class PlannerTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(planner.total_hours([1, 2, 3]), 6)

    def test_total_of_empty_list_is_zero(self):
        self.assertEqual(planner.total_hours([]), 0)

    def test_negative_hours_are_rejected(self):
        with self.assertRaises(ValueError):
            planner.total_hours([3, -2])

    def test_remaining(self):
        self.assertEqual(planner.remaining_hours([4], goal=10), 6)

    def test_remaining_is_never_negative(self):
        self.assertEqual(planner.remaining_hours([12], goal=10), 0)

    def test_longest_session(self):
        self.assertEqual(planner.longest_session([1, 3, 2]), 3)
        self.assertEqual(planner.longest_session([]), 0)


if __name__ == "__main__":
    unittest.main()
