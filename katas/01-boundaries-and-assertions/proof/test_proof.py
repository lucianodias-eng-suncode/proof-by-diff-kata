import unittest

from runner.load import solution


class Proof(unittest.TestCase):
    def test_first_page_starts_at_the_first_item(self):
        self.assertEqual(solution(__file__).paginate([1, 2, 3], 1, 2), [1, 2])

    def test_invalid_page_is_rejected(self):
        with self.assertRaises(ValueError):
            solution(__file__).paginate([1, 2, 3], 0, 2)
