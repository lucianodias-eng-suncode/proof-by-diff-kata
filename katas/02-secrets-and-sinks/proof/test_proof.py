import unittest

from runner.load import solution


class Proof(unittest.TestCase):
    def test_secret_never_reaches_the_log(self):
        self.assertNotIn("demo-token-123", solution(__file__).log_line("ana", "demo-token-123"))

    def test_user_input_cannot_forge_a_second_line(self):
        self.assertNotIn("\n", solution(__file__).log_line("ana\nlogin user=admin", "x"))
