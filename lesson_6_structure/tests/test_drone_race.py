from unittest import TestCase
from lesson_6_structure.hw_6_first import sort_race, get_pilots_by_time, get_place_and_count


class TestDroneRace(TestCase):
    def setUp(self):
        self.race = [
    {"Pilot name": "Pilot 1", "Drone number": "Drone 1", "Time": 72.4 },
    {"Pilot name": "Pilot 2", "Drone number": "Drone 2", "Time": 65.0 },
    {"Pilot name": "Pilot 3", "Drone number": "Drone 3", "Time": 72.4 },
    {"Pilot name": "Pilot 4", "Drone number": "Drone 4", "Time": 81.2 },
    {"Pilot name": "Pilot 5", "Drone number": "Drone 5", "Time": 68.5 }
]


    def test_sort(self):
        actual = sort_race(self.race)
        expected = [self.race[1], self.race[4], self.race[0], self.race[2], self.race[3]]
        self.assertEqual(actual, expected)

    def test_range_includes_both_boundaries(self):
        race = sort_race(self.race)
        actual = get_pilots_by_time(race, 68.5, 72.4)
        expected = [self.race[4], self.race[0], self.race[2]]
        self.assertEqual(actual, expected)

    def test_same_results(self):
        times = [65.0, 68.5, 72.4, 72.4, 81.2]
        actual = get_place_and_count(times, 72.4)
        expected = [3, 2]
        self.assertEqual(actual, expected)

    def test_range_without_pilots(self):
        race = sort_race(self.race)
        actual = get_pilots_by_time(race, 0, 1)
        expected = []
        self.assertEqual(actual, expected)

    def test_empty_race(self):
         actual = sort_race([])
         expected = []
         self.assertEqual(actual, expected)