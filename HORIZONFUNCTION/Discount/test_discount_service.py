import unittest
from discount_service import calculate_discounted_price

class TestDiscountService(unittest.TestCase):
    def test_save10_promo(self):
        self.assertEqual(calculate_discounted_price("Cereal", 100, "SAVE10"), 90.0)
        self.assertEqual(calculate_discounted_price("Milk", 5.50, "SAVE10"), 4.95)

    def test_halfoff_promo(self):
        self.assertEqual(calculate_discounted_price("Laptop", 1000, "HALFOFF"), 500.0)

    def test_invalid_or_no_promo(self):
        self.assertEqual(calculate_discounted_price("Bread", 20, "INVALID"), 20.0)
        self.assertEqual(calculate_discounted_price("Eggs", 10, None), 10.0)

    def test_edge_cases(self):
        self.assertEqual(calculate_discounted_price("Freebie", 0, "SAVE10"), 0.0)
        with self.assertRaises(ValueError):
            calculate_discounted_price("Ghost", -10, "SAVE10")

if __name__ == "__main__":
    unittest.main()
