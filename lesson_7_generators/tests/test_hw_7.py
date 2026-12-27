from unittest import TestCase

from lesson_7_generators.hw_7 import generate_multiples, make_batches


class TestGenerateMultiples(TestCase):
    def test_generate_multiples_3_4(self):
        number = 3
        count = 4
        expected = [3, 6, 9, 12]
        result = list(generate_multiples(number, count))
        self.assertEqual(result, expected)

    def test_generate_multiples_7_1(self):
        number = 7
        count = 1
        expected = [7]
        result = list(generate_multiples(number, count))
        self.assertEqual(result, expected)

    def test_generate_multiples_number_zero(self):
        number = 0
        count = 5
        expected = []
        result = list(generate_multiples(number, count))
        self.assertEqual(result, expected)

    def test_generate_multiples_count_zero(self):
        number = 3
        count = 0
        expected = []
        result = list(generate_multiples(number, count))
        self.assertEqual(result, expected)

class TestMakeBatches(TestCase):
    def test_make_batches_items_7(self):
        items = range(1, 8)
        batch_size = 3
        expected = [[1, 2, 3], [4, 5, 6], [7]]
        result = list(make_batches(items, batch_size))
        self.assertEqual(result, expected)

    def test_make_batches_items_division_size(self):
        items = range(1, 7)
        batch_size = 3
        expected = [[1, 2, 3], [4, 5, 6]]
        result = list(make_batches(items, batch_size))
        self.assertEqual(result, expected)

    def test_make_batches_items_lower_size(self):
        items = range(1, 3)
        batch_size = 3
        expected = [[1, 2]]
        result = list(make_batches(items, batch_size))
        self.assertEqual(result, expected)

    def test_make_batches_no_items(self):
        items = []
        batch_size = 3
        expected = []
        result = list(make_batches(items, batch_size))
        self.assertEqual(result, expected)

    def test_make_batches_items_zero(self):
        items = 0
        batch_size = 3
        expected = []
        result = list(make_batches(items, batch_size))
        self.assertEqual(result, expected)

    def test_make_batches_batch_size_zero(self):
        items = range(1, 7)
        batch_size = 0
        expected = []
        result = list(make_batches(items, batch_size))
        self.assertEqual(result, expected)

    def test_make_batches_items_generator_input(self):
        items = (number for number in range(1, 8))
        batch_size = 3
        expected = [[1, 2, 3], [4, 5, 6], [7]]
        result = list(make_batches(items, batch_size))
        self.assertEqual(result, expected)



