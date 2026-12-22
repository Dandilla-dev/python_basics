from unittest import TestCase
from lesson_6_structure.part2_bisect import get_numbers_range

EXPECTED_RANGE4_20 = [4, 7, 20, 20, 20, 20]


class TestNumbersRange(TestCase):
    def setUp(self):
        self.numbers = [1, 1, 4, 7, 20, 20, 20, 20, 30, 100]

    def test_range_includes_both_boundaries_4_20(self):
        actual = get_numbers_range(self.numbers, 4, 20)
        self.assertEqual(EXPECTED_RANGE4_20, actual)

    def test_range_includes_both_boundaries_4_30(self):
        actual = get_numbers_range(self.numbers, 4, 30)
        expected = EXPECTED_RANGE4_20.copy()
        expected.append(30)
        self.assertEqual(expected, actual)

    def test_range_includes_both_boundaries_1_20(self):
        actual = get_numbers_range(self.numbers, 1, 20)
        expected = [1,1,4,7,20,20,20,20]
        self.assertEqual(expected, actual)