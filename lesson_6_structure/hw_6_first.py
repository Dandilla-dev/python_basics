from array import array
from bisect import bisect_left, bisect_right
import random

def create_race(count):
    race = []
    for number in range(1, count+1):
        time = round(60 + random.uniform(0, 20), 1)
        record = {"Pilot name": f"Pilot {number}", "Drone number": f"Drone {number}", "Time": time}
        race.append(record)
    return race

# drone_race = [
#     {"Pilot name": "Pilot 1", "Drone number": "Drone 1", "Time": 72.4 },
#     {"Pilot name": "Pilot 2", "Drone number": "Drone 2", "Time": 65.0 },
#     {"Pilot name": "Pilot 3", "Drone number": "Drone 3", "Time": 72.4 },
#     {"Pilot name": "Pilot 4", "Drone number": "Drone 4", "Time": 81.2 },
#     {"Pilot name": "Pilot 5", "Drone number": "Drone 5", "Time": 68.5 }
# ]

drone_race = create_race(4)

def keySort_by_time(drone_race):
    return drone_race["Time"]

def sort_race(race):
    return sorted(race, key=keySort_by_time)

drone_race_sorted = sort_race(drone_race)
times = []
for item in drone_race_sorted:
    times.append(item["Time"])

drone_race_array = array("d", times)
print(drone_race_array)
print("Sorted results:", drone_race_sorted)

def get_pilots_by_time(list_, min_, max_):
    left = bisect_left(list_, min_, key=keySort_by_time)
    right = bisect_right(list_, max_, key=keySort_by_time)
    return list_[left:right]


print(get_pilots_by_time(drone_race_sorted, 68.5, 72.4))

def get_place_and_count(times_array, time):
    left = bisect_left(times_array,time)
    right = bisect_right(times_array,time)
    place = left + 1
    count = right - left
    return [place, count]

def get_full_info(race, times_array, time):
    place, count = get_place_and_count(times_array, time)
    pilots = get_pilots_by_time(race, time, time)
    names = []
    for pilot in pilots:
        names.append(pilot["Pilot name"])
    return [names, place, count]

# print(get_full_info(drone_race_sorted, drone_race_array, 72.4))
print(get_full_info(drone_race_sorted, drone_race_array, times[0]))