import unittest

from runner.load import solution


class Proof(unittest.TestCase):
    def test_retry_does_not_charge_twice(self):
        payments = solution(__file__).Payments()
        self.assertEqual(payments.charge("k1", 500), payments.charge("k1", 500))
        self.assertEqual(payments.charges, [500])

    def test_key_reuse_with_another_amount_is_an_error(self):
        payments = solution(__file__).Payments()
        payments.charge("k1", 500)
        with self.assertRaises(ValueError):
            payments.charge("k1", 900)
