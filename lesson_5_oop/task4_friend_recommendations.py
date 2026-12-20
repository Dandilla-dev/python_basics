def friend_sort_key(recommendation):
    name, mutual_friends = recommendation
    return -mutual_friends, name


def recommend_friends(network, user, blocked):
    if user not in network:
        return []

    current_friends = network[user]
    candidate_counts = {}

    for friend in current_friends:
        friends_of_friend = network.get(friend, set())

        for candidate in friends_of_friend:
            if candidate == user:
                continue
            if candidate in current_friends or candidate in blocked:
                continue

            candidate_counts[candidate] = candidate_counts.get(candidate, 0) + 1

    recommendations = list(candidate_counts.items())
    recommendations.sort(key=friend_sort_key)
    return recommendations


network = {
    "Anna": {"Boris", "Clara"},
    "Boris": {"Anna", "Dina", "Erik"},
    "Clara": {"Anna", "Dina", "Fay"},
    "Dina": {"Boris", "Clara", "Greg"},
    "Erik": {"Boris"},
    "Fay": {"Clara"},
    "Greg": {"Dina"},
}
original_network = {
    "Anna": {"Boris", "Clara"},
    "Boris": {"Anna", "Dina", "Erik"},
    "Clara": {"Anna", "Dina", "Fay"},
    "Dina": {"Boris", "Clara", "Greg"},
    "Erik": {"Boris"},
    "Fay": {"Clara"},
    "Greg": {"Dina"},
}
blocked = {"Fay"}


print(
    "Anna's recommendations:",
    recommend_friends(network, "Anna", {"Fay"}),
)
print("No user:", recommend_friends(network, "Unknown", set()))
print(
    "All candidates blocked:",
    recommend_friends(network, "Anna", {"Dina", "Erik", "Fay"}),
)
print(
    "Alphabetical tie:",
    recommend_friends(network, "Anna", set()),
)
print(network["Anna"])