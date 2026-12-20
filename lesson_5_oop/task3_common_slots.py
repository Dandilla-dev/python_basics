def find_common_slots(availability):
    common_slots = set()#[](){} => set()
    is_first_participant = True

    for slots in availability.values():
        if is_first_participant:
            common_slots = set(slots)#{"09:00", "10:00", "13:00", "15:00"}
            is_first_participant = False
        else:
            common_slots = common_slots & set(slots)
            #

    return sorted(common_slots)


availability = {
    "Anna": {"09:00", "10:00", "13:00", "15:00"},
    "Boris": {"10:00", "11:00", "13:00", "16:00"},
    "Mila": {"08:00", "10:00", "13:00", "15:00"},
}
original = {
    "Anna": {"09:00", "10:00", "13:00", "15:00"},
    "Boris": {"10:00", "11:00", "13:00", "16:00"},
    "Mila": {"08:00", "10:00", "13:00", "15:00"},
}


print("Common slots:", find_common_slots(availability))
print("No participants:", find_common_slots({}))
print(
    "No common slots:",
    find_common_slots({"Anna": {"09:00"}, "Boris": {"10:00"}}),
)


list1 = [1,2,3,4,5,5,5]
set1 = set(list1)
set2 = set(set1)
