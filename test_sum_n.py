import unittest

from sum_n import sum_first_n


class TestSumFirstN(unittest.TestCase):
    def test_small_values(self):
        self.assertEqual(sum_first_n(0), 0)
        self.assertEqual(sum_first_n(1), 1)
        self.assertEqual(sum_first_n(2), 3)
        self.assertEqual(sum_first_n(3), 6)
        self.assertEqual(sum_first_n(10), 55)

    def test_large_value(self):
        self.assertEqual(sum_first_n(100_000), 100_000 * 100_001 // 2)

    def test_type_error(self):
        with self.assertRaises(TypeError):
            sum_first_n(3.14)
        with self.assertRaises(TypeError):
            sum_first_n("5")  # type: ignore[arg-type]

    def test_value_error(self):
        with self.assertRaises(ValueError):
            sum_first_n(-1)


if __name__ == "__main__":
    unittest.main(verbosity=2)