import copy
import math


def is_finite_number(value):
    return type(value) is int or (
            type(value) is float and math.isfinite(value)
    )


# ========FIRST TASK=============

def clean_tags(raw_tags, allowed_tags):
    if not isinstance(raw_tags, (list, tuple)):
        print("Error: raw_tags must be a list or tuple.")
        return None
    if not isinstance(allowed_tags, (list, tuple, set)):
        print("Error: allowed_tags must be a list, tuple or set.")
        return None

    allowed = set()
    for tag in allowed_tags:
        if isinstance(tag, str) and tag.strip():
            allowed.add(tag.strip().lower())

    known = set()
    unknown = set()
    for tag in raw_tags:
        if not isinstance(tag, str):
            print(f"skipping {tag!r}: not a string")
            continue
        tag = tag.strip().lower()
        if not tag:
            continue
        if tag in allowed:
            known.add(tag)
        else:
            unknown.add(tag)

    return sorted(known), sorted(unknown)


raw = [" Python", "python", "SQL ", "", "   ", "Go", "cooking", "Cooking", 42]
allowed = ["python", "sql", "go"]
raw_copy, allowed_copy = raw.copy(), allowed.copy()
print(clean_tags(raw, allowed))
print("raw not changed:", raw == raw_copy)
print("allowed not changed:", allowed == allowed_copy)
print(clean_tags([], allowed))
print(clean_tags(["", "  "], allowed))
print(clean_tags(["Rust", "rust"], allowed))
print(clean_tags("python", allowed))


# ========SECOND TASK=============

class ReadingProgress:
    def __init__(self, title, total_pages, pages_read=0):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("title must be a non-empty string")
        if type(total_pages) is not int or total_pages <= 0:
            raise ValueError("total_pages must be a positive int")
        if type(pages_read) is not int or not 0 <= pages_read <= total_pages:
            raise ValueError("pages_read must be an int from 0 to total_pages")
        self.title = title.strip()
        self.total_pages = total_pages
        self.pages_read = pages_read

    def read(self, pages):
        if type(pages) is not int or pages <= 0:
            print(f"Error: pages must be a positive int, got {pages!r}")
            return False
        left = self.total_pages - self.pages_read
        if pages > left:
            print(f"Error: only {left} pages left in '{self.title}'")
            return False
        self.pages_read += pages
        return True

    def percent(self):
        return round(self.pages_read / self.total_pages * 100, 1)

    def __str__(self):
        return (f"{self.title}: {self.pages_read}/{self.total_pages} pages "
                f"({self.percent()}%)")

    def __repr__(self):
        return (f"ReadingProgress({self.title!r}, {self.total_pages}, "
                f"{self.pages_read})")


book1 = ReadingProgress("Dune", 600)
book2 = ReadingProgress("1984", 300)
book1.read(150)
book2.read(30)
print(book1)
print(book2)
print(book1.percent())
print(book2.read(-5))
print(book2.read(1000))
print(book2.read(2.5))
print(book2)
print(book2.read(270), book2)
print([book1, book2])
try:
    ReadingProgress("Bad", -10)
except ValueError as error:
    print("ValueError:", error)


# ========THIRD TASK=============

def find_common_slots(availability):
    if not isinstance(availability, dict):
        print("Error: availability must be a dict.")
        return None
    if not availability:
        return []
    for name, slots in availability.items():
        if not isinstance(slots, set):
            print(f"Error: slots of {name!r} must be a set.")
            return None
        if not all(isinstance(slot, str) for slot in slots):
            print(f"Error: slots of {name!r} must be strings.")
            return None

    all_slots = list(availability.values())
    common = set(all_slots[0])
    for slots in all_slots[1:]:
        common = common & slots
    return sorted(common)


availability = {
    "Anna": {"09:00", "10:00", "13:00", "15:00"},
    "Boris": {"10:00", "11:00", "13:00", "16:00"},
    "Mila": {"08:00", "10:00", "13:00", "15:00"},
}
snapshot = copy.deepcopy(availability)
print(find_common_slots(availability))
print("not changed:", availability == snapshot)
print(find_common_slots({"Anna": {"09:00"}, "Boris": {"10:00"}}))
print(find_common_slots({}))
print(find_common_slots({"Anna": ["09:00"]}))


# ========FOURTH TASK=============

def sort_key(pair):
    name = pair[0]
    count = pair[1]
    return (-count, name)


def recommend_friends(network, user, blocked):
    if not isinstance(network, dict):
        print("Error: network must be a dict.")
        return None
    if not isinstance(user, str) or user not in network:
        print(f"Error: unknown user {user!r}.")
        return None
    if not isinstance(blocked, (set, list, tuple)):
        print("Error: blocked must be a set, list or tuple.")
        return None
    for name, friends in network.items():
        if not isinstance(friends, set):
            print(f"Error: friends of {name!r} must be a set.")
            return None

    blocked = set(blocked)
    my_friends = network[user]

    mutual = {}
    for friend in my_friends:
        for candidate in network.get(friend, set()):
            if (candidate == user or candidate in my_friends
                    or candidate in blocked):
                continue
            mutual[candidate] = mutual.get(candidate, 0) + 1

    return sorted(mutual.items(), key=sort_key)


network = {
    "Anna": {"Boris", "Clara"},
    "Boris": {"Anna", "Dina", "Erik"},
    "Clara": {"Anna", "Dina", "Fay"},
    "Dina": {"Boris", "Clara", "Greg"},
    "Erik": {"Boris"},
    "Fay": {"Clara"},
    "Greg": {"Dina"},
}
snapshot = copy.deepcopy(network)
blocked = {"Fay"}
print(recommend_friends(network, "Anna", blocked))
print("not changed:", network == snapshot and blocked == {"Fay"})
print(recommend_friends(network, "Anna", set()))
print(recommend_friends(network, "Anna", {"Dina", "Erik", "Fay"}))
print(recommend_friends({"A": {"B"}, "B": {"A"}}, "A", set()))
print(recommend_friends(network, "Zoe", set()))
