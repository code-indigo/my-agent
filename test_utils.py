"""Unit tests for utils.py."""

import unittest

from utils import calculate_average, get_user_name


class TestCalculateAverage(unittest.TestCase):
    """Tests for calculate_average()."""

    # --- Empty / falsy inputs ---
    def test_empty_list_returns_zero(self):
        """An empty list should return 0."""
        self.assertEqual(calculate_average([]), 0)

    # --- Single element ---
    def test_single_positive_integer(self):
        """A list with one integer should return that integer as a float."""
        self.assertEqual(calculate_average([5]), 5)

    def test_single_zero(self):
        """A list containing only zero should return 0."""
        self.assertEqual(calculate_average([0]), 0)

    def test_single_negative_integer(self):
        """A list with one negative integer should return that value."""
        self.assertEqual(calculate_average([-4]), -4)

    # --- Multiple integers ---
    def test_multiple_positive_integers(self):
        """Average of [1, 2, 3, 4, 5] should be 3.0."""
        self.assertAlmostEqual(calculate_average([1, 2, 3, 4, 5]), 3.0)

    def test_all_same_values(self):
        """Average of identical values should equal that value."""
        self.assertEqual(calculate_average([7, 7, 7, 7]), 7.0)

    def test_mixed_positive_and_negative(self):
        """Average of [-5, 5] should be 0.0."""
        self.assertAlmostEqual(calculate_average([-5, 5]), 0.0)

    def test_all_negative_integers(self):
        """Average of [-1, -2, -3] should be -2.0."""
        self.assertAlmostEqual(calculate_average([-1, -2, -3]), -2.0)

    # --- Floats ---
    def test_float_values(self):
        """Average of [1.5, 2.5] should be 2.0."""
        self.assertAlmostEqual(calculate_average([1.5, 2.5]), 2.0)

    def test_mixed_int_and_float(self):
        """Average of [1, 2, 3.0] should be 2.0."""
        self.assertAlmostEqual(calculate_average([1, 2, 3.0]), 2.0)

    # --- Non-integer average ---
    def test_non_whole_average(self):
        """Average of [1, 2] should be 1.5."""
        self.assertAlmostEqual(calculate_average([1, 2]), 1.5)

    # --- Large numbers ---
    def test_large_numbers(self):
        """Average of [1_000_000, 2_000_000] should be 1_500_000.0."""
        self.assertAlmostEqual(
            calculate_average([1_000_000, 2_000_000]), 1_500_000.0
        )


class TestGetUserName(unittest.TestCase):
    """Tests for get_user_name()."""

    # --- Falsy inputs ---
    def test_none_input_returns_none(self):
        """None should return None."""
        self.assertIsNone(get_user_name(None))

    def test_empty_dict_returns_none(self):
        """An empty dict is falsy and should return None."""
        self.assertIsNone(get_user_name({}))

    # --- Missing or empty name ---
    def test_dict_without_name_key_returns_none(self):
        """A dict with no 'name' key should return None."""
        self.assertIsNone(get_user_name({"age": 30}))

    def test_empty_name_string_returns_none(self):
        """A dict with an empty 'name' string should return None."""
        self.assertIsNone(get_user_name({"name": ""}))

    # --- Valid name cases ---
    def test_lowercase_name_is_uppercased(self):
        """A lowercase name should be returned in uppercase."""
        self.assertEqual(get_user_name({"name": "alice"}), "ALICE")

    def test_uppercase_name_stays_uppercase(self):
        """An already-uppercase name should be returned as-is in uppercase."""
        self.assertEqual(get_user_name({"name": "BOB"}), "BOB")

    def test_mixed_case_name_is_uppercased(self):
        """A mixed-case name should be fully uppercased."""
        self.assertEqual(get_user_name({"name": "ChArLiE"}), "CHARLIE")

    def test_name_with_spaces(self):
        """A name containing spaces should be uppercased in full."""
        self.assertEqual(get_user_name({"name": "john doe"}), "JOHN DOE")

    def test_extra_keys_are_ignored(self):
        """Extra keys in the dict should not affect the result."""
        self.assertEqual(
            get_user_name({"name": "diana", "age": 25, "role": "admin"}),
            "DIANA",
        )


if __name__ == "__main__":
    unittest.main()
