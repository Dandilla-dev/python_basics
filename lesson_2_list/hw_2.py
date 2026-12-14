import random

import math


def is_finite_number(value):
    if type(value) is float or type(value) is float:
        return True
    return False

def is_valid_movie(movie):
    if type(movie) is not tuple or len(movie) != 3:
        return False
    title, rating, votes = movie
    return (
        type(title) is str and
        is_finite_number(rating) and
        type(votes) is int and votes >= 0
    )


#First Task

movies1 = [("Dune", 8.0, 900), ("Arrival", 8.0, 1200), ("Up", 8.2, 700), ("Soul", 8.0, 900)]
same_movies = [("Melancholia", 7.5, 500), ("The Fountain", 7.5, 500), ("Mother!", 7.5, 500)]

def define_values(movie):
    if not is_valid_movie:
        return None
    title, rating, votes = movie
    return (-rating, -votes, title)


def rank_movies(movies):
    if type(movies) is not list:
        return []
    for m in movies:
        if not is_valid_movie(m):
           return []
    return sorted(movies, key=define_values)

result = rank_movies(movies1)
print(result)
print(movies1)
print(rank_movies([]))
print(rank_movies([("Dune", 8.0, 900)]))
print(rank_movies(same_movies))

# Second Task
dishes = [("Tea", 2.5, True), ("Coffee", 5.0, True), ("Cake", 4.5, False), ("Juice", 3.0, True)]

def get_available_dishes(dishes, budget):
    return [f"{dish[0]} — {dish[1]:.2f}" for dish in dishes if (budget >= dish[1] and dish[2])]

print(get_available_dishes(dishes, 4.0))
print(get_available_dishes([], 4.0))
print(get_available_dishes(dishes, 0))
print(get_available_dishes(dishes, 5.0))
print(dishes)

# Third Task

participants = ["Mia", "Noah", "Liam", "Emma", "Oliver"]
excluded = ["Noah"]
quantity = 2

def draw_winners(participants, excluded, quantity):
    result = [participant for participant in participants if participant not in excluded]
    temp = min(len(result), quantity)
    return sorted(random.sample(result, quantity))

winners = draw_winners(participants, excluded, quantity)

print(winners)
print(len(winners) == quantity)
print(len(set(winners)) == len(winners))
print(excluded not in winners)
for winner in winners:
    print(winner in participants)
print(winners == sorted(winners))