
import unittest

from budget import (
    input_tokens,
    output_tokens,
    total_tokens,
    daily_cost,
    monthly_cost,
    safe_rpm,
    safe_tpm
)


class TestTokenBudget(unittest.TestCase):

    def test_input_tokens(self):
        self.assertEqual(input_tokens, 2400000)

    def test_output_tokens(self):
        self.assertEqual(output_tokens, 600000)

    def test_total_tokens(self):
        self.assertEqual(total_tokens, 3000000)

    def test_daily_cost(self):
        self.assertAlmostEqual(daily_cost, 1.44)

    def test_monthly_cost(self):
        self.assertAlmostEqual(monthly_cost, 43.20)

    def test_safe_rpm(self):
        self.assertEqual(safe_rpm, 36)

    def test_safe_tpm(self):
        self.assertEqual(safe_tpm, 54000)


if __name__ == "__main__":
    unittest.main()
