import unittest

from runner.load import solution


class Proof(unittest.TestCase):
    def test_failure_is_recorded_and_not_swallowed(self):
        events = []
        with self.assertRaises(ZeroDivisionError):
            solution(__file__).handle(lambda: 1 / 0, events)
        self.assertEqual(events, [{"event": "job_failed", "error": "ZeroDivisionError"}])
