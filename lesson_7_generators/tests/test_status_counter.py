"""
запись должна быть словарем, значения других типов пропускаются
поле статус должно содержать целое число 100...599
строки, логические значения, нон и числа вне диапазона не считаются статусами
записи без поля статус пропускаются
пустой вход дает пустой словарь
исходные записи не изменяются
вход можно обработать за один проход без создания копии всего набора
"""
from unittest import TestCase

from lesson_7_generators.status_counter import count_status_codes


class TestCountStatusCodes(TestCase):
    def test_counts_each_status(self):
        requests = [
            {"status": 200},
            {"status": 201},
            {"status": 404},
            {"status": 500},
            {"status": 404},
            {"status": 200},
            {"status": 201},
            {"status": 200},
            {"status": 404},
        ]
        expected = {200: 3, 201: 2, 404: 3, 500: 1}
        actual = count_status_codes(requests)
        self.assertEqual(expected, actual)

    def test_returns_empty_dict_for_empty_input(self):
        expected = {}
        actual = count_status_codes([])
        self.assertEqual(expected, actual)

    def test_skip_missing_status(self):
        requests = [
            {"status": 200},
            {"status": None},
            {},
            {"status": 404},
            {"status": True},
            {"status": 666},
            {"status": 99},
        ]
        expected = {200: 1, 404: 1}
        actual = count_status_codes(requests)
        self.assertEqual(expected, actual)

    def test_skips_value_not_records(self):
        requests = [
            {"status": 200},
            None,
            {"statuss": 200},
            "status: 404",
            {"status": True},

        ]
        expected = {200:1}
        actual = count_status_codes(requests)
        self.assertEqual(expected,actual)

    def test_skips_value_not_status(self):
        requests = [
            {"value": 200},
            None,
            {"statuss": 200},
            "status: 404",
            {"mama": 200},

        ]
        expected = {}
        actual = count_status_codes(requests)
        self.assertEqual(expected,actual)
